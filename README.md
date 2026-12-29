# Ready OS

Ready OS is a desktop Linux project built on Arch. The aim is simple: a system that feels considered from the first boot, stays understandable, and lets people choose the tools and desktop that suit their computer.

The project is being built in small, testable steps. This repository contains the live preview, original visual assets and system tools for the KDE Plasma flagship desktop.

## The current live base

- Arch Linux and the upstream Archiso live environment.
- KDE Plasma as the main desktop, with Dolphin and Konsole kept close at hand.
- NetworkManager and PipeWire for networking and audio.
- Spectacle is the current screenshot utility in the live image; Ready Capture is not yet a separate Ready OS application.
- A temporary live account. This is not an installed user profile.

## Visual identity in the current development branch

The current branding direction is intentionally restrained: near-black graphite, almost-black forest green and muted sage accents. Blue tones, neon effects, heavy blur, glossy 3D marks and decorative glow are excluded.

The current main branch contains:
- Four original 1920×1080 dark wallpapers: Quiet Fjord, Misted Ridges, Soft Contours and Still Forest.
- Flat, transparent SVG logo variants: a white night wordmark, a black day wordmark and matching standalone marks.
- A standalone Ready `R` icon for KDE Kickoff; the full wordmark is reserved for brand surfaces such as the Plymouth splash.
- A monochrome icon normalizer that converts Ready OS-owned SVG paint colours to `currentColor` during package/image staging. Third-party app marks are not recoloured.
- A near-black KDE color scheme and a much more subdued panel surface.

The Plasma layout uses one full-width floating top panel: the Ready R launcher is on the left, the Ready OS clock is centred with native expandable Plasma spacers, and the System Tray is on the right. Plasma's adaptive surface becomes opaque and flush when a window touches the panel; the lower dock uses dodge-windows mode. The desktop clock is removed so there is no duplicate. The precise fullscreen interaction still needs a VM test. KDE's current panel source describes the adaptive state changes and floating margin behavior in its panel implementation. See [KDE Plasma Panel.qml](https://github.com/KDE/plasma-desktop/blob/master/desktoppackage/contents/views/Panel.qml).

## Latest verified ISO build

GitHub Actions Live Beta Build run 203 completed successfully on 2026-12-28 from source commit `6b9ce3cbe4e9d497337001bdc43d3e210bd1f5b3`. It uploaded `readyos-live-preview-0.2` (artifact ID `18097869173`, 1,569,884,150 bytes; artifact archive SHA-256 `5ffec296ad390d02b3d633c16d69f6de3c0e3c34552d1854ea999ac7cfc8f251`). This ISO includes the dark brand, wallpaper set and white Plymouth logo, but predates the full-width top-bar update. It confirms an ISO build and artifact upload only; no VM boot or graphical runtime test is claimed.

Live Beta Build run 204 is rebuilding the image from main commit `2706547c8affba094aa20b8c2307e1140c0d8ec9`, which also includes the full-width floating top bar and integrated clock. Update this section only after run 204 uploads its artifact.

## What is not ready yet

This is live media, not an installer. There is no supported disk installation, Update Center, signed Ready OS package repository or recovery system yet.

Brave is the intended default browser and the target is to have it preinstalled in the ISO, but it is deliberately not added in this branding change. Arch's official guidance currently points Arch users to the AUR for Brave; the recommended Ready OS path is to own and review a pinned package recipe, build it in an isolated Arch environment, validate its vendor source/signature and licensing, then include it only after the redistribution path is approved. No AUR helper is being added to the live image. See [Brave and AUR support](docs/BRAVE_AND_AUR.md).

The Optimizer currently reports system information and offers read-only suggestions. It does not kill processes, disable services or change kernel settings.

## Project structure

- `apps/readyos-center/` — source for the current Python GTK Welcome, Hardware and Optimizer prototype.
- `apps/ready-settings/` — first Rust/GTK 4 Ready Settings prototype (not yet packaged in the ISO).
- `branding/logos/ReadyOS/` — original flat day/night logo variants.
- `branding/icons/ReadyOS/` — scalable application and system icons.
- `branding/wallpapers/ReadyOS/` — original desktop backgrounds.
- `branding/plasma/` and `branding/colors/` — Plasma clock, theme, layout and color scheme.
- `branding/plymouth/ReadyOS/` — startup theme using the white night logo.
- `iso/` and `scripts/` — Archiso overlay, package selection, icon normalization and build checks.
- `packaging/` — Arch PKGBUILD recipes for the Ready OS visual packages.
- `docs/` — architecture, first-party app design, testing, licensing and contributor notes.

## Testing

Use a disposable virtual machine. Do not attach a host disk containing personal data to installation experiments. See [Getting Started](docs/GETTING_STARTED.md), [Beta Testing](docs/BETA_TESTING.md) and [Installation Status](docs/INSTALLATION.md).

The build status and known limitations are recorded in [the Development Log](docs/DEVLOG.md). No graphical feature is marked as verified until it has been tested in a VM.

## The next product direction

Ready OS is being designed in small, testable layers. The next development direction is documented in [First-party applications](docs/READY_APPS.md):
- new Ready OS-owned desktop utilities in Rust with a shared GTK 4 UI system;
- touch-aware controls, keyboard-first input recovery and clear microphone/camera activity indicators;
- Ready Settings, Capture, Gallery, Calc, Notes, Clock, Recorder, Credits and Help;
- GNOME and LXQt as possible future desktop choices; KDE Plasma is the current preview target, while XFCE and Openbox remain deferred;
- an application catalogue that clearly distinguishes official signed packages, Ready OS packages, community sources and proprietary add-ons.

These are product decisions and proposals, not features already present in the ISO. The live preview and installation status above remains unchanged until each component passes CI and virtual-machine testing.

## Branding and upstream credits

The interface uses the **Ready OS** name. About and Credits will say **“Ready OS is based on Arch Linux”**, identify the upstream projects and licences, and avoid any suggestion that Arch Linux endorses or sponsors Ready OS. Upstream names remain intact where required in technical files, package metadata and legal notices.
