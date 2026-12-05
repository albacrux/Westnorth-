#!/usr/bin/env python3
# Westnorth: hand untranslated pt-BR strings to Gemini and bring the answer back.
#
#   export  <domain> <outdir> [--max-chars N] [--prefix H]
#       Writes <outdir>/<domain>-lote-NN.txt (input for Gemini) and
#       <outdir>/<domain>-manifest.json (id -> msgid). Takes every entry of
#       po/<domain>/pt_BR.po that is untranslated or fuzzy.
#   import  <domain> <manifest.json> <answer.txt>...
#       Reads Gemini's answers, validates markup, and writes the valid ones to
#       utils/westnorth/translations/<domain>-gemini.py (merged with what is already
#       there). Invalid or missing ids go to <answer>.erros.txt in the same format as the
#       export, ready to be sent back to Gemini.
#
# Both sides use the same plain-text format, one block per string:
#   ### H001
#   <text, real line breaks>
# After that run utils/westnorth/apply_translations.py.
import json
import os
import re
import runpy
import sys

import polib  # pip install polib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TR_DIR = os.path.join(ROOT, "utils/westnorth/translations")

# Things that must come out of the translation exactly as they went in.
TOKEN_RE = re.compile(r"<[^>]+>|\{[^{}]*\}|\$\w+|%\d*\$?[sdif]|\[[^\]]*\]|\\n")
FENCE_RE = re.compile(r"^```\w*\s*$")


def pending_entries(domain):
    po = polib.pofile(os.path.join(ROOT, "po", domain, "pt_BR.po"))
    out = []
    for e in po:
        if e.obsolete or e.msgid_plural or e.msgctxt:
            continue
        if not e.msgstr or "fuzzy" in e.flags:
            out.append(e)
    return out


def block(ident, text):
    return f"### {ident}\n{text}\n"


def parse_blocks(text):
    """Parses '### ID' blocks; returns {id: text}. Tolerates ``` fences around the answer."""
    lines = [ln for ln in text.replace("\r\n", "\n").split("\n") if not FENCE_RE.match(ln)]
    blocks, cur, buf = {}, None, []
    for ln in lines:
        # The prompt lets Gemini end the answer with "DÚVIDAS: ..." or "CONTINUA": that is not part of
        # the last translation.
        if cur is not None and re.match(r"^(DÚVIDAS:|CONTINUA\s*$)", ln):
            blocks[cur] = "\n".join(buf).strip("\n")
            cur, buf = None, []
            continue
        m = re.match(r"^###\s+([A-Za-z]+\d+)\s*$", ln)
        if m:
            if cur is not None:
                blocks[cur] = "\n".join(buf).strip("\n")
            cur, buf = m.group(1), []
        elif cur is not None:
            buf.append(ln)
    if cur is not None:
        blocks[cur] = "\n".join(buf).strip("\n")
    return blocks


def export(domain, outdir, max_chars=12000, prefix="H"):
    entries = pending_entries(domain)
    os.makedirs(outdir, exist_ok=True)
    manifest, batches, cur, size = {}, [], [], 0
    for n, e in enumerate(entries, 1):
        ident = f"{prefix}{n:03d}"
        manifest[ident] = e.msgid
        text = e.msgid.strip("\n")
        if cur and size + len(text) > max_chars:
            batches.append(cur)
            cur, size = [], 0
        cur.append((ident, text))
        size += len(text)
    if cur:
        batches.append(cur)
    for i, b in enumerate(batches, 1):
        path = os.path.join(outdir, f"{domain}-lote-{i:02d}.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(block(ident, text) for ident, text in b))
        print(f"{path}: {len(b)} textos, {sum(len(t) for _, t in b)} caracteres")
    with open(os.path.join(outdir, f"{domain}-manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print(f"{len(manifest)} textos em {len(batches)} lotes")


def check(src, dst):
    """Returns a list of problems in translation dst of source src."""
    problems = []
    a = sorted(TOKEN_RE.findall(src))
    b = sorted(TOKEN_RE.findall(dst))
    if a != b:
        missing = [t for t in a if t not in b]
        extra = [t for t in b if t not in a]
        if missing:
            problems.append(f"marcação faltando ou alterada: {missing[:4]}")
        if extra:
            problems.append(f"marcação nova: {extra[:4]}")
    if src.count("\n") != dst.count("\n"):
        problems.append(f"quebras de linha: {src.count(chr(10))} no original, {dst.count(chr(10))} na tradução")
    if src.count("•") != dst.count("•"):
        problems.append("número de marcadores • diferente")
    if dst.strip() == src.strip() and len(src) > 40:
        problems.append("igual ao original (não traduzido)")
    if not dst.strip():
        problems.append("vazio")
    return problems


def import_answers(domain, manifest_path, answers):
    with open(manifest_path, encoding="utf-8") as f:
        manifest = json.load(f)
    got = {}
    for path in answers:
        with open(path, encoding="utf-8") as f:
            got.update(parse_blocks(f.read()))
    out_path = os.path.join(TR_DIR, f"{domain}-gemini.py")
    done = runpy.run_path(out_path)["T"] if os.path.exists(out_path) else {}
    bad = []
    for ident, msgid in manifest.items():
        if msgid in done:
            continue
        if ident not in got:
            bad.append((ident, msgid, "ausente na resposta"))
            continue
        lead = msgid[: len(msgid) - len(msgid.lstrip("\n"))]
        trail = msgid[len(msgid.rstrip("\n")):]
        dst = got[ident]
        # Answers copied through a Google Doc come back with every blank line doubled: when the
        # original has no run of 3+ newlines, collapse the ones in the answer (nothing is lost).
        if "\n\n\n" not in msgid:
            dst = re.sub(r"\n{3,}", "\n\n", dst)
        problems = check(msgid.strip("\n"), dst)
        if problems:
            bad.append((ident, msgid, "; ".join(problems)))
        else:
            done[msgid] = lead + dst + trail
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f'# Westnorth: pt-BR for domain "{domain}", written by Gemini and validated by\n')
        f.write("# utils/westnorth/gemini_translations.py import.\nT = {\n")
        for k, v in done.items():
            f.write(f"{k!r}:\n    {v!r},\n")
        f.write("}\n")
    print(f"{len(done)} traduções em {out_path}")
    if bad:
        err = answers[-1] + ".erros.txt"
        with open(err, "w", encoding="utf-8") as f:
            for ident, msgid, why in bad:
                f.write(f"<!-- problema: {why} -->\n")
                f.write(block(ident, msgid.strip("\n")) + "\n")
        for ident, _, why in bad:
            print(f"  {ident}: {why}")
        print(f"{len(bad)} a refazer: {err}")
        return 1
    return 0


def main(argv):
    if len(argv) >= 3 and argv[0] == "export":
        kw = {}
        rest = argv[3:]
        while rest:
            if rest[0] == "--max-chars":
                kw["max_chars"] = int(rest[1])
            elif rest[0] == "--prefix":
                kw["prefix"] = rest[1]
            rest = rest[2:]
        export(argv[1], argv[2], **kw)
        return 0
    if len(argv) >= 4 and argv[0] == "import":
        return import_answers(argv[1], argv[2], argv[3:])
    with open(__file__, encoding="utf-8") as f:
        print("".join(ln[2:] for ln in f.readlines()[1:25] if ln.startswith("#")))
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
