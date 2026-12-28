# ReadyOS icon theme

**Status:** Initial vector asset set, not yet packaged or integrated into a desktop session.

This directory contains an original Ready OS application icon theme. The first direction uses a dark graphite tile, restrained glass-like highlights, cyan/teal strokes and violet secondary accents. The artwork is designed as a coherent family and does not use Windows, Apple or Arch Linux logos.

## Included icons

| Icon name | Ready OS component |
|---|---|
| `readyos-welcome` | Ready Welcome |
| `readyos-settings` | Ready Settings |
| `readyos-app-center` | Ready App Center |
| `readyos-update-center` | Ready Update Center |
| `readyos-security` | Ready Security Center |
| `readyos-system-monitor` | Ready System Monitor |
| `readyos-theme-studio` | Ready Theme Studio |
| `readyos-gaming` | Ready Gaming |
| `readyos-streamer` | Ready Streamer |
| `readyos-backup` | Ready Backup & Recovery |
| `readyos-diagnostics` | Ready Diagnostics |
| `readyos-profile-manager` | Ready Profile Manager |
| `readyos-terminal` | Ready Terminal |
| `readyos-browser` | Ready Browser |
| `readyos-files` | Ready Files |
| `readyos-about` | Ready About & Credits |

## Format and use

- Standalone SVG files live in `scalable/apps/`.
- `index.theme` declares a freedesktop-compatible scalable application-icon directory.
- Icon names are prefixed with `readyos-` to avoid collisions with upstream application icons.
- The artwork uses only SVG geometry and embedded gradients; it does not depend on remote resources, fonts or raster images.

The icon theme has not yet been installed or visually tested in KDE Plasma, XFCE or Openbox. A later packaging task must install it under the system icon-theme directory and test lookup at multiple display sizes.

## Licensing

The original SVG artwork in this directory is dedicated under **CC0-1.0**. Each SVG carries an SPDX identifier. Full legal text: <https://creativecommons.org/publicdomain/zero/1.0/legalcode>.

The generated concept sheet used during visual exploration is not included in this production asset directory. These SVG files are independently authored vector artwork, not crops or conversions of that sheet.

This license applies only to the SVG artwork in this directory. It does not license the Ready OS name or trademarks, third-party projects, upstream application icons, or other assets elsewhere in the repository.
