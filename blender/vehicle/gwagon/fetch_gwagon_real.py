#!/usr/bin/env python3
"""Fetch the real G-Class source model for VEH_GWAGON_01 (Agent 1).

Downloads the CC-BY 4.0 "Gelandewagen G-Class" multi-part model by Anatoliy
Larsen (Vorobej72), Thingiverse thing:4807995, from its archive.org mirror,
and extracts only what the build needs:

    assets/vehicle/VEH_GWAGON_01/src_thingiverse_4807995/
        files/Gelandewagen_G-Class_v57.stl   (assembled body, 417k tris)
        README.txt  LICENSE.txt              (author's files, kept for the record)

The archive.org item record says CC-BY 4.0; the LICENSE.txt inside the author's
zip says "cc-sa". Both files are kept as evidence. See DECISIONS.md D-029.

Usage (no login, no API key):
    python3 blender/vehicle/gwagon/fetch_gwagon_real.py
    python3 blender/vehicle/gwagon/fetch_gwagon_real.py --all   # all print parts too
"""
from __future__ import annotations

import argparse
import hashlib
import os
import sys
import urllib.request
import zipfile

ITEM = "thingiverse-4807995"
ZIP_URL = "https://archive.org/download/thingiverse-4807995/_4807995.zip"
STL_NAME = "Gelandewagen_G-Class_v57.stl"
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
DEST = os.path.join(REPO, "assets", "vehicle", "VEH_GWAGON_01", "src_thingiverse_4807995")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main(argv=None):
    p = argparse.ArgumentParser(description="Fetch the real G-Class STL (CC-BY)")
    p.add_argument("--all", action="store_true", help="extract every print part")
    p.add_argument("--force", action="store_true")
    args = p.parse_args(argv)

    stl_path = os.path.join(DEST, "files", STL_NAME)
    if os.path.exists(stl_path) and not args.force:
        print("already present:", stl_path)
        print("sha256:", sha256(stl_path))
        return 0

    os.makedirs(os.path.join(DEST, "files"), exist_ok=True)
    tmp = os.path.join(DEST, "_4807995.zip")
    print("downloading", ZIP_URL)
    req = urllib.request.Request(ZIP_URL, headers={"User-Agent": "THE-LAST-MILE-agent1/1.0"})
    with urllib.request.urlopen(req, timeout=180) as r, open(tmp, "wb") as out:
        while True:
            block = r.read(1 << 20)
            if not block:
                break
            out.write(block)
    print("zip bytes:", os.path.getsize(tmp), "sha256:", sha256(tmp))

    with zipfile.ZipFile(tmp) as z:
        for info in z.infolist():
            name = info.filename
            if info.is_dir():
                continue
            base = os.path.basename(name)
            keep = (base in (STL_NAME, "README.txt", "LICENSE.txt")) or \
                   (args.all and name.startswith("files/") and base.lower().endswith(".stl"))
            if not keep:
                continue
            target = os.path.join(DEST, name.replace("/", os.sep))
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with z.open(info) as src, open(target, "wb") as dst:
                dst.write(src.read())
            print("extracted", name, info.file_size)
    os.remove(tmp)
    if not os.path.exists(stl_path):
        print("ERROR: STL not found in the zip", file=sys.stderr)
        return 1
    print("done. STL sha256:", sha256(stl_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
