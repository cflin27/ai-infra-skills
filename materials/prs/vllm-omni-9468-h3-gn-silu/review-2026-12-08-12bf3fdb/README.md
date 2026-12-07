# vLLM-Omni #9468 validation

[Pull request](https://github.com/vllm-project/vllm-omni/pull/9468) ·
[Merge-base](https://github.com/vllm-project/vllm-omni/commit/b7bbfbdb4f2b3c070d9632043ea6cd2b1c601270) ·
[Candidate](https://github.com/cflin27/vllm-omni/commit/12bf3fdbe56dc5c60a462519ab34c8961427c247)

- [Component samples and probe](component.json). The video component timer starts after encoder staging and includes the synchronized codec call. Each arm uses one warmup and three measured calls in each of two blocks. A separate counted probe verifies path activation. Allocated and reserved peaks reset before each call and read after synchronization.
- [Original baseline audio-video](baseline.mp4) and [original candidate audio-video](candidate.mp4). [Request, stream metadata and decoded RGB/PCM comparison](ref2va.json). Both arms use the same read-only MiniMax-H3 checkpoint, one Ascend 950DT, loopback HTTP, eager execution, VAE tiling, and distributed layerwise offload without all-gather. The one-request-per-arm run checks media correctness. It does not establish serving throughput or a full-request memory peak.
- 17 CPU cases passed with no accelerator devices mounted. The changed Python files passed Ruff 0.14.10 check and format verification.

The tested component revisions are recorded in `component.json`. If the component used the candidate's direct predecessor, the scoped production source is syntax-tree identical after stripping comments. The end-to-end receipts are tied to the outgoing candidate. Any nonzero API shutdown status is retained in `ref2va.json`.

[Side-by-side comparison with audio](comparison.mp4) shows baseline on the left and candidate on the right. It uses the candidate audio track; the two original files retain the measured streams. [CPU test totals](cpu-tests.json).

The video component probe counted 5,600 fused calls. The HTTP smoke produced equal outputs. Its original observer did not capture a request-scoped count. The [supplemental HTTP observation](request-fusion-observation.json) counted 4,900 successful fused calls on the outgoing candidate and returned the same original MP4 bytes.

## Replay the HTTP check

Install each pinned source revision in the image identified in `ref2va.json`. Use the same local copy of the public checkpoint in both arms. The exact checkpoint download revision was not independently identified. Start the server separately for each arm on one idle Ascend 950DT:

```sh
python -m vllm_omni.entrypoints.cli.main serve "$MODEL_DIR" --omni \
  --host 127.0.0.1 --port 18781 --trust-remote-code --task-type ref2va \
  --num-gpus 1 --usp 1 --ring 1 --text-encoder-tp-size 1 \
  --vae-parallel-mode tile --vae-use-tiling --vae-patch-parallel-size 1 \
  --enable-distributed-layerwise-offload --dlo-no-use-allgather \
  --enforce-eager --diffusion-attention-backend FLASH_ATTN
```

Use the reference source and transformation in `ref2va.json`. Send multipart `input_references` once per reference in the recorded order. The following Bash fragment sends one request:

```bash
references=()
for fixture in "$@"; do
  references+=(-F "input_references=@$fixture")
done
curl --fail-with-body -sS http://127.0.0.1:18781/v1/videos/sync \
  -F "prompt=$(jq -r .prompt ref2va.json)" \
  -F width=832 -F height=480 -F fps=24 -F num_inference_steps=1 \
  -F flow_shift=12 -F seed=0 \
  -F "extra_params=$(jq -c '{task, duration:.request.duration, audio_flow_shift:.request.audio_flow_shift}' ref2va.json)" \
  "${references[@]}" -o output.mp4
```

## Component reproducibility

[Component runner, exact image and ABBA invocation](round2-repro-component.md) · [Mounted video VAE file digests](round2-actual-video-vae.sha256). The digests cover all 18 files, including the weight file. They were collected from the same read-only mount after the runs. The latest file modification time preceded both arms.
