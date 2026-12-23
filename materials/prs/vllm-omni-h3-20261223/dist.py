import hashlib
import inspect
import json
import os
import sys
import time
from datetime import timedelta
from pathlib import Path

import numpy as np
import torch
import torch.distributed as dist
import torch_npu
from vllm_omni.diffusion.models.minimax_h3 import vae

mode, src = sys.argv[1:]
assert Path(vae.__file__).resolve().is_relative_to(Path("/work") / src)
rank = int(os.environ["RANK"])
size = int(os.environ["WORLD_SIZE"])
torch.npu.set_device(rank)
torch.set_num_threads(1)
dist.init_process_group("hccl", timeout=timedelta(seconds=150))


def record(**fields):
    with open(f"/out/results-{rank}.jsonl", "a") as f:
        print(json.dumps(dict(src=src, rank=rank, **fields)), file=f)
    if rank == 0:
        print(fields, flush=True)


def install():
    global hits
    if src.startswith("10167"):
        from vllm_omni.diffusion.models.minimax_h3 import vae_tile_balance as lib

        owner, name = lib, "_run_window"
    elif src.startswith("11003"):
        owner, name = model, "_stream_encode_video_tiles"
    else:
        return
    original = getattr(owner, name)

    def observe(*args, **kwargs):
        global hits
        y = original(*args, **kwargs)
        hits += int(y is not None)
        return y

    setattr(owner, name, observe)


try:
    kwargs = {"encode_tile_balance_max_tasks": 56} if src.startswith("10167") else {}
    model = vae.MiniMaxH3VideoVAE(
        "/model/Ref2VA/video_vae",
        device=torch.device("npu", rank),
        load_device=torch.device("cpu"),
        encode_only=True,
        trust_remote_code=True,
        **kwargs,
    ).eval()
    model.set_parallel_size(size, process_group=dist.group.WORLD)
    model.model.processor.crop_mode = "top_left"
    model.encoder_component.load_to_device()
    print("ready", rank, flush=True)
    shape = (124, 768, 1344, 3) if mode == "dist" else (49, 256, 448, 3)
    frames = np.random.default_rng(123).integers(0, 256, shape, dtype=np.uint8)
    record(
        version=(Path("/work") / src / "version").read_text(),
        source=vae.__file__,
        checkpoint=inspect.getfile(type(model.model)),
        shape=shape,
    )
    install()
    order = [False, True, False, True, True, False] if src.startswith("11003") else [src != "base"] * 4
    for idx, enabled in enumerate(order):
        os.environ["VLLM_OMNI_H3_VAE_STREAM_TILE"] = str(int(enabled and src.startswith("11003")))
        hits = 0
        dist.barrier()
        torch.npu.synchronize()
        torch.npu.reset_peak_memory_stats()
        start = time.perf_counter()
        rows, latent = model.encode_video(frames)
        torch.npu.synchronize()
        ms = (time.perf_counter() - start) * 1000
        a, r = torch.npu.max_memory_allocated(), torch.npu.max_memory_reserved()
        arr = rows.cpu().contiguous().numpy()
        assert np.isfinite(arr).all()
        record(
            idx=idx,
            enabled=enabled,
            hits=hits,
            ms=ms,
            allocated=a,
            reserved=r,
            latent=latent,
            sha=hashlib.sha256(arr.tobytes()).hexdigest(),
        )
        if enabled:
            assert hits > 0
        del rows, arr
finally:
    dist.destroy_process_group()
