#!/usr/bin/env python3
"""Validate ETS2 .sii and .sui files for balanced braces, @include paths, and localization keys."""

from __future__ import annotations

import re
import sys
from pathlib import Path

MOD_ROOT = Path(__file__).resolve().parent.parent / "mod_package"
INCLUDE_RE = re.compile(r'^\s*@include\s+"([^"]+)"', re.MULTILINE)
TOKEN_RE = re.compile(r"@@([a-z0-9_]+)@@")
LOCALE_KEY_RE = re.compile(r'^\s*key\[\]:\s*"([^"]+)"', re.MULTILINE)

# Built-in ETS2 localization tokens provided by base game
BUILTIN_TOKENS = {"hp", "kw", "nm", "rpm"}


def strip_comments(text: str) -> str:
    """Remove # and // line comments for brace counting."""
    lines = []
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("#") or stripped.startswith("//"):
            continue
        lines.append(line)
    return "\n".join(lines)


def check_braces(path: Path, text: str) -> list[str]:
    """Verify balanced curly braces in an SII/SUI file."""
    cleaned = strip_comments(text)
    depth = 0
    for ch in cleaned:
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                return [f"{path.relative_to(MOD_ROOT)}: unexpected closing '}}'"]
    if depth != 0:
        return [f"{path.relative_to(MOD_ROOT)}: unclosed '{{' (depth={depth})"]
    return []


def check_includes(path: Path, text: str) -> list[str]:
    """Verify every @include target exists relative to the file's directory."""
    errors = []
    for match in INCLUDE_RE.finditer(text):
        rel_target = match.group(1)
        target_path = (path.parent / rel_target).resolve()
        if not target_path.exists():
            errors.append(
                f"{path.relative_to(MOD_ROOT)}: broken @include \"{rel_target}\""
            )
    return errors


def load_locale_keys() -> dict[str, set[str]]:
    """Collect defined keys per locale folder."""
    locales: dict[str, set[str]] = {}
    locale_dir = MOD_ROOT / "locale"
    if not locale_dir.exists():
        return locales

    for lang_dir in locale_dir.iterdir():
        if not lang_dir.is_dir():
            continue
        keys: set[str] = set()
        for sii_file in lang_dir.glob("*.sii"):
            keys.update(LOCALE_KEY_RE.findall(sii_file.read_text(encoding="utf-8")))
        locales[lang_dir.name] = keys
    return locales


def main() -> int:
    if not MOD_ROOT.exists():
        print(f"ERROR: {MOD_ROOT} not found", file=sys.stderr)
        return 1

    sii_files = sorted(list(MOD_ROOT.rglob("*.sii")) + list(MOD_ROOT.rglob("*.sui")))
    errors: list[str] = []
    used_tokens: set[str] = set()

    for file_path in sii_files:
        text = file_path.read_text(encoding="utf-8")
        if file_path.suffix == ".sii" and "SiiNunit" not in text:
            errors.append(f"{file_path.relative_to(MOD_ROOT)}: missing SiiNunit header")
        errors.extend(check_braces(file_path, text))
        errors.extend(check_includes(file_path, text))
        used_tokens.update(TOKEN_RE.findall(text))

    locales = load_locale_keys()
    for lang, keys in locales.items():
        missing = sorted((used_tokens - BUILTIN_TOKENS) - keys)
        for token in missing:
            errors.append(f"locale/{lang}: missing translation key '{token}'")

    if errors:
        print("Validation FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"Validation PASSED: {len(sii_files)} SII/SUI files checked, 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
