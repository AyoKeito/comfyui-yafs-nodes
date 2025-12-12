import os
import json
import time
import re
import numpy as np
from PIL import Image
import folder_paths


def parse_tokens(text):
    """
    Parse time tokens in text like [time(%Y-%m-%d)].
    Supports strftime format codes.
    """
    def replace_time_token(match):
        format_code = match.group(1)
        return time.strftime(format_code, time.localtime(time.time()))

    # Replace [time(format)] tokens
    text = re.sub(r'\[time\((.*?)\)\]', replace_time_token, text)

    return text


class SaveWebPFixedFilename:
    """
    Save images in WEBP format with a fixed custom filename.
    Combines the WEBP support from was-ns with custom filename support from comfyui-save-file-extended.
    """

    def __init__(self):
        self.output_dir = folder_paths.get_output_directory()
        self.type = "output"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "images": ("IMAGE", {"tooltip": "Image tensor batch to save."}),
                "filename": ("STRING", {"default": "output", "tooltip": "Fixed filename for saved images (without extension). For batches, will append _000, _001, etc."}),
            },
            "optional": {
                "quality": ("INT", {"default": 90, "min": 1, "max": 100, "step": 1, "tooltip": "WEBP quality (1-100). Higher is better quality but larger file size."}),
                "lossless": ("BOOLEAN", {"default": False, "tooltip": "Enable lossless WEBP compression (ignores quality setting)."}),
                "subfolder": ("STRING", {"default": "", "tooltip": "Subfolder within the output directory to save images. Supports tokens like [time(%Y-%m-%d)]."}),
                "save_metadata": ("BOOLEAN", {"default": True, "tooltip": "Save ComfyUI workflow and prompt metadata to WEBP EXIF data."}),
            },
            "hidden": {
                "prompt": "PROMPT",
                "extra_pnginfo": "EXTRA_PNGINFO"
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("filepath",)
    OUTPUT_IS_LIST = (True,)
    FUNCTION = "save_webp"
    OUTPUT_NODE = True
    CATEGORY = "image"

    def save_webp(
        self,
        images,
        filename="output",
        quality=90,
        lossless=False,
        subfolder="",
        save_metadata=True,
        prompt=None,
        extra_pnginfo=None
    ):
        # Prepare output directory
        output_path = self.output_dir
        parsed_subfolder = ""
        if subfolder and subfolder.strip():
            # Parse tokens like [time(%Y-%m-%d)]
            parsed_subfolder = parse_tokens(subfolder.strip())
            output_path = os.path.join(output_path, parsed_subfolder)
            os.makedirs(output_path, exist_ok=True)

        results = []
        filepaths = []

        for batch_number, image in enumerate(images):
            # Convert tensor to PIL Image
            i = 255. * image.cpu().numpy()
            img = Image.fromarray(np.clip(i, 0, 255).astype(np.uint8))

            # Prepare EXIF metadata for WEBP
            exif_data = None
            if save_metadata:
                img_exif = img.getexif()
                if prompt is not None:
                    prompt_str = json.dumps(prompt)
                    img_exif[0x010f] = "Prompt:" + prompt_str

                if extra_pnginfo is not None:
                    workflow_metadata = ''
                    for x in extra_pnginfo:
                        workflow_metadata += json.dumps(extra_pnginfo[x])
                    img_exif[0x010e] = "Workflow:" + workflow_metadata

                exif_data = img_exif.tobytes()

            # Generate filename
            if len(images) > 1:
                file = f"{filename}_{batch_number:03d}.webp"
            else:
                file = f"{filename}.webp"

            # Save the image
            output_file = os.path.join(output_path, file)

            try:
                save_params = {
                    "format": "WEBP",
                    "quality": quality,
                    "lossless": lossless
                }
                if exif_data is not None:
                    save_params["exif"] = exif_data

                img.save(output_file, **save_params)

                print(f"Image saved to: {output_file}")
                filepaths.append(output_file)

                # Prepare result for UI preview
                results.append({
                    "filename": file,
                    "subfolder": parsed_subfolder,
                    "type": self.type
                })

            except Exception as e:
                print(f"Error saving file to {output_file}: {e}")
                raise

        return {
            "ui": {"images": results},
            "result": (filepaths,)
        }


# Node registration
NODE_CLASS_MAPPINGS = {
    "SaveWebPFixedFilename": SaveWebPFixedFilename
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SaveWebPFixedFilename": "Save WEBP (Fixed Filename)"
}
