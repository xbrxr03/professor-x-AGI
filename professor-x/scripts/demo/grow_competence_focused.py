#!/usr/bin/env python3
"""
Focused-fix transfer experiment.

Measures whether a frozen local model improves on a source repo-fix task and held-out variants when
the focused-fix harness receives a reusable fix pattern from a prior verified task.

The script runs the existing `--repo-fix-focused` bench path, not the legacy ReAct loop.
"""

import argparse
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path


REPO = Path(__file__).resolve().parents[2]
BIN = REPO / "target" / "debug" / "professor-x"
TASKS = REPO / "scripts" / "benchmarks" / "repo_fix" / "tasks_hard_full.json"
SIGRUN = REPO / "scripts" / "benchmarks" / "repo_fix" / "sig_runner.py"
DEFAULT_MODEL = os.environ.get("DEMO_MODEL") or os.environ.get("MODEL") or "qwen3:8b-q4_K_M"
ARTIFACT_GLOB = str(REPO / "artifacts" / "repo-fix" / "*" / "*.json")
DEFAULT_RUNNER = os.environ.get("PX_REPO_FIX_RUNNER", "cargo")


def load_manifest():
    return json.loads(TASKS.read_text())["tasks"]


def task_entry(task_id):
    manifest = {task["id"]: task for task in load_manifest()}
    if task_id in manifest:
        return manifest[task_id]
    setup = f"scripts/benchmarks/repo_fix/{task_id}"
    return {
        "id": task_id,
        "category": "repo_fix",
        "setup": setup,
        "description": (
            f"check.py fails due to a bug in the source. Find the root cause across the files in "
            f"{setup} and fix it so check.py passes. Do not edit check.py."
        ),
        "verify_cmd": "python3 check.py",
        "expect_exit": 0,
    }


def signature_for(task_id):
    setup = REPO / task_entry(task_id)["setup"]
    run = subprocess.run(
        ["python3", str(SIGRUN)],
        cwd=setup,
        capture_output=True,
        text=True,
        timeout=120,
    )
    if run.returncode != 0:
        raise RuntimeError(f"signature computation failed for {task_id}: {run.stderr.strip()}")
    sig = run.stdout.strip()
    if not sig:
        raise RuntimeError(f"empty signature for {task_id}")
    return sig


def build_pattern_hint(text):
    return text.strip()


def build_exact_code_hint(fix_file, buggy_module):
    corrected = Path(fix_file).read_text().strip()
    if buggy_module:
        return f"On a past verified task, the corrected `{buggy_module}` was:\n{corrected}"
    return f"On a past verified task, the corrected source file was:\n{corrected}"


def parse_artifact_path(stdout):
    match = re.search(r"artifact = (.+)", stdout)
    if match:
        return Path(match.group(1).strip())
    artifacts = sorted(glob.glob(ARTIFACT_GLOB), key=os.path.getmtime)
    if artifacts:
        return Path(artifacts[-1])
    raise RuntimeError("could not locate repo-fix artifact from focused-fix run")


def focused_fix_command(model, runner):
    if runner == "binary":
        return [str(BIN), "--repo-fix-focused", "--model", model]
    if runner == "cargo":
        return ["cargo", "run", "--quiet", "--bin", "professor-x", "--", "--repo-fix-focused", "--model", model]
    raise ValueError(f"unknown runner: {runner}")


def run_condition(name, task_ids, model, retries, k, runner, hint_file=None, hints_json=None, timeout=2400):
    results = {task_id: 0 for task_id in task_ids}
    with tempfile.TemporaryDirectory(prefix="px-focused-transfer-") as td:
        manifest_path = Path(td) / "tasks.json"
        manifest_path.write_text(json.dumps({"tasks": [task_entry(task_id) for task_id in task_ids]}))

        for trial in range(1, k + 1):
            env = dict(os.environ)
            env["REPO_FIX_TASKS"] = str(manifest_path)
            env["MODEL"] = model
            env["REPO_FIX_FOCUSED_RETRIES"] = str(retries)
            env.pop("REPO_FIX_FOCUSED_HINT_FILE", None)
            env.pop("REPO_FIX_FOCUSED_HINTS_JSON", None)
            if hint_file:
                env["REPO_FIX_FOCUSED_HINT_FILE"] = str(hint_file)
            if hints_json:
                env["REPO_FIX_FOCUSED_HINTS_JSON"] = str(hints_json)

            run = subprocess.run(
                focused_fix_command(model, runner),
                cwd=REPO,
                env=env,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
            if run.returncode != 0:
                raise RuntimeError(
                    f"{name} trial {trial}/{k} failed with exit {run.returncode}\n"
                    f"stdout:\n{run.stdout}\n\nstderr:\n{run.stderr}"
                )
            artifact_path = parse_artifact_path(run.stdout)
            artifact = json.loads(artifact_path.read_text())
            statuses = {task["id"]: task["passed"] for task in artifact["tasks"]}
            for task_id in task_ids:
                if statuses.get(task_id):
                    results[task_id] += 1
            print(
                f"[{name}] trial {trial}/{k}: "
                + ", ".join(
                    f"{task_id}={'PASS' if statuses.get(task_id) else 'fail'}" for task_id in task_ids
                )
            )
    return results


def run_hinted_condition(name, source_task, task_ids, model, retries, k, runner, buggy_module, hint, timeout):
    with tempfile.TemporaryDirectory(prefix="px-focused-hints-") as td:
        hint_index = Path(td) / "signature_index.json"
        hint_index.write_text(
            json.dumps(
                {
                    "entries": [
                        {
                            "id": f"{source_task}_learned_{name}",
                            "family": source_task,
                            "signature": signature_for(source_task),
                            "buggy_module": buggy_module,
                            "hint": hint,
                        }
                    ]
                },
                indent=2,
            )
        )
        return run_condition(
            name,
            task_ids,
            model=model,
            retries=retries,
            k=k,
            runner=runner,
            hints_json=hint_index,
            timeout=timeout,
        )


def print_summary(task_ids, baseline, experiments, k, source_task):
    print("\n==== SUMMARY ====")
    print("condition".ljust(18) + "".join(task_id.rjust(22) for task_id in task_ids))
    print(
        "baseline".ljust(18)
        + "".join(f"{baseline[task_id]}/{k}".rjust(22) for task_id in task_ids)
    )
    for name, results in experiments:
        print(name.ljust(18) + "".join(f"{results[task_id]}/{k}".rjust(22) for task_id in task_ids))

    for name, results in experiments:
        crossed = (
            baseline[source_task] <= 1
            and results[source_task] >= max(k - 1, 1)
            and results[source_task] > baseline[source_task]
        )
        lifted = [task_id for task_id in task_ids[1:] if results[task_id] > baseline[task_id]]
        print(f"\n{name}:")
        print(
            f"  source task {source_task}: {baseline[source_task]}/{k} -> {results[source_task]}/{k}"
            + ("  (crossed)" if crossed else "")
        )
        if lifted:
            print(
                "  transfer lift: "
                + ", ".join(
                    f"{task_id} {baseline[task_id]}/{k} -> {results[task_id]}/{k}" for task_id in lifted
                )
            )
        else:
            print("  transfer lift: none")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", required=True, help="source task id, e.g. hard_015")
    parser.add_argument(
        "--variant",
        action="append",
        default=[],
        help="held-out task id to measure transfer on; may be repeated",
    )
    parser.add_argument("--k", type=int, default=3, help="repetitions per condition")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument(
        "--runner",
        choices=["cargo", "binary"],
        default=DEFAULT_RUNNER,
        help="how to launch professor-x; cargo is safer during active development",
    )
    parser.add_argument(
        "--retries",
        type=int,
        default=int(os.environ.get("REPO_FIX_FOCUSED_RETRIES", "1")),
    )
    parser.add_argument("--fix-file", help="path to a verified corrected source file from the source task")
    parser.add_argument("--buggy-module", default="", help="name of the corrected module, for hint text")
    parser.add_argument("--hint-text", help="abstract reusable pattern to inject")
    parser.add_argument(
        "--timeout",
        type=int,
        default=2400,
        help="per focused-fix bench invocation timeout in seconds",
    )
    args = parser.parse_args()

    if not args.variant:
        if args.task == "hard_015":
            args.variant = ["hard_015_variant", "hard_015_transfer2"]
        else:
            parser.error("provide at least one --variant")

    task_ids = [args.task] + args.variant
    print(f"[setup] model={args.model} retries={args.retries} k={args.k} runner={args.runner}")
    print(f"[setup] tasks={', '.join(task_ids)}")

    baseline = run_condition(
        "baseline",
        task_ids,
        model=args.model,
        retries=args.retries,
        k=args.k,
        runner=args.runner,
        timeout=args.timeout,
    )

    experiments = []
    if args.hint_text:
        experiments.append(
            (
                "pattern",
                run_hinted_condition(
                    "pattern",
                    args.task,
                    task_ids,
                    model=args.model,
                    retries=args.retries,
                    k=args.k,
                    runner=args.runner,
                    buggy_module=args.buggy_module,
                    hint=build_pattern_hint(args.hint_text),
                    timeout=args.timeout,
                ),
            )
        )
    if args.fix_file:
        experiments.append(
            (
                "exact_code",
                run_hinted_condition(
                    "exact_code",
                    args.task,
                    task_ids,
                    model=args.model,
                    retries=args.retries,
                    k=args.k,
                    runner=args.runner,
                    buggy_module=args.buggy_module,
                    hint=build_exact_code_hint(args.fix_file, args.buggy_module),
                    timeout=args.timeout,
                ),
            )
        )

    if not experiments:
        print("\nNo hinted condition was requested. Baseline run only.")
        return 0

    print_summary(task_ids, baseline, experiments, args.k, args.task)
    return 0


if __name__ == "__main__":
    sys.exit(main())
