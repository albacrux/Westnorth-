#!/usr/bin/env python3
# Westnorth: checks the unit sprites (docs/westnorth/plano-sprites.md, validator
# checklist) before and after they enter the repository:
#   - size: 72x72 (1x) or 144x144 (@2x)
#   - binary alpha: no semi-transparent pixels (the engine's ~OUTLINE and team
#     color recoloring expect hard edges)
#   - figure height 50-85% of the frame, feet on the line y=58/72 (+-2)
#   - team color: the standing frame has pixels of the magenta palette that
#     ~RC() recolors (data/core/team-colors.cfg, "magenta"), and no frame has
#     "almost magenta" pixels off that palette (they stay pink on every team)
#   - alignment: between a unit's frames (standing, defend-N, attack-N) the
#     feet line does not move (error); a horizontal shift of the feet is
#     reported as information (lunges and steps in attack poses are intended)
#   - @2x: same feet line as its 1x frame (the box may differ: the art is
#     redrawn at 2x, not scaled)
# Usage: utils/westnorth/validate_sprites.py [--fix] [DIR]   (default: the classes' sprites;
#   subfolders are checked too, e.g. data/westnorth/images/units/hd for the upstream units)
#   --fix snaps almost-magenta pixels to the nearest team-color palette entry
#   (a mechanical fix for generator noise; rerun the check afterwards).
# Exit status 1 when an error is found; warnings do not fail.
import os
import re
import sys
from collections import defaultdict

from PIL import Image

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
DEFAULT_DIR = os.path.join(ROOT, "data/westnorth/images/units/westnorth")
FEET_Y = 58           # 1x
FEET_TOLERANCE = 2
HEIGHT_RANGE = (0.50, 0.85)
MAX_JUMP = 3          # px at 1x


def magenta_palette():
    with open(os.path.join(ROOT, "data/core/team-colors.cfg"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\s*magenta=(.*)", line)
            if m:
                return {tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) for c in m.group(1).strip().split(",")}
    raise SystemExit("magenta palette not found")


def near_magenta(rgb, palette):
    """Strongly magenta-hued (red and blue well above green) but not in the palette."""
    r, g, b = rgb
    return rgb not in palette and r > 150 and b > 80 and g < 70 and r - g > 120 and b - g > 60


def pixels(im):
    # Pillow 12+ renamed getdata (deprecated, removed in 14)
    return im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata()


def feet(alpha, bbox, scale):
    """Horizontal center of the lowest 6 (scaled) rows of the figure."""
    w, _ = alpha.size
    xs = []
    for y in range(max(bbox[1], bbox[3] - 6 * scale), bbox[3]):
        xs += [x for x in range(w) if alpha.getpixel((x, y)) > 0]
    return sum(xs) / len(xs) if xs else w / 2


def snap_to_palette(path, palette):
    im = Image.open(path).convert("RGBA")
    pal = sorted(palette)
    changed = 0
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = im.getpixel((x, y))
            if a and near_magenta((r, g, b), palette):
                best = min(pal, key=lambda c: (c[0] - r) ** 2 + (c[1] - g) ** 2 + (c[2] - b) ** 2)
                im.putpixel((x, y), (*best, a))
                changed += 1
    if changed:
        im.save(path)
    return changed


def png_files(folder):
    """Relative paths of every PNG under folder (the HD pack keeps one folder per race)."""
    return sorted(os.path.relpath(os.path.join(dp, fn), folder)
                  for dp, _, fns in os.walk(folder) for fn in fns if fn.endswith(".png"))


def main():
    args = [a for a in sys.argv[1:] if a != "--fix"]
    folder = args[0] if args else DEFAULT_DIR
    palette = magenta_palette()
    if "--fix" in sys.argv:
        for name in png_files(folder):
            n = snap_to_palette(os.path.join(folder, name), palette)
            if n:
                print(f"fixed {name}: {n} pixel(s) snapped to the team-color palette")
    errors, warnings, infos = [], [], []
    frames = defaultdict(dict)  # stem -> {frame: (feet_y, feet_x)} at 1x
    boxes = {}
    for name in png_files(folder):
        path = os.path.join(folder, name)
        scale = 2 if "@2x" in name else 4 if "@4x" in name else 1
        im = Image.open(path).convert("RGBA")
        size = 72 * scale
        if im.size != (size, size):
            errors.append(f"{name}: size {im.size}, expected {size}x{size}")
            continue
        alpha = im.split()[3]
        semi = sum(1 for a in pixels(alpha) if 0 < a < 255)
        if semi:
            errors.append(f"{name}: {semi} semi-transparent pixels")
        bbox = alpha.point(lambda a: 255 if a else 0).getbbox()
        if not bbox:
            errors.append(f"{name}: empty image")
            continue
        height = (bbox[3] - bbox[1]) / size
        if not HEIGHT_RANGE[0] <= height <= HEIGHT_RANGE[1]:
            warnings.append(f"{name}: figure height {height:.0%} outside {HEIGHT_RANGE[0]:.0%}-{HEIGHT_RANGE[1]:.0%}")
        feet_y = (bbox[3] - 1) / scale
        if abs(feet_y - FEET_Y) > FEET_TOLERANCE:
            errors.append(f"{name}: feet at y={feet_y:.0f}/72, expected {FEET_Y}+-{FEET_TOLERANCE}")
        base = name.replace("@2x", "").replace("@4x", "")[:-4]
        m = re.match(r"(.+?)(?:-(attack|defend)-(\d))?$", base)
        stem, frame = m.group(1), (f"{m.group(2)}-{m.group(3)}" if m.group(2) else "standing")
        stray = [p for p in pixels(im) if p[3] and near_magenta(p[:3], palette)]
        if stray:
            errors.append(f"{name}: {len(stray)} almost-magenta pixel(s) off the team-color palette, e.g. {stray[0][:3]}")
        if scale == 1:
            frames[stem][frame] = (feet_y, feet(alpha, bbox, 1))
            if frame == "standing":
                tc = sum(1 for p in pixels(im) if p[3] and p[:3] in palette)
                if tc == 0:
                    errors.append(f"{name}: no team-color (magenta) pixels")
        boxes[(base, scale)] = bbox
    for (base, scale), box in boxes.items():
        if scale == 2 and (base, 1) in boxes:
            one = boxes[(base, 1)]
            if abs(box[3] - 2 * one[3]) > 4:
                errors.append(f"{base}@2x: feet at y={box[3]}, 1x frame at y={one[3]} (x2 = {2 * one[3]})")
    for stem, fr in sorted(frames.items()):
        if "standing" not in fr:
            errors.append(f"{stem}: no standing frame")
            continue
        sy, sx = fr["standing"]
        for frame, (fy, fx) in sorted(fr.items()):
            if abs(fy - sy) > MAX_JUMP:
                errors.append(f"{stem}-{frame}: feet line moves {fy - sy:+.1f} px from standing")
            elif abs(fx - sx) > MAX_JUMP * 2:
                infos.append(f"{stem}-{frame}: feet shift {fx - sx:+.1f} px sideways (pose)")
    n = len(boxes)
    for i in infos:
        print("info:", i)
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"validate_sprites: {n} images, {len(frames)} units, {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
