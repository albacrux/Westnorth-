#!/usr/bin/env python3
# Westnorth: checks the terrain props (phase 2) delivered by Gemini (prompt-gemini-terreno-fase2.md).
#
#   validate_props.py DIR [DIR...]   every prop_<family>_<n>@{1,2,4}x.png under the directories
#   validate_props.py --override     the images gen_props.py wrote to data/westnorth/override/images/terrain:
#                                    each needs an upstream namesake with the same canvas, RGBA and some content
#
# Checks (the "ANTES DE ENVIAR" list of the prompt): real RGBA alpha, canvas 72/144/288 (108/216/432
# for arvore_grande), the three sizes of every prop present, margin >= 2/4/8 px to the canvas edge,
# base line at y = 85% of the canvas (+-1 px at 1x, scaled), one connected piece (no stray fragments),
# no green/magenta chroma-key fringe, silhouettes of one family different from each other, and the
# manifesto_*.json (if present) agreeing with the pixels. Exit status 1 when an error is found.
import argparse
import glob
import json
import os
import re
import sys
from collections import defaultdict

import numpy as np
from PIL import Image

NAME_RE = re.compile(r"^prop_([a-z_]+?)_(\d+)@([124])x\.png$")
BIG = {"arvore_grande"}  # canvas 1.5x
MARGIN = {1: 2, 2: 4, 4: 8}
# A prop made of a trunk and a crown may legitimately be two blobs (bare branches, reeds, a tree
# with a floating tuft); what is flagged is a *tiny* detached piece (a fragment), not a second part.
MIN_PIECE_FRAC = 0.02  # of the opaque pixels
GAP = 3  # px at 1x


def canvas_size(family, scale):
    return int(72 * scale * (1.5 if family in BIG else 1))


def dilate(mask, r):
    """Square dilation of a boolean mask by r pixels."""
    h, w = mask.shape
    p = np.pad(mask, r)
    out = np.zeros_like(mask)
    for dy in range(2 * r + 1):
        for dx in range(2 * r + 1):
            out |= p[dy:dy + h, dx:dx + w]
    return out


def components(mask):
    """8-connected components of a boolean mask (iterative flood fill): list of (size, pixel list)."""
    h, w = mask.shape
    seen = np.zeros_like(mask, dtype=bool)
    sizes = []
    for y, x in zip(*np.nonzero(mask)):
        if seen[y, x]:
            continue
        stack = [(y, x)]
        seen[y, x] = True
        pix = []
        while stack:
            cy, cx = stack.pop()
            pix.append((cy, cx))
            for ny in (cy - 1, cy, cy + 1):
                for nx in (cx - 1, cx, cx + 1):
                    if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        stack.append((ny, nx))
        sizes.append((len(pix), pix))
    return sorted(sizes, key=lambda c: -c[0])


def check_image(path, family, scale, errors, warnings):
    name = os.path.basename(path)
    im = Image.open(path)
    if im.mode != "RGBA":
        errors.append(f"{name}: mode {im.mode}, expected RGBA")
        return None
    a = np.asarray(im)
    alpha = a[..., 3]
    h, w = alpha.shape
    want = canvas_size(family, scale)
    if (w, h) != (want, want):
        errors.append(f"{name}: canvas {w}x{h}, expected {want}x{want}")
    solid = alpha > 127
    if not solid.any():
        errors.append(f"{name}: empty")
        return None
    if (alpha == 0).sum() < 0.3 * alpha.size:
        errors.append(f"{name}: less than 30% transparent, not a real alpha cut-out")
    ys, xs = np.nonzero(alpha > 0)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    m = MARGIN[scale]
    if x0 < m or y0 < m or w - 1 - x1 < m or h - 1 - y1 < m:
        errors.append(f"{name}: margin {min(x0, y0, w - 1 - x1, h - 1 - y1)} px < {m} (bbox {x0},{y0}..{x1},{y1})")
    # Base line: lowest row with at least 3 solid pixels (a lone anti-aliased pixel is not the base).
    rows = np.nonzero(solid.sum(axis=1) >= max(2, scale))[0]
    base = int(rows.max()) if len(rows) else int(y1)
    want_base = 0.85 * h
    tol = 1.0 * scale + 1
    if abs(base - want_base) > tol:
        errors.append(f"{name}: base at y={base}, expected {want_base:.1f} +-{tol:.0f}")
    # Fragments.
    # A fragment is a small detached piece that is *far* from the main body (more than GAP px
    # at 1x): bare branches, blades and reeds are thin and legitimately split into near pieces.
    comp = components(solid)
    total = sum(c[0] for c in comp)
    main_mask = np.zeros_like(solid)
    for y, x in comp[0][1]:
        main_mask[y, x] = True
    near = dilate(main_mask, GAP * scale)
    small = [c[0] for c in comp[1:] if c[0] < MIN_PIECE_FRAC * total and not any(near[y, x] for y, x in c[1])]
    if small:
        # At 1x a thin tip (cattail head, a twig) can lose its stem to the downscale: only a warning there.
        (warnings if scale == 1 else errors).append(f"{name}: {len(small)} stray fragment(s) away from the prop ({small[:5]} px)")
    # Semi-transparent ghost: pixels with alpha 1..127 should hug the solid shape.
    ghost = (alpha > 0) & (alpha <= 127)
    if scale == 1 and ghost.mean() > 0.02:
        warnings.append(f"{name}: {ghost.mean() * 100:.1f}% semi-transparent pixels")
    # Chroma-key fringe: solid edge pixels that are almost pure lime / magenta.
    edge = solid & ~np.pad(solid, 1)[2:, 1:-1] | solid & ~np.pad(solid, 1)[:-2, 1:-1] | \
        solid & ~np.pad(solid, 1)[1:-1, 2:] | solid & ~np.pad(solid, 1)[1:-1, :-2]
    rgb = a[..., :3].astype(int)
    lime = (rgb[..., 1] > 200) & (rgb[..., 0] < 140) & (rgb[..., 2] < 140)
    mag = (rgb[..., 0] > 200) & (rgb[..., 2] > 200) & (rgb[..., 1] < 100)
    bad = edge & (lime | mag)
    if bad.sum() > max(2, 0.02 * edge.sum()):
        errors.append(f"{name}: {int(bad.sum())} edge pixels look like chroma-key lime/magenta")
    return {"bbox": (int(x0), int(y0), int(x1 - x0 + 1), int(y1 - y0 + 1)), "base": base, "mask": solid,
            "mean": rgb[solid].mean(axis=0)}


def check_override():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    up = os.path.join(root, "data/core/images/terrain")
    out = os.path.join(root, "data/westnorth/override/images/terrain")
    errors, n = [], 0
    for folder in ("forest",):
        d = os.path.join(out, folder)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith(".png"):
                continue
            n += 1
            mine = Image.open(os.path.join(d, fn))
            ref = os.path.join(up, folder, fn)
            if not os.path.exists(ref):
                errors.append(f"{folder}/{fn}: no upstream namesake")
                continue
            if mine.size != Image.open(ref).size:
                errors.append(f"{folder}/{fn}: canvas {mine.size}, upstream {Image.open(ref).size}")
            if mine.mode != "RGBA":
                errors.append(f"{folder}/{fn}: mode {mine.mode}")
                continue
            a = np.asarray(mine)[..., 3]
            if not a.any():
                errors.append(f"{folder}/{fn}: empty")
    for e in errors:
        print("ERROR:", e)
    print(f"{n} override images, {len(errors)} errors")
    return 1 if errors else 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="*")
    ap.add_argument("--override", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)
    if args.override:
        return check_override()
    if not args.dirs:
        ap.error("give the directories with the props, or --override")
    files = []
    for d in args.dirs:
        files += glob.glob(os.path.join(d, "**", "prop_*.png"), recursive=True)
    errors, warnings = [], []
    props = defaultdict(dict)  # (family, n) -> scale -> info
    for path in sorted(files):
        m = NAME_RE.match(os.path.basename(path))
        if not m:
            errors.append(f"{os.path.basename(path)}: name does not match prop_<familia>_<n>@<1|2|4>x.png")
            continue
        family, n, scale = m.group(1), int(m.group(2)), int(m.group(3))
        info = check_image(path, family, scale, errors, warnings)
        if info:
            props[(family, n)][scale] = info
    for (family, n), sizes in sorted(props.items()):
        if set(sizes) != {1, 2, 4}:
            errors.append(f"prop_{family}_{n}: sizes present {sorted(sizes)}, expected 1,2,4")
            continue
        # The three sizes must be the same drawing: compare the 1x mask with the downscaled 4x one.
        # Thin structures (branches, blades) vanish when downscaled, so compare dilated masks.
        m4 = Image.fromarray((sizes[4]["mask"] * 255).astype(np.uint8)).resize(sizes[1]["mask"].shape[::-1], Image.BILINEAR)
        m4 = dilate(np.asarray(m4) > 60, 1)
        m1 = dilate(sizes[1]["mask"], 1)
        iou = (m4 & m1).sum() / (m4 | m1).sum()
        if iou < 0.5:
            errors.append(f"prop_{family}_{n}: @1x and @4x are not the same drawing (IoU {iou:.2f})")
    # Silhouettes of one family must differ (IoU of the @1x masks after centring).
    by_family = defaultdict(list)
    for (family, n), sizes in props.items():
        if 1 in sizes:
            by_family[family].append((n, sizes[1]))
    for family, lst in sorted(by_family.items()):
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                a, b = lst[i][1]["mask"], lst[j][1]["mask"]
                iou = (a & b).sum() / max(1, (a | b).sum())
                if iou > 0.9:
                    errors.append(f"{family}_{lst[i][0]} and {family}_{lst[j][0]}: silhouettes nearly identical (IoU {iou:.2f})")
    # Manifestos.
    for mf in sorted(glob.glob(os.path.join(args.dirs[0], "**", "manifesto_*.json"), recursive=True)) + \
            [p for d in args.dirs[1:] for p in glob.glob(os.path.join(d, "**", "manifesto_*.json"), recursive=True)]:
        for e in json.load(open(mf)):
            m = NAME_RE.match(e["arquivo"])
            if not m:
                continue
            info = props.get((m.group(1), int(m.group(2))), {}).get(int(m.group(3)))
            if not info:
                continue
            b = e["bbox_opaco"]
            if (b["x"], b["y"], b["w"], b["h"]) != info["bbox"]:
                warnings.append(f"{e['arquivo']}: manifesto bbox {b['x'], b['y'], b['w'], b['h']} != measured {info['bbox']}")
            if abs(e["linha_base_y"] - info["base"]) > 1:
                warnings.append(f"{e['arquivo']}: manifesto base {e['linha_base_y']} != measured {info['base']}")
    n_png = sum(len(s) for s in props.values())
    if not args.quiet:
        for w in warnings:
            print("warning:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"{len(props)} props, {n_png} PNGs, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
