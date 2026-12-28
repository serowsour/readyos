"""Tests for the Ready OS SVG icon normalizer."""

from __future__ import annotations

import tempfile
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from scripts.normalize_icons import normalize_style, normalize_svg


class NormalizeIconsTests(unittest.TestCase):
    def test_presentation_colours_become_current_color(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "icon.svg"
            path.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16">'
                '<path fill="#ffffff" stroke="#55d8c2" d="M1 1h8"/>'
                '<path fill="none" stroke="none" d="M2 2h3"/>'
                '</svg>',
                encoding="utf-8",
            )
            self.assertTrue(normalize_svg(path))
            root = ET.parse(path).getroot()
            paths = [node for node in root if node.tag.endswith("path")]
            self.assertEqual(paths[0].get("fill"), "currentColor")
            self.assertEqual(paths[0].get("stroke"), "currentColor")
            self.assertEqual(paths[1].get("fill"), "none")
            self.assertEqual(paths[1].get("stroke"), "none")

    def test_inline_style_colours_become_current_color(self) -> None:
        style = "fill:#fff;stroke: url(#accent);opacity:0.5;stop-color:#123456"
        self.assertEqual(
            normalize_style(style),
            "fill:currentColor;stroke:currentColor;opacity:0.5;stop-color:currentColor",
        )

    def test_existing_current_color_is_unchanged(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "icon.svg"
            original = (
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16">'
                '<path fill="currentColor" d="M1 1h8"/>'
                '</svg>'
            )
            path.write_text(original, encoding="utf-8")
            self.assertFalse(normalize_svg(path))
            self.assertEqual(path.read_text(encoding="utf-8"), original)

    def test_invalid_svg_raises_a_clear_error(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "broken.svg"
            path.write_text("<svg><path></svg>", encoding="utf-8")
            with self.assertRaises(ValueError):
                normalize_svg(path)


if __name__ == "__main__":
    unittest.main()
