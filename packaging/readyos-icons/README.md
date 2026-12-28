# readyos-icons package

This Arch PKGBUILD packages the complete ReadyOS icon theme, not just the original application icons.

## Included icon groups

- Applications and Ready OS tools.
- Actions such as volume, search, power, notifications and launcher actions, including the standalone Ready `R`.
- Status icons for battery, network, Bluetooth and microphone.
- Devices such as speakers, headphones, display, keyboard, mouse and camera.
- Places such as home, folders and trash.

During package assembly the Ready OS-owned SVGs are passed through `scripts/normalize_icons.py`. Fixed fill/stroke colours, including the former teal and violet details, become `currentColor`, so the active desktop palette controls the icon foreground. The transformation preserves transparent/none paths and is not applied to upstream application logos.

The source artwork is CC0-1.0; the PKGBUILD and normalization script are 0BSD. The project-wide license for Ready OS software source remains a separate decision.

## Build

Run `makepkg -f` from this directory in a complete Ready OS repository checkout. The recipe reads the theme from `../../branding/icons/ReadyOS/` and installs it under `/usr/share/icons/ReadyOS/`.

## Status

The recipe applies theme normalization during packaging. An actual Arch package build and visual lookup test in KDE remain pending.
