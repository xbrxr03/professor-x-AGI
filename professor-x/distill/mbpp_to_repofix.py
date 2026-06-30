#!/usr/bin/env python3
"""Convert MBPP (self-contained Python tasks) -> repo-fix fixtures (offline, no Docker).

Each MBPP task: text (spec), code (reference solution), test_list (asserts). We:
  1. keep only tasks whose REFERENCE solution actually passes its own tests (filters MBPP noise),
  2. plant a deterministic bug (first behavior-changing string mutation that makes >=1 test FAIL
     while the reference passes; fallback = stub the function body) -> guaranteed red->green,
  3. write a fixture dir (solution.py = buggy, check.py = tests) + validate red->green,
  4. emit a manifest in repo-fix format.

CPU only (runs python3, no model). Usage:
  python3 distill/mbpp_to_repofix.py --limit 40 --out-manifest scripts/benchmarks/repo_fix/tasks_mbpp.json
"""
import argparse, json, os, subprocess, sys, tempfile, shutil

OUTDIR = "scripts/benchmarks/repo_fix/mbpp"
MUTATIONS = [
    (" + ", " - "), (" - ", " + "), (" == ", " != "), (" != ", " == "),
    (" < ", " > "), (" > ", " < "), (" <= ", " >= "), (" >= ", " <= "),
    ("return True", "return False"), ("return False", "return True"),
    (" and ", " or "), (" or ", " and "), ("+ 1", "+ 2"), ("- 1", "- 2"),
    ("range(1,", "range(0,"), ("range(0,", "range(1,"), ("[0]", "[1]"), ("[1:]", "[2:]"),
]

def check_src(test_setup, test_list):
    body = "\n".join("    " + a for a in test_list)
    setup = (test_setup or "").strip()
    return (
        "import sys\n"
        "from solution import *\n"
        + (setup + "\n" if setup else "")
        + "try:\n" + body + "\n    print('ok'); sys.exit(0)\n"
        "except AssertionError as e:\n    print('FAIL', e); sys.exit(1)\n"
        "except Exception as e:\n    print('ERR', repr(e)); sys.exit(1)\n"
    )

def run_check(workdir):
    try:
        r = subprocess.run([sys.executable, "check.py"], cwd=workdir,
                           capture_output=True, text=True, timeout=10)
        return r.returncode
    except subprocess.TimeoutExpired:
        return 124  # timeout (e.g. a bug that loops forever) == fail/red, never crash the run

def validate_pair(tmp, ref_code, buggy_code, check_code):
    """Return True iff reference PASSES (exit 0) and buggy FAILS (exit !=0)."""
    open(os.path.join(tmp, "check.py"), "w").write(check_code)
    open(os.path.join(tmp, "solution.py"), "w").write(ref_code)
    if run_check(tmp) != 0:
        return None  # reference doesn't pass its own tests -> skip (MBPP noise)
    open(os.path.join(tmp, "solution.py"), "w").write(buggy_code)
    return run_check(tmp) != 0  # buggy must be red

def make_buggy(ref_code, check_code, tmp):
    # try mutations first (a real bug-fix), then stub fallback
    for a, b in MUTATIONS:
        if a in ref_code:
            cand = ref_code.replace(a, b, 1)
            if cand == ref_code:
                continue
            v = validate_pair(tmp, ref_code, cand, check_code)
            if v is None:
                return None, None  # ref fails its own tests
            if v:
                return cand, "mutation"
    # fallback: stub the LAST def's body with `pass` (guaranteed red if tests call it)
    lines = ref_code.split("\n")
    def_idx = max((i for i, l in enumerate(lines) if l.lstrip().startswith("def ")), default=None)
    if def_idx is not None:
        indent = len(lines[def_idx]) - len(lines[def_idx].lstrip())
        stub = lines[:def_idx + 1] + [" " * (indent + 4) + "pass"]
        cand = "\n".join(stub)
        v = validate_pair(tmp, ref_code, cand, check_code)
        if v:
            return cand, "stub"
    return None, None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="0 = all")
    ap.add_argument("--out-manifest", default="scripts/benchmarks/repo_fix/tasks_mbpp.json")
    a = ap.parse_args()
    from datasets import load_dataset, concatenate_datasets
    parts = [load_dataset("mbpp", split=s) for s in ("train", "test", "validation", "prompt")]
    ds = concatenate_datasets(parts)
    if a.limit:
        ds = ds.select(range(min(a.limit, len(ds))))
    os.makedirs(OUTDIR, exist_ok=True)
    tasks, kept, skip_ref, skip_bug = [], 0, 0, 0
    with tempfile.TemporaryDirectory() as tmp:
        for ex in ds:
            tid = ex["task_id"]; ref = ex["code"]; tests = ex["test_list"]
            if not ref or not tests:
                continue
            chk = check_src(ex.get("test_setup_code"), tests)
            buggy, kind = make_buggy(ref, chk, tmp)
            if buggy is None:
                skip_bug += 1
                continue
            d = os.path.join(OUTDIR, f"mbpp_{tid}")
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "solution.py"), "w").write(buggy)
            open(os.path.join(d, "check.py"), "w").write(chk)
            # gold goes to a SIBLING dir NOT copied into the agent's workdir (avoid reward-hack leak)
            gold_dir = OUTDIR + "_gold"; os.makedirs(gold_dir, exist_ok=True)
            open(os.path.join(gold_dir, f"mbpp_{tid}.py"), "w").write(ref)
            # final red->green confirmation in the real dir
            if run_check_dir(d, buggy, ref, chk):
                kept += 1
                tasks.append({
                    "id": f"mbpp_{tid}", "category": "repo_fix",
                    "setup": f"{OUTDIR}/mbpp_{tid}",
                    "description": f"solution.py fails check.py ({ex['text'].strip()[:120]}). Fix solution.py so check.py passes. Do not edit check.py.",
                    "verify_cmd": "python3 check.py", "expect_exit": 0,
                    "bug_kind": kind,
                })
            else:
                skip_bug += 1
    json.dump({"benchmark": "mbpp-repofix", "n_tasks": len(tasks), "tasks": tasks},
              open(a.out_manifest, "w"), indent=1)
    print(f"kept {kept} validated red->green tasks | skipped {skip_bug} (no breaking bug found)")
    from collections import Counter
    print("bug kinds:", dict(Counter(t["bug_kind"] for t in tasks)))
    print("manifest:", a.out_manifest)

def run_check_dir(d, buggy, ref, chk):
    """Confirm in the actual fixture dir: buggy red, reference green (then restore buggy)."""
    open(os.path.join(d, "solution.py"), "w").write(ref)
    green = run_check(d) == 0
    open(os.path.join(d, "solution.py"), "w").write(buggy)
    red = run_check(d) != 0
    return green and red

if __name__ == "__main__":
    main()
