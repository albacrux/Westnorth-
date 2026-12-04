#!/usr/bin/env python3
# Westnorth: checks the terrain art made by gen_terrain.py (D108, prompt-gemini-terreno.md).
#
#   validate_terrain.py                 the images in data/westnorth/override/images/terrain
#   validate_terrain.py --textures DIR  also the acceptance test (prompt, section 5) of the
#                                       terreno_<id>.png textures the Gemini delivered
#   validate_terrain.py --profile       prints the upstream profile of every terrain (the targets
#                                       of prompt-gemini-terreno-retrabalho.md, as a table)
#
# Images: every one that belongs to a terrain of gen_terrain.TERRAINS must have an upstream
# namesake (data/core/images/terrain/<dir>/<name>.png), be 72x72, and carry exactly the
# upstream alpha channel (so the hex shape, the transition masks and the 3888 px2 of the
# bases are the upstream's). Textures: 1024x1024 (or 2048), opaque, seamless on the four edges,
# stationary, no #000000 / near-white pixels (snow excepted), and **the same visual pattern as the
# upstream terrain** it replaces (D114): mean colour (CIELAB distance), brightness spread,
# saturation and fineness of detail are compared with the profile measured on the upstream base
# images of that terrain, so "keep the look" is a number, not an opinion.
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


def upstream_profile(tid):
    """Measures the upstream base images of terrain `tid` (opaque pixels of every variant)."""
    folder, base = gen_terrain.TERRAINS[tid]
    d = os.path.join(ROOT, "data/core/images/terrain", folder)
    px, grad = [], []
    for fn in sorted(os.listdir(d)):
        p = gen_terrain.parse(fn[:-4], base) if fn.endswith(".png") else None
        if not p or p[1]:
            continue
        a = np.asarray(Image.open(os.path.join(d, fn)).convert("RGBA"))
        opaque = a[..., 3] == 255
        px.append(a[opaque][:, :3])
        lum = lstar(a[..., :3])
        gy = np.abs(np.diff(lum, axis=0))[:, :-1]
        gx = np.abs(np.diff(lum, axis=1))[:-1, :]
        inner = opaque[:-1, :-1] & opaque[1:, 1:]
        grad.append((gx + gy)[inner].mean())
    if not px:
        return None
    pix = np.concatenate(px)
    lum = lstar(pix)
    hsv = np.asarray(Image.fromarray(pix.reshape(-1, 1, 3)).convert("HSV")).reshape(-1, 3)
    return {"mean": pix.mean(axis=0), "lstd": float(lum.std()), "lmean": float(lum.mean()),
            "sat": float(hsv[:, 1].mean() / 255 * 100), "grad": float(np.mean(grad))}


def rgb_to_lab(rgb):
    c = np.asarray(rgb, dtype=np.float64) / 255.0
    lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    xyz = lin @ np.array([[0.4124, 0.2126, 0.0193], [0.3576, 0.7152, 0.1192], [0.1805, 0.0722, 0.9505]])
    xyz = xyz / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 216 / 24389, np.cbrt(xyz), (24389 / 27 * xyz + 16) / 116)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])


def check_profile(name, tid, a, errors, info):
    """Same visual pattern as the upstream terrain: colour, spread, saturation, detail."""
    if tid not in gen_terrain.TERRAINS:
        errors.append(f"{name}: unknown terrain id {tid!r} (see gen_terrain.TERRAINS)")
        return
    ref = upstream_profile(tid)
    if not ref:
        return
    # what one hex shows: the texture reduced by gen_terrain.SCALE (fine detail that the box
    # filter averages away must not count towards the contrast)
    small = gen_terrain.reduced(Image.fromarray(a))
    sl = lstar(small)
    grad = float((np.abs(np.diff(sl, axis=0))[:, :-1] + np.abs(np.diff(sl, axis=1))[:-1, :]).mean())
    hsv = np.asarray(Image.fromarray(a).convert("HSV")).reshape(-1, 3)
    sat = float(hsv[:, 1].mean() / 255 * 100)
    de = float(np.linalg.norm(rgb_to_lab(a.reshape(-1, 3).mean(axis=0)) - rgb_to_lab(ref["mean"])))
    ratio = float(sl.std() / ref["lstd"])
    gratio = grad / ref["grad"]
    if de > 10:
        errors.append(f"{name}: mean colour is {de:.1f} CIELAB units from the upstream's "
                      f"(limit 10; yours {[int(x) for x in a.reshape(-1, 3).mean(axis=0)]}, "
                      f"upstream {[int(x) for x in ref['mean']]})")
    if not 0.6 <= ratio <= 1.6:
        errors.append(f"{name}: L* spread is {ratio:.2f}x the upstream's (allowed 0.6-1.6x; "
                      f"upstream std {ref['lstd']:.1f})")
    if abs(sat - ref["sat"]) > 15:
        errors.append(f"{name}: saturation {sat:.0f}% vs the upstream's {ref['sat']:.0f}% (limit 15 points)")
    if not 0.5 <= gratio <= 2.0:
        errors.append(f"{name}: detail energy is {gratio:.2f}x the upstream's at hex size (allowed 0.5-2x): "
                      + ("too smooth/blurry" if gratio < 0.5 else "too busy/coarse-contrast"))
    info.append(f"{name}: vs upstream dE {de:.1f}, spread {ratio:.2f}x, sat {sat:.0f}% (up {ref['sat']:.0f}%), detail {gratio:.2f}x")


def print_profile():
    print("| id | RGB médio | cor | L* médio | desvio L* | saturação | detalhe |")
    print("|---|---|---|---|---|---|---|")
    for tid in gen_terrain.TERRAINS:
        r = upstream_profile(tid)
        if not r:
            continue
        rgb = [int(round(x)) for x in r["mean"]]
        print(f"| `{tid}` | {rgb[0]}, {rgb[1]}, {rgb[2]} | `#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}` | "
              f"{r['lmean']:.0f} | {r['lstd']:.1f} | {r['sat']:.0f}% | {r['grad']:.1f} |")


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
    snow = tid in ("snow", "hills_snow")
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
    # contrast: the upstream profile decides (the first round's generic L* <= 8 / range <= 18 made
    # the grass pale and flat; D114), here only a sanity ceiling
    lum = lstar(a)
    std = float(lum.std())
    p1, p99 = np.percentile(lum, [1, 99])
    if std > 14:
        errors.append(f"{name}: L* std {std:.2f} (ceiling 14)")
    check_profile(name, tid, a, errors, info)
    # extreme pixels
    if np.any(np.all(a == 0, axis=-1)):
        errors.append(f"{name}: has pure black (#000000) pixels")
    if not snow and np.any(a.min(axis=-1) > 0xF2):
        errors.append(f"{name}: has near-white pixels above #F2F2F2")


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--textures")
    ap.add_argument("--profile", action="store_true")
    args = ap.parse_args(argv)
    if args.profile:
        print_profile()
        return 0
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
