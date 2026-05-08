#!/usr/bin/env python3
"""
Simple AI image background remover CLI using the `rembg` package.
Saves output as PNG with alpha channel.
"""
import argparse
from pathlib import Path
from rembg import remove
from PIL import Image
import io

SUPPORTED = {'.jpg', '.jpeg', '.png', '.webp', '.bmp', '.tiff'}


def process_file(in_path: Path, out_path: Path):
    with open(in_path, 'rb') as f:
        input_bytes = f.read()
    output_bytes = remove(input_bytes)
    img = Image.open(io.BytesIO(output_bytes)).convert('RGBA')
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, 'PNG')


def collect_inputs(inputs):
    paths = []
    for p in inputs:
        p = Path(p)
        if not p.exists():
            continue
        if p.is_dir():
            for f in sorted(p.iterdir()):
                if f.suffix.lower() in SUPPORTED:
                    paths.append(f)
        else:
            if p.suffix.lower() in SUPPORTED:
                paths.append(p)
    return paths


def main():
    parser = argparse.ArgumentParser(description='Remove background from images (outputs PNG with alpha).')
    parser.add_argument('inputs', nargs='+', help='Input file(s) or folder(s)')
    parser.add_argument('-o', '--outdir', default='out', help='Output directory (default: ./out)')
    parser.add_argument('--overwrite', action='store_true', help='Overwrite existing outputs')
    args = parser.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    files = collect_inputs(args.inputs)
    if not files:
        print('No supported input files found.')
        return

    for f in files:
        out_path = outdir / (f.stem + '.png')
        if out_path.exists() and not args.overwrite:
            print(f'Skipping (exists): {out_path}')
            continue
        try:
            print(f'Processing: {f} -> {out_path}')
            process_file(f, out_path)
        except Exception as e:
            print(f'Error processing {f}: {e}')

    print('Done.')


if __name__ == '__main__':
    main()
