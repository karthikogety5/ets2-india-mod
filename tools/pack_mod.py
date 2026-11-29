#!/usr/bin/env python3
"""Package mod_package/ into dist/india_tirupati_hyd.scs using ZIP_STORED (0% compression)."""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MOD_ROOT = REPO_ROOT / "mod_package"
OUT_FILE = REPO_ROOT / "dist" / "india_tirupati_hyd.scs"


def main() -> int:
    if not MOD_ROOT.exists():
        print(f"ERROR: {MOD_ROOT} not found", file=sys.stderr)
        return 1

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in MOD_ROOT.rglob("*") if p.is_file() and p.name != ".DS_Store")

    with zipfile.ZipFile(OUT_FILE, mode="w", compression=zipfile.ZIP_STORED) as zf:
        for file_path in files:
            arcname = file_path.relative_to(MOD_ROOT).as_posix()
            zf.write(file_path, arcname=arcname)

    size_kb = OUT_FILE.stat().st_size / 1024.0
    print(f"Packed {len(files)} files -> {OUT_FILE} ({size_kb:.1f} KB, Store/0% compression)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
