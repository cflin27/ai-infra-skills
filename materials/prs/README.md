# PR Archives

Create one directory per public PR or topic:

```text
materials/prs/<repo-or-pr-id>/
├── README.md
├── rfc-design.md
├── validation-and-benefit.md
└── review-response.md
```

## Current Public Archives

- [Ascend inference and engineering RFCs](ascend-inference-rfcs/),
  18 illustrated designs in Chinese for Cache-DiT, vLLM-Omni and MindIE-SD.
- [vllm-omni-h3-ascend-prs-20261112](vllm-omni-h3-ascend-prs-20261112/):
  public-safe archive for six cflin27 MiniMax-H3 Ascend PRs in
  `vllm-project/vllm-omni`.
- [vllm-omni-11003-h3-stream-tile](vllm-omni-11003-h3-stream-tile/):
  public-safe archive for the MiniMax-H3 streamed reference-video tile PR in
  `vllm-project/vllm-omni`, including the eight-rank functional A/B, the public
  Ref2VA precision comparison, and stage and end-to-end gates.
- [vllm-omni-9468-h3-gn-silu](vllm-omni-9468-h3-gn-silu/): public-safe archive
  for [vllm-project/vllm-omni#9468](https://github.com/vllm-project/vllm-omni/pull/9468),
  fusing MiniMax-H3 encoder GroupNorm and SiLU on Ascend 910B devices with a
  device-gated install and explicit fallback coverage.
- [vllm-omni-11004-h3-audio-encoder-staging](vllm-omni-11004-h3-audio-encoder-staging/):
  public-safe archive for the MiniMax-H3 PR that stages only the audio-encoder
  weight groups during reference encoding, including the real-checkpoint
  residency proof, the six-pair 50 NFE precision comparison, and the isolated
  stage versus full-request memory boundary.
- [vllm-omni-11005-h3-audio-overlap](vllm-omni-11005-h3-audio-overlap/):
  public-safe archive for
  [vllm-project/vllm-omni#11005](https://github.com/vllm-project/vllm-omni/pull/11005),
  overlapping MiniMax-H3 CPU audio preprocessing with visual encoding on the
  Ascend encoder leader.
- [vllm-omni-10167-h3-vae-tile-balance](vllm-omni-10167-h3-vae-tile-balance/):
  public-safe archive for
  [vllm-project/vllm-omni#10167](https://github.com/vllm-project/vllm-omni/pull/10167),
  cross-clip video VAE tile balancing on Ascend, including the eight-rank
  native Stage0 hit, the public Ref2VA precision comparison, the formal VAE
  stage gate, the 50 NFE guard, machine-readable evidence records and a
  synchronized comparison GIF.

`_example-public-pr/` is a skeleton only, not validation evidence.

Add real entries only after confirming that every input, branch, model, metric,
and discussion link is public.
