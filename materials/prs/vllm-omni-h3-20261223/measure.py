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

    def image():
        model.encoder_component.load_to_device()
        try:
            return torch.cat([model.encode_image(im) for im in images])
        finally:
            model.encoder_component.offload_to_cpu()

    def video():
        return model.encode_video(frames)[0]

    def bench(fn):
        for index in range(4):
            torch.npu.synchronize()
            torch.npu.reset_peak_memory_stats()
            start = time.perf_counter()
            y = fn()
            torch.npu.synchronize()
            ms = (time.perf_counter() - start) * 1000
            a, r = torch.npu.max_memory_allocated(), torch.npu.max_memory_reserved()
            out = y.detach().cpu().contiguous().numpy()
            assert np.isfinite(out).all()
            record(
                scope=fn.__name__,
                index=index,
                ms=ms,
                allocated=a,
                reserved=r,
                sha=hashlib.sha256(out.tobytes()).hexdigest(),
            )
            del y, out
        count = 0
        import torch.nn.functional as F

        if src.startswith("9467"):
            from vllm_omni.diffusion.models.minimax_h3.ops.vae import (
                npu_image_conv as mod,
            )

            name = "_eligible"
        elif src.startswith("9468"):
            fn_impl = model.model.encoder.forward.__func__.__globals__["norm_silu"]
            mod = fn_impl.__closure__[fn_impl.__code__.co_freevars.index("fused")]
            name = "cell_contents"
        else:
            mod, name = F, "pad"
        orig = getattr(mod, name)

        def observe(*args, **kwargs):
            nonlocal count
            result = orig(*args, **kwargs)
            if name == "pad":
                pad = kwargs.get("pad", args[1] if len(args) > 1 else ())
                if len(pad) == 6 and not any(pad):
                    count += 1
            elif name != "_eligible" or result:
                count += 1
            return result

        setattr(mod, name, observe)
        fn()
        torch.npu.synchronize()
        setattr(mod, name, orig)
        record(probe=fn.__name__, name=name, count=count)

    if mode in ("images", "both"):
        rng = np.random.default_rng(9467)
        images = [Image.fromarray(rng.integers(0, 256, (256, 448, 3), dtype=np.uint8)) for _ in range(6)]
        bench(image)
    if mode in ("video", "both"):
        model.encoder_component.load_to_device()
        frames = np.random.default_rng(9468).integers(0, 256, (124, 768, 1344, 3), dtype=np.uint8)
        bench(video)
        model.encoder_component.offload_to_cpu()
