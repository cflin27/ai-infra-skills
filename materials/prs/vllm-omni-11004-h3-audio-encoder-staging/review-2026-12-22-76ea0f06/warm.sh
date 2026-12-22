#!/bin/bash
set -euo pipefail
work=$PWD
cd "$work"
port=18781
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
for i in {1..720}; do
  if curl --max-time 2 -fsS "http://127.0.0.1:$port/health" >/dev/null 2>&1; then
    break
  fi
  if ! kill -0 "$pid" 2>/dev/null; then
    tail -40 server.log
    exit 1
  fi
  sleep 2
done
for i in 0 1 2 3; do
    touch "/sync/$1-$i"
    for j in {1..480}; do
        if test -f "/sync/warm-audio-$i" && test -f "/sync/warm-base-$i"; then break; fi
        sleep 1
    done
    test -f "/sync/warm-audio-$i" && test -f "/sync/warm-base-$i" || exit 33
    mkdir "trial-$i"
    cd "trial-$i"
    date +%s.%N > request.start
    curl --fail-with-body -sS --max-time 400 -X POST "http://127.0.0.1:$port/v1/videos/sync" \
        -F 'prompt=Continue the action in the reference video with coherent motion and sound.' \
        -F 'width=832' -F 'height=480' -F 'fps=24' -F 'num_inference_steps=1' \
        -F 'flow_shift=12' -F 'seed=3101' \
        -F 'extra_params={"task":"ref2va","duration":4.0,"audio_flow_shift":3.0}' \
        -F "input_references=@$work/public-input.mp4;type=video/mp4" \
        -o output.mp4 -w '%{http_code} %{time_total} %{size_download}\n' | tee http.txt
    date +%s.%N > request.end
    sha256sum output.mp4
    cd "$work"
done
