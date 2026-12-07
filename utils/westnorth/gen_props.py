#!/usr/bin/env python3
# Westnorth: rebuilds the upstream forest and cave-mushroom overlays out of the Gemini props
# (terrain phase 2, prompt-gemini-terreno-fase2.md; decisoes.md D139).
#
#   gen_props.py PROPS_DIR            PROPS_DIR holds prop_<family>_<n>@4x.png (any sub-folder)
#   gen_props.py PROPS_DIR --only forest/pine
#   gen_props.py PROPS_DIR --preview OUT.png   contact sheet upstream | new over grass (2x)
#
# Method. The upstream images keep their NAME and CANVAS (so every terrain-graphics rule, base=/center=
# offset and variation list keeps working, as with gen_terrain.py) but the trees/rocks/reeds inside are
# re-drawn from the props: the *solid* area of the upstream picture (alpha >= 200: the crowns, the
# stones) is the footprint to cover, and props are placed greedily, best fit first, scaled to the size
# of the upstream objects, until the footprint is covered (or MAX_N props are down). Overlaps are free,
# props sticking out of the footprint are penalised, so the density, the silhouette of the clump and the
# way it leans against the hex edge stay the upstream's. Props are drawn back to front (by their base
# line) over a soft ground shadow drawn here (the props carry none). Everything is deterministic: same
# inputs, same bytes.
#
# The props come from the 4x art (288 px canvas) shrunk with premultiplied-alpha box filter (area average: no ringing halo): the engine
# draws 72 px hexes, so a prop shrinks to 14-25 px, the size of one upstream tree.
# Reverting is deleting data/westnorth/override/images/terrain/forest.
# Not covered (left to upstream): snow-forest*/mixed-winter-snow* (no snowy pine prop), great-tree*, *-hills-tile
# (ground + trees), mushroom-base*, tropical/, and the rocks/stones/reeds of embellishments/ (faint ground
# decoration, not discrete objects). The props arbusto_*, mato_alto_*, pedra_pequena_*, junco_pantano_*,
# arvore_morta_* are delivered and validated but have no upstream image to replace yet.
import argparse
import glob
import os
import re
import sys

import numpy as np
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
UP = os.path.join(ROOT, "data/core/images/terrain")
OUT = os.path.join(ROOT, "data/westnorth/override/images/terrain")

SRC = 4  # the props are read at @4x
TREE_SCALES = (0.30, 0.36, 0.43, 0.52, 0.62)

# (folder, name regex, props, scales, max props, outside penalty, shadow strength, shadow colour)
# The first rule that matches wins; every image of the folder that matches no rule is left to upstream.
SHADOW_TREE = (20, 34, 14)
SHADOW_ROCK = (20, 18, 14)
RULES = [
    ("forest", r"deciduous-summer.*", ["folhosa_verao"], TREE_SCALES, 30, 1.4, 0.24, SHADOW_TREE),
    ("forest", r"deciduous-fall.*", ["folhosa_outono"], TREE_SCALES, 30, 1.4, 0.24, SHADOW_TREE),
    ("forest", r"deciduous-winter-snow.*", ["folhosa_neve"], TREE_SCALES, 30, 1.2, 0.20, SHADOW_TREE),
    ("forest", r"deciduous-winter.*", ["folhosa_inverno"], TREE_SCALES, 14, 0.8, 0.20, SHADOW_TREE),
    ("forest", r"mixed-summer.*", ["mista", "pinheiro", "folhosa_verao"], TREE_SCALES, 30, 1.4, 0.24, SHADOW_TREE),
    ("forest", r"mixed-fall.*", ["mista", "pinheiro", "folhosa_outono"], TREE_SCALES, 30, 1.4, 0.24, SHADOW_TREE),
    ("forest", r"mixed-winter(?!-snow).*", ["pinheiro", "folhosa_inverno"], TREE_SCALES, 30, 1.2, 0.20, SHADOW_TREE),
    ("forest", r"pine.*", ["pinheiro"], TREE_SCALES, 30, 1.4, 0.24, SHADOW_TREE),
    ("forest", r"mushrooms(?!-water|-beam)[^.]*", ["cogumelo_caverna"], TREE_SCALES, 10, 1.4, 0.20, SHADOW_ROCK),
]
SOLID = 200  # alpha of the upstream footprint


def load_props(props_dir):
    """family -> [(name, premultiplied float RGBA array at @4x)]"""
    out = {}
    for path in sorted(glob.glob(os.path.join(props_dir, "**", f"prop_*@{SRC}x.png"), recursive=True)):
        m = re.match(rf"prop_([a-z_]+?)_(\d+)@{SRC}x\.png$", os.path.basename(path))
        if not m:
            continue
        a = np.asarray(Image.open(path).convert("RGBA")).astype(np.float32) / 255.0
        a[..., :3] *= a[..., 3:]
        out.setdefault(m.group(1), []).append((f"{m.group(1)}_{m.group(2)}", a))
    return out


_cache = {}


def sprite(name, arr, scale):
    """The prop `name` shrunk to `scale` x its @1x size: (premultiplied RGBA float, anchor x, anchor y)."""
    key = (name, scale)
    if key not in _cache:
        h = arr.shape[0]
        size = max(4, round(h / SRC * scale))
        chans = [Image.fromarray(arr[..., i], "F").resize((size, size), Image.BOX) for i in range(4)]
        s = np.clip(np.stack([np.asarray(c) for c in chans], axis=-1), 0, 1)
        s[..., :3] = np.minimum(s[..., :3], s[..., 3:])
        _cache[key] = (s, size / 2.0, 0.85 * size)
    return _cache[key]


def correlate(a, k):
    """out[y, x] = sum a[y+i, x+j] * k[i, j] (valid positions only), by FFT."""
    h, w = a.shape
    kh, kw = k.shape
    fa = np.fft.rfft2(a, s=(h + kh, w + kw))
    fk = np.fft.rfft2(k, s=(h + kh, w + kw))
    full = np.fft.irfft2(fa * np.conj(fk), s=(h + kh, w + kw))
    return full[: h - kh + 1, : w - kw + 1]


def fit(target, props, scales, max_n, penalty, seed):
    """Greedy cover of the bool footprint `target` with props: [(name, scale, x0, y0)], top-left corners
    (may be negative: the prop is then clipped by the canvas)."""
    h, w = target.shape
    pad = 24
    inside = np.zeros((h + 2 * pad, w + 2 * pad), np.float32)
    outside = np.ones_like(inside)
    outside[pad : pad + h, pad : pad + w] = (~target).astype(np.float32)
    inside[pad : pad + h, pad : pad + w] = target.astype(np.float32)
    covered = np.zeros_like(inside)
    uses = {}
    placed = []
    rng = np.random.RandomState(seed)
    cands = [(n, s, sc) for fam in props for (n, a) in fam for sc in scales for s in [sprite(n, a, sc)]]
    for _ in range(max_n):
        best = None
        uncovered = inside * (1 - 0.7 * covered)  # re-covering earns a little: dense clumps overlap
        for n, (s, ax, ay), sc in cands:
            k = (s[..., 3] > 0.5).astype(np.float32)
            area = k.sum()
            if area < 4:
                continue
            ys, xs = np.nonzero(k)
            y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            kk = k[y0:y1, x0:x1]
            gain = correlate(uncovered, kk) - penalty * correlate(outside, kk)
            gain *= 0.93 ** uses.get(n, 0)
            gain += rng.uniform(0, 0.01, gain.shape)  # deterministic tie-break
            iy, ix = np.unravel_index(np.argmax(gain), gain.shape)
            if best is None or gain[iy, ix] > best[0]:
                best = (gain[iy, ix], n, sc, int(ix + x0 - pad), int(iy + y0 - pad), kk, ix, iy)
        if best is None or best[0] < 7:
            break
        _, n, sc, x0, y0, kk, ix, iy = best
        uses[n] = uses.get(n, 0) + 1
        placed.append((n, sc, x0, y0))
        covered[iy : iy + kk.shape[0], ix : ix + kk.shape[1]] = np.maximum(
            covered[iy : iy + kk.shape[0], ix : ix + kk.shape[1]], kk
        )
        if (covered * inside).sum() >= 0.97 * inside.sum():
            break
    return placed


def box_blur(a, r):
    k = 2 * r + 1
    p = np.pad(a, r, mode="edge")
    c = np.cumsum(np.cumsum(p, 0), 1)
    c = np.pad(c, ((1, 0), (1, 0)))
    return (c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]) / (k * k)


def compose(shape, placed, lookup, shadow, shadow_rgb):
    """Premultiplied float canvas: soft ground shadows first, then the props back to front."""
    h, w = shape
    sh = np.zeros((h, w), np.float32)
    items = []
    for n, sc, x0, y0 in placed:
        s, ax, ay = sprite(n, lookup[n], sc)
        items.append((y0 + ay, n, sc, x0, y0, s, ax, ay))
    for base, n, sc, x0, y0, s, ax, ay in sorted(items, key=lambda t: (t[0], t[3])):
        # ellipse at the foot of the prop, as wide as its body, leaning to the lower left (light: upper right)
        cols = np.nonzero((s[..., 3] > 0.5).any(axis=0))[0]
        half = max(2.0, (cols.max() - cols.min() + 1) / 2.0) if len(cols) else 3.0
        cx, cy = x0 + ax - 0.12 * half, base + 0.5
        yy, xx = np.mgrid[0:h, 0:w]
        d = ((xx - cx) / (0.95 * half)) ** 2 + ((yy - cy) / max(1.5, 0.30 * half)) ** 2
        sh = np.maximum(sh, np.clip(1.4 - d, 0, 1))
    sh = box_blur(box_blur(sh, 1), 1) * shadow
    canvas = np.zeros((h, w, 4), np.float32)
    canvas[..., 3] = sh
    canvas[..., :3] = sh[..., None] * (np.array(shadow_rgb, np.float32) / 255.0)
    for base, n, sc, x0, y0, s, ax, ay in sorted(items, key=lambda t: (t[0], t[3])):
        sy0, sx0 = max(0, -y0), max(0, -x0)
        dy0, dx0 = max(0, y0), max(0, x0)
        hh = min(s.shape[0] - sy0, h - dy0)
        ww = min(s.shape[1] - sx0, w - dx0)
        if hh <= 0 or ww <= 0:
            continue
        piece = s[sy0 : sy0 + hh, sx0 : sx0 + ww]
        dst = canvas[dy0 : dy0 + hh, dx0 : dx0 + ww]
        dst[:] = piece + dst * (1 - piece[..., 3:4])
    return canvas


def to_rgba8(canvas):
    a = canvas[..., 3:4]
    rgb = np.where(a > 1e-4, canvas[..., :3] / np.maximum(a, 1e-4), 0)
    out = np.concatenate([np.clip(rgb, 0, 1), np.clip(a, 0, 1)], axis=-1)
    out = np.rint(out * 255).astype(np.uint8)
    out[out[..., 3] == 0, :3] = 0
    return out


def match_colour(img, up_rgba):
    """Scales the colours of `img` so that the mean of every channel over the solid area equals the
    upstream picture's (the props are paler than the upstream art; the profile of the upstream terrain
    is the target, as in validate_terrain.py). Multiplicative, so the dark outlines stay dark."""
    solid_up = up_rgba[..., 3] >= SOLID
    solid = img[..., 3] >= SOLID
    if solid_up.sum() < 12 or solid.sum() < 12:
        return img
    out = img.astype(np.float32)
    for c in range(3):
        gain = float(np.clip(up_rgba[..., c][solid_up].mean() / max(out[..., c][solid].mean(), 1.0), 0.7, 1.3))
        out[..., c] *= gain
    out[..., :3] = np.clip(out[..., :3], 0, 255)
    return np.rint(out).astype(np.uint8)


def seed_of(name):
    return sum(ord(c) * (i + 1) for i, c in enumerate(name)) % 100003


def process(folder, fn, rule, lookup, dry_run):
    _, _, fams, scales, max_n, penalty, shadow, shadow_rgb = rule
    src = Image.open(os.path.join(UP, folder, fn)).convert("RGBA")
    target = np.asarray(src)[..., 3] >= SOLID
    if target.sum() < 12:
        return None
    pools = [lookup_fam for f in fams for lookup_fam in [lookup[f]]]
    placed = fit(target, pools, scales, max_n, penalty, seed_of(fn))
    flat = {n: a for pool in pools for n, a in pool}
    canvas = compose(target.shape, placed, flat, shadow, shadow_rgb)
    img = match_colour(to_rgba8(canvas), np.asarray(src))
    if not dry_run:
        os.makedirs(os.path.join(OUT, folder), exist_ok=True)
        Image.fromarray(img, "RGBA").save(os.path.join(OUT, folder, fn), optimize=True)
    cov = (target & (img[..., 3] >= 128)).sum() / target.sum()
    spill = ((~target) & (img[..., 3] >= 200)).sum() / max(1, target.sum())
    return len(placed), cov, spill, img


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("props")
    ap.add_argument("--only", default="", help="folder/name-prefix, comma separated")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--preview", default="", help="write a contact sheet (upstream | new) here")
    ap.add_argument("--preview-only", action="store_true", help="draw the sheet from the files already written")
    args = ap.parse_args(argv)
    only = [o for o in args.only.split(",") if o]
    if args.preview_only:
        rows = []
        for o in only:
            folder, fn = o.split("/")
            rows.append((folder, fn, 0, 0, 0, np.asarray(Image.open(os.path.join(OUT, folder, fn)).convert("RGBA"))))
        write_preview(args.preview, rows)
        return 0
    lookup = load_props(args.props)
    total, rows = 0, []
    for rule in RULES:
        folder, rx, fams = rule[0], re.compile(rule[1] + r"\.png$"), rule[2]
        missing = [f for f in fams if f not in lookup]
        if missing:
            print(f"missing props {missing} for {folder}/{rule[1]}", file=sys.stderr)
            return 1
        for fn in sorted(os.listdir(os.path.join(UP, folder))):
            if not rx.fullmatch(fn) or any(
                rx2.fullmatch(fn) for r2 in RULES[: RULES.index(rule)] if r2[0] == folder for rx2 in [re.compile(r2[1] + r"\.png$")]
            ):
                continue
            if only and not any(f"{folder}/{fn}".startswith(o) for o in only):
                continue
            res = process(folder, fn, rule, lookup, args.dry_run)
            if res is None:
                continue
            n, cov, spill, img = res
            total += 1
            rows.append((folder, fn, n, cov, spill, img))
    for folder, fn, n, cov, spill, _ in rows:
        flag = "" if cov >= 0.2 and spill <= 0.8 else "  <-- check"
        print(f"{folder}/{fn:36} {n:2} props  coverage {cov:4.0%}  spill {spill:4.0%}{flag}")
    print(f"{total} images" + (" (dry run)" if args.dry_run else ""))
    if args.preview and rows:
        write_preview(args.preview, rows)
    return 0 if total else 1


def write_preview(path, rows, cols=4):
    grass = Image.open(os.path.join(ROOT, "data/core/images/terrain/grass/green.png")).convert("RGBA")
    px = np.asarray(grass).reshape(-1, 4)
    mean = px[px[:, 3] == 255][:, :3].mean(0)
    base = Image.new("RGBA", grass.size, tuple(int(v) for v in mean) + (255,))
    base.alpha_composite(grass)
    grass = base
    cells = []
    for folder, fn, _, _, _, img in rows:
        up = Image.open(os.path.join(UP, folder, fn)).convert("RGBA")
        w, h = up.size
        pair = Image.new("RGBA", (2 * w, h))
        for i, im in enumerate((up, Image.fromarray(img, "RGBA"))):
            bg = Image.new("RGBA", (w, h))
            for y in range(0, h, 72):
                for x in range(0, w, 72):
                    bg.alpha_composite(grass, (x, y))
            bg.alpha_composite(im)
            pair.paste(bg, (i * w, 0))
        cells.append(pair.resize((pair.width * 2, pair.height * 2), Image.NEAREST))
    cw = max(c.width for c in cells)
    ch = max(c.height for c in cells)
    nrows = (len(cells) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * cw, nrows * ch), (30, 30, 30, 255))
    for i, c in enumerate(cells):
        sheet.paste(c, ((i % cols) * cw, (i // cols) * ch))
    sheet.convert("RGB").save(path)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
