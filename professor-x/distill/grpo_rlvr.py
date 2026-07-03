#!/usr/bin/env python3
"""RLVR via GRPO: sharpen qwen3:8b on the deterministic verifier (check.py) — the untested weights
lever on a 3060. Contrastive (uses the model's own PASSES vs FAILS), unlike p4/p5 rejection-sampling.

Single-turn code-gen framing (tractable on 12GB, no vllm): prompt = task spec + buggy solution.py;
the model outputs the corrected solution.py; REWARD = does check.py pass. No gold used — the verifier
is the only signal. Train on an MBPP slice, hold out the gate set (last 16).
"""
import json, os, re, shutil, subprocess, tempfile, sys

BASE = "scripts/benchmarks/repo_fix"
HELDOUT = {f"mbpp_{i}" for i in (595,596,597,598,599,600,1,2,3,4,5,6,7,8,9,10)}  # the gate set — never train
MAXTRAIN = int(os.environ.get("RL_MAXTRAIN", "300"))

def build_dataset():
    from datasets import Dataset
    rows = []
    for t in json.load(open(f"{BASE}/tasks_mbpp.json"))["tasks"]:
        tid = t["id"]
        if tid in HELDOUT:
            continue
        sp = os.path.join(t["setup"], "solution.py")
        if not os.path.exists(sp):
            continue
        buggy = open(sp).read()
        spec = t["description"].split("(")[-1].split(")")[0] if "(" in t["description"] else t["description"]
        prompt = (
            "You are fixing a Python file so its tests pass.\n\n"
            f"Task: {t['description']}\n\n"
            f"Current solution.py:\n```python\n{buggy}\n```\n\n"
            "Output the COMPLETE corrected solution.py inside one ```python code block. Output only the code block."
        )
        rows.append({"prompt": prompt, "task_id": tid, "setup": t["setup"]})
        if len(rows) >= MAXTRAIN:
            break
    print(f"RL train tasks: {len(rows)} (held out {len(HELDOUT)})", flush=True)
    return Dataset.from_list(rows)

CODE_RE = re.compile(r"```(?:python)?\s*(.*?)```", re.S)

def extract_code(text):
    m = CODE_RE.search(text or "")
    return m.group(1).strip() if m else (text or "").strip()

def run_verifier(setup, code):
    """Write code as solution.py in a temp copy of setup, run check.py. Reward 1.0 if exit 0."""
    if not code or "def " not in code:
        return 0.0
    with tempfile.TemporaryDirectory() as d:
        for f in os.listdir(setup):
            if f in ("solution.py", "__pycache__"):
                continue
            shutil.copy(os.path.join(setup, f), os.path.join(d, f))
        open(os.path.join(d, "solution.py"), "w").write(code)
        try:
            r = subprocess.run([sys.executable, "check.py"], cwd=d, capture_output=True, timeout=10)
            return 1.0 if r.returncode == 0 else 0.0
        except Exception:
            return 0.0

def verifier_reward(completions, task_id=None, setup=None, **kw):
    outs = []
    for i, comp in enumerate(completions):
        text = comp if isinstance(comp, str) else comp[0]["content"]
        outs.append(run_verifier(setup[i], extract_code(text)))
    return outs

def main():
    from unsloth import FastLanguageModel
    from trl import GRPOTrainer, GRPOConfig
    model, tok = FastLanguageModel.from_pretrained(
        model_name=os.environ.get("PX_BASE_MODEL", "unsloth/Qwen3-8B-unsloth-bnb-4bit"),
        max_seq_length=2048, load_in_4bit=True, fast_inference=False,
    )
    model = FastLanguageModel.get_peft_model(model, r=16, lora_alpha=32, lora_dropout=0.0,
        target_modules=["q_proj","k_proj","v_proj","o_proj","gate_proj","up_proj","down_proj"])
    ds = build_dataset()
    args = GRPOConfig(
        output_dir="distill/out/rl", num_generations=int(os.environ.get("RL_NGEN","2")),
        per_device_train_batch_size=int(os.environ.get("RL_BS","2")), gradient_accumulation_steps=4,
        max_prompt_length=640, max_completion_length=256,
        learning_rate=5e-6, logging_steps=1, max_steps=int(os.environ.get("RL_STEPS","120")),
        save_steps=40, bf16=True, use_vllm=False, temperature=0.8,
        report_to="none", beta=0.04,
    )
    trainer = GRPOTrainer(model=model, processing_class=tok, reward_funcs=[verifier_reward],
                          args=args, train_dataset=ds)
    trainer.train()
    model.save_pretrained("distill/out/adapter")  # reuse merge_fp16.py path
    tok.save_pretrained("distill/out/adapter")
    print("RLVR adapter saved to distill/out/adapter", flush=True)

if __name__ == "__main__":
    main()
