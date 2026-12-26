#!/usr/bin/env python3
"""Build Aster's three pack_*.zip files from this repository's packs/ directories.

Usage:
    python3 tools/build_packs.py /path/to/aster [--out DIR]

Without --out, writes to <aster>/app/src/main/assets/packs/pack_{emil,matt,nagi}.zip.
The output is deterministic: sorted paths, fixed timestamp 2026-12-26 00:00:00,
0644 permissions, deflate compression.
"""
import argparse
import hashlib
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKS = [
    ("emil-skills", "pack_emil.zip"),
    ("matt-skills", "pack_matt.zip"),
    ("nagi-skills", "pack_nagi.zip"),
]
FIXED_DATE = (2026, 12, 26, 0, 0, 0)


def build(src_dir, out_path):
    files = []
    for base, _, names in os.walk(src_dir):
        for name in names:
            if not name.endswith(".md"):
                continue
            full = os.path.join(base, name)
            rel = os.path.relpath(full, src_dir).replace(os.sep, "/")
            files.append((rel, full))
    files.sort()
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel, full in files:
            zi = zipfile.ZipInfo(rel, date_time=FIXED_DATE)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            z.writestr(zi, open(full, "rb").read())
    return len(files), sum(os.path.getsize(f) for _, f in files), hashlib.sha256(open(out_path, "rb").read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("aster", help="path to the Aster project root")
    ap.add_argument("--out", help="optional output directory (default: <aster>/app/src/main/assets/packs)")
    args = ap.parse_args()
    out_dir = args.out or os.path.join(args.aster, "app", "src", "main", "assets", "packs")
    if not args.out and not os.path.isdir(os.path.join(args.aster, "app", "src", "main")):
        sys.exit("not an Aster project (missing app/src/main): %s" % args.aster)
    os.makedirs(out_dir, exist_ok=True)
    for pid, zipname in PACKS:
        src = os.path.join(ROOT, "packs", pid)
        if not os.path.isdir(src):
            sys.exit("missing source pack: %s" % src)
        docs, raw_bytes, sha = build(src, os.path.join(out_dir, zipname))
        print("%-12s -> %s docs=%d bytes=%d sha256=%s" % (pid, os.path.join(out_dir, zipname), docs, raw_bytes, sha))


if __name__ == "__main__":
    main()