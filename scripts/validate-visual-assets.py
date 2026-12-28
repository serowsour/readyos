#!/usr/bin/env python3
"""Validate Ready OS visual asset packages with Python's standard library."""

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

    status_root = ICON_ROOT / "scalable/status"
    must_have_status = {
        "audio-volume-high.svg",
        "audio-volume-medium.svg",
        "audio-volume-low.svg",
        "audio-volume-muted.svg",
        "battery-level-000.svg",
        "battery-level-010.svg",
        "battery-level-020.svg",
        "battery-level-040.svg",
        "battery-level-060.svg",
        "battery-level-080.svg",
        "battery-level-100.svg",
        "battery-charging.svg",
        "battery-alert.svg",
        "network-wireless-signal-none.svg",
        "network-wireless-signal-weak.svg",
        "network-wireless-signal-ok.svg",
        "network-wireless-signal-good.svg",
        "network-wireless-signal-excellent.svg",
        "network-wired.svg",
        "bluetooth-active.svg",
        "bluetooth-disabled.svg",
        "brightness-high.svg",
        "brightness-low.svg",
        "brightness-auto.svg",
        "audio-input-microphone.svg",
        "microphone-muted.svg",
        "notification-new.svg",
        "software-update-urgent.svg",
    }
    status_files = {path.name for path in status_root.glob("*.svg")}
    missing_status = must_have_status - status_files
    if missing_status:
        fail(f"Missing essential status icons: {sorted(missing_status)}")

    for icon_name in must_have_status:
        content = (status_root / icon_name).read_text(encoding="utf-8")
        if "currentColor" not in content:
            fail(f"Status icon is not palette-adaptive: {icon_name}")
        if "linearGradient" in content or "radialGradient" in content:
            fail(f"Status icon must remain monochrome: {icon_name}")

    expected_battery_widths = {
        "battery-level-000.svg": 0,
        "battery-level-010.svg": 4,
        "battery-level-020.svg": 7,
        "battery-level-040.svg": 15,
        "battery-level-060.svg": 23,
        "battery-level-080.svg": 30,
        "battery-level-100.svg": 37,
    }
    actual_battery_widths = []
    for icon_name, expected_width in expected_battery_widths.items():
        content = (status_root / icon_name).read_text(encoding="utf-8")
        match = re.search(
            r'<rect x="12" y="23" width="([0-9]+)" height="18"[^>]*fill="currentColor"',
            content,
        )
        actual_width = int(match.group(1)) if match else 0
        if actual_width != expected_width:
            fail(f"{icon_name} fill width is {actual_width}, expected {expected_width}")
        actual_battery_widths.append(actual_width)
    if actual_battery_widths != sorted(actual_battery_widths):
        fail("Battery level icon fill widths are not monotonically increasing")

    for filename in ("readyos-mark.svg", "readyos-wordmark.svg"):
        brand_file = BRAND_ROOT / filename
        if not brand_file.is_file():
            fail(f"Missing original Ready OS brand asset: {filename}")
        parse_svg(brand_file)

    # The complete Ready OS icon set is symbolic, transparent and palette-adaptive.
    # Hard-coded colors and gradients make the same glyph unreadable on one of the
    # supported light/dark Plasma palettes, so reject them in every icon context.
    for path in ICON_ROOT.rglob("*.svg"):
        content = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT)
        if "currentColor" not in content:
            fail(f"Icon is not palette-adaptive: {relative}")
        if "linearGradient" in content or "radialGradient" in content:
            fail(f"Icon must not use decorative gradients: {relative}")
        if re.search(r'(?:fill|stroke)="#[0-9a-fA-F]{3,8}"', content):
            fail(f"Icon has a hard-coded color instead of currentColor: {relative}")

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
        "hint-top-margin", "hint-bottom-margin",
        "hint-left-margin", "hint-right-margin",
        "hint-apply-color-scheme",
    }
    if not required_panel_ids <= panel_ids:
        fail(f"Plasma panel SVG is missing standard slices or hints: {sorted(required_panel_ids - panel_ids)}")
    if any(str(item).startswith("floating-") for item in panel_ids if item):
        fail("Plasma panel SVG contains non-standard floating-* element IDs")

    for variant in ("solid", "translucent"):
        variant_svg = plasma_theme / variant / "widgets/panel-background.svg"
        if not variant_svg.is_file():
            fail(f"Missing Plasma panel background variant: {variant}")
        parse_svg(variant_svg)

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
