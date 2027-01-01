"""Verify README-black-clover.md and assets/grimoire/ without modifying the existing README.md."""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README-black-clover.md"
GRIMOIRE_DIR = ROOT / "assets" / "grimoire"
CYBER_TOKENS = ["#00f0ff", "#a855f7", "#ec4899", "cybergrid", "cyberpunk", "tech-stack.svg", "hero-banner.svg"]


def main() -> int:
    errors: list[str] = []

    if not README.exists():
        print("FAIL: README-black-clover.md missing")
        return 1

    # Confirm original README.md is intact
    orig = ROOT / "README.md"
    if not orig.exists():
        errors.append("Original README.md is missing!")

    # Config JSON valid
    cfg_path = ROOT / "config" / "grimoire.json"
    if not cfg_path.exists():
        errors.append("Missing config/grimoire.json")
    else:
        try:
            json.loads(cfg_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid config/grimoire.json: {exc}")

    # Check README-black-clover.md
    text = README.read_text(encoding="utf-8")
    if re.search(r"<script\b", text, re.IGNORECASE):
        errors.append("README-black-clover.md contains forbidden <script> tag")
    for tok in CYBER_TOKENS:
        if tok.lower() in text.lower():
            errors.append(f"README-black-clover.md contains leftover cyberpunk reference: {tok}")

    local_refs = set(re.findall(r'src=["\'](\.?/?assets/[^"\']+)["\']', text))
    local_refs.update(re.findall(r'!\[[^\]]*\]\((\.?/?assets/[^)]+)\)', text))
    for ref in sorted(local_refs):
        clean = ref.lstrip("./")
        if not (ROOT / clean).exists():
            errors.append(f"README-black-clover.md references missing asset: {ref}")

    # Verify SVG files in assets/grimoire/
    svgs = sorted(GRIMOIRE_DIR.glob("*.svg"))
    for svg in svgs:
        raw = svg.read_text(encoding="utf-8")
        try:
            root = ET.fromstring(raw)
        except ET.ParseError as exc:
            errors.append(f"Malformed SVG XML in {svg.name}: {exc}")
            continue
        if "viewBox" not in root.attrib:
            errors.append(f"{svg.name}: missing viewBox")
        if re.search(r"<script\b", raw, re.IGNORECASE):
            errors.append(f"{svg.name}: forbidden <script> tag")
        if "@import" in raw:
            errors.append(f"{svg.name}: external @import blocked by GitHub")
        if "prefers-reduced-motion" not in raw:
            errors.append(f"{svg.name}: missing prefers-reduced-motion fallback")
        for tok in ["#00f0ff", "#a855f7", "#ec4899"]:
            if tok in raw.lower():
                errors.append(f"{svg.name}: contains cyberpunk accent {tok}")

    hrefs = re.findall(r'href=["\']([^"\']*)["\']', text)
    for h in hrefs:
        if not h or h == "#":
            errors.append(f"Invalid empty/placeholder href: {h!r}")

    print(f"Grimoire check: {len(svgs)} SVGs | {len(local_refs)} asset refs | {len(hrefs)} HTML links")
    if errors:
        print("\nFAILURES:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("ALL GRIMOIRE CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
