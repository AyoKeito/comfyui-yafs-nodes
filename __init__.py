from .save_webp_fixed_filename import SaveWebPFixedFilename
from .custom_load_latent import CustomLoadLatent
from .custom_save_latent import CustomSaveLatent

NODE_CLASS_MAPPINGS = {
    "SaveWebPFixedFilename": SaveWebPFixedFilename,
    "CustomLoadLatent": CustomLoadLatent,
    "CustomSaveLatent": CustomSaveLatent,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SaveWebPFixedFilename": "Save WEBP (Fixed Filename)",
    "CustomLoadLatent": "Load Latent (Custom Path)",
    "CustomSaveLatent": "Save Latent (Custom Path)",
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
