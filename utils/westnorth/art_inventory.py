#!/usr/bin/env python3
# Westnorth: inventory of ALL the game's graphic material, for the art delivery plan
# (docs/westnorth/plano-arte-completo.md). Counts the images of data/core/images and of every
# campaign (data/campaigns/*/images), by category, and marks what the fork already replaced:
#   - upstream paths in data/westnorth/image-redirects.txt (HD units and portraits, D87-D95);
#   - files under data/westnorth/override/images (villages, schedule banners, orb...).
# Prints Markdown tables to stdout; --json writes the raw numbers.
# Usage: utils/westnorth/art_inventory.py [--json FILE]
import argparse
import collections
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CORE = os.path.join(ROOT, "data/core/images")
CAMPAIGNS = os.path.join(ROOT, "data/campaigns")
OVERRIDE = os.path.join(ROOT, "data/westnorth/override/images")
REDIRECTS = os.path.join(ROOT, "data/westnorth/image-redirects.txt")
IMG_EXT = (".png", ".webp", ".jpg", ".jpeg")

DIRS = r"(?:n|ne|se|s|sw|nw)"
TRANSITION = re.compile(rf"^.*-{DIRS}(?:-{DIRS})*\.png$")


def images(root):
    out = []
    for dp, _, fns in os.walk(root):
        for fn in fns:
            if fn.lower().endswith(IMG_EXT):
                out.append(os.path.relpath(os.path.join(dp, fn), root))
    return out


def load_redirects():
    keys = set()
    with open(REDIRECTS, encoding="utf-8") as f:
        for line in f:
            if line.strip() and not line.startswith("#"):
                keys.add(line.split()[0])
    return keys


def mb(paths, root):
    return sum(os.path.getsize(os.path.join(root, p)) for p in paths) / 1e6


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    args = ap.parse_args()

    redirected = load_redirects()
    overridden = set(images(OVERRIDE)) if os.path.isdir(OVERRIDE) else set()
    result = {"core": {}, "terrain": {}, "campaigns": {}}

    core = images(CORE)
    by_top = collections.defaultdict(list)
    for p in core:
        by_top[p.split("/")[0]].append(p)
    for top, ps in by_top.items():
        done = sum(1 for p in ps if p in redirected or p in overridden)
        result["core"][top] = dict(files=len(ps), mb=round(mb(ps, CORE), 1), replaced=done)

    terrain = collections.defaultdict(list)
    for p in by_top.get("terrain", []):
        parts = p.split("/")
        terrain[parts[1] if len(parts) > 2 else "(raiz)"].append(p)
    for sub, ps in terrain.items():
        trans = sum(1 for p in ps if TRANSITION.match(os.path.basename(p)))
        done = sum(1 for p in ps if p in redirected or p in overridden)
        result["terrain"][sub] = dict(files=len(ps), transitions=trans, base=len(ps) - trans,
                                      mb=round(mb(ps, CORE), 1), replaced=done)

    for camp in sorted(os.listdir(CAMPAIGNS)):
        root = os.path.join(CAMPAIGNS, camp, "images")
        if not os.path.isdir(root):
            continue
        cats = collections.Counter(p.split("/")[0] if "/" in p else "(raiz)" for p in images(root))
        result["campaigns"][camp] = dict(cats)

    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=1, ensure_ascii=False)

    print("### Núcleo do jogo (`data/core/images`)\n")
    print("| Categoria | Arquivos | MB | Já trocados | Observação |")
    print("|---|---|---|---|---|")
    notes = {"units": "quadros de animação (~7 200 no upstream)", "terrain": "ver tabela do terreno",
             "portraits": "400×400", "halo": "efeitos animados (feitiços, curas, fogo)",
             "projectiles": "flechas, bolas de fogo, raios", "attacks": "ícones de arma",
             "scenery": "tendas, estandartes, ruínas", "items": "baús, placas, armadilhas",
             "themes": "elementos da interface do jogo", "misc": "barras, ícones, cursores, relógios",
             "icons": "ícones gerais", "help": "figuras do manual", "flags": "bandeiras de equipe",
             "story": "telas de história (1600×900)", "maps": "mapas pergaminho das campanhas",
             "unit_env": "sombras e brilhos de unidade", "lobby": "sala multijogador",
             "masks": "máscaras do motor (não é arte)"}
    for top, v in sorted(result["core"].items(), key=lambda kv: -kv[1]["files"]):
        print(f"| `{top}` | {v['files']} | {v['mb']} | {v['replaced']} | {notes.get(top, '')} |")
    tot = sum(v["files"] for v in result["core"].values())
    rep = sum(v["replaced"] for v in result["core"].values())
    print(f"| **Total** | **{tot}** | **{round(sum(v['mb'] for v in result['core'].values()), 1)}** | **{rep}** | |")

    print("\n### Terreno (`data/core/images/terrain`)\n")
    print("| Família | Arquivos | Tiles/peças de base | Transições (por direção) | MB | Já trocados |")
    print("|---|---|---|---|---|---|")
    for sub, v in sorted(result["terrain"].items(), key=lambda kv: -kv[1]["files"]):
        print(f"| `{sub}` | {v['files']} | {v['base']} | {v['transitions']} | {v['mb']} | {v['replaced']} |")

    print("\n### Campanhas (`data/campaigns/*/images`)\n")
    cats = sorted({c for v in result["campaigns"].values() for c in v})
    top_cats = [c for c in ("units", "portraits", "halo", "scenery", "terrain", "maps", "bigmap", "story", "items",
                            "icons", "misc", "projectiles", "attacks") if c in cats]
    print("| Campanha | " + " | ".join(f"`{c}`" for c in top_cats) + " | Outros | Total |")
    print("|---|" + "---|" * (len(top_cats) + 2))
    for camp, v in sorted(result["campaigns"].items(), key=lambda kv: -sum(kv[1].values())):
        other = sum(n for c, n in v.items() if c not in top_cats)
        print(f"| {camp} | " + " | ".join(str(v.get(c, 0)) for c in top_cats) + f" | {other} | {sum(v.values())} |")
    totals = collections.Counter()
    for v in result["campaigns"].values():
        totals.update(v)
    print("| **Total** | " + " | ".join(f"**{totals.get(c, 0)}**" for c in top_cats)
          + f" | **{sum(n for c, n in totals.items() if c not in top_cats)}** | **{sum(totals.values())}** |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
