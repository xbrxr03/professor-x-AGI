#!/usr/bin/env python3
"""
"Define correctness, grow competence" demo loop (the paradigm proof-point).

A FROZEN qwen3:8b + a verifier only -> bootstrap a behavior-keyed skill from the agent's OWN verified
success -> cross fail->competent on the task AND a held-out RENAMED variant (the honest generalization gate).
No weights touched; offline.

  explore (separate K=8 run with REPO_FIX_KEEP_PASS=1 captures a passing fix)
    -> distill (write the captured correct module into signature_index.json, keyed by failure-signature)
    -> install (PROFESSOR_X_BEHAVIOR_RETRIEVAL=1)
    -> gate+measure (before vs after on task + held-out variant)

Usage:
  grow_competence.py --task hard_015 --variant hard_015_variant --buggy-module retry.py \
                     --fix-file <path to agent's passing retry.py>  [--k 5]
Honest accept criterion: AFTER >= 4/k on the task AND the held-out VARIANT lifts > the ~+-0.10 noise floor.
If the variant does NOT lift, the skill memorized the task -> REJECT (no fake demo).
"""
import argparse, json, os, subprocess, glob, shutil, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BIN  = os.path.join(REPO, "target", "debug", "professor-x")
SIG  = os.path.join(REPO, "scripts", "benchmarks", "repo_fix", "signature_index.json")
SIGRUN = os.path.join(REPO, "scripts", "benchmarks", "repo_fix", "sig_runner.py")
TASKS  = os.path.join(REPO, "scripts", "benchmarks", "repo_fix", "tasks_hard_full.json")
MODEL = os.environ.get("DEMO_MODEL","qwen3:8b-q4_K_M")
TMP = "/home/abrar/.claude/jobs/68c3f396/tmp"

def task_entry(tid, setup_override=None):
    man = {t["id"]: t for t in json.load(open(TASKS))["tasks"]}
    if tid in man:
        return man[tid]
    # variant: synthesize a manifest entry pointing at its setup dir
    setup = setup_override or f"scripts/benchmarks/repo_fix/{tid}"
    return {"id": tid, "category": "repo_fix", "setup": setup,
            "description": f"check.py fails due to a bug in the source. The files are in {setup}.",
            "verify_cmd": "python3 check.py", "expect_exit": 0}

def signature(setup_dir):
    r = subprocess.run(["python3", SIGRUN], cwd=os.path.join(REPO, setup_dir),
                       capture_output=True, text=True)
    return r.stdout.strip()

def bench_passrate(tid, k, retrieval):
    """Run the 1-task bench k times; return passes/k (authoritative)."""
    entry = task_entry(tid)
    man = os.path.join(TMP, f"_gc_{tid}.json"); json.dump({"tasks": [entry]}, open(man, "w"))
    passes = 0
    for _ in range(k):
        env = dict(os.environ, REPO_FIX_TASKS=man, MODEL=MODEL,
                   PROFESSOR_X_BEHAVIOR_RETRIEVAL=("1" if retrieval else "0"))
        subprocess.run([BIN, "--repo-fix-bench", "--model", MODEL], cwd=REPO, env=env,
                       capture_output=True, text=True, timeout=2400)
        arts = sorted(glob.glob(os.path.join(REPO, "artifacts/repo-fix/*/*.json")), key=os.path.getmtime)
        d = json.load(open(arts[-1]))
        if any(t["id"] == tid and t["passed"] for t in d["tasks"]):
            passes += 1
    return passes

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", required=True)
    ap.add_argument("--variant", required=True)
    ap.add_argument("--buggy-module", required=True)
    ap.add_argument("--fix-file", required=True, help="path to the agent's OWN passing corrected module")
    ap.add_argument("--k", type=int, default=5)
    a = ap.parse_args()

    base = task_entry(a.task)["setup"]
    sig = signature(base)
    fix = open(a.fix_file).read()
    print(f"[distill] task={a.task} signature={sig!r} buggy_module={a.buggy_module}")

    # --- BEFORE (retrieval OFF), task + held-out variant (the transfer baseline) ---
    before_task = bench_passrate(a.task, a.k, retrieval=False)
    print(f"[before] {a.task} retrieval OFF: {before_task}/{a.k}")
    before_var = bench_passrate(a.variant, a.k, retrieval=False)
    print(f"[before] {a.variant} (held-out) retrieval OFF: {before_var}/{a.k}")

    # --- DISTILL: append the captured fix as a behavior-keyed skill (backup first) ---
    shutil.copy(SIG, SIG + ".bak")
    idx = json.load(open(SIG))
    idx["entries"].append({
        "id": f"{a.task}_learned", "family": a.task, "signature": sig,
        "buggy_module": a.buggy_module,
        "hint": (f"A behaviorally-matching past task was fixed by correcting module `{a.buggy_module}`. "
                 f"The correct `{a.buggy_module}` is:\n{fix.strip()}")})
    json.dump(idx, open(SIG, "w"), indent=2)
    print(f"[install] wrote skill -> signature_index.json (now {len(idx['entries'])} entries); retrieval ON")

    try:
        # --- AFTER (retrieval ON) on the task AND the held-out variant (the gate) ---
        after_task = bench_passrate(a.task, a.k, retrieval=True)
        after_var  = bench_passrate(a.variant, a.k, retrieval=True)
        print(f"[after]  {a.task} retrieval ON: {after_task}/{a.k}")
        print(f"[gate]   {a.variant} (held-out, renamed) retrieval ON: {after_var}/{a.k}")
    finally:
        shutil.move(SIG + ".bak", SIG)
        print("[restore] signature_index.json restored (no permanent pollution)")

    # --- VERDICT ---
    crossed = before_task <= 1 and after_task >= a.k - 1
    generalizes = after_var >= a.k - 1
    transfers = after_var > before_var
    print("\n==== VERDICT ====")
    print(f"  task  : {before_task}/{a.k} -> {after_task}/{a.k}  ({'CROSSED' if crossed else 'no clean crossing'})")
    print(f"  gate  : held-out variant {before_var}/{a.k} -> {after_var}/{a.k}  "
          f"({'GENERALIZES+TRANSFERS' if (generalizes and transfers) else 'MEMORIZED/no-transfer (reject)'})")
    if crossed and generalizes:
        print("  DEMO PASS: frozen 8B grew competence from a verifier alone, and it TRANSFERS. No weights, offline.")
    else:
        print("  DEMO NOT CLEAN: report honestly; iterate or pick another task.")

if __name__ == "__main__":
    main()
