# MiniMax-H3 video tile streaming on two Ascend 950DTs

[vLLM-Omni #11003](https://github.com/vllm-project/vllm-omni/pull/11003) · [Tested source](https://github.com/vllm-project/vllm-omni/commit/de4163285ee832b0acb0a8beeb440f36f297f1e5)

Both arms use the same test-only transport with synchronous contiguous HCCL gathers split into chunks of at most 1,720,320 bytes per rank, assembled in the original rank order. Toggle `VLLM_OMNI_H3_VAE_STREAM_TILE` between 0 and 1. The same standalone native FP32 probe passed at 2 MiB/rank and timed out at 3,440,640 B/rank on two 950DT hosts with the same image. Native large-payload HCCL remains unverified.

[Component A/B](component.json) uses the MiniMax-H3 Ref2VA checkpoint and 124 synthetic RGB frames at 1344×768. Generate the same seed-123 input and record one measured call per arm after one warmup. The two ranks and both arms produced bit-identical encoder rows. Per-rank peak allocated memory was 4.98 → 3.39 GiB, a 31.91% reduction. Peak reserved was 5.15 GiB in both arms.

[Serving A/B](requests.json) uses one request per arm on the same [public video reference](https://cdn.hailuoai.com/prod/hailuo_demo/testsets/h3_promo_eval_ref2va/gallery/sr_v2p26_trio_seed42_20260724/inputs/297573323635_00_%E8%A7%86%E9%A2%911_YnyRbxEwio_video_20260525_163755_1927e9d3.mp4), 1 NFE, seed 3101, and 832×480 at 24 fps. Set USP, text-encoder TP and VAE patch parallelism to 2 and use distributed layerwise offload with rank-local weight loading. The candidate hit streaming on both ranks for the 107-frame 1344×768 reference tensor. Both arms returned HTTP 200 with byte-identical 107-frame MP4s and stereo audio. [Decoded RGB and PCM](decoded-comparison.json) matched exactly. The original 40-second shutdown window expired in both arms. The single HTTP observation per arm is descriptive.

[Shutdown retest](shutdown-retest.json) used the same request and transport with a 110-second external grace. Each output matched its original MP4 hash. Both API parents recorded exit 0 after 71 seconds, while DLO weight restoration was interrupted in both arms. Parent wait records confirm SIGKILL for both candidate ranks and one baseline rank. The other baseline rank’s exit status was not retained. Containers were removed and both granted cards were released.

[Baseline](baseline.mp4) · [Candidate](candidate.mp4) · [Side by side with stereo audio](comparison.mp4)

Raw worker and host logs, the local container launch wrapper, and the transport hook are retained privately.
