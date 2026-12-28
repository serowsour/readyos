#!/usr/bin/env python3
"""Normalize Ready OS-owned SVG icons to a single theme-controlled foreground."""

from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

COLOR_PROPERTIES = {"fill", "stroke", "stop-color"}


def normalize_style(style: str) -> str:
    declarations: list[str] = []
    for declaration in style.split(";"):
        if not declaration.strip() or ":" not in declaration:
            continue
        property_name, value = declaration.split(":", 1)
        key = property_name.strip().lower()
        raw_value = value.strip()
        if key in COLOR_PROPERTIES and raw_value.lower() not in {
            "none", "transparent", "inherit", "initial", "unset", "currentcolor"
        }:
            raw_value = "currentColor"
        declarations.append(f"{property_name.strip()}:{raw_value}")
    return ";".join(declarations)


def normalize_svg(path: Path) -> bool:
    """Replace fixed paint colours in one SVG. Return whether it changed."""
    try:
        tree = ET.parse(path)
    except (ET.ParseError, OSError) as error:
        raise ValueError(f"cannot parse {path}: {error}") from error

    changed = False
    for element in tree.iter():
        for attribute in ("fill", "stroke", "stop-color"):
            value = element.get(attribute)
            if value is None:
                continue
            if value.strip().lower() in {
                "none", "transparent", "inherit", "initial", "unset", "currentcolor"
            }:
                continue
            element.set(attribute, "currentColor")
            changed = True

        style = element.get("style")
        if style is not None:
            normalized = normalize_style(style)
            if normalized != style:
                element.set("style", normalized)
                changed = True

    if changed:
        tree.write(path, encoding="utf-8", xml_declaration=True)
    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("icon_theme", type=Path, help="root of the staged ReadyOS icon theme")
    args = parser.parse_args()
    root = args.icon_theme

    if not root.is_dir():
        parser.error(f"icon theme directory does not exist: {root}")

    icons = sorted(root.rglob("*.svg"))
    if not icons:
        parser.error(f"no SVG icons found under: {root}")

    changed = 0
    try:
        for path in icons:
            changed += int(normalize_svg(path))
    except ValueError as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1

    print(f"PASS: normalized {len(icons)} Ready OS SVG icons ({changed} changed).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
