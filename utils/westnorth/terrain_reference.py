#!/usr/bin/env python3
# Westnorth: builds the reference pack of the terrain rework (D114): for every terrain of
# gen_terrain.TERRAINS, an image of the UPSTREAM art laid out the way the game shows it (hex
# lattice, 2x so a hex is 144 px = the crop of the 1024 texture that one hex shows).
#
#   terrain_reference.py OUT_DIR [--only id,id]
#
# Writes ref_<id>.jpg (a 6x4 hex lattice of the upstream bases, variants drawn by hash) and
# ref_<id>_variantes.jpg (every base variant side by side, in its hex shape, 2x).
# These are what the Gemini must imitate in palette, contrast and fineness of detail.
import argparse
import hashlib
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
import gen_terrain  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BG = (58, 58, 64)
Z = 2   # 1x -> 2x, like gen_terrain.SCALE


def bases(tid):
    folder, base = gen_terrain.TERRAINS[tid]
    d = os.path.join(ROOT, "data/core/images/terrain", folder)
    out = []
    for fn in sorted(os.listdir(d)):
        if fn.endswith(".png"):
            p = gen_terrain.parse(fn[:-4], base)
            if p and not p[1]:
                out.append((p[0], Image.open(os.path.join(d, fn)).convert("RGBA")))
    return out


def up(im):
    return im.resize((im.width * Z, im.height * Z), Image.LANCZOS)


def lattice(tid, tiles, cols=6, rows=4):
    h = gen_terrain.HEX * Z
    step = 54 * Z
    w = (cols - 1) * step + h
    ht = rows * h + h // 2
    img = Image.new("RGBA", (w, ht), BG + (255,))
    for c in range(cols):
        for r in range(rows):
            k = int.from_bytes(hashlib.sha256(f"{tid}:{c}:{r}".encode()).digest()[:2], "big") % len(tiles)
            x = c * step
            y = r * h + (h // 2 if c % 2 else 0)
            t = up(tiles[k][1])
            img.alpha_composite(t, (x, y))
    return img.convert("RGB")


def variants(tiles):
    h = gen_terrain.HEX * Z
    img = Image.new("RGBA", (len(tiles) * (h + 8) + 8, h + 16), BG + (255,))
    for i, (_, t) in enumerate(tiles):
        img.alpha_composite(up(t), (8 + i * (h + 8), 8))
    return img.convert("RGB")


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--only", default="")
    args = ap.parse_args(argv)
    only = set(filter(None, args.only.split(",")))
    os.makedirs(args.out, exist_ok=True)
    n = 0
    for tid in gen_terrain.TERRAINS:
        if only and tid not in only:
            continue
        tiles = bases(tid)
        if not tiles:
            continue
        lattice(tid, tiles).save(os.path.join(args.out, f"ref_{tid}.jpg"), quality=95, subsampling=0)
        variants(tiles).save(os.path.join(args.out, f"ref_{tid}_variantes.jpg"), quality=95, subsampling=0)
        n += 1
    print(f"{n} terrains")
    return 0 if n else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
