#!/usr/bin/env python3
# Westnorth: checks the terrain art made by gen_terrain.py (D108, prompt-gemini-terreno.md).
#
#   validate_terrain.py                 the images in data/westnorth/override/images/terrain
#   validate_terrain.py --textures DIR  also the acceptance test (prompt, section 5) of the
#                                       terreno_<id>.png textures the Gemini delivered
#
# Images: every one that belongs to a terrain of gen_terrain.TERRAINS must have an upstream
# namesake (data/core/images/terrain/<dir>/<name>.png), be 72x72, and carry exactly the
# upstream alpha channel (so the hex shape, the transition masks and the 3888 px2 of the
# bases are the upstream's). Textures: 1024x1024 (or 2048), opaque, seamless on the four edges,
# stationary, low contrast, no #000000 / near-white pixels (snow excepted).
# Exit status 1 when an error is found.
import argparse
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
import gen_terrain  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def lstar(rgb):
    """CIE L* (0-100) of an sRGB uint8 array."""
    c = rgb.astype(np.float64) / 255.0
    lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    y = lin @ np.array([0.2126, 0.7152, 0.0722])
    f = np.where(y > 216 / 24389, np.cbrt(y), (24389 / 27 * y + 16) / 116)
    return 116 * f - 16


def check_images(errors, info):
    out = os.path.join(ROOT, "data/westnorth/override/images/terrain")
    up = os.path.join(ROOT, "data/core/images/terrain")
    bases = {}   # folder -> [(id, base)]
    for tid, (folder, base) in gen_terrain.TERRAINS.items():
        bases.setdefault(folder, []).append((tid, base))
    n = 0
    for folder in sorted(os.listdir(out)) if os.path.isdir(out) else []:
        if folder not in bases:
            continue   # e.g. village (D68): not made by this tool
        for fn in sorted(os.listdir(os.path.join(out, folder))):
            if not fn.endswith(".png"):
                continue
            rel = f"{folder}/{fn}"
            if not any(gen_terrain.parse(fn[:-4], b) for _, b in bases[folder]):
                errors.append(f"{rel}: not an image of any terrain of gen_terrain.TERRAINS")
                continue
            ref = os.path.join(up, folder, fn)
            if not os.path.exists(ref):
                errors.append(f"{rel}: no upstream namesake")
                continue
            new = Image.open(os.path.join(out, folder, fn)).convert("RGBA")
            old = Image.open(ref).convert("RGBA")
            if new.size != (gen_terrain.HEX, gen_terrain.HEX):
                errors.append(f"{rel}: size {new.size}, want {gen_terrain.HEX}x{gen_terrain.HEX}")
                continue
            if new.size != old.size or np.any(np.asarray(new)[..., 3] != np.asarray(old)[..., 3]):
                errors.append(f"{rel}: alpha channel differs from the upstream's")
            n += 1
    info.append(f"{n} terrain images checked against the upstream alpha")


def check_texture(path, tid, errors, info):
    name = os.path.basename(path)
    im = Image.open(path)
    if im.size not in ((1024, 1024), (2048, 2048)):
        errors.append(f"{name}: size {im.size}, want 1024x1024 or 2048x2048")
        return
    if im.mode != "RGB":
        errors.append(f"{name}: mode {im.mode}, want an opaque RGB PNG (no alpha)")
        return
    a = np.asarray(im)
    snow = tid.startswith("snow") or tid == "hills_snow"
    relief = tid.startswith("hills") or tid == "sand_desert"
    # seam: first vs last column/row against neighbouring columns/rows
    f = a.astype(np.float64)
    for axis, label in ((1, "column"), (0, "row")):
        first, last = np.take(f, 0, axis), np.take(f, -1, axis)
        seam = np.abs(first - last).mean()
        inner = np.abs(np.take(f, 1, axis) - first).mean()
        if seam >= 6 or seam >= 2 * max(inner, 1.0):
            errors.append(f"{name}: seam between first and last {label} = {seam:.1f}/255 "
                          f"(neighbouring {label}s differ {inner:.1f})")
    # stationarity: mean colour of the four quadrants within 6%
    h = a.shape[0] // 2
    means = np.array([a[:h, :h].mean(axis=(0, 1)), a[:h, h:].mean(axis=(0, 1)),
                      a[h:, :h].mean(axis=(0, 1)), a[h:, h:].mean(axis=(0, 1))])
    spread = (means.max(axis=0) - means.min(axis=0)) / 255 * 100
    if spread.max() >= 6:
        errors.append(f"{name}: quadrant mean colours differ {spread.max():.1f}% (limit 6%)")
    # contrast
    lum = lstar(a)
    std = float(lum.std())
    p1, p99 = np.percentile(lum, [1, 99])
    std_max = 12 if relief else 8
    range_max = 12 if snow else 18
    if std > std_max:
        errors.append(f"{name}: L* std {std:.2f} (limit {std_max})")
    if p99 - p1 > range_max and not relief:
        errors.append(f"{name}: L* p1-p99 range {p99 - p1:.1f} (limit {range_max})")
    # extreme pixels
    if np.any(np.all(a == 0, axis=-1)):
        errors.append(f"{name}: has pure black (#000000) pixels")
    if not snow and np.any(a.min(axis=-1) > 0xF2):
        errors.append(f"{name}: has near-white pixels above #F2F2F2")
    info.append(f"{name}: L* std {std:.2f}, range {p99 - p1:.1f}")


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--textures")
    args = ap.parse_args(argv)
    errors, info = [], []
    check_images(errors, info)
    if args.textures:
        for fn in sorted(os.listdir(args.textures)):
            if fn.startswith("terreno_") and fn.endswith(".png") and "_teste" not in fn \
                    and not fn.endswith("_2048.png"):
                check_texture(os.path.join(args.textures, fn), fn[len("terreno_"):-4], errors, info)
    for line in info:
        print("info:", line)
    for e in errors:
        print("ERROR:", e)
    print(f"validate_terrain: {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
