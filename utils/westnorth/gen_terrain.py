#!/usr/bin/env python3
# Westnorth: terrain art = Gemini texture + upstream geometry (D108, prompt-gemini-terreno.md).
#
# The Gemini delivers one seamless 1024x1024 texture per terrain (no hex, no border, no
# shadow). The hex shapes and the ~40 transition masks per terrain stay the upstream's: for
# every upstream image of a terrain this tool writes an image with the SAME NAME and the
# SAME ALPHA CHANNEL, whose RGB is a window of the texture. Nothing in terrain-graphics
# changes, and deleting a file from the override folder brings the upstream art back (D68).
#
#   gen_terrain.py TEXTURES_DIR [--repo-root DIR] [--only id,id] [--dry-run]
#
# TEXTURES_DIR holds terreno_<id>.png (1024x1024, opaque, seamless). Only the ids whose file
# is there are generated. Output: data/westnorth/override/images/terrain/<dir>/<name>.png.
#
# Which upstream files belong to a terrain: <base><N>[-<transition>] where N is the variant
# number (none = 1) and <transition> is [abrupt|medium|long-]<n|ne|se|s|sw|nw>[-...]. So
# "dirt" does not take "dirt-dark" or "road-icy"; "*-symbol", "*-tile", "snow-to-water-*"
# (water, phase 3) and the like are left alone.
#
# Window rule: a base variant N takes a window at a position fixed by hash(id, N). Every
# transition of a terrain takes the window of variant 1, so the strip that bleeds into the
# neighbour hex continues the most common variant there.
import argparse
import hashlib
import os
import re
import sys

import numpy as np
from PIL import Image

HEX = 72
SCALE = 2   # a hex shows a 144x144 crop of the 1024 texture (prompt, section 4, rule 4)

# id -> (folder under data/core/images/terrain, base name)
TERRAINS = {
    "grass_green": ("grass", "green"),
    "grass_semidry": ("grass", "semi-dry"),
    "grass_dry": ("grass", "dry"),
    "grass_leaf_litter": ("grass", "leaf-litter"),
    "dirt": ("flat", "dirt"),
    "dirt_dark": ("flat", "dirt-dark"),
    "road_stone": ("flat", "road"),
    "road_clean": ("flat", "road-clean"),
    "stone_path": ("flat", "stone-path"),
    "sand_desert": ("sand", "desert"),
    "sand_beach": ("sand", "beach"),
    "snow": ("frozen", "snow"),
    "ice": ("frozen", "ice"),
    "mud": ("swamp", "mud"),
    "cave_floor": ("cave", "floor"),
    "cave_earthy": ("cave", "earthy-floor"),
    "cave_flagstones": ("cave", "flagstones-dark"),
    "hills_regular": ("hills", "regular"),
    "hills_dry": ("hills", "dry"),
    "hills_snow": ("hills", "snow"),
    "hills_desert": ("hills", "desert"),
}

DIRS = r"(?:n|ne|se|s|sw|nw)"
TRANSITION = rf"(?:-(?:abrupt-|medium-|long-)?{DIRS}(?:-{DIRS})*)"


def name_re(base):
    return re.compile(rf"^{re.escape(base)}(\d*)({TRANSITION})?$")


def parse(stem, base):
    """(variant, is_transition) when `stem` is an image of `base`, else None."""
    m = name_re(base).match(stem)
    if not m:
        return None
    return int(m.group(1) or 1), bool(m.group(2))


def window_pos(terrain_id, variant, size):
    h = hashlib.sha256(f"{terrain_id}:{variant}".encode()).digest()
    return int.from_bytes(h[:4], "big") % size, int.from_bytes(h[4:8], "big") % size, h[8] & 1


def reduced(texture):
    """Texture reduced by SCALE with a box filter (area average)."""
    a = np.asarray(texture.convert("RGB"), dtype=np.float32)
    h, w, _ = a.shape
    a = a[: h - h % SCALE, : w - w % SCALE]
    a = a.reshape(h // SCALE, SCALE, w // SCALE, SCALE, 3).mean(axis=(1, 3))
    return np.clip(a + 0.5, 0, 255).astype(np.uint8)


def cut(small, terrain_id, variant):
    """A HEX x HEX window of the (wrapping) reduced texture."""
    size = small.shape[0]
    ox, oy, flip = window_pos(terrain_id, variant, size)
    ys = (np.arange(HEX) + oy) % size
    xs = (np.arange(HEX) + ox) % size
    win = small[np.ix_(ys, xs)]
    return win[:, ::-1] if flip else win


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("textures")
    ap.add_argument("--repo-root", default=os.path.join(os.path.dirname(__file__), "..", ".."))
    ap.add_argument("--only", default="")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)
    root = os.path.abspath(args.repo_root)
    up = os.path.join(root, "data/core/images/terrain")
    out = os.path.join(root, "data/westnorth/override/images/terrain")
    only = set(filter(None, args.only.split(",")))
    total = 0
    for tid, (folder, base) in TERRAINS.items():
        tex_path = os.path.join(args.textures, f"terreno_{tid}.png")
        if (only and tid not in only) or not os.path.exists(tex_path):
            continue
        small = reduced(Image.open(tex_path))
        base_window = cut(small, tid, 1)
        n_base = n_trans = 0
        for fn in sorted(os.listdir(os.path.join(up, folder))):
            if not fn.endswith(".png"):
                continue
            p = parse(fn[:-4], base)
            if not p:
                continue
            variant, trans = p
            src = Image.open(os.path.join(up, folder, fn)).convert("RGBA")
            if src.size != (HEX, HEX):
                print(f"skip {folder}/{fn}: {src.size} is not {HEX}x{HEX}")
                continue
            rgb = base_window if trans else cut(small, tid, variant)
            img = np.dstack([rgb, np.asarray(src)[..., 3]])
            if not args.dry_run:
                os.makedirs(os.path.join(out, folder), exist_ok=True)
                Image.fromarray(img, "RGBA").save(os.path.join(out, folder, fn), optimize=True)
            n_trans += trans
            n_base += not trans
        print(f"{tid:18} {folder}/{base}: {n_base} bases, {n_trans} transitions")
        total += n_base + n_trans
    print(f"{total} images" + (" (dry run)" if args.dry_run else ""))
    return 0 if total else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
