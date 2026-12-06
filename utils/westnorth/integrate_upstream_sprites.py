#!/usr/bin/env python3
# Westnorth: integrates the HD sprite and portrait packs for the UPSTREAM units
# (plano-sprites.md, section 4) into the repository.
#
# The packs (one zip per block of 3 units, made on the owner's desktop) give each
# unit only 6 frames: standing, attack-1..3 and defend-1..2, plus a 400x400
# portrait. The upstream unit types reference dozens of frame files each
# (attack-sword-1..6, bow-attack-1..4, idle, victory, run...) under other names,
# so copying the pack over the upstream files would leave old and new art mixed.
# Instead this tool:
#   1. copies the new frames (1x and @2x) to data/westnorth/images/units/hd/<dir>/,
#      the portraits (as WebP q92 with lossless alpha, like the upstream ones) to
#      data/westnorth/images/portraits/hd/<race>/;
#   2. reads every upstream unit_type that the pack covers, finds every frame file
#      it references and decides which new frame stands in for it (by the animation
#      it appears in: attack frames are spread over attack-1..3, defense over
#      defend-1/2, everything else is the standing frame);
#   3. writes data/westnorth/image-redirects.txt, "<upstream path> <new path>" per
#      line, which src/filesystem.cpp applies when the engine looks up an image.
# Nothing under data/core changes, and emptying the table brings the old art back.
#
# Usage: integrate_upstream_sprites.py SOURCE_DIR [--repo-root DIR] [--dry-run] [--merge]
#   SOURCE_DIR: the folder where the zips were extracted (it must contain
#   data/westnorth/override/images/{units,portraits}/...).
#   --merge: SOURCE_DIR holds only a NEW delivery (e.g. Lote 4). The sprites already in the repository
#   stay, and so do their redirect lines; the lines of the new units replace the old ones for the same
#   file. Without it the tool rebuilds units/hd, portraits/hd and the whole table from SOURCE_DIR alone
#   (it needs every pack of every delivery in there).
import argparse
import filecmp
import itertools
import os
import re
import shutil
import sys
from collections import defaultdict

from PIL import Image

UNIT_DIR_NEW = "units/hd"
PORTRAIT_DIR_NEW = "portraits/hd"
PADDED_DIR_NEW = "units/hd-padded"
REDIRECTS = "data/westnorth/image-redirects.txt"

# Pack names that differ from the upstream image names: "pack dir/stem" -> upstream base image.
ALIASES = {
    "orcs/crossbowman": "units/orcs/xbowman.png",
    "trolls/rocklobber": "units/trolls/lobber.png",
    "undead/ghost": "units/undead-spirit/ghost-base.png",
    "undead/shadow": "units/undead-spirit/shadow-s-2.png",
    "undead/wraith": "units/undead-spirit/wraith-s.png",
    "undead/spectre": "units/undead-spirit/spectre.png",
    "undead/nightgaunt": "units/undead-spirit/nightgaunt.png",
    "drakes/thrasher": "units/drakes/slasher.png",
    "undead/bat": "units/bats/bat-se-3.png",
    # Campaign units (the pack name is the Gemini one; the value is the base image of the
    # unit_type, or, when no unit_type reads it, the image the scenario uses). "/name" = no folder.
    "/stymphalian": "units/stymphalian-1.png",
    "/pirate-skiff": "units/pirate-skiff/skiff.png",
    "/pirate-flagship": "units/pirate-flagship/pirate-galleon.png",
    "/snow-imp": "units/monsters/snowcreep.png",
    "/mari2": "units/mari2/mari.png",
    "/mari3": "units/mari3/mari.png",
    "/cave-goblin": "units/monsters/cave-imp.png",
    "/cave-wyrm": "units/monsters/wyrm-se-3.png",
    "/cave-wyrmlet": "units/monsters/wyrmlet-se-3.png",
    "/wyrm": "units/wyrm-se-3.png",
    "/gray-bogeyman": "units/monsters/cave-bogeyman.png",
    "/caravan": "units/dwarves/caravan.png",
    "/vampire-lady": "units/undead-vampirelady.png",
    "/trow-lich-lord": "units/jevyan/jevyan.png",
    "/sota-ancient-lich": "units/ancient-lich/ancient-lich.png",
    "/sota-noble": "units/noble.png",
    "/npc-arand": "units/arand/arand.png",
    "/npc-garard": "units/garard/garard.png",
    "saurians/wild-saurian": "units/saurians/wild.png",
    "saurians/beast-saurian": "units/saurians/beast.png",
    "undead-skeletal/death-squire": "units/undead-skeletal/deathsquire.png",
    "orcs/sea-orc": "units/sea-orc/sea-orc.png",
    "monsters/darawf": "units/monsters/dawarf.png",
    "monsters/alien-spire": "units/alien/spire.png",
    "monsters/alien-body": "units/alien/core-compact.png",
    "monsters/alien-minion": "units/alien/orb-small.png",
    "other/dark-assassin-cloaked": "units/other/dark-assassin.png",
    "dwarves/witness": "units/witness.png",
    "dwarves/annalist": "units/annalist.png",
    "dwarves/loremaster": "units/loremaster.png",
    "shadow-mage/rogue-mage": "units/rogue-mage/rogue-mage.png",
    "shadow-mage/shadow-lord": "units/rogue-mage/shadow-lord.png",
    "shadow-mage/shadow-mage": "units/rogue-mage/shadow-mage.png",
}

# Units whose upstream .cfg builds the image names from a macro argument: pack "dir/stem" ->
# (cfg file, base image, {macro argument: value}). The frames are read with the argument filled in.
MACRO_UNITS = {
    "undead/zombie": ("data/core/units/undead/Corpse_Walking.cfg", "units/undead/zombie.png",
                      {"BASE_NAME": "zombie"}),
}

# Old pack units that a corrected pack replaced under ANOTHER spelling of the same unit: "old" is
# skipped, otherwise both land on the same upstream file and the old one wins (it sorts later).
# One pack unit that also stands in for a SECOND upstream image (same unit under another file name
# or another campaign), by visual comparison of the upstream art with the pack frame (D115, nova-bateria.md):
# "pack dir/stem" -> upstream base images. Handled like the by-name units below, so the pack frame
# also stands in for the attack/defend frames that sit next to the base image.
EXTRA_BY_NAME = [
    ("monsters/stone-golem", "units/golem.png"),                 # Dusk of Dawn: Stone Golem and Great Stone Golem
    ("undead/dark_shape", "units/undead-ravanal/dark-shape.png"),
    ("caravan", "units/caravan/caravan.png"),                    # Heir to the Throne
    ("quintain", "units/quintain/quintain.png"),
    ("vampire-lady", "units/vampire-lady/undead-vampirelady.png"),
    ("orcs/sea-orc", "units/sea-orc.png"),
    ("eldred/eldred", "units/eldred-hunker/eldred.png"),
    ("eldred/eldred", "units/eldred-magic/eldred.png"),
    ("eldred/eldred", "units/eldred-unarmed/eldred.png"),
    ("dwarves/masked-dragonguard", "units/masked_dragonguard.png"),   # The Hammer of Thursagan
    ("dwarves/masked-guardsman", "units/masked_guard.png"),
    ("dwarves/masked-lord", "units/masked_lord.png"),
    ("dwarves/masked-sentinel", "units/masked_sentinel.png"),
    ("dwarves/masked-stalwart", "units/masked_stalwart.png"),
    ("dwarves/masked-steelclad", "units/masked_steelclad.png"),
    ("dwarves/masked-thunderer", "units/masked_thunderer.png"),
    ("dwarves/masked-thunderguard", "units/masked_thunderguard.png"),
]

# Upstream frames that share a name prefix with an EXTRA_BY_NAME unit but are another unit
# (the goblin-drawn Wagon is not the Caravan; a sword swoosh is an effect, not the unit): left with the original art.
EXTRA_EXCLUDE = {"units/caravan/caravan_goblin.png",
                 "units/sea-orc-swoosh.png"}   # a blade trail, not the orc: keep the original effect

SUPERSEDED = {
    "undead-skeletal/deathsquire": "undead-skeletal/death-squire",   # p4_ei_bloco4-v2
    # the Gerrick lieutenant/commander of the first packs: the nova-bateria packs draw the same
    # upstream units (infantry-lieutenant / infantry-commander) properly
    "gerrick2": "infantry-lieutenant",
    "gerrick3": "infantry-commander",
}

# A .cfg that defines several unit types (SotA_Corpses.cfg: walking corpse + zombie bat) would
# hand all its frames to whichever unit is matched first. For these bases only the frames whose
# file name starts with the given prefix are redirected; the rest stays with the other units.
# Bases that the .cfg draws with ~CROP(x,y,72,72) out of a bigger canvas (the old art is 100x100): a
# 72x72 HD sprite would be cropped to nothing, so the redirect points to a copy of the HD stand image
# pasted at (x, y) of a transparent canvas of that size, which the crop then gives back unchanged.
# base image -> (canvas width, canvas height, x, y). Copies go to PADDED_DIR_NEW.
PADDED_BASES = {
    "units/owaec/L2/owaec-L2.png": (100, 100, 14, 14),
    "units/owaec/L3/owaec-L3.png": (100, 100, 14, 14),
    "units/owaec/L4/owaec-L4.png": (100, 100, 14, 14),
}

# Upstream frames that stay as they are even though the unit's pack covers them: a variation the
# scenario switches to that must look different (Possessed Garak is a corrupted elf; at the end of
# 03_Stirring_in_the_Night he is set to variation=defeated, the same unit without the possession).
LEAVE_ALONE = {"units/quenoth/corrupted-elf-defeated.png"}

# Frames of the same .cfg that belong to another body: the Walking Corpse file also draws the bat and
# falcon variations (a flying creature must not become the walking zombie). They keep the original art
# until the variations get their own sprites (sprites/nova-bateria.md, group "corpos").
FRAME_DENY = {
    # soulless-die-5..10 are the shared disintegration frames that the SotA bat variation also uses as the last
    # frames of its death; redirected, a dying bat would end as a human zombie (Devin review of #101).
    "units/undead/zombie.png": ("zombie-bat", "zombie-falcon", "soulless-die-5", "soulless-die-6", "soulless-die-7",
                                "soulless-die-8", "soulless-die-9", "soulless-die-10"),
    # Lote 4 (D129): the Soulless file also draws the bat variation (soulless-bat-*, which keeps its own
    # HD sprite from soulless-bat-se-3) and its shared death frames; the human body must not take them.
    "units/undead/soulless.png": ("soulless-bat", "soulless-die-5", "soulless-die-6", "soulless-die-7",
                                  "soulless-die-8", "soulless-die-9", "soulless-die-10"),
}

FRAME_PREFIX = {
    "units/undead/corpses-unit.png": "corpses-unit",
    "units/undead/soulless-bat-se-3.png": "soulless-bat",
}

# Pack portraits whose name differs from the upstream file: "race/name" -> "race/name".
PORTRAIT_ALIASES = {
    "undead/dark-adept": "humans/dark-adept",
    "undead/skeleton-archer": "undead/archer",
    "undead/vampire-bat": "monsters/bat",
    "monsters/dragon": "monsters/fire-dragon",
    "monsters/spider": "monsters/giant-spider",
    "monsters/seaserpent": "monsters/sea-serpent",
    "monsters/wolf-great": "wolves/wolf-great",
    "ogres/ogre": "monsters/ogre",
    "ogres/young-ogre": "monsters/young-ogre",
    "monsters/ant-ant-queen": "monsters/ant-queen",
}

FRAME_RE = re.compile(r"units/(?:[\w\-/.]|\[[^\]]*\])+?\.png")
TAG_RE = re.compile(r"^\s*\[(/?)\+?([a-z_]+)\]")
MACRO_RE = re.compile(r"\{([A-Z][A-Z0-9_:]*)")


def expand(path):
    """Expand the [1~6] / [1~4,1] / [a,b] groups of a WML image name."""
    parts = re.split(r"(\[[^\]]*\])", path)
    options = []
    for part in parts:
        if part.startswith("["):
            items = []
            for item in part[1:-1].split(","):
                m = re.fullmatch(r"(\d+)~(\d+)", item)
                if m:
                    a, b = int(m.group(1)), int(m.group(2))
                    step = 1 if b >= a else -1
                    items += [str(n) for n in range(a, b + step, step)]
                else:
                    items.append(item)
            options.append(items)
        else:
            options.append([part])
    return ["".join(c) for c in itertools.product(*options)]


AUX_IMAGE_RE = re.compile(r"[-_](shadow|mask|flame|glow|backglow|halo|swoosh|fog|dust)(?:[-_\d\[\]~,]|ne|nw|se|sw|n|s|b)*\.png$")


class Frame:
    def __init__(self, role, index, count, plain):
        self.role = role      # stand | attack | defend | death
        self.index = index    # position in the expanded group
        self.count = count
        self.plain = plain    # appears with no image modifier that edits geometry


def scan_unit_cfg(path, data_images, subst=None):
    """Return (base_image, {frame path: Frame}) for a unit_type .cfg file."""
    base = None
    frames = {}
    stack = []
    with open(path, encoding="utf-8") as f:
        text = f.read()
    # Argument-less #define NAME ... #enddef (the dunefolk files keep their path prefix in one)
    for name, value in re.findall(r"#define (\w+)\n(.*?)\s*#enddef", text):
        text = text.replace("{" + name + "}", value.strip())
    for name, value in (subst or {}).items():
        text = text.replace("{" + name + "}", value)
    # "{PATH}/x.png" with PATH defined as "units/delfador/L1/" gives "L1//x.png": collapse the
    # doubled slash (it made the four Delfador packs match nothing)
    text = re.sub(r"(?<=[\w\-])/{2,}(?=[\w\-\[{])", "/", text)
    if True:
        for line in text.splitlines(keepends=True):
            s = line.strip()
            if s.startswith("#"):
                continue
            m = TAG_RE.match(line)
            if m:
                if m.group(1):
                    if stack and stack[-1] == m.group(2):
                        stack.pop()
                else:
                    stack.append(m.group(2))
            macro = MACRO_RE.search(line)
            macro = macro.group(1) if macro else ""
            ctx = stack[-1] if stack else ""
            in_attack = "attack_anim" in stack or "ATTACK" in macro
            in_defend = "defend" in stack or "DEFENSE" in macro or "DEFEND" in macro
            in_death = "death" in stack or "DEATH" in macro
            role_line = "attack" if in_attack else "defend" if in_defend else "death" if in_death else "stand"
            if base is None and re.match(r"\s*image=", line) and stack == ["unit_type"]:
                m2 = FRAME_RE.search(line)
                if m2:
                    base = m2.group(0)
            for n, m3 in enumerate(FRAME_RE.finditer(line)):
                raw = m3.group(0)
                # ~CROP/~SCALE/~ROTATE assume the old frame's geometry, so the new art cannot go
                # there. (image_icon crops are only the sidebar portrait: they survive on 72x72.)
                plain = (line.lstrip().startswith("image_icon")
                         or not re.match(r"~(CROP|SCALE|SCALE_SHARP|ROTATE)\(", line[m3.end():]))
                # an overlay_frame is a part drawn over the unit (a rune, a glow), not the unit:
                # the new full sprite there would be drawn twice
                if "overlay_frame" in stack:
                    plain = False
                # a shadow/mask/flame/glow/halo image is an effect layer, not the unit (the caribe
                # shadow, the fire ant flames, the galleon ~MASK): the unit's sprite must not go there
                if AUX_IMAGE_RE.search(os.path.basename(raw)):
                    plain = False
                names = expand(raw)
                for i, name in enumerate(names):
                    if name not in data_images:
                        continue
                    role = role_line
                    if role == "defend":
                        # DEFENSE_ANIM(hit image, standing image): first path is the hit.
                        index, count = (0 if n == 0 else 1), 2
                    else:
                        index, count = i, len(names)
                    old = frames.get(name)
                    if old is None:
                        frames[name] = Frame(role, index, count, plain)
                    elif not plain:
                        old.plain = False
    return base, frames


def pick_new(base_stem, name, fr):
    """Name (without .png) of the new frame that stands in for the upstream frame."""
    stem = os.path.splitext(os.path.basename(name))[0]
    if stem == base_stem:
        return base_stem
    if re.search(r"defend-?2$", stem):
        return base_stem + "-defend-2"
    if re.search(r"defend-?1$", stem):
        return base_stem + "-defend-1"
    if fr.role == "defend":
        return base_stem + ("-defend-2" if fr.index == 0 else "-defend-1")
    if fr.role == "death":
        return base_stem + "-defend-2"
    if fr.role == "attack":
        k = min(2, fr.index * 3 // max(1, fr.count)) + 1
        if fr.count == 1:
            k = 2
        return f"{base_stem}-attack-{k}"
    return base_stem


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--repo-root", default=os.path.join(os.path.dirname(__file__), "..", ".."))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--merge", action="store_true",
                    help="keep the sprites and redirects already in the repository; add/replace only the "
                         "ones from SOURCE_DIR (for a delivery that is a new batch, not the full set)")
    ap.add_argument("--with-2x", action="store_true",
                    help="also copy the @2x frames (the engine draws the 1x ones; @2x triples the size of "
                         "the Android data patch, so they stay in the Drive until the engine uses them)")
    args = ap.parse_args()
    root = os.path.abspath(args.repo_root)
    src = os.path.join(args.source, "data/westnorth/override/images")
    # Westnorth: the upstream art lives in data/core/images and in each campaign's images/ (the
    # campaign units: Delfador, Konrad, the Quenoth...). Both are looked up by the same logical
    # "units/..." path, so the redirects do not care which one holds the file.
    image_roots = [os.path.join(root, "data/core/images")]
    campaigns = os.path.join(root, "data/campaigns")
    for name in sorted(os.listdir(campaigns)):
        if os.path.isdir(os.path.join(campaigns, name, "images")):
            image_roots.append(os.path.join(campaigns, name, "images"))
    internal = os.path.join(root, "data/internal")
    for name in sorted(os.listdir(internal)):
        if os.path.isdir(os.path.join(internal, name, "images")):
            image_roots.append(os.path.join(internal, name, "images"))

    def upstream_image(rel):
        """Is `rel` (e.g. portraits/humans/x.webp) one of the upstream images?"""
        return any(os.path.exists(os.path.join(r, rel)) for r in image_roots)

    data_images = set()
    for r in image_roots:
        for dp, _, fns in os.walk(os.path.join(r, "units")):
            for fn in fns:
                if fn.endswith(".png"):
                    data_images.add(os.path.relpath(os.path.join(dp, fn), r))

    # Catalog of upstream unit types: base image -> cfg path
    catalog = defaultdict(list)
    cfg_dirs = [os.path.join(root, "data/core/units")]
    for name in sorted(os.listdir(campaigns)):
        if os.path.isdir(os.path.join(campaigns, name, "units")):
            cfg_dirs.append(os.path.join(campaigns, name, "units"))
    for name in sorted(os.listdir(internal)):
        if os.path.isdir(os.path.join(internal, name, "units")):
            cfg_dirs.append(os.path.join(internal, name, "units"))
    scans = {}
    for cfg_dir in cfg_dirs:
        for dp, _, fns in os.walk(cfg_dir):
            for fn in sorted(fns):
                if not fn.endswith(".cfg"):
                    continue
                p = os.path.join(dp, fn)
                base, frames = scan_unit_cfg(p, data_images)
                if base:
                    scans[p] = (base, frames)
                    catalog[base].append(p)
    for _, (cfg, base, subst) in MACRO_UNITS.items():
        p = os.path.join(root, cfg)
        _, frames = scan_unit_cfg(p, data_images, subst)
        scans[p] = (base, frames)
        catalog[base].append(p)

    # Pack units: <dir>/<stem>.png with their 5 frames
    pack = []
    unit_src = os.path.join(src, "units")
    for dp, _, fns in os.walk(unit_src):
        for fn in sorted(fns):
            if fn.endswith(".png") and "@" not in fn and not re.search(r"-(attack|defend)-\d\.png$", fn):
                rel = os.path.relpath(os.path.join(dp, fn), unit_src)
                pack.append(rel[:-4])

    class Redirects(dict):
        """Remembers when two pack units redirect the same upstream frame (the last one wins)."""
        conflicts = []

        def __setitem__(self, k, v):
            if k in self and self[k] != v:
                self.conflicts.append((k, self[k], v))
            super().__setitem__(k, v)

    pack = [e for e in pack if e not in SUPERSEDED]
    redirects = Redirects()
    copies = []          # (source file, destination relative to data/westnorth/images)
    pads = []            # (source file, destination, (canvas w, canvas h, x, y)): see PADDED_BASES
    report = []
    unmatched = []
    by_name = []         # (pack entry, upstream base image) for units no unit_type .cfg reads
    for entry in sorted(pack):
        pdir, stem = os.path.split(entry)
        key = f"{pdir}/{stem}"
        want = ALIASES.get(key) or (MACRO_UNITS[key][1] if key in MACRO_UNITS else None)
        cands = [b for b in catalog if os.path.basename(b)[:-4] == os.path.basename(want)[:-4]] if want else []
        if want:
            cands = [b for b in catalog if b == want]
            if not cands and want in data_images:
                by_name.append((entry, want))    # an alias to an image no unit_type reads
                continue
        else:
            prefix = f"units/{pdir}/" if pdir else "units/"
            cands = [b for b in catalog if os.path.basename(b) == stem + ".png" and b.startswith(prefix)]
            if len(cands) > 1:
                # the same name in a parent and a child folder: the exact folder wins
                cands = [b for b in cands if os.path.dirname(b) == prefix.rstrip("/")] or cands
        if len(cands) != 1:
            guess = f"units/{pdir}/{stem}.png" if pdir else f"units/{stem}.png"
            if not cands and guess not in data_images:
                # the pack folder is not the upstream one (units/eyestalk/ vs monsters/): a file with
                # that name in a single other folder is the same unit
                same = [i for i in data_images if os.path.basename(i) == stem + ".png"]
                guess = same[0] if len(same) == 1 else guess
            if not cands and guess in data_images:
                by_name.append((entry, guess))   # no unit_type reads it: matched by file name below
            else:
                unmatched.append((key, cands))
            continue
        base = cands[0]
        up_dir = os.path.dirname(base)[len("units/"):]
        new_dir = f"{UNIT_DIR_NEW}/{up_dir}".rstrip("/")
        # the new frame files
        new_stem = os.path.basename(base)[:-4]
        for suffix in ("", "-attack-1", "-attack-2", "-attack-3", "-defend-1", "-defend-2"):
            for res in (("", "@2x") if args.with_2x else ("",)):
                f = os.path.join(unit_src, pdir, f"{stem}{suffix}{res}.png")
                if os.path.exists(f):
                    copies.append((f, f"{new_dir}/{new_stem}{suffix}{res}.png"))
                elif res == "":
                    report.append(f"missing {f}")
        n_frames = 0
        skipped = 0
        for cfg in catalog[base]:
            for name, fr in scans[cfg][1].items():
                if not fr.plain:
                    skipped += 1
                    continue
                target = pick_new(new_stem, name, fr)
                if os.path.dirname(name) != os.path.dirname(base):
                    # frame lives in another directory (shared art): keep it as is
                    skipped += 1
                    continue
                if base in FRAME_DENY and os.path.basename(name).startswith(FRAME_DENY[base]):
                    skipped += 1
                    continue
                if name in LEAVE_ALONE:
                    skipped += 1
                    continue
                if base in FRAME_PREFIX and not os.path.basename(name).startswith(FRAME_PREFIX[base]):
                    skipped += 1
                    continue
                redirects[name] = f"{new_dir}/{target}.png"
                n_frames += 1
        if base in PADDED_BASES:
            f = os.path.join(unit_src, pdir, f"{stem}.png")
            dest = f"{PADDED_DIR_NEW}/{up_dir}/{new_stem}.png"
            pads.append((f, dest, PADDED_BASES[base]))
            redirects[base] = dest
            n_frames += 1
        report.append(f"{key:34} -> {base:42} {n_frames:3} frames redirected, {skipped} left alone")

    # Units that no unit_type reads (scenario-defined, or the image name is built by a macro): the
    # upstream frames are the files of the same folder named after the base image, and the role of
    # each comes from its name (attack-N, defend-N, death...), since there is no animation to read.
    pack_set = set(pack)
    for entry, base in EXTRA_BY_NAME:
        if entry in pack_set and base in data_images and (entry, base) not in by_name:
            by_name.append((entry, base))
        else:
            print(f"EXTRA_BY_NAME not applied: {entry} -> {base}")
    wired = {e for e, _ in by_name}
    unmatched = [u for u in unmatched if u[0] not in wired]
    stems_by_dir = defaultdict(list)
    for entry, base in by_name:
        stems_by_dir[os.path.dirname(base)].append(os.path.basename(base)[:-4])
    for entry, base in sorted(by_name):
        pdir, stem = os.path.split(entry)
        up_dir = os.path.dirname(base)[len("units/"):]
        new_dir = f"{UNIT_DIR_NEW}/{up_dir}".rstrip("/")
        for suffix in ("", "-attack-1", "-attack-2", "-attack-3", "-defend-1", "-defend-2"):
            for res in (("", "@2x") if args.with_2x else ("",)):
                f = os.path.join(unit_src, pdir, f"{stem}{suffix}{res}.png")
                if os.path.exists(f):
                    copies.append((f, f"{new_dir}/{stem}{suffix}{res}.png"))
                elif res == "":
                    report.append(f"missing {f}")
        mine = {}
        ustem = os.path.basename(base)[:-4]    # the upstream name (the pack's may differ: an alias)
        for name in data_images:
            if os.path.dirname(name) != os.path.dirname(base):
                continue
            fn = os.path.basename(name)[:-4]
            owner = max((t for t in stems_by_dir[os.path.dirname(base)]
                         if fn == t or re.match(re.escape(t) + r"[-_\d]", fn)), key=len, default=None)
            # shadow/mask/glow layers are effects, not the body (D121): zombie-falcon-shadow.png keeps its art
            if base in FRAME_DENY and os.path.basename(name).startswith(FRAME_DENY[base]):
                continue
            if owner == ustem and name not in EXTRA_EXCLUDE and not AUX_IMAGE_RE.search(os.path.basename(name)):
                mine[name] = fn
        attacks = [fn for fn in mine.values() if "attack" in fn[len(ustem):]]
        n_attack = max([int((re.findall(r"\d+", fn[len(ustem):]) or ["1"])[0]) for fn in attacks] or [1])
        for name, fn in mine.items():
            rest = fn[len(ustem):]
            if "attack" in rest:
                idx = int((re.findall(r"\d+", rest) or ["1"])[0]) - 1
                k = 2 if n_attack == 1 else min(2, idx * 3 // n_attack) + 1
                target = f"{stem}-attack-{k}"
            elif "defend" in rest or "death" in rest:
                target = f"{stem}-defend-2" if re.search(r"defend-?2|death", rest) else f"{stem}-defend-1"
            else:
                target = stem
            redirects[name] = f"{new_dir}/{target}.png"
        report.append(f"{entry:34} -> {base:42} {len(mine):3} frames redirected (by file name)")

    # Portraits
    portrait_src = os.path.join(src, "portraits")
    portraits = []
    no_portrait = []
    for dp, _, fns in os.walk(portrait_src):
        for fn in sorted(fns):
            if not fn.endswith(".png"):
                continue
            rel = os.path.relpath(os.path.join(dp, fn), portrait_src)
            name = PORTRAIT_ALIASES.get(rel[:-4], rel[:-4])
            # the upstream portraits are .webp (core) or .png (some campaigns): keep its extension
            ext = next((e for e in ("webp", "png") if upstream_image(f"portraits/{name}.{e}")), None)
            if ext:
                portraits.append((os.path.join(dp, fn), name, ext))
                redirects[f"portraits/{name}.{ext}"] = f"{PORTRAIT_DIR_NEW}/{name}.{ext}"
            else:
                no_portrait.append(rel)

    print("\n".join(report))
    for k, a, b in redirects.conflicts:
        print(f"CONFLICT {k}: {a} replaced by {b}")
    print(f"\n{len(pack) - len(unmatched)}/{len(pack)} units matched, {len(redirects)} redirects, "
          f"{len(copies)} sprite files, {len(portraits)} portraits")
    for key, c in unmatched:
        print(f"UNMATCHED unit {key} {c}")
    for rel in no_portrait:
        print(f"UNMATCHED portrait {rel}")
    # Two pack units that land on the same file: the last copy wins, silently. This is how an old
    # "deathsquire" pack buried the corrected "death-squire" (same upstream unit, two spellings).
    # Drop the old name from the source folder, or list it in SUPERSEDED, and rerun.
    first = {}
    clashes = 0
    for f, rel in copies:
        if rel in first and not filecmp.cmp(first[rel], f, shallow=False):
            clashes += 1
            print(f"COPY CONFLICT {rel}: {os.path.relpath(first[rel], src)} replaced by {os.path.relpath(f, src)}")
        first[rel] = f
    print(f"{clashes} copy conflicts")
    if args.dry_run:
        return

    out = os.path.join(root, "data/westnorth/images")
    if not args.merge:
        for d in (UNIT_DIR_NEW, PORTRAIT_DIR_NEW, PADDED_DIR_NEW):
            shutil.rmtree(os.path.join(out, d), ignore_errors=True)
    for f, rel in copies:
        dest = os.path.join(out, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(f, dest)
    for f, rel, (cw, ch, x, y) in pads:
        dest = os.path.join(out, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        canvas.paste(Image.open(f).convert("RGBA"), (x, y))
        canvas.save(dest, "PNG", optimize=True)
    for f, rel, ext in portraits:
        dest = os.path.join(out, PORTRAIT_DIR_NEW, f"{rel}.{ext}")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        img = Image.open(f).convert("RGBA")
        if ext == "webp":
            img.save(dest, "WEBP", quality=92, alpha_quality=100, method=6)
        else:
            img.save(dest, "PNG", optimize=True)
    if args.merge:
        # Lines of the old table whose requested path the new batch does not redirect stay as they were.
        with open(os.path.join(root, REDIRECTS), encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("#") or " " not in line.strip():
                    continue
                k, v = line.rstrip("\n").split(" ", 1)
                redirects.setdefault(k, v)
    with open(os.path.join(root, REDIRECTS), "w", encoding="utf-8") as fh:
        fh.write("# Westnorth: image redirects, generated by utils/westnorth/integrate_upstream_sprites.py.\n"
                 "# \"<requested path> <replacement path>\" (paths relative to images/), applied by\n"
                 "# filesystem::get_binary_file_location. Empty this file to get the upstream art back.\n")
        for k in sorted(redirects):
            fh.write(f"{k} {redirects[k]}\n")


if __name__ == "__main__":
    sys.exit(main())
