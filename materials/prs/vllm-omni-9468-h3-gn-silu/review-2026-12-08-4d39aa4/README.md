# PR #9468 temporal GroupNorm layout validation

- Old fused revision `12bf3fdbe56dc5c60a462519ab34c8961427c247`.
- NPU-measured candidate `6fa68c581613559ad6eecd573d2d60e9e18cb8fd`. The production source tree is byte-identical to review candidate `4d39aa48d1f638b637ce439245d2501b15bb6b4e`. The latter preserves the updated CPU regression's exact batched reference and per-frame tolerance (`rtol=0`, `atol=1e-6`).
- Single Ascend 950DT on each host, image `quay.io/ascend/vllm-omni@sha256:90697565a70b2d528e1cc869f7a5448f83f3e243254b961cb2a9c1de2772eb8a`, torch-npu `2.10.0.post7`. Both hosts verified the same 18 mounted VAE file hashes from the earlier experiment before loading the model.

The CPU test supplies a value-preserving strided view immediately after temporal merge. On the old source it fails at `fused_inputs[0].is_contiguous()`. The candidate passes all 18 tests, including exact agreement with the contiguous batched control. The injected layout exercises the guard with a CPU stub. The pinned real checkpoint already makes the merge output contiguous, so the real 950DT probe tests the production layout. It compares storage pointers at the merge and immediately before native dispatch.

The component timing scope is one synchronized `MiniMaxH3VideoVAE.encode_video` call with the encoder already resident. Input is 124×768×1344 deterministic RGB from NumPy seed 9468. ABBA, one warm-up followed by two timed calls per fresh container, profiler and layout observer disabled. Allocated and reserved peaks are reset immediately before the call and read after final synchronization. Hashing happens outside the timed window.

The one-card Ref2VA source uses a public 4-second reference workflow at 832×480, 24 fps, seed 0 and one denoising step. The actual MP4 has 107 video frames at 24 fps and stereo audio at 32 kHz. There was one HTTP 200 per arm. API shutdown returned 137 in both arms. The endpoint times are request receipts.

Both this run's original MP4s have SHA-256 `af019d6036ce39cb87795492ee3bff7fd471c9a45ce4da62c3efaeb96079c9d3`, exactly matching the earlier published media. Decode comparison also checked all RGB24 and signed 16-bit PCM samples. [Playable original with audio](https://raw.githubusercontent.com/cflin27/ai-infra-skills/050be0cdbeb89a44572f868ff044a6e20528dd6e/materials/prs/vllm-omni-9468-h3-gn-silu/review-2026-12-08-12bf3fdb/candidate.mp4) · [Earlier full optimization measurements and replay recipe](https://github.com/cflin27/ai-infra-skills/tree/050be0cdbeb89a44572f868ff044a6e20528dd6e/materials/prs/vllm-omni-9468-h3-gn-silu/review-2026-12-08-12bf3fdb)

Raw samples, Git and import identities, memory and media receipts are in [validation.json](validation.json).
