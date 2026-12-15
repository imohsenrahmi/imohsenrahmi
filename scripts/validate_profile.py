#!/usr/bin/env python3
"""Validate the bilingual GitHub profile README and its local visual assets."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
README_FILES = ("README.md", "README.fa.md")


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)


def local_references(markdown: str):
    """Yield local href/src/srcset and Markdown link/image targets."""
    values = []
    for attr in ("href", "src", "srcset"):
        for match in re.finditer(rf"""\b{attr}\s*=\s*["']([^"']+)["']""", markdown, re.I):
            value = match.group(1).strip()
            values.extend(value.split(",") if attr == "srcset" else [value])

    for match in re.finditer(r"!?(?:\[[^\]]*\])\(([^)]+)\)", markdown):
        values.append(match.group(1).strip().split()[0])

    for value in values:
        target = value.strip().split()[0] if value.strip() else ""
        if not target:
            continue
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or target.startswith("#"):
            continue
        if target.startswith("./") or target.startswith("../") or target.startswith("/"):
            yield parsed.path.lstrip("/")


def main() -> int:
    errors: list[str] = []
    docs = {}
    for filename in README_FILES:
        path = ROOT / filename
        if not path.is_file():
            errors.append(f"Missing required file: {filename}")
            continue
        docs[filename] = path.read_text(encoding="utf-8")

    if len(docs) == len(README_FILES):
        en = docs["README.md"]
        fa = docs["README.fa.md"]

        if 'href="./README.fa.md"' not in en:
            errors.append("English README must link to README.fa.md.")
        if 'href="./README.md"' not in fa:
            errors.append("Persian README must link back to README.md.")
        if 'dir="ltr"' not in en.lower():
            errors.append("English README should explicitly mark its language switch as LTR.")
        if 'dir="rtl"' not in fa.lower():
            errors.append("Persian README must include RTL layout containers.")

        # Both language variants should expose the same core content pillars.
        required_en = ("Engineering experience", "Technical toolkit", "Selected projects", "How I approach engineering")
        required_fa = ("تجربه مهندسی", "جعبه‌ابزار فنی", "پروژه‌های منتخب", "رویکرد من در مهندسی")
        for heading in required_en:
            if heading not in en:
                errors.append(f"English README is missing the section: {heading}")
        for heading in required_fa:
            if heading not in fa:
                errors.append(f"Persian README is missing the section: {heading}")

        link_check_files = set(README_FILES) | {"BRAND-GUIDE.md"}
        for filename in sorted(link_check_files):
            path_doc = ROOT / filename
            if not path_doc.is_file():
                errors.append(f"Missing documentation file: {filename}")
                continue
            markdown = path_doc.read_text(encoding="utf-8")
            for target in local_references(markdown):
                path = (ROOT / target).resolve()
                try:
                    path.relative_to(ROOT.resolve())
                except ValueError:
                    errors.append(f"{filename} references a path outside the repository: {target}")
                    continue
                if not path.is_file():
                    errors.append(f"{filename} references a missing local file: {target}")

    svg_files = sorted((ROOT / "profile").glob("*.svg"))
    if not svg_files:
        errors.append("No SVG brand artwork found in profile/.")
    for svg in svg_files:
        try:
            root_node = ET.parse(svg).getroot()
            if not root_node.tag.endswith("svg"):
                errors.append(f"Invalid SVG root element: {svg.relative_to(ROOT)}")
            if not root_node.attrib.get("viewBox"):
                errors.append(f"SVG is missing viewBox: {svg.relative_to(ROOT)}")
        except ET.ParseError as exc:
            errors.append(f"Invalid SVG XML in {svg.relative_to(ROOT)}: {exc}")

    if errors:
        for error in errors:
            fail(error)
        print(f"Profile validation failed with {len(errors)} issue(s).")
        return 1

    print(f"Profile validation passed: {len(docs)} README languages, {len(svg_files)} SVG assets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
