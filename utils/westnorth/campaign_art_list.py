#!/usr/bin/env python3
# Westnorth: lists the unit types that the campaigns define themselves (heroes, bosses, special
# monsters) and the art each one needs, for the Gemini delivery plan (docs/westnorth/plano-arte-completo.md).
# For every [unit_type] under data/campaigns it reads id, name, level, base image and portrait, and
# says whether the base image is exclusive to the campaign (data/campaigns/<c>/images) or reused from
# data/core/images (then it is already covered by the HD packs, when the upstream unit has one).
# Output: Markdown to stdout, or --json FILE. The upstream paths are the ones the game asks for.
# Usage: utils/westnorth/campaign_art_list.py [--json FILE] [--only-missing]
import argparse
import json
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CORE = os.path.join(ROOT, "data/core/images")
CAMPAIGNS = os.path.join(ROOT, "data/campaigns")
REDIRECTS = os.path.join(ROOT, "data/westnorth/image-redirects.txt")

KV = re.compile(r'^\s*([a-z_]+)\s*=\s*"?([^"#]*?)"?\s*$')


def unit_types(path):
    """Yield dicts with the first-level keys of every [unit_type] of a cfg file."""
    cur, depth = None, 0
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            s = line.strip()
            if s.startswith("[unit_type]"):
                cur, depth = {}, 0
                continue
            if cur is None:
                continue
            if re.match(r"\[[a-z_+]+\]", s):
                depth += 1
                continue
            if re.match(r"\[/[a-z_]+\]", s):
                if depth == 0:
                    yield cur
                    cur = None
                else:
                    depth -= 1
                continue
            if depth == 0:
                m = KV.match(line)
                if m and m.group(1) in ("id", "name", "image", "profile", "level", "race", "do_not_list", "hide_help"):
                    cur.setdefault(m.group(1), m.group(2).strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--only-missing", action="store_true", help="only units whose art is exclusive to the campaign")
    args = ap.parse_args()

    redirected = set()
    with open(REDIRECTS, encoding="utf-8") as f:
        for line in f:
            if line.strip() and not line.startswith("#"):
                redirected.add(line.split()[0])

    rows = []
    for camp in sorted(os.listdir(CAMPAIGNS)):
        cdir = os.path.join(CAMPAIGNS, camp)
        for dp, _, fns in os.walk(cdir):
            for fn in sorted(fns):
                if not fn.endswith(".cfg"):
                    continue
                for ut in unit_types(os.path.join(dp, fn)):
                    uid = ut.get("id")
                    if not uid or uid.startswith("$") or "{" in uid:
                        continue
                    image = ut.get("image", "")
                    base = image.split("~")[0].lstrip("/")
                    own = os.path.exists(os.path.join(cdir, "images", base)) if base else False
                    shared = os.path.exists(os.path.join(CORE, base)) if base else False
                    portrait = ut.get("profile", "")
                    p_own = bool(portrait) and os.path.exists(os.path.join(cdir, "images", portrait.split("~")[0].lstrip("/")))
                    rows.append(dict(campaign=camp, id=uid, name=ut.get("name", ""), level=ut.get("level", "?"),
                                     race=ut.get("race", ""), image=base,
                                     art="campanha" if own and not shared else ("núcleo" if shared else "sem arquivo"),
                                     hd=base in redirected, portrait=portrait, portrait_own=p_own))
    if args.only_missing:
        rows = [r for r in rows if r["art"] == "campanha"]
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(rows, f, indent=1, ensure_ascii=False)

    by = defaultdict(list)
    for r in rows:
        by[r["campaign"]].append(r)
    tot = defaultdict(int)
    print("| Campanha | Tipos | Arte própria da campanha | Reusa arte do núcleo | Já com arte HD | Retrato próprio |")
    print("|---|---|---|---|---|---|")
    for camp, rs in sorted(by.items(), key=lambda kv: -len(kv[1])):
        own = sum(r["art"] == "campanha" for r in rs)
        core = sum(r["art"] == "núcleo" for r in rs)
        hd = sum(r["hd"] for r in rs)
        po = sum(r["portrait_own"] for r in rs)
        print(f"| {camp} | {len(rs)} | {own} | {core} | {hd} | {po} |")
        for k, v in (("n", len(rs)), ("own", own), ("core", core), ("hd", hd), ("po", po)):
            tot[k] += v
    print(f"| **Total** | **{tot['n']}** | **{tot['own']}** | **{tot['core']}** | **{tot['hd']}** | **{tot['po']}** |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
