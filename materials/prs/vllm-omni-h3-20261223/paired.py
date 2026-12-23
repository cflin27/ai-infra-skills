import hashlib
import json
from pathlib import Path

import numpy as np
import torch
import torch_npu
from vllm_omni.diffusion.models.minimax_h3 import vae

assert Path(vae.__file__).resolve().is_relative_to("/work/11205")
torch.npu.set_device(0)
torch.set_num_threads(1)
with torch.inference_mode():
    model = vae.MiniMaxH3VideoVAE(
        "/model/Ref2VA/video_vae",
        device=torch.device("npu:0"),
        load_device=torch.device("cpu"),
        trust_remote_code=True,
    ).eval()
    model.encoder_component.load_to_device()
    inputs = np.random.default_rng(9468).integers(0, 256, (124, 768, 1344, 3), dtype=np.uint8)
    modules = [
        (m, m._omni_noop_spatial_pad, m._apply_padding)
        for m in model.model.encoder.modules()
        if hasattr(m, "_omni_noop_spatial_pad")
    ]
    print("pad modules", len(modules), flush=True)
    assert modules
    from time import perf_counter

    ref = None
    for i, enabled in enumerate([False, True] + [False, True, True, False] * 2):
        for m, orig, opt in modules:
            m._apply_padding = opt if enabled else orig
        torch.npu.synchronize()
        torch.npu.reset_peak_memory_stats()
        t = perf_counter()
        y = model.encode_video(inputs)[0]
        torch.npu.synchronize()
        ms = (perf_counter() - t) * 1000
        sha = hashlib.sha256(y.cpu().contiguous().numpy().tobytes()).hexdigest()
        if ref is None:
            ref = sha
        assert ref == sha
        data = dict(
            src="11205",
            index=max(0, i - 1),
            scope="on" if enabled else "off",
            ms=ms,
            sha=sha,
            allocated=torch.npu.max_memory_allocated(),
            reserved=torch.npu.max_memory_reserved(),
        )
        with open("results.jsonl", "a") as f:
            print(json.dumps(data), file=f)
        print(data, flush=True)
        del y
