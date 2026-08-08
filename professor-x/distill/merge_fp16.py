#!/usr/bin/env python3
"""Merge the trained LoRA adapter into the fp16 base ON CPU, fully offline — SHARD-STREAMED.

Path of least resistance after the dead ends:
  · Ollama can't serve LoRA adapters → need a merged model.
  · merged_16bit / 4-bit-dequant kept bitsandbytes → llama.cpp can't convert.
  · 12GB GPU can't hold fp16 8B → merge on CPU.
  · Loading the full base via AutoModelForCausalLM + PeftModel.merge_and_unload() holds the
    ~16GB base plus merge overhead all in RAM at once — on a 31GB machine with other processes
    running, this reliably OOM-kills partway through (observed repeatedly on 2026-08-07: RSS
    climbing 3GB->10.5GB+ within 20s of merge_and_unload() and still rising when killed).
This version merges ONE base safetensors shard at a time (each ~3-4GB), applying only the LoRA
deltas that land in that shard, writing it out, then freeing it before the next — peak RAM is
roughly one shard + the (small, ~175MB) adapter, not the whole model twice.
Needs the fp16 base cached first (snapshot_download Qwen/Qwen3-8B). Produces clean fp16 safetensors
+ the official Qwen3 chat template → llama.cpp convert → q4_K_M → Ollama.
"""
import json
import os
import re
import shutil

os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"

import torch
from huggingface_hub import snapshot_download
from safetensors import safe_open
from safetensors.torch import save_file
from transformers import AutoTokenizer

HERE = os.path.dirname(os.path.abspath(__file__))
ADAPTER = os.path.join(HERE, "out", "adapter")
OUT = os.path.join(HERE, "out", "gguf")
BASE = os.environ.get("PX_FP16_BASE", "Qwen/Qwen3-8B")

ADAPTER_KEY_RE = re.compile(r"^base_model\.model\.(?P<base>.+)\.lora_(?P<ab>[AB])\.weight$")


def load_adapter_deltas():
    """adapter target layer prefix -> (lora_A [r,in], lora_B [out,r], scaling)."""
    with open(os.path.join(ADAPTER, "adapter_config.json")) as f:
        cfg = json.load(f)
    assert not cfg.get("use_dora"), "merge math below doesn't handle DoRA — update it first"
    assert not cfg.get("use_rslora"), "merge math below assumes plain (alpha/r) scaling"
    assert not cfg.get("fan_in_fan_out"), "merge math below assumes standard nn.Linear orientation"
    assert not cfg.get("lora_bias"), "merge math below doesn't carry a LoRA bias term"
    scaling = cfg["lora_alpha"] / cfg["r"]

    raw = {}
    with safe_open(os.path.join(ADAPTER, "adapter_model.safetensors"), framework="pt") as f:
        for key in f.keys():
            raw[key] = f.get_tensor(key)

    deltas = {}
    for key, tensor in raw.items():
        m = ADAPTER_KEY_RE.match(key)
        if not m:
            continue  # not a lora_A/lora_B weight (e.g. an unexpected extra key) — leave unmerged
        base_prefix, ab = m.group("base"), m.group("ab")
        slot = deltas.setdefault(base_prefix, {})
        slot["A" if ab == "A" else "B"] = tensor
    for prefix, slot in deltas.items():
        assert "A" in slot and "B" in slot, f"incomplete LoRA pair for {prefix}"
    print(f"  loaded {len(deltas)} LoRA-targeted layers (r={cfg['r']}, alpha={cfg['lora_alpha']}, "
          f"scaling={scaling})", flush=True)
    return deltas, scaling


def main():
    print(f"resolving fp16 base {BASE} (offline cache)…", flush=True)
    snap = snapshot_download(BASE, allow_patterns=["*.json", "*.safetensors", "*.txt", "*.jinja"])

    deltas, scaling = load_adapter_deltas()

    with open(os.path.join(snap, "model.safetensors.index.json")) as f:
        index = json.load(f)
    weight_map = index["weight_map"]
    shards = sorted(set(weight_map.values()))
    by_shard = {s: [k for k, v in weight_map.items() if v == s] for s in shards}

    os.makedirs(OUT, exist_ok=True)
    merged_count = 0
    for shard in shards:
        print(f"  streaming shard {shard} ({len(by_shard[shard])} tensors)…", flush=True)
        out_tensors = {}
        with safe_open(os.path.join(snap, shard), framework="pt") as f:
            for name in by_shard[shard]:
                tensor = f.get_tensor(name)
                base_prefix = name[:-len(".weight")] if name.endswith(".weight") else None
                slot = deltas.get(base_prefix) if base_prefix else None
                if slot is not None:
                    delta = (slot["B"].to(torch.float32) @ slot["A"].to(torch.float32)) * scaling
                    tensor = (tensor.to(torch.float32) + delta).to(tensor.dtype)
                    merged_count += 1
                out_tensors[name] = tensor.contiguous()
        save_file(out_tensors, os.path.join(OUT, shard), metadata={"format": "pt"})
        del out_tensors  # drop this shard's tensors before loading the next one

    assert merged_count == len(deltas), (
        f"merged {merged_count} layers but had {len(deltas)} LoRA deltas — some target never "
        "matched a base tensor name (naming mismatch?)"
    )

    shutil.copy(os.path.join(snap, "model.safetensors.index.json"), OUT)
    for extra in ("config.json", "generation_config.json"):
        src = os.path.join(snap, extra)
        if os.path.exists(src):
            shutil.copy(src, OUT)

    print("saving tokenizer →", OUT, flush=True)
    tok = AutoTokenizer.from_pretrained(BASE)
    tok.save_pretrained(OUT)
    print(f"MERGE_FP16_DONE ({merged_count} layers merged, {len(shards)} shards)", flush=True)


if __name__ == "__main__":
    main()
