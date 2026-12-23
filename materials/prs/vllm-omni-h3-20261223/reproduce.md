# Replay the encoder and HTTP checks

Use the Ascend 950DT image `quay.io/ascend/vllm-omni:v0.35.0rc1-a5` (local image ID `sha256:c7f74ee236e6cf91197aaeb830935200ada89c048572d35f1a77bb1d60766089`), driver 25.6.rc3.1, PyTorch 2.13.0+cpu and torch-npu 2.13.0.post1. The two hosts used the same [VAE file hashes](checkpoint.sha256), checked under `/model/Ref2VA`. The [checkpoint](https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/42ed227ee7df40d41602854ae760620d6eb651fe/Ref2VA) was mounted read-only. Only the listed files were hashed.

Mount the scripts in `/scripts` and a new writable output folder at `/out`. Supply one clean [vLLM-Omni](https://github.com/vllm-project/vllm-omni) checkout per [source label](sources.json) at `/work/LABEL`, with its full commit SHA in a file called `version` in that directory. PR history can be fetched with `git fetch origin refs/pull/NUMBER/head`. Use the label `9468` for either host's run and `11003` for the streaming candidate. The Python modules were imported from that source directory. Later test-typing and recipe edits left production files identical for df080a04 → 25fa6a73, 085f19a2 → 8b9abd74 and 6ac02f74 → 521688d9.

For the local intermediate df080a04, use public 25fa6a73 when replaying host A. [Production tree IDs](production-trees.json) identify equivalent sources. Use the actual checkout SHA for replay.

## Component commands

Run inside the image with only the requested NPUs visible. For multi-rank runs expose the container's private network interface for HCCL. The scripts below retain the measurement logic, with formatting and health-wait checks adjusted for replay.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HOME=/tmp/h3-hf
export PYTORCH_NPU_ALLOC_CONF=expandable_segments:True
export VLLM_WORKER_MULTIPROC_METHOD=spawn VLLM_OMNI_VIDEO_SYNC_TIMEOUT=480
export HCCL_SOCKET_IFNAME=lo GLOO_SOCKET_IFNAME=lo
cd /out
for src in base 9467 9467 base; do
    PYTHONPATH=/work/$src python /scripts/measure.py images "$src"
done
```

Use [measure.py](measure.py) with `both` and source 9468 on each host, or `video` and source 11205, in the same base/candidate/candidate/base order. Start with an empty output directory per comparison. Index 0 is warmup in each process. Three calls per block enter the mean. The final instrumented call in each block is excluded. Image batches use six seeded 448×256 RGB images. Video uses 124 seeded 1344×768 RGB frames. [paired.py](paired.py) runs in the 11205 checkout with the same resident model, two warmups followed by ABBA twice, switching the padding methods only.

```bash
export HCCL_SOCKET_IFNAME=eth0 GLOO_SOCKET_IFNAME=eth0
export HCCL_CONNECT_TIMEOUT=120 HCCL_EXEC_TIMEOUT=120
for src in 11003 10167v2 base; do
    PYTHONPATH=/work/$src python -m torch.distributed.run --nproc-per-node=8 \
        --master-addr=127.0.0.1 --master-port=18747 /scripts/dist.py dist "$src"
done
```

For the four-rank run, use `11003old 11003` and four processes. [dist.py](dist.py) uses top-left crop, seed 123 and the encode-only VAE. For 11003 discard indices 0 and 1 and take ABBA with two calls per arm. For 10167v2 and base discard index 0 in each arm and keep three calls. Reduce each synchronized interval by maximum over ranks before averaging. Memory values are bytes. The rank records include lightweight path counters. Other devices on the host could be active. No profiler was attached.

## HTTP commands

Fetch the [public input](https://cdn.hailuoai.com/prod/hailuo_demo/testsets/h3_promo_eval_ref2va/gallery/sr_v2p26_trio_seed42_20260724/inputs/297573323635_00_%E8%A7%86%E9%A2%911_YnyRbxEwio_video_20260525_163755_1927e9d3.mp4) as `/input/public-input.mp4`, SHA-256 `d6edc20ac82aa980c9cbd0b05b371f60d12dc8d018492e571b42de0086819c41`. Use the environment above with loopback for one rank and the matching checkout on PYTHONPATH. Each run needs a fresh output directory.

- [serve-full.sh](serve-full.sh) takes `httpimage` for img0 and img1 (base and 9467), `http` for httpbase2, httpnorm and httppad (base, 9468-A and 11205), and `httptile` for httptile (11003).
- Two-rank runs use `httpbaloff` for base and `httpbalon` for 10167v2. The latter uses [sitecustomize.py](sitecustomize.py) to record successful encoder windows. Both take the first three seconds of the public video scaled to 448×256. [serve-small.sh](serve-small.sh) requests 256×256 output at 4 seconds.
- [e2e.sh](e2e.sh) uses a shared barrier before each request. Mount the four separate output directories as `/work/warmbase`, `/work/warmnorm`, `/work/warmpad` and `/work/warmtile` in each container and the matching folder writable at `/out`. Pass `httpbase`, `httpnorm`, `httppad` and `http11003` respectively. Use base, 9468-A, 11205 and 11003-warm. Trial 0 is warmup. Trials 1–3 are measured.

Hash the returned MP4, then the output of `ffmpeg -v error -i output.mp4 -an -pix_fmt rgb24 -f rawvideo -` and `ffmpeg -v error -i output.mp4 -vn -acodec pcm_s16le -f s16le -`. Only one representative is included when every output byte matches. Machine-specific launcher logs, credentials, checkpoint weights and host inventory stay outside this archive.

## HTTP peak memory replay

Use the commit and mode in [each row](peaks.json). Pass the mode as the only argument to the HTTP script. Run the same two-rank small script for both bal arms, and the single-card full script for the others. Set `VLLM_LOGGING_LEVEL=DEBUG`. Set `VLLM_OMNI_H3_VAE_ENCODER_FUSION` to the recorded fusion value when non-null. Otherwise leave it unset. The streaming variable starts unset and the script enables it for httptile. Use separate cards for paired requests. Each script captures the response headers in headers.txt. Record X-Peak-Memory-MB (primary rank peak reserved MiB), X-Inference-Time-S and X-Stage-Durations. Compare HTTP time_total and SHA-256 against the matched media. Each service returned HTTP 200 and exited normally.

## Encoder switch replay

Use [toggle.py](toggle.py) in the component environment above. For [#9467](convSwitch.json) set src=9467 and mode=images. For [#9468](normSwitch.json) use src=9468 (host A revision) and mode=both. Run each series on a single device with the corresponding checkout on PYTHONPATH and an empty output directory. Each process warms up once per workload (index 0), then times three six-image batches and, for #9468, one 124-frame encode. Both series ran concurrently on different devices. Conditioning hashes matched the respective base.

```bash
for flag in 0 1 1 0; do
  VLLM_OMNI_H3_VAE_ENCODER_FUSION=$flag python /scripts/toggle.py "$mode" "$src"
done
```

For the [resident #9467 comparison](resident.json), run `python /scripts/resident.py images 9467` with fusion enabled. The script loads the encoder once and alternates the saved native and optimized Conv3D forwards on the same model. One ABBA cycle warms both paths. The next five cycles time ten batches per arm, including image preparation and conditioning but excluding staging and offload.
