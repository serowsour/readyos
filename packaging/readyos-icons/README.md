# readyos-icons package

This Arch PKGBUILD packages the complete ReadyOS icon theme, not just the original application icons.

## Included icon groups

- Applications and Ready OS tools.
- Actions such as volume, search, power, notifications and launcher actions.
- Status icons for battery, network, Bluetooth and microphone.
- Devices such as speakers, headphones, display, keyboard, mouse and camera.
- Places such as home, folders and trash.

The artwork uses transparent SVGs, rounded strokes and pale/teal accents so it remains visible on the dark Ready OS desktop. The SVG artwork is CC0-1.0; the PKGBUILD source is 0BSD. The project-wide license for Ready OS software source remains a separate decision.

## Build

Run `makepkg -f` from this directory in a complete Ready OS repository checkout. The recipe reads the theme from `../../branding/icons/ReadyOS/` and installs it under `/usr/share/icons/ReadyOS/`.

## Status

The recipe has been updated for all five icon contexts. The actual Arch package build and visual lookup test in KDE/XFCE/Openbox remain pending.
