#!/usr/bin/env python3
"""Validate Ready OS visual assets and their theme-adaptation inputs."""

from __future__ import annotations

import configparser
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ICON_ROOT = ROOT / "branding" / "icons" / "ReadyOS"
WALLPAPER_ROOT = ROOT / "branding" / "wallpapers" / "ReadyOS"
LOGO_ROOT = ROOT / "branding" / "logos" / "ReadyOS"


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def parse_svg(path: Path) -> ET.Element:
    try:
        tree = ET.parse(path)
    except (ET.ParseError, OSError) as error:
        fail(f"Invalid SVG {path.relative_to(ROOT)}: {error}")
    root = tree.getroot()
    if not root.tag.endswith("svg"):
        fail(f"Root element is not SVG: {path.relative_to(ROOT)}")
    if not root.get("viewBox"):
        fail(f"SVG has no viewBox: {path.relative_to(ROOT)}")
    return root


def validate_logo(path: Path, expected_fill: str, *, wordmark: bool) -> None:
    root = parse_svg(path)
    tags = {element.tag.rsplit("}", 1)[-1] for element in root.iter()}
    if {"rect", "image", "filter", "linearGradient", "radialGradient"} & tags:
        fail(f"Logo must be flat, vector-only and have a transparent background: {path.name}")
    fills = {element.get("fill", "").lower() for element in root.iter()}
    if expected_fill.lower() not in fills:
        fail(f"Logo has the wrong monochrome fill: {path.name}")
    if wordmark and not any(
        element.tag.endswith("text") and (element.text or "").strip() == "Ready OS"
        for element in root.iter()
    ):
        fail(f"Wordmark is missing exact Ready OS text: {path.name}")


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
    }
    status_files = {path.name for path in (ICON_ROOT / "scalable/status").glob("*.svg")}
    missing_status = must_have_status - status_files
    if missing_status:
        fail(f"Missing essential status icons: {sorted(missing_status)}")

    launcher_mark = ICON_ROOT / "scalable/actions/readyos-r.svg"
    launcher_root = parse_svg(launcher_mark)
    if not any(element.get("fill") == "currentColor" for element in launcher_root.iter()):
        fail("The Ready launcher R must use currentColor.")

    logo_files = {
        "readyos-mark-day.svg": ("#151915", False),
        "readyos-mark-night.svg": ("#F0F2EC", False),
        "readyos-logo-day.svg": ("#151915", True),
        "readyos-logo-night.svg": ("#F0F2EC", True),
    }
    for filename, (expected_fill, wordmark) in logo_files.items():
        path = LOGO_ROOT / filename
        if not path.is_file():
            fail(f"Missing Ready OS logo asset: {filename}")
        validate_logo(path, expected_fill, wordmark=wordmark)

    wallpaper_files = sorted(WALLPAPER_ROOT.glob("*.svg"))
    if len(wallpaper_files) < 4:
        fail("Expected four original Ready OS dark forest wallpapers")
    for path in wallpaper_files:
        parse_svg(path)
        root = ET.parse(path).getroot()
        if root.get("width") != "1920" or root.get("height") != "1080":
            fail(f"Wallpaper must use the 1920x1080 canvas: {path.name}")
        colors = re.findall(r"#[0-9a-fA-F]{6}", path.read_text(encoding="utf-8"))
        for color in colors:
            red, green, blue = (int(color[index:index + 2], 16) for index in (1, 3, 5))
            if blue > green and blue > red:
                fail(f"Wallpaper contains a blue-dominant colour: {path.name} ({color})")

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
    solid_panel_svg = plasma_theme / "solid/widgets/panel-background.svg"
    parse_svg(solid_panel_svg)
    panel_ids = {element.get("id") for element in ET.parse(panel_svg).getroot().iter()}
    required_panel_ids = {
        "topleft", "top", "topright", "left", "center",
        "right", "bottomleft", "bottom", "bottomright",
    }
    if not required_panel_ids <= panel_ids:
        fail(f"Plasma panel SVG is missing slices: {sorted(required_panel_ids - panel_ids)}")
    solid_panel_ids = {element.get("id") for element in ET.parse(solid_panel_svg).getroot().iter()}
    if not required_panel_ids <= solid_panel_ids:
        fail(f"Solid Plasma panel SVG is missing slices: {sorted(required_panel_ids - solid_panel_ids)}")

    color_scheme = ROOT / "branding/colors/ReadyOS.colors"
    if not color_scheme.is_file():
        fail("Ready OS KDE color scheme is missing")
    color_text = color_scheme.read_text(encoding="utf-8").lower()
    if "name=readyos" not in color_text or "backgroundnormal=10,13,10" not in color_text:
        fail("Ready OS color scheme is not using the near-black forest palette")

    plymouth = ROOT / "branding/plymouth/ReadyOS"
    theme_file = plymouth / "readyos.plymouth"
    script_file = plymouth / "readyos.script"
    if not theme_file.is_file() or not script_file.is_file():
        fail("Ready OS Plymouth theme files are incomplete")
    script = script_file.read_text(encoding="utf-8")
    for required in (
        'Image("readyos-logo-night.png")',
        'Image("readyos-mark-night.png")',
        "watermark_sprite.SetOpacity(0.055)",
        "Plymouth.SetRefreshFunction",
        "Plymouth.SetBootProgressFunction",
    ):
        if required not in script:
            fail(f"Plymouth script is missing expected component: {required}")
    if 'Image.Text("R"' in script:
        fail("Plymouth must load the original white logo, not a typed R.")

    print(
        "PASS: visual assets validated "
        f"({icon_count} source SVG icons, {len(wallpaper_files)} wallpapers, "
        "day/night logo variants, theme palette, Plasma clock/theme and Plymouth)."
    )


if __name__ == "__main__":
    main()
