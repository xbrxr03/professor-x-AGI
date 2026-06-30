use anyhow::{bail, Result};
use sha2::{Digest, Sha256};
use std::path::{Path, PathBuf};

pub const DEFAULT_HASH_CHARS: usize = 3;

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct HashEditOutcome {
    pub summary: String,
    pub applied_line: usize,
    pub note: String,
    pub before: String,
    pub after: String,
}

pub fn resolve_workspace_path(workspace_root: &Path, path: &str) -> PathBuf {
    let path_ref = Path::new(path);
    if path_ref.is_absolute() {
        path_ref.to_path_buf()
    } else {
        workspace_root.join(path_ref)
    }
}

pub fn hash_read_file(workspace_root: &Path, path: &str) -> Result<String> {
    let resolved = resolve_workspace_path(workspace_root, path);
    let content = std::fs::read_to_string(&resolved)?;
    Ok(hash_read_content(&content, DEFAULT_HASH_CHARS))
}

pub fn hash_read_content(content: &str, hash_chars: usize) -> String {
    content
        .lines()
        .enumerate()
        .map(|(idx, line)| format!("L{}|{}| {}", idx + 1, line_hash(line, hash_chars), line))
        .collect::<Vec<_>>()
        .join("\n")
}

pub fn hash_edit_file(
    workspace_root: &Path,
    path: &str,
    line: usize,
    expected_hash: &str,
    new_text: &str,
    mode: &str,
) -> Result<HashEditOutcome> {
    if line == 0 {
        bail!("fs.hash_edit line must be 1-based");
    }
    if !matches!(mode, "check" | "apply") {
        bail!("fs.hash_edit mode must be 'check' or 'apply'");
    }

    let resolved = resolve_workspace_path(workspace_root, path);
    let original = std::fs::read_to_string(&resolved)?;
    // Weak local models frequently INVENT the line hash (e.g. "abc", "e3e") even when their
    // edit is correct — a strict hash check then blocks correct edits while providing no real
    // safety (a fabricated hash guarantees nothing). Try strict first; on a hash mismatch,
    // fall back to a line-based apply. The caller runs editverify on the candidate, so a
    // wrong-line edit that breaks the file is still rejected — that is the real guard.
    let (updated, applied_line, note) = if expected_hash.trim().is_empty() {
        apply_by_line_with_python_autocorrect(&original, line, new_text, Some("no hash provided"))?
    } else {
        match hash_edit_content(&original, line, expected_hash, new_text) {
            Ok(u) => (u, line, String::new()),
            Err(e) if e.to_string().contains("stale line hash") => {
                apply_by_line_with_python_autocorrect(
                    &original,
                    line,
                    new_text,
                    Some("hash mismatch"),
                )?
            }
            Err(e) if is_wrong_line_python_edit(&e) => {
                apply_by_line_with_python_autocorrect(&original, line, new_text, None)?
            }
            Err(e) => return Err(e),
        }
    };
    if mode == "apply" {
        std::fs::write(&resolved, &updated)?;
    }

    Ok(HashEditOutcome {
        summary: format!("hash_edit {mode} {path} line {applied_line}{note}"),
        applied_line,
        note,
        before: original,
        after: updated,
    })
}

fn apply_by_line_with_python_autocorrect(
    content: &str,
    line: usize,
    new_text: &str,
    reason: Option<&str>,
) -> Result<(String, usize, String)> {
    match apply_by_line(content, line, new_text) {
        Ok(updated) => Ok((updated, line, line_apply_note(reason, false))),
        Err(e) if is_wrong_line_python_edit(&e) => {
            let (updated, applied_line) = apply_python_body_line_fallback(content, line, new_text)?;
            Ok((updated, applied_line, line_apply_note(reason, true)))
        }
        Err(e) => Err(e),
    }
}

/// Apply `new_text` to a 1-based line without a hash check (forgiving fallback for weak
/// models that invent hashes). Correctness is guarded downstream by editverify.
fn apply_by_line(content: &str, line: usize, new_text: &str) -> Result<String> {
    let mut lines = split_preserving_trailing_newline(content);
    let idx = line - 1;
    let Some(current) = lines.get_mut(idx) else {
        bail!(
            "line {line} is outside file; file has {} line(s)",
            lines.len()
        );
    };
    reject_obvious_python_wrong_line_edit(current, new_text)?;
    *current = new_text.to_string();
    Ok(join_preserving_final_newline(
        &lines,
        content.ends_with('\n'),
    ))
}

fn apply_python_body_line_fallback(
    content: &str,
    line: usize,
    new_text: &str,
) -> Result<(String, usize)> {
    let mut lines = split_preserving_trailing_newline(content);
    let idx = line - 1;
    let Some(current) = lines.get(idx) else {
        bail!(
            "line {line} is outside file; file has {} line(s)",
            lines.len()
        );
    };
    let current_trimmed = current.trim_start().to_string();
    let current_is_def = is_python_def_line(current);
    let Some(next) = lines.get_mut(idx + 1) else {
        bail!(
            "refusing likely wrong-line Python edit: attempted to replace function definition `{}` with indented body `{}`; edit the function body line instead",
            current_trimmed,
            new_text.trim_start()
        );
    };
    if !current_is_def
        || !looks_like_python_body_line(new_text)
        || !is_indented_line(next)
        || next.trim().is_empty()
        || next.trim_start().starts_with("def ")
        || next.trim_start().starts_with("class ")
        || indentation_prefix(next) != indentation_prefix(new_text)
    {
        bail!(
            "refusing likely wrong-line Python edit: attempted to replace function definition `{}` with indented body `{}`; edit the function body line instead",
            current_trimmed,
            new_text.trim_start()
        );
    }
    *next = new_text.to_string();
    Ok((
        join_preserving_final_newline(&lines, content.ends_with('\n')),
        line + 1,
    ))
}

pub fn hash_edit_content(
    content: &str,
    line: usize,
    expected_hash: &str,
    new_text: &str,
) -> Result<String> {
    if line == 0 {
        bail!("line must be 1-based");
    }
    let mut lines = split_preserving_trailing_newline(content);
    let idx = line - 1;
    let Some(current) = lines.get_mut(idx) else {
        bail!(
            "line {line} is outside file; file has {} line(s)",
            lines.len()
        );
    };

    let actual_hash = line_hash(
        current,
        expected_hash.chars().count().max(DEFAULT_HASH_CHARS),
    );
    if actual_hash != expected_hash {
        bail!(
            "stale line hash at L{line}: expected {expected_hash}, current {actual_hash}; re-read with fs.hash_read before editing"
        );
    }

    reject_obvious_python_wrong_line_edit(current, new_text)?;
    *current = new_text.to_string();
    Ok(join_preserving_final_newline(
        &lines,
        content.ends_with('\n'),
    ))
}

fn reject_obvious_python_wrong_line_edit(current: &str, new_text: &str) -> Result<()> {
    let current_trimmed = current.trim_start();
    let new_trimmed = new_text.trim_start();
    if is_python_def_line(current) && looks_like_python_body_line(new_text) {
        bail!(
            "refusing likely wrong-line Python edit: attempted to replace function definition `{}` with indented body `{}`; edit the function body line instead",
            current_trimmed,
            new_trimmed
        );
    }
    Ok(())
}

fn is_wrong_line_python_edit(err: &anyhow::Error) -> bool {
    err.to_string().contains("wrong-line Python edit")
}

fn line_apply_note(reason: Option<&str>, autocorrected: bool) -> String {
    let mut parts = Vec::new();
    if let Some(reason) = reason {
        parts.push(reason.to_string());
    }
    if autocorrected {
        parts.push("requested def line; applied to next indented body line".to_string());
    } else if reason.is_some() {
        parts.push("applied by line".to_string());
    }
    if parts.is_empty() {
        return String::new();
    }
    parts.push("verified by lint".to_string());
    format!(" ({})", parts.join("; "))
}

fn is_python_def_line(line: &str) -> bool {
    let trimmed = line.trim_start();
    trimmed.starts_with("def ") && trimmed.ends_with(':')
}

fn looks_like_python_body_line(new_text: &str) -> bool {
    let trimmed = new_text.trim_start();
    is_indented_line(new_text)
        && (trimmed.starts_with("return ")
            || trimmed.starts_with("raise ")
            || trimmed.starts_with("if ")
            || trimmed.starts_with("for ")
            || trimmed.starts_with("while ")
            || trimmed.starts_with("with ")
            || trimmed.starts_with("try:")
            || trimmed == "pass")
}

fn is_indented_line(text: &str) -> bool {
    text.starts_with(' ') || text.starts_with('\t')
}

fn indentation_prefix(text: &str) -> &str {
    let end = text
        .char_indices()
        .find_map(|(idx, ch)| (!(ch == ' ' || ch == '\t')).then_some(idx))
        .unwrap_or(text.len());
    &text[..end]
}

pub fn line_hash(line: &str, chars: usize) -> String {
    let mut hasher = Sha256::new();
    hasher.update(line.as_bytes());
    let hex = format!("{:x}", hasher.finalize());
    hex.chars().take(chars.max(1)).collect()
}

fn split_preserving_trailing_newline(content: &str) -> Vec<String> {
    if content.is_empty() {
        return Vec::new();
    }
    content.lines().map(ToString::to_string).collect()
}

fn join_preserving_final_newline(lines: &[String], trailing_newline: bool) -> String {
    let mut out = lines.join("\n");
    if trailing_newline {
        out.push('\n');
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn hash_read_labels_lines_with_stable_short_hashes() {
        let rendered = hash_read_content("alpha\nbeta\n", 3);
        assert!(rendered.contains("L1|8ed| alpha"));
        assert!(rendered.contains("L2|f44| beta"));
    }

    #[test]
    fn hash_edit_updates_matching_line() {
        let hash = line_hash("beta", 3);
        let edited = hash_edit_content("alpha\nbeta\n", 2, &hash, "gamma").unwrap();
        assert_eq!(edited, "alpha\ngamma\n");
    }

    #[test]
    fn hash_edit_rejects_stale_hash_without_change() {
        let err = hash_edit_content("alpha\nbeta\n", 2, "bad", "gamma").unwrap_err();
        assert!(err.to_string().contains("stale line hash"));
    }

    #[test]
    fn hash_edit_rejects_python_def_replaced_by_indented_body() {
        let hash = line_hash("def mul(a, b):", 3);
        let err = hash_edit_content(
            "def mul(a, b):\n    return a + b\n",
            1,
            &hash,
            "    return a * b",
        )
        .unwrap_err();
        assert!(err.to_string().contains("wrong-line Python edit"));
    }

    #[test]
    fn hash_edit_line_fallback_rejects_python_def_replaced_by_indented_body() {
        let err =
            apply_by_line("def mul(a, b):\n    return a + b\n", 1, "    return a * b").unwrap_err();
        assert!(err.to_string().contains("wrong-line Python edit"));
    }

    #[test]
    fn python_body_autocorrect_moves_edit_to_next_line() {
        let (edited, applied_line) = apply_python_body_line_fallback(
            "def slugify(s):\n    return s.replace(\" \", \"\")\n",
            1,
            "    return s.replace(' ', '-')",
        )
        .unwrap();
        assert_eq!(applied_line, 2);
        assert_eq!(edited, "def slugify(s):\n    return s.replace(' ', '-')\n");
    }
}
