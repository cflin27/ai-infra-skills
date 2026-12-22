"""Run from a pinned vllm-omni checkout on one Ascend device with the MiniMax-H3 root mounted at /model."""
import hashlib
import json
import sys
import time
from importlib.metadata import version
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import torch
import torch_npu

from vllm_omni.diffusion.data import OmniDiffusionConfig
from vllm_omni.diffusion.models.minimax_h3 import pipeline_minimax_h3 as module
from vllm_omni.diffusion.models.minimax_h3.vae import MiniMaxH3AudioVAE, MiniMaxH3VideoVAE
from vllm_omni.model_executor.models.minimax_h3.conditioning import MiniMaxH3EncoderMediaInput

modality, arm = sys.argv[1:]
assert modality in ('video', 'audio')
assert torch.npu.device_count() == 1
torch.npu.set_device(0)
device = torch.device('npu:0')
pipe = object.__new__(module.MiniMaxH3Pipeline)
torch.nn.Module.__init__(pipe)
pipe.od_config = OmniDiffusionConfig(diffusion_offload_config=None, enable_layerwise_offload=True)
pipe._model_cpu_offload_modules = []
options = dict(device=device, load_device=torch.device('cpu'), trust_remote_code=True)
rng = np.random.default_rng(3101)
if modality == 'video':
    vae = MiniMaxH3VideoVAE('/model/Ref2VA/video_vae', **options).eval()
    pipe.video_vae = vae
    pipe.audio_vae = None
    frames = torch.from_numpy(rng.integers(0, 256, (33, 256, 448, 3), dtype=np.uint8))
    inputs = dict(videos=(frames,), video_audios=(None,))
    method = 'encode_video'
    decoder_names = ('decoder', 'post_quant_conv')
else:
    vae = MiniMaxH3AudioVAE('/model/Ref2VA/audio_vae', **options).eval()
    pipe.audio_vae = vae
    pipe.video_vae = SimpleNamespace(is_distributed_enabled=lambda: False)
    wave = torch.from_numpy(rng.uniform(-0.1, 0.1, (2, 128000)).astype(np.float32))
    inputs = dict(audios=((wave, 32000),))
    method = 'encode_waveform'
    decoder_names = ('decoder', 'dec_in_proj', 'logs_proj')
media = MiniMaxH3EncoderMediaInput(task='ref2va', height=480, width=832, num_frames=124, latent_t=37, audio_t=207, **inputs)
assert pipe._uses_manual_component_offload(vae)
original = getattr(vae, method)
placement = []


def observe(*args, **kwargs):
    weights = [p for name in decoder_names if isinstance(part := getattr(vae.model, name, None), torch.nn.Module)
               for p in part.parameters()]
    total = sum(p.numel() * p.element_size() for p in weights)
    active = sum(p.numel() * p.element_size() for p in weights if p.device == device)
    placement.append(dict(decoder_bytes=total, decoder_on_device=active))
    assert total > 0 and active == (total if arm == 'base' else 0), placement
    return original(*args, **kwargs)


def run():
    result = pipe._encode_local_media(media)
    return result.visual_condition if modality == 'video' else result.audio_condition


samples = []
with torch.inference_mode():
    setattr(vae, method, observe)
    run()
    setattr(vae, method, original)
    assert len(placement) == 1
    for _ in range(4):
        torch.npu.synchronize()
        before = torch.npu.memory_allocated()
        torch.npu.reset_peak_memory_stats()
        start = time.perf_counter()
        rows = run()
        torch.npu.synchronize()
        elapsed = (time.perf_counter() - start) * 1000
        peak = torch.npu.max_memory_allocated()
        array = rows.detach().cpu().contiguous().view(torch.uint8).numpy()
        assert torch.isfinite(rows).all()
        samples.append(dict(ms=elapsed, start_bytes=before, peak_bytes=peak, shape=list(rows.shape),
                            dtype=str(rows.dtype), sha256=hashlib.sha256(array.tobytes()).hexdigest()))
        del rows
report = dict(modality=modality, arm=arm, device=torch.npu.get_device_name(0), torch=torch.__version__,
              torch_npu=torch_npu.__version__, vllm=version('vllm'), transformers=version('transformers'),
              numpy=np.__version__, placement=placement, warmup=samples[0], measurements=samples[1:])
Path('measurements.json').write_text(json.dumps(report, indent=2) + '\n')
print(report, flush=True)
