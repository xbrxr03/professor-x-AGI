#!/usr/bin/env bash
set -uo pipefail
cd /home/abrar/professor-x-main-integrate/professor-x
PY=distill/.venv/bin/python; LL=distill/llama.cpp
say(){ echo "[rl-serve] $* $(date +%H:%M:%S)"; }
say "free GPU"; for m in $(ollama ps 2>/dev/null | awk 'NR>1{print $1}'); do ollama stop "$m" 2>/dev/null; done; sleep 3
say "MERGE";    $PY distill/merge_fp16.py || { say "MERGE FAIL"; exit 1; }
say "CONVERT";  $PY $LL/convert_hf_to_gguf.py distill/out/gguf --outfile distill/out/gguf/rl-f16.gguf --outtype f16 || { say "CONVERT FAIL"; exit 1; }
say "QUANTIZE"; $LL/build/bin/llama-quantize distill/out/gguf/rl-f16.gguf distill/out/gguf/rl-Q4_K_M.gguf Q4_K_M || { say "QUANT FAIL"; exit 1; }
say "SERVE";    sed 's|p4-Q4_K_M|rl-Q4_K_M|g' distill/Modelfile.p4 > distill/Modelfile.rl
( cd distill && ollama create profx-rl -f Modelfile.rl ) || { say "SERVE FAIL"; exit 1; }
say "STOP-SANITY"; $PY distill/check_stop_sanity.py --model profx-rl 2>&1 | tail -2
say "DONE — model: profx-rl"
