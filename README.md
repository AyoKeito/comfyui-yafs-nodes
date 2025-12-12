# ComfyUI YAFS Nodes

A unified ComfyUI custom node package providing image and latent I/O utilities with advanced filename control and path handling.

## Overview

This package combines functionality from two separate repositories:
- Image saving in WEBP format with custom filenames
- Latent representation save/load with custom paths

All nodes feature robust error handling, metadata preservation, and cross-platform compatibility.

## Features

### Image Nodes
- **WEBP Format**: Save images in modern WEBP format with configurable quality settings
- **Fixed Filenames**: Use custom filenames instead of auto-generated ones
- **Batch Support**: Automatically numbers batch images (e.g., `output_000.webp`, `output_001.webp`)
- **Lossless Option**: Choose between lossy compression (configurable quality) or lossless
- **Dynamic Subfolders**: Organize outputs with subfolders supporting time-based tokens
- **Metadata Control**: Toggle workflow and prompt metadata preservation in WEBP EXIF
- **Filepath Output**: Returns saved filepaths for use in downstream nodes

### Latent Nodes
- **Custom Path Support**: Save and load latent representations to/from custom directories
- **Secure Path Handling**: Built-in path traversal protection and validation
- **Metadata Preservation**: Saves ComfyUI workflow and prompt data with latents
- **Cross-Platform**: Normalized path handling for Windows/Linux/Mac
- **Smart Caching**: File change detection for efficient workflow updates
- **Error Recovery**: Handles permission errors with fallback naming

## Installation

### Via ComfyUI Manager (Recommended)

1. Install [ComfyUI Manager](https://github.com/ltdrdata/ComfyUI-Manager)
2. Search for "comfyui-yafs-nodes" in the Manager
3. Click Install

### Manual Installation

1. Navigate to your ComfyUI custom nodes directory:
   ```bash
   cd ComfyUI/custom_nodes/
   ```

2. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/comfyui-yafs-nodes.git
   ```

3. Restart ComfyUI

## Nodes

### Save WEBP (Fixed Filename)

**Category**: `image`

Save images in WEBP format with fixed custom filenames.

#### Inputs

**Required:**
- `images` - Image tensor batch to save
- `filename` - Fixed filename for saved images (without extension)

**Optional:**
- `quality` (1-100, default: 90) - WEBP compression quality. Higher values = better quality but larger files
- `lossless` (boolean, default: false) - Enable lossless compression (ignores quality setting when enabled)
- `subfolder` (string, default: "") - Subfolder within output directory. Supports time tokens like `[time(%Y-%m-%d)]`
- `save_metadata` (boolean, default: true) - Save ComfyUI workflow and prompt metadata to WEBP EXIF data

#### Outputs
- `filepath` - List of full file paths to saved images

#### Examples

**Basic Usage:**
- Connect image output to `images` input
- Set `filename` to "my_image"
- Result: `my_image.webp` saved in ComfyUI output directory

**Batch Images:**
- Process 5 images with `filename` set to "render"
- Result: `render_000.webp`, `render_001.webp`, ... `render_004.webp`

**Dynamic Subfolder:**
- Set `subfolder` to `[time(%Y-%m-%d)]/renders`
- Result: Images saved to `output/2025-10-21/renders/`

**Time Token Format:**

The `subfolder` parameter supports strftime format codes within `[time()]` tokens:
- `[time(%Y-%m-%d)]` → `2025-10-21`
- `[time(%Y/%m/%d)]` → `2025/10/21`
- `[time(%H-%M-%S)]` → `14-30-45`
- `[time(%Y%m%d_%H%M%S)]` → `20251021_143045`

See [Python strftime reference](https://docs.python.org/3/library/time.html#time.strftime) for all format codes.

---

### Save Latent (Custom Path)

**Category**: `yafs/latent`

Save latent representations to custom file paths with metadata.

#### Inputs

**Required:**
- `samples` - Latent representation to save
- `file_path` - Path to save the latent file (e.g., `input/temp.latent`)
  - Supports relative paths (resolved from ComfyUI root)
  - Supports absolute paths (must be within ComfyUI directory)

**Hidden:**
- `prompt` - ComfyUI prompt data
- `extra_pnginfo` - Workflow metadata

#### Features
- Saves in safetensors format for fast loading
- Automatic directory creation
- Permission error recovery with alternative filenames
- Path traversal attack prevention
- Metadata embedding (workflow + prompt)

---

### Load Latent (Custom Path)

**Category**: `yafs/latent`

Load latent representations from custom file paths.

#### Inputs

**Required:**
- `file_path` - Path to the latent file to load (e.g., `input/temp.latent`)

#### Outputs
- `LATENT` - Loaded latent representation

#### Features
- File existence validation
- Safetensors format verification
- Backward compatibility with legacy latent formats
- Chunked file hashing for change detection
- Secure path resolution

## Technical Details

### Image Node - Metadata Storage

When `save_metadata` is enabled, the node preserves ComfyUI workflow metadata in WEBP EXIF fields:
- **EXIF 0x010f**: ComfyUI prompt data (prefixed with "Prompt:")
- **EXIF 0x010e**: Workflow metadata (prefixed with "Workflow:")

### Latent Nodes - Path Security

Both latent nodes include security measures:
- Path traversal prevention (blocks `..` in paths)
- ComfyUI root validation (ensures paths stay within ComfyUI directory)
- Cross-platform normalization with `os.path.normpath()`

### Latent Nodes - File Format

Latent files are saved in safetensors format with:
- `latent_tensor` - The actual latent data
- `latent_format_version_0` - Version marker for compatibility
- Embedded metadata (prompt + workflow JSON)

## Dependencies

- ComfyUI (provides `folder_paths` module)
- Pillow (PIL) - Image processing (for WEBP node)
- NumPy - Tensor conversion (for WEBP node)
- safetensors - Latent file format (for latent nodes)
- PyTorch - Tensor operations (for latent nodes)

All dependencies are included in standard ComfyUI installations.

## License

[Your chosen license - e.g., MIT, GPL-3.0, etc.]

## Credits

This package merges functionality from:
- [yafs-just-save](https://github.com/AyoKeito/yafs-just-save) - WEBP saving with custom filenames
- [yafs-comfy-latent-nodes](https://github.com/AyoKeito/yafs-comfy-latent-nodes) - Latent I/O with custom paths

Original inspirations:
- WEBP implementation inspired by [WAS Node Suite](https://github.com/WASasquatch/was-node-suite-comfyui)
- Custom filename functionality inspired by [comfyui-save-file-extended](https://github.com/bytes2pro/comfyui-save-file-extended)

## Support

If you encounter issues or have suggestions, please open an issue on GitHub.
