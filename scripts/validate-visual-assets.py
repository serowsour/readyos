#!/usr/bin/env python3
"""Validate Ready OS visual asset packages with Python's standard library."""

from __future__ import annotations

import configparser
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ICON_ROOT = ROOT / "branding" / "icons" / "ReadyOS"
WALLPAPER_ROOT = ROOT / "branding" / "wallpapers" / "ReadyOS"


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def parse_svg(path: Path) -> None:
    try:
        tree = ET.parse(path)
    except (ET.ParseError, OSError) as error:
        fail(f"Invalid SVG {path.relative_to(ROOT)}: {error}")
    root = tree.getroot()
    if not root.tag.endswith("svg"):
        fail(f"Root element is not SVG: {path.relative_to(ROOT)}")
    if not root.get("viewBox"):
        fail(f"SVG has no viewBox: {path.relative_to(ROOT)}")


def main() -> None:
    theme_path = ICON_ROOT / "index.theme"
    if not theme_path.is_file():
        fail("Missing ReadyOS index.theme")

    parser = configparser.ConfigParser(interpolation=None)
    try:
        parser.read(theme_path, encoding="utf-8")
    except configparser.Error as error:
        fail(f"Invalid icon theme metadata: {error}")

    if not parser.has_section("Icon Theme"):
        fail("index.theme is missing [Icon Theme]")
    declared = [item.strip() for item in parser.get("Icon Theme", "Directories").split(",") if item.strip()]
    if not declared:
        fail("index.theme declares no icon directories")

    icon_count = 0
    for directory in declared:
        folder = ICON_ROOT / directory
        if not folder.is_dir():
            fail(f"Declared icon directory is missing: {directory}")
        svg_files = sorted(folder.glob("*.svg"))
        if not svg_files:
            fail(f"Declared icon directory contains no SVG files: {directory}")
        for path in svg_files:
            parse_svg(path)
            icon_count += 1

    wallpaper_files = sorted(WALLPAPER_ROOT.glob("*.svg"))
    if len(wallpaper_files) < 3:
        fail("Expected at least three original Ready OS wallpapers")
    for path in wallpaper_files:
        parse_svg(path)
        root = ET.parse(path).getroot()
        if root.get("width") != "1920" or root.get("height") != "1080":
            fail(f"Wallpaper must use the 1920x1080 canvas: {path.name}")

    clock_meta = ROOT / "branding/plasma/ReadyOS-Clock/metadata.json"
    try:
        clock = json.loads(clock_meta.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(f"Invalid Ready OS clock metadata: {error}")
    if clock.get("KPlugin", {}).get("Id") != "org.readyos.clock":
        fail("Ready OS clock plasmoid ID is incorrect")
    if not (ROOT / "branding/plasma/ReadyOS-Clock/contents/ui/main.qml").is_file():
        fail("Ready OS clock main.qml is missing")

    plasma_theme = ROOT / "branding/plasma/ReadyOS-Theme"
    try:
        json.loads((plasma_theme / "metadata.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(f"Invalid Ready OS Plasma theme metadata: {error}")
    parse_svg(plasma_theme / "widgets/panel-background.svg")
    parse_svg(plasma_theme / "widgets/tooltip.svg")

    if not (ROOT / "branding/colors/ReadyOS.colors").is_file():
        fail("Ready OS KDE color scheme is missing")

    plymouth = ROOT / "branding/plymouth/ReadyOS"
    theme_file = plymouth / "readyos.plymouth"
    script_file = plymouth / "readyos.script"
    if not theme_file.is_file() or not script_file.is_file():
        fail("Ready OS Plymouth theme files are incomplete")
    script = script_file.read_text(encoding="utf-8")
    for required in ("Plymouth.SetRefreshFunction", "Plymouth.SetBootProgressFunction", "Image.Text"):
        if required not in script:
            fail(f"Plymouth script is missing expected component: {required}")

    print(
        "PASS: visual assets validated "
        f"({icon_count} SVG icons, {len(wallpaper_files)} wallpapers, Plasma clock/theme, Plymouth)."
    )


if __name__ == "__main__":
    main()
