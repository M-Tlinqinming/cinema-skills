"""Build crisp storyboard contact boards and 3D-vs-AIGC before/after comparison sheets.

Usage:
  python make_storyboard_sheet.py --out keyframes/storyboard.jpg --cols 2 keyframes/kf_01.png keyframes/kf_02.png ...
  python make_storyboard_sheet.py --compare --out keyframes/compare_3d_vs_aigc.jpg refs_3d/ref_01.png keyframes/kf_01.png ...
"""
import argparse
import math
import pathlib
import sys
from PIL import Image


def build_grid(paths, out_path, cols=2, cell_w=960, cell_h=540, pad=4):
    rows = math.ceil(len(paths) / cols)
    board = Image.new("RGB", (cols * cell_w + (cols + 1) * pad, rows * cell_h + (rows + 1) * pad), (10, 10, 12))
    for i, p in enumerate(paths):
        im = Image.open(p).convert("RGB").resize((cell_w, cell_h), Image.Resampling.LANCZOS)
        x = (i % cols) * (cell_w + pad) + pad
        y = (i // cols) * (cell_h + pad) + pad
        board.paste(im, (x, y))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    board.save(out_path, quality=94)
    print(f"Wrote grid {out_path} ({cols}x{rows}, {len(paths)} images)")


def build_compare(paths, out_path, cell_w=640, cell_h=360, pad=4):
    if len(paths) % 2 != 0:
        raise SystemExit("--compare requires an even number of alternating (ref, redraw) image paths")
    pairs = [(paths[i], paths[i + 1]) for i in range(0, len(paths), 2)]
    rows = len(pairs)
    board = Image.new("RGB", (cell_w * 2 + pad * 3, cell_h * rows + pad * (rows + 1)), (8, 8, 10))
    for r, (p1, p2) in enumerate(pairs):
        im1 = Image.open(p1).convert("RGB").resize((cell_w, cell_h), Image.Resampling.LANCZOS)
        im2 = Image.open(p2).convert("RGB").resize((cell_w, cell_h), Image.Resampling.LANCZOS)
        y = r * (cell_h + pad) + pad
        board.paste(im1, (pad, y))
        board.paste(im2, (cell_w + pad * 2, y))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    board.save(out_path, quality=94)
    print(f"Wrote comparison {out_path} ({rows} pairs)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--cols", type=int, default=2)
    ap.add_argument("--compare", action="store_true")
    ap.add_argument("images", nargs="+")
    a = ap.parse_args()
    paths = [pathlib.Path(p) for p in a.images]
    out_path = pathlib.Path(a.out)
    if a.compare:
        build_compare(paths, out_path)
    else:
        build_grid(paths, out_path, cols=a.cols)


if __name__ == "__main__":
    sys.exit(main())
