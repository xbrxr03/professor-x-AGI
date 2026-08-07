//! Unified, rollback-by-id store for self-improvement changes ACCEPTED by the trustworthy
//! benchmark-gated loops (`run_evolve_on_repofix`, `run_evolve_skill_on_repofix`,
//! `run_evolve_code_on_repofix` in `main.rs`) — never the legacy `--evolve-live`/`--evolve-forever`
//! loop (`evolved::loop_runner`), which uses `evolved::proposer::NodeDatabase` and does not measure
//! against the real repo-fix benchmark before accepting a change.
//!
//! This is the harness-lever half of the M4 dual-lever gate: every accepted change is logged here
//! with what it replaced, what gate it passed, and can be reverted by id via `--evolve-rollback`.

use anyhow::Result;
use chrono::{DateTime, Utc};
use rusqlite::{params, Connection, OptionalExtension};
use std::sync::{Arc, Mutex};

use crate::evolved::proposer::{parse_harness_component, HarnessComponent, NodeStatus};

#[derive(Debug, Clone)]
pub struct HarnessChangeRecord {
    pub id: i64,
    pub created_at: DateTime<Utc>,
    pub component: HarnessComponent,
    pub motivation: String,
    pub before_content: String,
    /// The new content for prompt/skill levers, or a `commit:<sha>` reference for the code lever.
    pub after_content_or_ref: String,
    pub gate_name: String,
    pub score_before: f64,
    pub score_after: f64,
    pub status: NodeStatus,
    pub rolled_back_at: Option<DateTime<Utc>>,
}

/// Each harness component may only ever persist to ONE designated path — defense in depth,
/// mirroring `evolved::code_safety::HARD_FORBIDDEN`, even though current callers don't accept
/// arbitrary paths. Returns the allowed path, or `None` if this component has no file-backed lever
/// (e.g. the code lever, which is git-commit-addressed instead).
pub fn allowed_persist_path(component: &HarnessComponent) -> Option<&'static str> {
    match component {
        HarnessComponent::SystemPrompt => Some("skills/conductor/system_prompt_override.md"),
        HarnessComponent::SkillDefinition(name) if name == "px-fix-bug" => {
            Some("skills/conductor/px-fix-bug.md")
        }
        _ => None,
    }
}

/// Reject a persist attempt that targets anything other than the one allow-listed path for this
/// component.
pub fn check_persist_path(component: &HarnessComponent, path: &str) -> std::result::Result<(), String> {
    match allowed_persist_path(component) {
        Some(allowed) if allowed == path => Ok(()),
        Some(allowed) => Err(format!(
            "harness_state: {component:?} may only persist to {allowed}, refusing {path}"
        )),
        None => Err(format!(
            "harness_state: {component:?} has no allow-listed file path (not a file-backed lever)"
        )),
    }
}

pub struct HarnessStateLog {
    db: Arc<Mutex<Connection>>,
}

impl HarnessStateLog {
    pub fn new(db: Arc<Mutex<Connection>>) -> Self {
        Self { db }
    }

    /// Record a change that ALREADY passed its benchmark gate. Only call this on accept.
    #[allow(clippy::too_many_arguments)]
    pub fn record_accepted(
        &self,
        component: HarnessComponent,
        motivation: impl Into<String>,
        before_content: impl Into<String>,
        after_content_or_ref: impl Into<String>,
        gate_name: impl Into<String>,
        score_before: f64,
        score_after: f64,
    ) -> Result<i64> {
        let db = self.db.lock().unwrap();
        let created_at = Utc::now();
        db.execute(
            "INSERT INTO harness_change_log
             (created_at, component, motivation, before_content, after_content_or_ref,
              gate_name, score_before, score_after, status, rolled_back_at)
             VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,NULL)",
            params![
                created_at.to_rfc3339(),
                format!("{:?}", component),
                motivation.into(),
                before_content.into(),
                after_content_or_ref.into(),
                gate_name.into(),
                score_before,
                score_after,
                format!("{:?}", NodeStatus::Accepted),
            ],
        )?;
        Ok(db.last_insert_rowid())
    }

    pub fn get(&self, id: i64) -> Result<Option<HarnessChangeRecord>> {
        let db = self.db.lock().unwrap();
        db.query_row(
            "SELECT id, created_at, component, motivation, before_content, after_content_or_ref,
                    gate_name, score_before, score_after, status, rolled_back_at
             FROM harness_change_log WHERE id = ?1",
            params![id],
            row_to_record,
        )
        .optional()
        .map_err(Into::into)
    }

    /// List records, most recent first, optionally filtered to one component's Debug-format tag
    /// (e.g. "SystemPrompt" or a prefix match like "SkillDefinition").
    pub fn list(&self, component_prefix: Option<&str>) -> Result<Vec<HarnessChangeRecord>> {
        let db = self.db.lock().unwrap();
        let mut stmt = db.prepare(
            "SELECT id, created_at, component, motivation, before_content, after_content_or_ref,
                    gate_name, score_before, score_after, status, rolled_back_at
             FROM harness_change_log ORDER BY id DESC",
        )?;
        let rows = stmt
            .query_map([], row_to_record)?
            .filter_map(|r| r.ok())
            .filter(|r| {
                component_prefix
                    .map(|p| format!("{:?}", r.component).starts_with(p))
                    .unwrap_or(true)
            })
            .collect();
        Ok(rows)
    }

    pub fn mark_rolled_back(&self, id: i64) -> Result<()> {
        let db = self.db.lock().unwrap();
        db.execute(
            "UPDATE harness_change_log SET status = ?1, rolled_back_at = ?2 WHERE id = ?3",
            params![
                format!("{:?}", NodeStatus::RolledBack),
                Utc::now().to_rfc3339(),
                id
            ],
        )?;
        Ok(())
    }
}

fn row_to_record(row: &rusqlite::Row) -> rusqlite::Result<HarnessChangeRecord> {
    let component_raw: String = row.get(2)?;
    let status_raw: String = row.get(9)?;
    let rolled_back_raw: Option<String> = row.get(10)?;
    let created_at_raw: String = row.get(1)?;
    Ok(HarnessChangeRecord {
        id: row.get(0)?,
        created_at: DateTime::parse_from_rfc3339(&created_at_raw)
            .map(|d| d.with_timezone(&Utc))
            .unwrap_or_else(|_| Utc::now()),
        component: parse_harness_component(&component_raw),
        motivation: row.get(3)?,
        before_content: row.get(4)?,
        after_content_or_ref: row.get(5)?,
        gate_name: row.get(6)?,
        score_before: row.get(7)?,
        score_after: row.get(8)?,
        status: match status_raw.as_str() {
            "Testing" => NodeStatus::Testing,
            "Accepted" => NodeStatus::Accepted,
            "Rejected" => NodeStatus::Rejected,
            "RolledBack" => NodeStatus::RolledBack,
            _ => NodeStatus::Proposed,
        },
        rolled_back_at: rolled_back_raw.and_then(|s| {
            DateTime::parse_from_rfc3339(&s)
                .ok()
                .map(|d| d.with_timezone(&Utc))
        }),
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    fn test_db() -> Arc<Mutex<Connection>> {
        let conn = Connection::open_in_memory().unwrap();
        conn.execute_batch(
            "CREATE TABLE harness_change_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                component TEXT NOT NULL,
                motivation TEXT NOT NULL,
                before_content TEXT NOT NULL DEFAULT '',
                after_content_or_ref TEXT NOT NULL DEFAULT '',
                gate_name TEXT NOT NULL DEFAULT '',
                score_before REAL NOT NULL DEFAULT 0.0,
                score_after REAL NOT NULL DEFAULT 0.0,
                status TEXT NOT NULL DEFAULT 'Accepted',
                rolled_back_at TEXT
            );",
        )
        .unwrap();
        Arc::new(Mutex::new(conn))
    }

    #[test]
    fn record_accepted_then_get_round_trips_component_and_scores() {
        let log = HarnessStateLog::new(test_db());
        let id = log
            .record_accepted(
                HarnessComponent::SkillDefinition("px-fix-bug".to_string()),
                "held-out gate improved",
                "old skill body",
                "new skill body",
                "repofix-holdout-K2-MDE0.05",
                0.667,
                0.733,
            )
            .unwrap();

        let rec = log.get(id).unwrap().expect("record must exist");
        assert!(matches!(
            &rec.component,
            HarnessComponent::SkillDefinition(name) if name == "px-fix-bug"
        ));
        assert_eq!(rec.before_content, "old skill body");
        assert_eq!(rec.after_content_or_ref, "new skill body");
        assert_eq!(rec.status, NodeStatus::Accepted);
        assert!((rec.score_after - 0.733).abs() < 1e-9);
        assert!(rec.rolled_back_at.is_none());
    }

    #[test]
    fn mark_rolled_back_updates_status_and_timestamp() {
        let log = HarnessStateLog::new(test_db());
        let id = log
            .record_accepted(
                HarnessComponent::SystemPrompt,
                "prompt beat baseline",
                "old prompt",
                "new prompt",
                "repofix-K2-MDE0.10",
                0.50,
                0.62,
            )
            .unwrap();

        log.mark_rolled_back(id).unwrap();
        let rec = log.get(id).unwrap().unwrap();
        assert_eq!(rec.status, NodeStatus::RolledBack);
        assert!(rec.rolled_back_at.is_some());
    }

    #[test]
    fn list_filters_by_component_prefix_and_orders_newest_first() {
        let log = HarnessStateLog::new(test_db());
        log.record_accepted(
            HarnessComponent::SystemPrompt,
            "m1",
            "b1",
            "a1",
            "g",
            0.1,
            0.2,
        )
        .unwrap();
        log.record_accepted(
            HarnessComponent::SkillDefinition("px-fix-bug".to_string()),
            "m2",
            "b2",
            "a2",
            "g",
            0.2,
            0.3,
        )
        .unwrap();
        log.record_accepted(
            HarnessComponent::SystemPrompt,
            "m3",
            "b3",
            "a3",
            "g",
            0.3,
            0.4,
        )
        .unwrap();

        let prompts = log.list(Some("SystemPrompt")).unwrap();
        assert_eq!(prompts.len(), 2);
        assert_eq!(prompts[0].motivation, "m3"); // newest first
        assert_eq!(prompts[1].motivation, "m1");

        let all = log.list(None).unwrap();
        assert_eq!(all.len(), 3);
    }

    #[test]
    fn check_persist_path_rejects_mismatched_and_unlisted_targets() {
        assert!(check_persist_path(
            &HarnessComponent::SystemPrompt,
            "skills/conductor/system_prompt_override.md"
        )
        .is_ok());
        assert!(check_persist_path(&HarnessComponent::SystemPrompt, "some/other/path.md").is_err());
        assert!(check_persist_path(
            &HarnessComponent::SkillDefinition("px-fix-bug".to_string()),
            "skills/conductor/px-fix-bug.md"
        )
        .is_ok());
        assert!(check_persist_path(
            &HarnessComponent::SkillDefinition("some-other-skill".to_string()),
            "skills/conductor/px-fix-bug.md"
        )
        .is_err());
        assert!(check_persist_path(&HarnessComponent::HarnessConfig, "anything").is_err());
    }
}
