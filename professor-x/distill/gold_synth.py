#!/usr/bin/env python3
"""Synthesize gold teacher trajectories for MBPP repo-fix tasks (capability signal).

For each task: a minimal valid harness-format trajectory that READS the buggy solution.py, WRITES the
gold solution (fs.write), and finishes. Emits curated-format rows ({"messages":[...]}) matching
distill/data/curated.jsonl, so it can be concatenated with the on-policy corpus and fed to train_qlora.

The system prompt is lifted verbatim from a real curated row so train==serve format holds.
Usage: python3 distill/gold_synth.py --limit 300 --out distill/data/gold_synth.jsonl
"""
import argparse, json, os

BASE = "scripts/benchmarks/repo_fix"

def system_prompt():
    # reuse the exact harness system prompt from a real on-policy trajectory
    with open("distill/data/curated.jsonl") as f:
        r = json.loads(f.readline())
    return r["messages"][0]["content"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=300)
    ap.add_argument("--out", default="distill/data/gold_synth.jsonl")
    a = ap.parse_args()
    sysmsg = system_prompt()
    manifest = json.load(open(f"{BASE}/tasks_mbpp.json"))["tasks"]
    n = 0
    with open(a.out, "w") as out:
        for t in manifest:
            tid = t["id"]
            setup = t["setup"]
            stub_p = os.path.join(setup, "solution.py")
            gold_p = f"{BASE}/mbpp_gold/{tid}.py"
            if not (os.path.exists(stub_p) and os.path.exists(gold_p)):
                continue
            stub = open(stub_p).read()
            gold = open(gold_p).read()
            if gold.strip() == stub.strip():
                continue
            path = f"/tmp/px-repofix-{tid}/solution.py"
            desc = t["description"]
            gold_json = json.dumps(gold)  # safe escaping for the Action Input
            msgs = [
                {"role": "system", "content": sysmsg},
                {"role": "user", "content": desc + f"\n\nThe files are in /tmp/px-repofix-{tid}. Read the buggy file, make a minimal edit to fix it, then finish."},
                {"role": "assistant", "content": f'Thought: \nAction: fs.read\nAction Input: {{"path":"{path}"}}'},
                {"role": "tool", "content": stub},
                {"role": "assistant", "content": f'Thought: \nAction: fs.write\nAction Input: {{"path":"{path}","content":{gold_json}}}'},
                {"role": "tool", "content": f"edited {path}"},
                {"role": "assistant", "content": 'Thought: \nAction: finish\nAction Input: {"answer":"Fixed solution.py with the correct implementation."}'},
                {"role": "tool", "content": "Fixed solution.py with the correct implementation."},
            ]
            out.write(json.dumps({"messages": msgs}) + "\n")
            n += 1
            if n >= a.limit:
                break
    print(f"wrote {n} gold teacher trajectories -> {a.out}")

if __name__ == "__main__":
    main()
