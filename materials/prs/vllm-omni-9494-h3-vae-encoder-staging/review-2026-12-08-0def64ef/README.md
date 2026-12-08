# MiniMax-H3 video encoder staging

[vLLM-Omni #9494](https://github.com/vllm-project/vllm-omni/pull/9494) compares base `b7bbfbdb` with HEAD `0def64ef`.

[Component samples](component.json) cover the video encoding stage on one Ascend 950DT. Across six calls per arm, mean time was 1260.08 to 618.51 ms and peak allocated fell from 12.44 to 3.41 GiB. The encoder loaded once in both arms. Decoder loads went from one to zero. Conditioning matched exactly.

One matched [Ref2VA request](requests.json) per arm used the [public reference video](https://cdn.hailuoai.com/prod/hailuo_demo/testsets/h3_promo_eval_ref2va/gallery/sr_v2p26_trio_seed42_20260724/inputs/297573323635_00_%E8%A7%86%E9%A2%911_YnyRbxEwio_video_20260525_163755_1927e9d3.mp4), 1 NFE, 832×480, 24 fps, and seed 3101. Both requests returned byte-identical 107-frame MP4s with stereo audio. [Decoded RGB and PCM comparisons](decoded-comparison.json) have zero maximum absolute error. Both API processes required forced shutdown after returning their output and the accelerator was released. The request pair verifies output parity for this workload.

[Baseline MP4](baseline.mp4) · [Candidate MP4](candidate.mp4) · [Side-by-side video with audio](comparison.mp4)

The [allocator experiment](allocator.json) used one separate request per arm. Calling the existing release helper returned 4.95 GiB of reserved allocator memory at denoise entry in about 71 ms. Both HEAD arms then reached 10.07 GiB reserved during denoising and returned byte-identical MP4s across all three arms. The release was an experiment on top of HEAD. The samples characterize this workload and the measured memory boundary.
