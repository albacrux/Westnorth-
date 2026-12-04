#!/usr/bin/env python3
# Westnorth: builds the upstream reference pack for the sprite generation batch (D115): for every
# row of docs/westnorth/sprites/nova-bateria.md marked "gerar", the UPSTREAM image of that unit
# (3x, nearest neighbour, on a neutral background), so the Gemini redraws the right character
# without anybody having to know the campaigns by heart.
#
#   sprite_reference_pack.py OUT_DIR
#
# Writes OUT_DIR/<campaign>/<type>.png and OUT_DIR/indice.md (type, game image, file).
import glob
import os
import re
import sys

from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DOC = os.path.join(ROOT, "docs/westnorth/sprites/nova-bateria.md")
BG = (58, 58, 64, 255)
Z = 3


def find(rel):
    for pat in (f"data/core/images/{rel}", f"data/campaigns/*/images/{rel}", f"data/internal/*/images/{rel}"):
        g = sorted(glob.glob(os.path.join(ROOT, pat)))
        if g:
            return g[0]
    full = os.path.join(ROOT, rel)
    return full if os.path.exists(full) else None


def main(out):
    campaign, rows = None, []
    for line in open(DOC, encoding="utf-8"):
        m = re.match(r"### (\S+)", line)
        if m:
            campaign = m.group(1)
        r = re.match(r"\| ([^|]+) \| `([^`]+)` \| gerar", line)
        if r and campaign:
            rows.append((campaign, r.group(1).strip(), r.group(2)))
    index = ["| Campanha | Tipo | Imagem do jogo | Arquivo de referência |", "|---|---|---|---|"]
    n = 0
    for campaign, typ, rel in rows:
        if rel.endswith("blank-hex.png"):
            continue
        path = find(rel)
        if not path:
            continue
        im = Image.open(path).convert("RGBA")
        im = im.resize((im.width * Z, im.height * Z), Image.NEAREST)
        canvas = Image.new("RGBA", (im.width + 16, im.height + 16), BG)
        canvas.alpha_composite(im, (8, 8))
        fn = re.sub(r"[^A-Za-z0-9_.-]+", "_", typ) + ".png"
        os.makedirs(os.path.join(out, campaign), exist_ok=True)
        canvas.convert("RGB").save(os.path.join(out, campaign, fn), optimize=True)
        index.append(f"| {campaign} | {typ} | `{rel}` | `{campaign}/{fn}` |")
        n += 1
    with open(os.path.join(out, "indice.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(index) + "\n")
    print(f"{n} references from {len(rows)} 'gerar' rows")
    return 0 if n else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
