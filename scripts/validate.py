#!/usr/bin/env python3
"""Validate the Dari / Iranian Persian differences dataset.

Checks the public API file, the manifest and the paged chunks:
format, required fields, allowed values, ID scheme, source references,
Persian script hygiene and duplicates. Exits non-zero on any error.

Usage: python3 scripts/validate.py
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = ROOT / "api" / "dari-persian-differences"
MANIFEST = ROOT / "api" / "manifest.json"

KINDS = {"lexical", "usage", "semantic", "pronunciation", "colloquial", "spelling"}
STATUSES = {"sourced", "needs-review"}
ID_RE = re.compile(r"^dpd-\d{3,}$")
ZWNJ = "\u200c"

errors = []


def err(msg):
    errors.append(msg)


def norm(text, fold_alef=True):
    """Normalise Persian text for duplicate detection."""
    text = text.replace("ي", "ی").replace("ى", "ی").replace("ك", "ک")
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    for ch in (ZWNJ, " ", "\u200e", "\u200f"):
        text = text.replace(ch, "")
    for a, b in (("ة", "ه"), ("أ", "ا"), ("إ", "ا"), ("ۀ", "ه")):
        text = text.replace(a, b)
    if fold_alef:
        text = text.replace("آ", "ا")
    return text


def nonempty_str(value):
    return isinstance(value, str) and value.strip() != ""


def main():
    data = json.loads(API.read_text(encoding="utf-8"))
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

    for key in ("version", "updatedAt", "sourceNote", "count", "sources", "entries"):
        if key not in data:
            err(f"API file: missing top-level key '{key}'")
    entries = data.get("entries", [])
    source_ids = set()
    for s in data.get("sources", []):
        if not nonempty_str(s.get("id")) or not nonempty_str(s.get("url")):
            err(f"source without id or url: {s}")
        if s.get("id") in source_ids:
            err(f"duplicate source id {s.get('id')}")
        source_ids.add(s.get("id"))

    if data.get("count") != len(entries):
        err(f"count is {data.get('count')} but there are {len(entries)} entries")
    if manifest.get("count") != len(entries):
        err(f"manifest count is {manifest.get('count')} but there are {len(entries)} entries")
    if manifest.get("updatedAt") != data.get("updatedAt"):
        err("manifest updatedAt differs from API updatedAt")

    ids = set()
    pairs = {}
    used_sources = set()
    for i, e in enumerate(entries, start=1):
        where = e.get("id", f"#{i}")
        expected = f"dpd-{i:03d}"
        if e.get("id") != expected:
            err(f"{where}: expected id {expected} (IDs must be sequential)")
        if not ID_RE.match(str(e.get("id", ""))):
            err(f"{where}: bad id format")
        if e.get("id") in ids:
            err(f"{where}: duplicate id")
        ids.add(e.get("id"))
        if e.get("kind") not in KINDS:
            err(f"{where}: unknown kind '{e.get('kind')}'")
        if e.get("status") not in STATUSES:
            err(f"{where}: unknown status '{e.get('status')}'")
        for field, subs in (("meaning", ("fa", "en")), ("dari", ("text", "roman")), ("iran", ("text", "roman"))):
            obj = e.get(field)
            if not isinstance(obj, dict):
                err(f"{where}: '{field}' must be an object")
                continue
            for sub in subs:
                if not nonempty_str(obj.get(sub)):
                    err(f"{where}: '{field}.{sub}' is empty")
        if not isinstance(e.get("note"), str):
            err(f"{where}: 'note' must be a string")
        srcs = e.get("sources")
        if not isinstance(srcs, list) or not srcs:
            err(f"{where}: needs at least one source")
        else:
            for s in srcs:
                used_sources.add(s)
                if s not in source_ids:
                    err(f"{where}: unknown source '{s}'")
        persian = [
            str(x) for x in (e.get("meaning", {}).get("fa"), e.get("dari", {}).get("text"), e.get("iran", {}).get("text"), e.get("note"))
        ]
        if any(re.search("[يكى]", x) for x in persian):
            err(f"{where}: Arabic ي/ك/ى found; use Persian ی/ک")
        if any(re.search(r"(?<![\u0600-\u06FF\u200c])(ن?می) (?=[\u0600-\u06FF]{2,})", x) for x in persian[1:3]):
            err(f"{where}: verb prefix «می» should be joined with ZWNJ, not a space")
        if e.get("kind") != "pronunciation" and e.get("kind") != "colloquial":
            key = (norm(e.get("dari", {}).get("text", ""), False), norm(e.get("iran", {}).get("text", ""), False))
            if key[0] == key[1] and e.get("kind") not in ("usage",):
                err(f"{where}: Dari and Iranian forms are identical for kind '{e.get('kind')}'")
        key = (e.get("kind"), norm(e.get("dari", {}).get("text", "")), norm(e.get("iran", {}).get("text", "")), e.get("dari", {}).get("roman"))
        if key in pairs:
            err(f"{where}: duplicate of {pairs[key]}")
        pairs[key] = where

    unused = {s["id"] for s in data.get("sources", []) if not str(s.get("use", "")).startswith("reference")} - used_sources
    for s in sorted(unused):
        err(f"source '{s}' is marked as data but no entry uses it")

    # pages must reproduce the full list in order
    paged = []
    for p in manifest.get("pages", []):
        path = ROOT / p["url"].lstrip("./")
        chunk = json.loads(path.read_text(encoding="utf-8"))
        if len(chunk) != p.get("count"):
            err(f"{p['url']}: manifest says {p.get('count')} records, file has {len(chunk)}")
        if len(chunk) > manifest.get("pageSize", 25):
            err(f"{p['url']}: more records than pageSize")
        paged.extend(chunk)
    if paged != entries:
        err("paged chunks in api/data do not match the entries in the API file")

    if errors:
        print(f"FAILED: {len(errors)} problem(s)")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    kinds = {}
    for e in entries:
        kinds[e["kind"]] = kinds.get(e["kind"], 0) + 1
    print(f"OK: {len(entries)} entries, {len(source_ids)} sources, {len(manifest['pages'])} pages")
    for k in sorted(kinds):
        print(f"  {k}: {kinds[k]}")


if __name__ == "__main__":
    main()
