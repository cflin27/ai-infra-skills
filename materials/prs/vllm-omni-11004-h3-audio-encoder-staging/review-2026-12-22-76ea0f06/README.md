# MiniMax-H3 reference audio encoding

[PR #11004](https://github.com/vllm-project/vllm-omni/pull/11004) · [Base 3b04793d](https://github.com/vllm-project/vllm-omni/commit/3b04793d4dc370caf46ab76b661b7a29b6faa198) · [Head 76ea0f06](https://github.com/vllm-project/vllm-omni/commit/76ea0f067c3d45e09f9bfd3e41bd7a7de57c0515) · [Exact MP4 returned by both runs](output.mp4)

| One Ascend 950DT | Base | Head |
| --- | ---: | ---: |
| Mean encoding ms (range) | 156.79 (123.66–185.35) | 88.65 (66.03–110.78) |
| Allocator peak during encoding, MiB | 891.96 | 644.00 |
| Decoder parameters on device during encoding, bytes | 259,749,444 | 0 |
| First HTTP request, s | 54.318 | 62.134 |
| Sampled card HBM maximum during first request, MiB | 22470 | 22460 |
| Warm HTTP mean s (range) | 52.03 (51.84–52.14) | 51.66 (51.38–52.01) |

[Component samples](component.json) cover the synchronized `_encode_local_media` call including staging, encoding and offload. The input is seeded synthetic data (4 s of stereo audio at 32 kHz). Each comparison used the same physical card in A–B–B–A order with fresh processes, one placement probe, one warmup and three measured calls per block. All 12 FP32 conditioning tensors matched bit for bit. Other cards on the host were active.

[Serving records](requests.json) cover one first Ref2VA request per process on separate cards of the same host. The two servers loaded concurrently and became ready at different times. Filesystem cache state was uncontrolled. Each ran one step at seed 3101 with a public video and its audio. Both HTTP 200 responses have identical file, decoded YUV and PCM hashes. The shared MP4 contains 107 frames at 24 fps and 32000 Hz stereo audio. Audio and video start at 0.000000 s and their durations differ by 8.3 ms. Both servers exited with status 0. Device-wide HBM readings sampled with `npu-smi info` include system use and can miss brief peaks. These single requests check output parity only.

[Warm request results](warm.json) come from two fresh servers. We extended the startup health wait to allow slow weight loading. We synchronized the start of each pair with a shared directory, excluded the first pair as warmup and kept the next three pairs. Each response matched the MP4 above. This small shared-host sample does not establish a request-level speedup.

## Reproduce

Use [MiniMaxAI/MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/42ed227ee7df40d41602854ae760620d6eb651fe/Ref2VA) at `/model`. The two VAE weight hashes match that revision. [Checkpoint manifest](checkpoint.sha256) pins the VAE files actually used. [Versions](versions.json) pins the image, both source snapshots and input. The serving tests shared a local model tree. Only the VAE weights were matched to the Hub revision.

Run from this directory in `quay.io/ascend/vllm-omni:v0.35.0rc1-a5` with one visible Ascend950DT_9572, driver 25.6.rc3.1, PyTorch 2.13.0+cpu, torch-npu 2.13.0.post1, vLLM 0.35.0+empty, transformers 5.19.0 and NumPy 2.2.6. Mount fresh checkouts at `/base` and `/head`. Give each serving run a clean working directory. The [server command and request](serve.sh) use the same arguments in both arms.

```bash
set -eu
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTORCH_NPU_ALLOC_CONF=expandable_segments:True
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HOME=/tmp/h3-hf
export HCCL_SOCKET_IFNAME=lo GLOO_SOCKET_IFNAME=lo VLLM_OMNI_VIDEO_SYNC_TIMEOUT=480 VLLM_WORKER_MULTIPROC_METHOD=spawn
curl -fL 'https://cdn.hailuoai.com/prod/hailuo_demo/testsets/h3_promo_eval_ref2va/gallery/sr_v2p26_trio_seed42_20260724/inputs/297573323635_00_%E8%A7%86%E9%A2%911_YnyRbxEwio_video_20260525_163755_1927e9d3.mp4' -o public-input.mp4
echo 'd6edc20ac82aa980c9cbd0b05b371f60d12dc8d018492e571b42de0086819c41  public-input.mp4' | sha256sum -c -
i=0
for arm in base audio audio base; do
    i=$((i+1))
    export PYTHONPATH=/head
    if [ "$arm" = base ]; then export PYTHONPATH=/base; fi
    python component.py audio "$arm"
    mv measurements.json "block-$i.json"
done
for tree in base head; do
    PYTHONPATH="/$tree" bash serve.sh
    mv output "output-$tree"
done
cmp output-base/output.mp4 output-head/output.mp4
```

For the paired repeat, launch a fresh server in each of two containers with identical inputs, a separate card per container, and a shared empty directory mounted at `/sync`. Use the same environment as above. From separate working directories containing `public-input.mp4` and [warm.sh](warm.sh), run `PYTHONPATH=/base bash warm.sh warm-base` and `PYTHONPATH=/head bash warm.sh warm-audio` concurrently.

## Regression tests

101 passed on Linux CPU with pinning, pinned-state queries, platform synchronization and cache release mocked. Two cache-fault cases failed on `60c6987e` and passed here. Both verify decoder restoration and the original exception. Two-rank Gloo passed. NCCL was excluded. Run these files from the head checkout in a configured test environment.

```bash
python -m pytest -q -m 'not parallel' \
    tests/diffusion/models/minimax_h3/test_minimax_h3_{offload,vae_split_residency,collectives,audio_split_residency}.py \
    tests/diffusion/models/minimax_h3/test_streaming_decoder_residency.py \
    tests/model_executor/models/test_minimax_h3_audio_encode_early.py
```
