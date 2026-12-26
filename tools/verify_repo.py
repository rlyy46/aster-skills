#!/usr/bin/env python3
"""Validate that packs/ directories match catalogs/*.json and the expected skill layout."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED_PACKS = {
    "emil-skills": {"zip": "pack_emil.zip", "docs": 37, "bytes": 413492},
    "matt-skills": {"zip": "pack_matt.zip", "docs": 113, "bytes": 677499},
    "nagi-skills": {"zip": "pack_nagi.zip", "docs": 11, "bytes": 41044},
}
EXPECTED_SKILL_COUNTS = {"emil": 23, "matt": 39, "nagi": 8}
EXPECTED_DEFAULTS = 10
NAGI_COMMANDS = {
    "team": "nagi:team",
    "setup-team": "nagi:setup-team",
    "grill": "nagi:grill",
    "architect": "nagi:architect",
    "prove-it": "nagi:prove-it",
    "de-slop": "nagi:de-slop",
    "tidy": "nagi:tidy",
    "checkup": "nagi:checkup",
}


def fail(errors, msg):
    errors.append(msg)
    print("FAIL:", msg)


def main():
    errors = []
    kc = json.load(open(os.path.join(ROOT, "catalogs", "knowledge_catalog.json"), encoding="utf-8"))
    sc = json.load(open(os.path.join(ROOT, "catalogs", "skills_catalog.json"), encoding="utf-8"))
    if kc.get("version") != 1:
        fail(errors, "knowledge_catalog version is not 1")
    if sc.get("version") != 1:
        fail(errors, "skills_catalog version is not 1")

    kpacks = {p["id"]: p for p in kc.get("packs", [])}
    if set(kpacks) != set(EXPECTED_PACKS):
        fail(errors, "knowledge_catalog pack ids %s != %s" % (sorted(kpacks), sorted(EXPECTED_PACKS)))

    for pid, exp in EXPECTED_PACKS.items():
        p = kpacks.get(pid)
        if not p:
            continue
        pdir = os.path.join(ROOT, "packs", pid)
        if not os.path.isdir(pdir):
            fail(errors, "missing pack directory: packs/%s" % pid)
            continue
        if p.get("asset") != "packs/" + exp["zip"]:
            fail(errors, "%s asset %r != packs/%s" % (pid, p.get("asset"), exp["zip"]))
        md = []
        for base, _, files in os.walk(pdir):
            for name in files:
                full = os.path.join(base, name)
                if name.endswith(".md"):
                    md.append(full)
        actual_bytes = sum(os.path.getsize(f) for f in md)
        if len(md) != p.get("docCount") or len(md) != exp["docs"]:
            fail(errors, "%s docs catalog=%s expected=%s actual=%d" % (pid, p.get("docCount"), exp["docs"], len(md)))
        if actual_bytes != p.get("bytes") or actual_bytes != exp["bytes"]:
            fail(errors, "%s bytes catalog=%s expected=%s actual=%d" % (pid, p.get("bytes"), exp["bytes"], actual_bytes))
        if not os.path.isfile(os.path.join(pdir, "LICENSE.md")):
            fail(errors, "%s missing LICENSE.md" % pid)
        print("ok  %-12s docs=%-3d bytes=%-7d license=yes" % (pid, len(md), actual_bytes))

    # Every non-md file is unexpected in the current snapshot.
    for pid in EXPECTED_PACKS:
        pdir = os.path.join(ROOT, "packs", pid)
        if not os.path.isdir(pdir):
            continue
        for base, _, files in os.walk(pdir):
            for name in files:
                if not name.endswith(".md"):
                    fail(errors, "unexpected non-markdown file in packs/%s: %s" % (pid, os.path.relpath(os.path.join(base, name), ROOT)))

    # Skills catalog checks.
    spacks = {p["id"]: p for p in sc.get("packs", [])}
    if set(spacks) != set(EXPECTED_SKILL_COUNTS):
        fail(errors, "skills_catalog pack keys %s" % sorted(spacks))
    skills = sc.get("skills", [])
    counts = {}
    for s in skills:
        counts[s.get("pack")] = counts.get(s.get("pack"), 0) + 1
        if not s.get("id", "").startswith(s.get("pack", "") + ":"):
            fail(errors, "skill id mismatch: %r" % s.get("id"))
        files = s.get("files") or ["SKILL.md"]
        # Resolve skill directory using the catalog's internal pack key.
        pkey = s.get("pack")
        pid = {"emil": "emil-skills", "matt": "matt-skills", "nagi": "nagi-skills"}.get(pkey)
        if not pid:
            continue
        sdir = os.path.join(ROOT, "packs", pid, s.get("dir", ""))
        for rel in files:
            # Aster content packs ship Markdown only; upstream non-Markdown
            # attachments stay listed in the catalog (see docs/ADAPTATION.md).
            if not rel.endswith(".md"):
                continue
            if not os.path.isfile(os.path.join(sdir, rel)):
                fail(errors, "missing skill file %s/%s/%s" % (pid, s.get("dir", ""), rel))
    for pack, want in EXPECTED_SKILL_COUNTS.items():
        if counts.get(pack, 0) != want:
            fail(errors, "skills count %s = %s, expected %d" % (pack, counts.get(pack, 0), want))
    defaults = [s for s in skills if s.get("default")]
    if len(defaults) != EXPECTED_DEFAULTS:
        fail(errors, "default-enabled skills = %d, expected %d" % (len(defaults), EXPECTED_DEFAULTS))
    ids = {s.get("id") for s in skills}
    for cmd, sid in NAGI_COMMANDS.items():
        if sid not in ids:
            fail(errors, "missing Nagi skill id %s for /%s" % (sid, cmd))
    nagi_skills = {s["name"] for s in skills if s.get("pack") == "nagi"}
    if nagi_skills != set(NAGI_COMMANDS):
        fail(errors, "Nagi skill names %s != %s" % (sorted(nagi_skills), sorted(NAGI_COMMANDS)))
    # Nagi license must keep both copyright notices.
    lic = open(os.path.join(ROOT, "packs", "nagi-skills", "LICENSE.md"), encoding="utf-8").read()
    if "Copyright (c) 2026 Nagi Studio" not in lic or "Copyright (c) 2026 Matt Pocock" not in lic:
        fail(errors, "nagi LICENSE.md must contain both Nagi Studio and Matt Pocock copyright notices")

    print("skills total=%d default=%d counts=%s" % (len(skills), len(defaults), counts))
    if errors:
        print("\n%d problem(s) found" % len(errors))
        return 1
    print("ALL OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())