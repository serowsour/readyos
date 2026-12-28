#!/usr/bin/env python3
"""Validate the Ready OS profile catalog using only the Python standard library."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "profiles" / "catalog.json"


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def unique_ids(items: list[dict], label: str) -> set[str]:
    ids = [item.get("id") for item in items]
    if any(not isinstance(value, str) or not value for value in ids):
        fail(f"{label} contains an item without a valid id")
    if len(ids) != len(set(ids)):
        fail(f"{label} contains duplicate ids")
    return set(ids)


def main() -> None:
    try:
        catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"Missing catalog: {CATALOG_PATH}")
    except json.JSONDecodeError as error:
        fail(f"Invalid JSON at line {error.lineno}, column {error.colno}: {error.msg}")

    if catalog.get("schema_version") != 1:
        fail("Unsupported or missing schema_version")

    desktops = unique_ids(catalog.get("desktop_adapters", []), "desktop_adapters")
    hardware = unique_ids(catalog.get("hardware_profiles", []), "hardware_profiles")
    experiences = unique_ids(catalog.get("experience_profiles", []), "experience_profiles")
    bundles = unique_ids(catalog.get("application_bundles", []), "application_bundles")
    visual_presets = unique_ids(catalog.get("visual_layout_presets", []), "visual_layout_presets")

    required_experiences = {"beginner", "regular-gui", "producer", "gamer", "streamer"}
    missing_experiences = required_experiences - experiences
    if missing_experiences:
        fail(f"Missing required experience profiles: {sorted(missing_experiences)}")

    required_visual_presets = {"simple", "regular", "custom"}
    missing_visual_presets = required_visual_presets - visual_presets
    if missing_visual_presets:
        fail(f"Missing required visual presets: {sorted(missing_visual_presets)}")

    if "gaming-tools" not in bundles or "streaming-tools" not in bundles:
        fail("Gaming and streaming application bundles must be defined")

    defaults = catalog.get("defaults", {})
    if defaults.get("hardware_profile") not in hardware:
        fail("defaults.hardware_profile does not reference a known hardware profile")
    if defaults.get("experience_profile") not in experiences:
        fail("defaults.experience_profile does not reference a known experience profile")

    for profile in catalog.get("hardware_profiles", []):
        if profile.get("desktop") not in desktops:
            fail(f"Hardware profile '{profile['id']}' references an unknown desktop")

    for profile in catalog.get("experience_profiles", []):
        unknown = set(profile.get("supported_desktops", [])) - desktops
        if unknown:
            fail(f"Experience '{profile['id']}' references unknown desktops: {sorted(unknown)}")
        for specialization in profile.get("specializations", []):
            if specialization.get("bundle_id") not in bundles:
                fail(
                    f"Specialization '{specialization.get('id')}' references "
                    f"an unknown application bundle"
                )

    for profile in catalog.get("experience_profiles", []):
        if profile.get("id") == "regular-gui":
            if not profile.get("layout_presets"):
                fail("Regular GUI must define at least one layout preset")
            if not profile.get("customization_levels"):
                fail("Regular GUI must define customization levels")

    print(
        "PASS: profile catalog is valid "
        f"({len(hardware)} hardware profiles, {len(experiences)} experiences, "
        f"{len(desktops)} desktop adapters, {len(bundles)} bundles)."
    )


if __name__ == "__main__":
    main()
