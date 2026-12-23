import hashlib
import inspect
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch_npu
from PIL import Image
from vllm_omni.diffusion.models.minimax_h3 import vae

mode, src = sys.argv[1:]
root = Path("/work") / src
assert Path(vae.__file__).resolve().is_relative_to(root)
torch.npu.set_device(0)
torch.set_num_threads(1)
device = torch.device("npu:0")


def record(**fields):
    with open("/out/results.jsonl", "a") as f:
        print(json.dumps(dict(src=src, **fields)), file=f)
    print(fields, flush=True)


with torch.inference_mode():
    model = vae.MiniMaxH3VideoVAE(
        "/model/Ref2VA/video_vae", device=device, load_device=torch.device("cpu"), trust_remote_code=True
    ).eval()
    record(
        vae=str(vae.__file__),
        checkpoint=inspect.getfile(type(model.model)),
        version=(root / "version").read_text(),
    )

    rng = np.random.default_rng(9467)
    images = [Image.fromarray(rng.integers(0, 256, (256, 448, 3), dtype=np.uint8)) for _ in range(6)]
    model.encoder_component.load_to_device()
    layers = [
        (m, m._omni_image_conv_forward, m.forward)
        for m in model.model.encoder.modules()
        if hasattr(m, "_omni_image_conv_forward")
    ]
    assert layers
    for index, enabled in enumerate([False, True, True, False] * 6):
        for layer, original, reduced in layers:
            layer.forward = reduced if enabled else original
        torch.npu.synchronize()
        torch.npu.reset_peak_memory_stats()
        start = time.perf_counter()
        y = torch.cat([model.encode_image(im) for im in images])
        torch.npu.synchronize()
        ms = (time.perf_counter() - start) * 1000
        a, r = torch.npu.max_memory_allocated(), torch.npu.max_memory_reserved()
        out = y.detach().cpu().contiguous().numpy()
        assert np.isfinite(out).all()
        record(
            scope="resident",
            enabled=enabled,
            index=index,
            warmup=index < 4,
            ms=ms,
            allocated=a,
            reserved=r,
            sha=hashlib.sha256(out.tobytes()).hexdigest(),
            layers=len(layers),
        )
        del y, out
    model.encoder_component.offload_to_cpu()
