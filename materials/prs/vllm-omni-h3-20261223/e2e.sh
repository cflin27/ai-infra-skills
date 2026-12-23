#!/bin/bash
set -euo pipefail
cd /out
port=18781
if [[ "$1" == http11003 ]]; then export VLLM_OMNI_H3_VAE_STREAM_TILE=1; fi
python -m vllm_omni.entrypoints.cli.main serve /model --omni \
  --host 127.0.0.1 --port "$port" --trust-remote-code --task-type ref2va \
  --num-gpus 1 --usp 1 --ring 1 --text-encoder-tp-size 1 \
  --vae-parallel-mode tile --vae-use-tiling --vae-patch-parallel-size 1 \
  --enable-distributed-layerwise-offload --dlo-no-use-allgather --enforce-eager \
  --diffusion-attention-backend FLASH_ATTN > server.log 2>&1 &
pid=$!
cleanup() {
  ret=$?
  trap - EXIT
  if kill -0 "$pid" 2>/dev/null; then
    kill -INT "$pid" || true
    for i in {1..60}; do
      kill -0 "$pid" 2>/dev/null || break
      sleep 1
    done
    if kill -0 "$pid" 2>/dev/null; then
      kill -TERM "$pid" || true
      sleep 8
    fi
    if kill -0 "$pid" 2>/dev/null; then
      kill -KILL "$pid" || true
    fi
  fi
  rc=0
  wait "$pid" || rc=$?
  echo "$rc" > api.exit
  exit "$ret"
}
trap cleanup EXIT
ready=0
for i in {1..800}; do
  if curl --max-time 2 -fsS "http://127.0.0.1:$port/health" >/dev/null 2>&1; then
    ready=1
    break
  fi
  if ! kill -0 "$pid" 2>/dev/null; then
    tail -40 server.log
    exit 1
  fi
  sleep 2
done
[[ "$ready" == 1 ]] || exit 1
for i in 0 1 2 3; do
    touch "/out/ready-$i"
    for j in {1..800}; do
        if test -f "/work/warmbase/ready-$i" && test -f "/work/warmnorm/ready-$i" && test -f "/work/warmpad/ready-$i" && test -f "/work/warmtile/ready-$i"; then break; fi
        sleep 1
    done
    test -f "/work/warmbase/ready-$i" && test -f "/work/warmnorm/ready-$i" && test -f "/work/warmpad/ready-$i" && test -f "/work/warmtile/ready-$i" || exit 33
    mkdir "trial-$i"
    cd "trial-$i"
date +%s.%N > request.start
curl --fail-with-body -sS --max-time 400 -X POST "http://127.0.0.1:$port/v1/videos/sync" \
    -F 'prompt=Continue the action in the reference video with coherent motion and sound.' \
    -F 'width=832' -F 'height=480' -F 'fps=24' -F 'num_inference_steps=1' \
    -F 'flow_shift=12' -F 'seed=3101' \
    -F 'extra_params={"task":"ref2va","duration":4.0,"audio_flow_shift":3.0}' \
    -F 'input_references=@/input/public-input.mp4;type=video/mp4' \
    -o output.mp4 -w '%{http_code} %{time_total} %{size_download}\n' | tee http.txt
date +%s.%N > request.end
sha256sum output.mp4
    cd /out
done
