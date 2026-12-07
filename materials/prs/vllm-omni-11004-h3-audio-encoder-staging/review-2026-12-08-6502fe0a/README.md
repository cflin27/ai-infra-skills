# vLLM-Omni #11004 validation

[Pull request](https://github.com/vllm-project/vllm-omni/pull/11004) ·
[Merge-base](https://github.com/vllm-project/vllm-omni/commit/f0e6d4ec7ba43449a6686a968c82c1603fd5eb3c) ·
[Candidate](https://github.com/cflin27/vllm-omni/commit/6502fe0aa4ac36193750f58bf0dd1f50b9cfe594)

- [Component samples and probe](component.json). The audio encoding timer includes staging, reference processing and synchronized return. Each arm uses one warmup and three measured calls in each of two blocks. A separate counted probe verifies path activation. Allocated and reserved peaks reset before each call and read after synchronization.
- [Original baseline audio-video](baseline.mp4) and [original candidate audio-video](candidate.mp4). [Request, stream metadata and decoded RGB/PCM comparison](ref2va.json). Both arms use the same read-only MiniMax-H3 checkpoint, one Ascend 950DT, loopback HTTP, eager execution, VAE tiling, and distributed layerwise offload without all-gather. The one-request-per-arm run checks media correctness. It does not establish serving throughput or a full-request memory peak.
- 20 CPU cases passed with no accelerator devices mounted. The original test file failed all 19 cases in the same environment. The changed Python files passed Ruff 0.14.10 check and format verification.

The tested component revisions are recorded in `component.json`. If the component used the candidate's direct predecessor, the scoped production source is syntax-tree identical after stripping comments. The end-to-end receipts are tied to the outgoing candidate. Any nonzero API shutdown status is retained in `ref2va.json`.

[Side-by-side comparison with audio](comparison.mp4) shows baseline on the left and candidate on the right. It uses the candidate audio track; the two original files retain the measured streams. [CPU test totals](cpu-tests.json).

Earlier eight-card checks used the production-equivalent predecessor. See [raw request results](eight-npu-requests.json) and the [1 NFE](baseline-vs-candidate-1nfe.mp4) and [50 NFE](baseline-vs-candidate-50nfe.mp4) audio-video comparisons.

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
