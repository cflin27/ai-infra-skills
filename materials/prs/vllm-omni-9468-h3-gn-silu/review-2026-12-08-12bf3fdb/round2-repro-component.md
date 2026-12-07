# Reproduce the #9468 video encoder comparison

The timed window is a synchronized call to `MiniMaxH3VideoVAE.encode_video` with the encoder already staged on one Ascend 950DT. The deterministic input is 124 RGB frames at 1344×768 generated with NumPy seed `9468`. All warmup and measured calls produced the same 37,296×96 conditioning tensor with SHA-256 `ea03d78144477946a1ebd61d86b320065ee724945449f03271fa76dee8122f58`.

Use the public [MiniMaxAI/MiniMax-H3 checkpoint revision](https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/42ed227ee7df40d41602854ae760620d6eb651fe) as the download starting point. Check the `Ref2VA/video_vae` subtree against the [VAE file hashes](round2-actual-video-vae.sha256). The hashes come from the mounted VAE after the experiment. The download revision of that mount was not independently recorded. The harness uses the VAE's supplied modeling code with `trust_remote_code=True`.

The measured baseline was `b7bbfbdb4f2b3c070d9632043ea6cd2b1c601270` and the measured candidate was `8ed427cf3702c2355f084f06f6fd3e1769c930f2`. The outgoing `12bf3fdbe56dc5c60a462519ab34c8961427c247` changes a comment. The component timer used the predecessor and the HTTP output check used the outgoing candidate.

## Run on an idle 950DT

From the directory containing `round2-repro-component.py`, set `SOURCE_REPO` to a public vLLM-Omni clone with both measured commits reachable. Set `MODEL_ROOT` to the local snapshot root and `CARD` to the available physical device number. The runner used `quay.io/ascend/vllm-omni:v0.33.0rc1-a5`. The Docker image ID recorded in both arms was `sha256:137f646fb163da421d90b206d7927faf27a9abe16ffb7791605e7efac7816f1a`. The replay uses the corresponding registry digest verified on the test host. The process reported `torch 2.10.0+cpu`, `torch-npu 2.10.0.post7` and `vLLM 0.33.0`.

```bash
set -euo pipefail
: "${SOURCE_REPO:?Set SOURCE_REPO to the vLLM-Omni clone}"
: "${MODEL_ROOT:?Set MODEL_ROOT to the checkpoint root}"
: "${CARD:?Set CARD to the idle physical device number}"

runner=$(realpath round2-repro-component.py)
vae_hashes=$(realpath round2-actual-video-vae.sha256)
MODEL_ROOT=$(realpath "$MODEL_ROOT")
(cd "$MODEL_ROOT/Ref2VA/video_vae" && sha256sum --check "$vae_hashes")
run_dir=$(mktemp -d)
image=quay.io/ascend/vllm-omni@sha256:90697565a70b2d528e1cc869f7a5448f83f3e243254b961cb2a9c1de2772eb8a
expected_image=sha256:137f646fb163da421d90b206d7927faf27a9abe16ffb7791605e7efac7816f1a
docker image inspect "$image" >/dev/null 2>&1 || docker pull "$image"
[[ $(docker image inspect "$image" --format '{{.Id}}') == "$expected_image" ]]

git -C "$SOURCE_REPO" worktree add --detach "$run_dir/baseline" b7bbfbdb4f2b3c070d9632043ea6cd2b1c601270
git -C "$SOURCE_REPO" worktree add --detach "$run_dir/candidate" 8ed427cf3702c2355f084f06f6fd3e1769c930f2

for spec in probe-pr:candidate base-A:baseline pr-B:candidate pr-C:candidate base-D:baseline; do
    block=${spec%:*}
    arm=${spec#*:}
    npu-smi info > "$run_dir/$block-before.log"
    grep -Fq "No running processes found in NPU $CARD " "$run_dir/$block-before.log"
    docker run --pull never --rm --network none --shm-size 8g --workdir /tmp \
        --device "/dev/davinci$CARD" --device /dev/davinci_manager \
        --device /dev/hisi_hdc --device /dev/ummu --device /dev/uburma \
        -v /usr/local/Ascend/driver:/usr/local/Ascend/driver:ro \
        -v /usr/local/dcmi:/usr/local/dcmi:ro \
        -v "$MODEL_ROOT:/model:ro" -v "$run_dir/$arm:/src:ro" \
        -v "$runner:/validation/round2-repro-component.py:ro" \
        --entrypoint /bin/bash "$image" -c '
            unset ASCEND_RT_VISIBLE_DEVICES ASCEND_VISIBLE_DEVICES
            export PYTHONPATH=/src PYTHONDONTWRITEBYTECODE=1 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
            export HF_HOME=/tmp/h3-test-hf HCCL_SOCKET_IFNAME=lo GLOO_SOCKET_IFNAME=lo
            export PYTORCH_NPU_ALLOC_CONF=expandable_segments:True OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
            export LD_LIBRARY_PATH=/usr/local/Ascend/driver/lib64/driver:/usr/local/Ascend/driver/lib64/common:/usr/local/Ascend/driver/lib64:/usr/local/dcmi:${LD_LIBRARY_PATH:-}
            exec python /validation/round2-repro-component.py "$1" "$2"
        ' _ "$arm" "$block" > "$run_dir/$block.log" 2>&1
    npu-smi info > "$run_dir/$block-after.log"
done

printf 'Logs in %s\n' "$run_dir"
git -C "$SOURCE_REPO" worktree remove "$run_dir/baseline"
git -C "$SOURCE_REPO" worktree remove "$run_dir/candidate"
```

`probe-pr` wraps `torch_npu.npu_group_norm_silu` and observed 5,600 calls. The timed blocks run in ABBA order (`base-A`, `pr-B`, `pr-C`, `base-D`), with one warmup and three measured calls per block. Timed calls use neither the wrapper nor an active profiler. The peak allocator counters reset immediately before each call and are read after final device synchronization. Output transfer and hashing happen after timing. The six timed calls per arm averaged 24,150.70 ms on baseline and 23,747.66 ms on candidate (1.67% lower).

The published driver is extracted from the shared benchmark. It retains the timed branch, synthetic input, probe, torch settings and synchronization. It removes the unrelated PR paths and replaces the shared runner's checkout exports with Git worktrees, its local runner-directory mount with a read-only script mount, and its final `.npy` save with the same per-call output hashes already used in the receipts. It emits repo-relative imported paths and adds the checkpoint code SHA-256 outside the timed window. The receipts are from the original shared benchmark, and this standalone extraction has only been checked for Python and shell syntax.
