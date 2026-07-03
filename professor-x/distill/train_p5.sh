#!/usr/bin/env bash
# p5 pipeline: train on the curated on-policy MBPP corpus -> merge -> gguf -> quantize -> serve.
# Only train_qlora uses the GPU (freed first); merge/convert/quantize are CPU. Fail-loud per step.
set -uo pipefail
cd /home/abrar/professor-x-main-integrate/professor-x
PY=distill/.venv/bin/python
LL=distill/llama.cpp
say(){ echo "[p5] $* $(date +%H:%M:%S)"; }

say "free GPU"; for m in $(ollama ps 2>/dev/null | awk 'NR>1{print $1}'); do ollama stop "$m" 2>/dev/null; done; sleep 3
say "corpus: $(wc -l < distill/data/curated.jsonl) curated examples"

say "TRAIN start"; PX_EPOCHS=2 $PY distill/train_qlora.py || { say "TRAIN FAIL"; exit 1; }
say "MERGE start"; $PY distill/merge_fp16.py || { say "MERGE FAIL"; exit 1; }
say "CONVERT start"; $PY $LL/convert_hf_to_gguf.py distill/out/gguf --outfile distill/out/gguf/p5-f16.gguf --outtype f16 || { say "CONVERT FAIL"; exit 1; }
say "QUANTIZE start"; $LL/build/bin/llama-quantize distill/out/gguf/p5-f16.gguf distill/out/gguf/p5-Q4_K_M.gguf Q4_K_M || { say "QUANT FAIL"; exit 1; }
say "NaN guard"; $PY distill/check_weights_finite.py distill/out/gguf/p5-Q4_K_M.gguf 2>&1 | tail -2 || say "WARN nan-check nonzero"
say "SERVE"; sed 's|p4-Q4_K_M|p5-Q4_K_M|g' distill/Modelfile.p4 > distill/Modelfile.p5
( cd distill && ollama create profx-distilled-p5 -f Modelfile.p5 ) || { say "SERVE FAIL"; exit 1; }
say "STOP-SANITY"; $PY distill/check_stop_sanity.py --model profx-distilled-p5 2>&1 | tail -3
say "DONE — model: profx-distilled-p5"
