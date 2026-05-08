AI Image Background Remover

Quick CLI that uses the `rembg` library (U^2-Net-based) to remove image backgrounds and save PNGs with transparency.

Setup

1. Create and activate a Python virtual environment (recommended):

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# or cmd
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

Usage

```bash
# Process a single file
python remove_bg.py input.jpg -o out

# Process a folder (all supported images)
python remove_bg.py images_folder -o out

# Process multiple inputs
python remove_bg.py img1.jpg img2.png folder_with_images -o out --overwrite
```

Notes

- Outputs are PNGs with alpha channel.
- `rembg` downloads and uses U^2-Net models; the first run may take longer.
- If you need a web UI or batch optimizations, I can add a small Flask app or parallel processing.
