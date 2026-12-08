# MiniMax-H3 rank-local video tile streaming

[vLLM-Omni #11003](https://github.com/vllm-project/vllm-omni/pull/11003)

These results cover `de4163285ee832b0acb0a8beeb440f36f297f1e5` with its final crop guard and rank agreement. Set `VLLM_OMNI_H3_VAE_STREAM_TILE=0` for the control and `1` for the candidate on the same source. [Component records](component.json) cover single-rank 124-frame 1344×768 and two-rank 37-frame 647×387 odd-center-crop inputs. Both comparisons produced identical conditioning. At 124 frames the single-rank mean was 24.137 → 24.298 s and peak allocated was 4.99 → 3.40 GiB. At 37 frames the two-rank mean of each call's slowest rank was 654.81 → 659.13 ms, and peak allocated fell by 125.35 MiB per rank.

The [matched Ref2VA requests](requests.json) used a [public video reference](https://cdn.hailuoai.com/prod/hailuo_demo/testsets/h3_promo_eval_ref2va/gallery/sr_v2p26_trio_seed42_20260724/inputs/297573323635_00_%E8%A7%86%E9%A2%911_YnyRbxEwio_video_20260525_163755_1927e9d3.mp4) on one Ascend 950DT with 1 NFE, 832×480, 24 fps, seed 3101, and four seconds requested. Each returned HTTP 200 and a 107-frame MP4 with stereo audio. The MP4s match byte for byte and the [decoded comparison](decoded-comparison.json) shows zero differing RGB and PCM values. Both API processes required forced shutdown after responding and the accelerator was released.

[Baseline MP4](baseline.mp4) · [Candidate MP4](candidate.mp4) · [Side by side with stereo audio](comparison.mp4)

Large-input multi-rank coverage is pending. An independent two-rank HCCL probe timed out at a representative FP32 tile-gather payload. The eight-rank historical run documented in the PR predates rank agreement.
