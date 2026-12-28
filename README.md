# Ready OS

Ready OS is an Arch Linux-based desktop distribution project. Its first supported desktop target is KDE Plasma 6. The aim is a straightforward system with a calm, carefully finished interface, dependable upstream tools and a small set of useful first-party applications.

The visual direction is based on the supplied Plasma reference: compact controls, dark graphite surfaces, restrained borders, clear folder and app symbols, a centered clock and a separate bottom dock. Ready OS artwork is original; upstream names, licenses and credits are retained.

## Current development scope

- Arch Linux x86_64 and Archiso.
- KDE Plasma 6 only for the current beta.
- Dolphin, Konsole, Spectacle, Gwenview and VLC remain the dependable upstream desktop applications.
- NetworkManager, BlueZ, PipeWire/WirePlumber and KScreen remain the owners of hardware control.
- pacman/libalpm remains the package transaction engine.
- GRUB is the intended installed-system bootloader; the ISO boot menu and installed bootloader are tested separately.

XFCE/Oh My PC and Openbox/Potato are deferred. They are not included as selectable profiles in the current beta. Additional desktop environments will be considered only after the KDE installer, updates and application family are stable.

## Project repositories

| Repository | Purpose |
| --- | --- |
| [readyos](https://github.com/serowsour/readyos) | Distribution core, docs, Archiso, installer, desktop integration, themes, icons, PKGBUILDs and CI |
| [ready_apps](https://github.com/serowsour/ready_apps) | First-party Ready OS application source and shared Rust/GTK components |
| [readyupdates](https://github.com/serowsour/readyupdates) | Signed pacman repository: package archives, repository database and package channels |
| [ready](https://github.com/serowsour/ready) | Public website, site devlogs and versioned OS/app release manifests |

The exact source-to-release order is documented in [Architecture](docs/ARCHITECTURE.md). Product release manifests live in the ready repository; pacman package metadata and archives live in readyupdates. These are different systems and must not be mixed.

## First-party applications

The planned Ready OS system application family includes Ready Settings, Capture, Gallery, Calc, Notes, Clock, Recorder, Touch, Input Recovery, Layout Studio, Credits, Help, Chess and Cards. Infinite Stories remains a Coming Soon entry until it has original content.

Several early Rust/GTK 4 prototypes are present in this branch, but the complete app family is not yet packaged or installed by default. Upstream applications remain available until Ready OS replacements pass functional and runtime testing. See [Ready OS Applications](docs/READY_APPS.md).

## Installation and release status

**Beta development — not a supported installer yet.**

There is no supported graphical installer or production ISO yet. The current installer code is a read-only storage planner. Do not use it to modify a real disk. The latest beta build attempts have exposed issues in the profile checks and CI; a new successful ISO and disposable-VM test are still required.

There is no signed Ready OS pacman repository or signed production release yet. Do not label a package, repository or ISO as signed until the owner's public key can be verified by a client. Signing keys must never be committed to Git.

The update-agent prototype discovers Arch package updates. It does not yet update the signed Ready OS release channel or perform a production graphical transaction.

## Visual and legal direction

- Status icons use transparent SVG and currentColor so Plasma can render them with light or dark foreground colors.
- The panel theme follows the Plasma 6 SVG format and system color scheme.
- Gel is subtle: solid palette-derived surfaces, restrained edge highlights and small corner radii. No neon gradients or oversized decorative elements.
- Original artwork is licensed and recorded separately from upstream software.
- About/Credits must be generated from the exact shipped package and asset manifest.
- Arch Linux is credited as the upstream base; no endorsement is implied.

## Repository map

- apps/ — source for first-party apps and system utilities.
- branding/ — logo, icons, Plasma theme/layout, colors, wallpaper and Plymouth.
- docs/ — product plan, architecture, installer, application, licensing and test specifications.
- iso/ — Archiso package list and live filesystem overlay.
- packaging/ — Arch PKGBUILD recipes.
- profiles/ — current product/profile metadata.
- scripts/ — validation and ISO build scripts.
- .github/workflows/ — CI and live-image build workflows.

## Development and testing

Use a disposable virtual machine for live-image and installer tests. Keep host disks with personal data disconnected from destructive installation experiments.

Start with:
- [Master Product Plan](READY_OS_MASTER_PLAN.md)
- [Architecture and repository responsibilities](docs/ARCHITECTURE.md)
- [Application family](docs/READY_APPS.md)
- [Installation status](docs/INSTALLATION.md)
- [Visual design rules](docs/VISUAL_DESIGN.md)
- [Security and signing model](docs/SECURITY_AND_SIGNING.md)
- [Development log](docs/DEVLOG.md)

Ready OS is experimental. A passing CI job is necessary, but it does not replace boot, installation, update and runtime testing in virtual machines.
