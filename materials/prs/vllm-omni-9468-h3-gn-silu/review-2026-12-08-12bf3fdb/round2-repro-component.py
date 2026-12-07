"""Reproduce the single-NPU #9468 video VAE component measurement."""

import argparse
import hashlib
import inspect
import json
import time
from pathlib import Path

import numpy as np
import torch
import torch_npu

from vllm_omni.diffusion.models.minimax_h3 import vae as vae_module


def record(**data):
    print(json.dumps(data), flush=True)


def identify(module):
    source = Path(inspect.getfile(module)).resolve()
    source_relative = source.relative_to("/src")
    record(path=str(source_relative), sha256=hashlib.sha256(source.read_bytes()).hexdigest())


def measure(video_vae_dir, arm, block):
    torch.set_num_threads(1)
    assert torch.npu.device_count() == 1
    torch.npu.set_device(0)
    device = torch.device("npu:0")
    candidate = arm == "candidate"
    probe = block.startswith("probe-")
    hits = None

    record(pr=9468, arm=arm, block=block, device=torch.npu.get_device_name(0),
           torch=torch.__version__, torch_npu=torch_npu.__version__)
    identify(vae_module)
    if candidate:
        from vllm_omni.diffusion.models.minimax_h3.ops.vae import group_norm_silu as operation

        identify(operation)

    if probe and candidate:
        original = torch_npu.npu_group_norm_silu

        def observed(*args, **kwargs):
            nonlocal hits
            if hits is not None:
                hits += 1
            return original(*args, **kwargs)

        torch_npu.npu_group_norm_silu = observed

    with torch.inference_mode():
        vae = vae_module.MiniMaxH3VideoVAE(
            str(video_vae_dir), device=device, load_device=torch.device("cpu"), trust_remote_code=True,
        ).eval()
        checkpoint_source = Path(inspect.getfile(type(vae.model)))
        record(checkpoint_source=checkpoint_source.name,
               checkpoint_source_sha256=hashlib.sha256(checkpoint_source.read_bytes()).hexdigest())
        rng = np.random.default_rng(9468)
        frames = rng.integers(0, 256, (124, 768, 1344, 3), dtype=np.uint8)
        vae.encoder_component.load_to_device()

        def encode():
            return vae.encode_video(frames)[0]

        try:
            for index in range(1 if probe else 4):
                hits = 0 if probe else None
                torch.npu.synchronize()
                allocated_before = torch.npu.memory_allocated()
                torch.npu.reset_peak_memory_stats()
                start = time.perf_counter()
                rows = encode()
                torch.npu.synchronize()
                elapsed = (time.perf_counter() - start) * 1000
                allocated = torch.npu.max_memory_allocated()
                reserved = torch.npu.max_memory_reserved()
                array = rows.detach().cpu().contiguous().numpy()
                assert np.isfinite(array).all()
                if probe and candidate:
                    assert hits > 0
                kind = "probe" if probe else "warmup" if index == 0 else "measured"
                record(sample=index, kind=kind, wall_ms=elapsed, hits=hits,
                       allocated_before=allocated_before, peak_allocated=allocated,
                       peak_reserved=reserved, shape=array.shape,
                       sha256=hashlib.sha256(array.tobytes()).hexdigest())
        finally:
            vae.encoder_component.offload_to_cpu()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arm", choices=("baseline", "candidate"))
    parser.add_argument("block")
    parser.add_argument("--video-vae-dir", type=Path, default=Path("/model/Ref2VA/video_vae"))
    args = parser.parse_args()
    measure(args.video_vae_dir, args.arm, args.block)


if __name__ == "__main__":
    main()
