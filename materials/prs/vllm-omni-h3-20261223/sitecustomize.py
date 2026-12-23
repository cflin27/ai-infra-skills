import builtins
import sys

original_import = builtins.__import__
module_name = "vllm_omni.diffusion.models.minimax_h3.vae_tile_balance"


def observe(*args, **kwargs):
    value = original_import(*args, **kwargs)
    module = sys.modules.get(module_name)
    if module is not None and hasattr(module, "_run_window") and not hasattr(module, "_observer"):
        module._observer = True
        original = module._run_window

        def window(*args, **kwargs):
            result = original(*args, **kwargs)
            print("BALANCE_WINDOW_OK", args[3], flush=True)
            return result

        module._run_window = window
        builtins.__import__ = original_import
    return value


builtins.__import__ = observe
