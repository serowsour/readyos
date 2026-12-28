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
BRAND_ROOT = ROOT / "branding" / "brand"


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

    if icon_count < 70:
        fail(f"Expected a complete icon family, found only {icon_count} icons")

    must_have_status = {
        "audio-volume-high.svg",
        "battery-level-100.svg",
        "network-wireless.svg",
        "preferences-system-bluetooth.svg",
        "brightness-high.svg",
        "brightness-low.svg",
        "battery-alert.svg",
        "microphone-muted.svg",
        "software-update-urgent.svg",
    }
    status_files = {path.name for path in (ICON_ROOT / "scalable/status").glob("*.svg")}
    missing_status = must_have_status - status_files
    if missing_status:
        fail(f"Missing essential status icons: {sorted(missing_status)}")

    for filename in ("readyos-mark.svg", "readyos-wordmark.svg"):
        brand_file = BRAND_ROOT / filename
        if not brand_file.is_file():
            fail(f"Missing original Ready OS brand asset: {filename}")
        parse_svg(brand_file)

    for path in ICON_ROOT.rglob("*.svg"):
        content = path.read_text(encoding="utf-8").lower()
        if 'fill="#000000"' in content or 'stroke="#000000"' in content:
            fail(f"Black-only icon may be invisible on dark surfaces: {path.relative_to(ROOT)}")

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
    clock_qml = ROOT / "branding/plasma/ReadyOS-Clock/contents/ui/main.qml"
    if not clock_qml.is_file():
        fail("Ready OS clock main.qml is missing")
    qml_text = clock_qml.read_text(encoding="utf-8")
    for required in ("PlasmoidItem", "Timer", "Qt.formatTime", "Qt.formatDate"):
        if required not in qml_text:
            fail(f"Ready OS clock is missing expected QML feature: {required}")

    plasma_theme = ROOT / "branding/plasma/ReadyOS-Theme"
    try:
        json.loads((plasma_theme / "metadata.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(f"Invalid Ready OS Plasma theme metadata: {error}")
    panel_svg = plasma_theme / "widgets/panel-background.svg"
    parse_svg(panel_svg)
    parse_svg(plasma_theme / "widgets/tooltip.svg")
    panel_ids = {element.get("id") for element in ET.parse(panel_svg).getroot().iter()}
    required_panel_ids = {
        "topleft", "top", "topright", "left", "center",
        "right", "bottomleft", "bottom", "bottomright",
        "floating-topleft", "floating-top", "floating-topright",
        "floating-left", "floating-center", "floating-right",
        "floating-bottomleft", "floating-bottom", "floating-bottomright",
        "floating-hint-top-margin", "floating-hint-bottom-margin",
        "floating-hint-left-margin", "floating-hint-right-margin",
    }
    if not required_panel_ids <= panel_ids:
        fail(f"Plasma panel SVG is missing slices: {sorted(required_panel_ids - panel_ids)}")

    if not (ROOT / "branding/colors/ReadyOS.colors").is_file():
        fail("Ready OS KDE color scheme is missing")

    plymouth = ROOT / "branding/plymouth/ReadyOS"
    theme_file = plymouth / "readyos.plymouth"
    script_file = plymouth / "readyos.script"
    if not theme_file.is_file() or not script_file.is_file():
        fail("Ready OS Plymouth theme files are incomplete")
    script = script_file.read_text(encoding="utf-8")
    for required in (
        'Image("readyos-mark.png")',
        "READY OS",
        "BASED ON ARCH LINUX",
        "Plymouth.SetRefreshFunction",
        "Plymouth.SetBootProgressFunction",
    ):
        if required not in script:
            fail(f"Plymouth script is missing expected component: {required}")

    print(
        "PASS: visual assets validated "
        f"({icon_count} SVG icons, {len(wallpaper_files)} wallpapers, Plasma clock/theme, Plymouth)."
    )


if __name__ == "__main__":
    main()
