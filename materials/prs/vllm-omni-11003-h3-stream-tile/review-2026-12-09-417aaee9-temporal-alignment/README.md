# #11003 · H3 temporal alignment and memory attribution

[vLLM-Omni #11003](https://github.com/vllm-project/vllm-omni/pull/11003)

Candidate `417aaee92a8a9855c5d6f174bf4d5afa7a2596b2`. The same candidate is used for both component arms. The only toggle is `VLLM_OMNI_H3_VAE_STREAM_TILE`, with a common test-only lossless HCCL split transport. Native large-payload HCCL remains unverified.

[Component samples](component-samples.json) cover 124 synthetic seed-123 frames at 1344×768 with Ref2VA on two Ascend 950DTs. After a warmup per arm, four measured requests per arm in balanced order gave 4.98 → 3.39 GiB peak allocated per rank (−31.91%) with 5.15 GiB peak reserved in both. Mean max-rank encode time was 12.138 → 12.224 s. Conditioning matched bitwise on all ranks. The separate allocator probe measured 1,535,901,696 B of live allocation attributable to the ordinary preparation buffer. The streaming arm bypassed that whole-video buffer. Both arms invoked the tile encoder 112 times per rank.

[Native temporal trim](native-trim.json) used the same hardware, source and transport, one call per arm. The checkpoint trimmed 130 input frames to 124 before repeat-padding. Streaming ran on both candidate ranks and all conditioning hashes matched.

[Serving](serving-receipt.json) reused the public request with 1 NFE and seed 3101. An incremental candidate rerun on the changed adapter produced a 107-frame stereo MP4 byte-identical to both prior test outputs. Both candidate ranks hit streaming. API exit was zero. One worker was confirmed to have received SIGKILL, and the other rank's final OS status was not retained. Device release was confirmed.

[Existing public baseline, candidate and side-by-side media](https://github.com/cflin27/ai-infra-skills/tree/e2bc48a1e0c35cfd57770df08ff9b201608b9639/materials/prs/vllm-omni-11003-h3-stream-tile/review-2026-12-08-de416328-dual-card)
