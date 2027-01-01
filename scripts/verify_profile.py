"""Automated verification for the GitHub profile README, SVG assets, configs, and workflows."""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
README = ROOT / "README.md"
CONFIG = ROOT / "config"
WORKFLOWS = ROOT / ".github" / "workflows"


def check_configs(errors: list[str]) -> None:
    expected = ["profile.json", "projects.json", "tech-stack.json", "theme.json"]
    for name in expected:
        p = CONFIG / name
        if not p.exists():
            errors.append(f"Missing config file: config/{name}")
            continue
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in config/{name}: {exc}")


def check_svgs(errors: list[str]) -> int:
    svg_files = sorted(ASSETS.glob("*.svg"))
    if not svg_files:
        errors.append("No SVG files found in assets/")
        return 0
    for svg in svg_files:
        raw = svg.read_text(encoding="utf-8")
        # 1. XML well-formedness
        try:
            root = ET.fromstring(raw)
        except ET.ParseError as exc:
            errors.append(f"Malformed SVG XML in {svg.name}: {exc}")
            continue
        if not root.tag.endswith("svg"):
            errors.append(f"{svg.name}: root element is {root.tag}, expected svg")
        if "viewBox" not in root.attrib:
            errors.append(f"{svg.name}: missing viewBox attribute")
        # 2. Forbidden JavaScript in SVGs
        if re.search(r"<script\b", raw, re.IGNORECASE):
            errors.append(f"{svg.name}: forbidden <script> tag detected")
        if re.search(r"\bon(click|load|mouseover|error)\s*=", raw, re.IGNORECASE):
            errors.append(f"{svg.name}: forbidden inline event handler detected")
        # 3. External @import / fonts blocked by GitHub CSP
        if "@import" in raw:
            errors.append(f"{svg.name}: external @import detected (blocked by GitHub)")
        # 4. Reduced-motion fallback check
        if "prefers-reduced-motion" not in raw:
            errors.append(f"{svg.name}: missing prefers-reduced-motion fallback")
    return len(svg_files)


def check_readme(errors: list[str]) -> tuple[int, int]:
    if not README.exists():
        errors.append("Missing README.md")
        return 0, 0
    text = README.read_text(encoding="utf-8")
    if re.search(r"<script\b", text, re.IGNORECASE):
        errors.append("README.md contains forbidden <script> tag")
    # Check local asset references in src="..." and ![](...)
    local_refs = set(re.findall(r'src=["\'](\.?/?assets/[^"\']+)["\']', text))
    local_refs.update(re.findall(r'!\[[^\]]*\]\((\.?/?assets/[^)]+)\)', text))
    for ref in sorted(local_refs):
        clean = ref.lstrip("./")
        if not (ROOT / clean).exists():
            errors.append(f"README.md references missing asset: {ref}")

    # Check href / markdown links are well-formed (no empty or placeholder '#')
    hrefs = re.findall(r'href=["\']([^"\']*)["\']', text)
    bad_hrefs = [h for h in hrefs if not h or h == "#"]
    for h in bad_hrefs:
        errors.append(f"README.md has empty or placeholder href: {h!r}")

    return len(local_refs), len(hrefs)


def check_workflows(errors: list[str]) -> int:
    ymls = sorted(WORKFLOWS.glob("*.y*ml"))
    if not ymls:
        errors.append("No GitHub Actions workflow files found in .github/workflows/")
        return 0
    for wf in ymls:
        content = wf.read_text(encoding="utf-8")
        for token in ["name:", "on:", "permissions:", "jobs:"]:
            if token not in content:
                errors.append(f"{wf.name}: missing required workflow key '{token}'")
    return len(ymls)


def main() -> int:
    errors: list[str] = []
    check_configs(errors)
    svg_count = check_svgs(errors)
    asset_refs, href_count = check_readme(errors)
    wf_count = check_workflows(errors)

    print(f"Verified: {svg_count} SVGs | {asset_refs} README asset refs | {href_count} HTML links | {wf_count} workflows")
    if errors:
        print("\nFAILURES:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
