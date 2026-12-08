# MiniMax-H3 audio VAE shared-child regression

[vLLM-Omni #11004](https://github.com/vllm-project/vllm-omni/pull/11004) · [Review finding](https://github.com/vllm-project/vllm-omni/pull/11004#pullrequestreview-6236436661) · [Incremental diff](https://github.com/vllm-project/vllm-omni/compare/6502fe0aa4ac36193750f58bf0dd1f50b9cfe594...623526666bead57bb7a7c9737dde228d26161a20)

HEAD `623526666bead57bb7a7c9737dde228d26161a20` falls back to whole staging when two direct names register the same module. The [CPU test record](cpu-tests.json) covers all 24 relevant tests. Three of the four alias cases fail when the test file runs against the previous VAE.

The fixed checkpoint has six registered children and enters split staging on both revisions. The [component samples](component.json) use the same four-second 32 kHz stereo clip on a single Ascend 950DT. They record synchronized audio encoding with staging, three measured samples on HEAD, identical conditioning, 644 MiB peak allocated and 652 MiB peak reserved. The [original encoder-staging comparison](https://github.com/cflin27/ai-infra-skills/tree/b60ca4da7d2483168e3509539d0e5c54668c04e0/materials/prs/vllm-omni-11004-h3-audio-encoder-staging/review-2026-12-08-6502fe0a) is versioned separately.

## Reproduce the mixed-reference smoke

Use one 950DT with the MiniMax-H3 Ref2VA checkpoint and the pinned runtime in [the request record](requests.json). Serve each revision in turn with enforced eager mode, FLASH_ATTN, rank-local distributed layerwise offload, and VAE tiling enabled. Use one device for each parallel dimension.

Extract the first frame from the [public reference video](https://cdn.hailuoai.com/prod/hailuo_demo/testsets/h3_promo_eval_ref2va/gallery/sr_v2p26_trio_seed42_20260724/inputs/297573323635_00_%E8%A7%86%E9%A2%911_YnyRbxEwio_video_20260525_163755_1927e9d3.mp4). Resize it to 832×480 with Lanczos. Export the first four seconds of audio as stereo 32 kHz signed 16-bit PCM WAV. Send both files as multipart `input_references` to `/v1/videos/sync`. Use 832×480, 24 fps, four seconds, 1 NFE, seed 0, flow shift 12 and audio flow shift 3. The prompt was `Continue the scene in <Picture 1> with natural motion and match the ambience of <Audio 1>.`

Each revision returned HTTP 200 and produced the same 107-frame MP4 with stereo audio. Byte comparison and decoded RGB and PCM both matched exactly. Both API processes required forced shutdown after delivering the media. The launchers exited zero and both runs released the accelerator. This matched pair checks output parity for the stated workload.

[Previous MP4](previous.mp4) · [HEAD MP4](candidate.mp4) · [Side by side with stereo audio](comparison.mp4) · [Decoded RGB and PCM comparison](decoded-comparison.json)
