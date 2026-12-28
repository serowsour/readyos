# Ready OS Architecture

**Status:** Active architecture, version 0.2-draft  
**Base:** Arch Linux x86_64  
**Current desktop target:** KDE Plasma 6 only  
**Last reviewed:** 2026-12-28

> This document separates current source code, planned behavior and release-ready functionality. A source file or passing syntax check is not proof of a working installed feature.

## 1. Current product scope

Ready OS is an Arch-based Linux distribution with an original desktop experience and a first-party application family.

The current beta scope is deliberately narrow:

- Arch Linux x86_64.
- KDE Plasma 6 and KWin as the only supported desktop for this beta.
- Dolphin, Konsole, Spectacle, Gwenview and VLC remain the dependable upstream applications.
- NetworkManager manages networking; BlueZ/Bluedevil manage Bluetooth; PipeWire/WirePlumber manage audio; KScreen manages display layouts.
- pacman/libalpm remains the package transaction engine.
- GRUB is the requested installed-system bootloader; the live ISO boot menu is a separate concern.

**XFCE / Oh My PC and Openbox / Potato are deferred.** They are not active choices in the current installer, package manifest or release acceptance matrix. They may be reconsidered later as separately tested desktop adapters. GNOME and LXQt are also deferred proposals, not current product options.

## 2. System layers

1. **Arch Linux upstream:** kernel, systemd, pacman, libraries, drivers, desktop dependencies and official packages.
2. **Ready OS platform:** Archiso profile, boot splash, Plasma theme/layout, default configuration, base packages, first-run integration, branding and diagnostics.
3. **Ready OS applications:** independently versioned first-party applications and their shared Rust/GTK components.
4. **Package distribution:** signed Arch-compatible Ready OS packages and repository metadata.
5. **Product releases:** signed ISO assets, version manifests, release notes, screenshots and public project website.
6. **Installed-system services:** safe update discovery, Ready CLI, backup/recovery integration and narrow privileged operations.

Do not reimplement pacman, the kernel, input drivers, NetworkManager, PipeWire, KWin or mature KDE settings modules.

## 3. GitHub repositories and their exact responsibilities

The repositories are related, but each has one clear source of truth.

| Repository | Owns | Must not become |
|---|---|---|
| `serowsour/readyos` | Distribution core, architecture and development docs, Archiso/ISO build, desktop integration, themes, icons, installer source, PKGBUILDs and CI | Binary package mirror or website release catalogue |
| `serowsour/ready_apps` | Source for Ready OS first-party apps, shared UI components, app tests and app package recipes | General Arch package repository |
| `serowsour/readyupdates` | Pacman repository database, signed Ready OS package archives, repository channels and publication metadata | Git source-of-truth for app code or the website |
| `serowsour/ready` | Public website under `site/`, site devlogs, release manifests under `releases/`, release notes and pointers to GitHub/mirror assets | The installed-system package manager |

### Development and publication order

1. Change platform code in `readyos` or app code in `ready_apps`.
2. Run formatting, unit tests, static checks, license checks and package build tests.
3. Build the first-party Arch packages in CI. Produce an SBOM/provenance record for the exact build.
4. Review package names, conflicts, dependencies, licenses, migrations and upgrade/downgrade behavior.
5. Sign package archives and repository metadata using the protected Ready OS signing key. Never store private keys in Git.
6. Publish packages and the updated repository database to `readyupdates`.
7. Build the ISO from the reviewed platform commit and tested package set. Generate SHA-256 and a detached ISO signature.
8. Publish the ISO as a GitHub Release asset and, when configured, copy the exact same bytes to the configured mirror.
9. Update the JSON release manifest in `ready`. Only manifests marked `published` may appear as public releases.
10. The site reads the manifests and links to the verified GitHub asset and mirror. It does not invent download URLs or treat drafts as releases.

### Version model

The public release catalogue in `ready` uses semantic versions and a folder hierarchy such as:

```text
ready/
├── site/
│   ├── src/                 # Rust site server/catalogue reader
│   ├── static/              # HTML, CSS, JS and original site assets
│   ├── config/site.json     # GitHub and mirror configuration
│   ├── gallery/             # Screenshot index and images
│   └── devlogs/
└── releases/
    ├── os/
    │   ├── v0.1.0/
    │   │   ├── release.json
    │   │   └── updates/v0.1.1/update.json
    │   └── v0.2.0/
    │       ├── release.json
    │       └── updates/v0.2.1/update.json
    └── apps/
        └── ready-calc/
            └── v0.1.0/
                ├── app.json
                └── updates/v0.1.1/update.json
```

The website compares versions numerically using Semantic Versioning and ignores `draft`, invalid or folder/manifest-mismatched entries. A higher draft must never replace a lower published release.

This hierarchy is for product release metadata. A pacman repository is different: pacman consumes a repository database and signed package archives. Package versions use the package's `pkgver` and `pkgrel`; they are not nested in the website's `v0.1.0/updates/v0.1.1` directory layout. Do not make pacman clients parse website manifests.

## 4. Desktop design

The supplied desktop reference defines the visual direction: restrained Plasma styling, a dark graphite file manager, simple clear icons, compact top panel, small centered clock, and a separate bottom dock.

Rules:

- Prefer solid palette-derived surfaces with a fine edge and soft corner radius.
- Gel is a subtle material cue, not neon, strong blur, glass balloons or large gradients.
- Avoid oversized text, repeated marketing slogans and decorative cards around ordinary controls.
- The clock is medium/small text in the top panel, centered; no desktop clock card.
- The top panel and bottom dock are visually separated from the screen edge and from each other.
- The bottom dock is icon-first. Window titles must not collide with application content.
- Status icons use transparent SVG canvases and `currentColor`, so Plasma can render light glyphs on dark surfaces and dark glyphs on light surfaces.
- Battery state is represented by real, monotonically increasing fill levels; charging and critical states are distinct.
- The icon set is original and must be tested at 16, 22, 24 and 32 px.
- Device state and system settings are delegated to native Plasma/KDE components unless a Ready OS control has been implemented and runtime-tested.

Plasma theme files must follow the Plasma 6 theme SVG format and official nine-slice IDs/hints. Do not invent panel scripting properties. Layout scripts must use the documented Plasma scripting API. References:
- https://develop.kde.org/docs/plasma/theme/theme-elements/
- https://develop.kde.org/docs/plasma/theme/background-svg/
- https://develop.kde.org/docs/plasma/theme/theme-colors/
- https://develop.kde.org/docs/plasma/scripting/api/

## 5. First-party applications

The planned installed-system Ready OS application family is specified in `docs/READY_APPS.md`. It includes Settings, Capture, Gallery, Calc, Notes, Clock, Recorder, Touch, Input Recovery, Layout Studio, Credits, Help, Chess and Cards. Infinite Stories stays a Coming Soon entry until it has original content.

New first-party apps default to stable Rust and GTK 4 Rust bindings. Shared components live in `ready_apps`. Every app needs real file/system integration, accessibility and tests before packaging.

Upstream fallbacks stay installed until the Ready OS replacement has feature parity and passes runtime tests. Existing early sources for Calc, Gallery, Notes, Clock and Settings are prototypes, not a complete application suite. The update agent currently discovers Arch package updates only; it is not the signed Ready OS release updater.

## 6. Package and update architecture

- Arch packages: official Arch repositories and signatures.
- Ready OS packages: `readyupdates`, signed package files and signed repository database.
- Application code: `ready_apps`.
- Product releases: `ready` manifests and GitHub Release/mirror assets.
- Client package transactions: pacman/libalpm.
- User-facing command: the planned Rust `ready` CLI and graphical Update Center.
- System update checks: lightweight user-session discovery; no automatic transaction.
- System upgrades: complete transactions only, never partial upgrades.
- Authentication: polkit or an audited authorization flow; never store or pipe user passwords.

A notification disappearing must not clear the pending update state. A tray indicator remains until a fresh successful check confirms that no updates remain or the user completes and verifies the update.

The current Update Agent source uses `checkupdates` for Arch packages. It is not a production updater and does not consume signed Ready OS package metadata yet.

## 7. Installer architecture

The supported graphical installer does not exist yet. The current Python module under `apps/readyos-installer/` is a read-only storage planner and must not run partitioning or formatting commands.

The intended installer is a Rust/GTK 4 wizard with these pages:

1. Welcome and language.
2. Keyboard, locale and time zone.
3. Network readiness.
4. Hardware and firmware compatibility report.
5. User account and host name.
6. Disk selection and layout proposal.
7. Filesystem, Btrfs subvolumes and optional LUKS2 encryption.
8. Installed desktop (KDE Plasma only in this beta) and Ready OS system applications.
9. Bootloader: GRUB.
10. Review of every disk/partition change.
11. Explicit final confirmation.
12. Install progress, completion and first boot.

The installer must show disk model, serial, device path, capacity, partition table, existing EFI System Partition, free ranges and proposed changes. Reuse an existing EFI System Partition without formatting by default. Never silently resize, reformat or delete Windows/data partitions. Refuse ambiguous, unsupported or insufficient-space layouts.

Use Archinstall as an engine only through a pinned and tested CLI/config contract. Current Arch Linux package metadata lists archinstall 4.5-1; its upstream CLI accepts separate general configuration and credentials files. Credentials files must be short-lived, mode 0600 on tmpfs, never logged, never written to Git, and cleaned up on completion/failure. Validate the exact 4.5 schema and configuration output before enabling the destructive action. References:
- https://archlinux.org/packages/extra/any/archinstall/
- https://github.com/archlinux/archinstall

No disk-writing code may be enabled before disposable VM tests cover blank UEFI disks, existing EFI/Windows dual-boot disks, multiple disks, encryption, power/network interruption, insufficient space, GRUB fallback and recovery. No real-disk install is approved while these tests are absent.

## 8. Security, signing and provenance

Git repositories, pacman packages and ISO artifacts use distinct signing mechanisms:

- Sign maintainer commits/tags where the owner's GPG or SSH signing key is configured.
- Sign package archives and repository metadata with a dedicated Ready OS package key.
- Sign ISO artifacts separately and publish SHA-256 plus a detached signature.
- Publish public fingerprints and key-rotation/revocation instructions.
- Use protected CI identity and signing permissions; private keys never enter a public repository or ordinary logs.
- Generate credits from the exact shipped package manifest.

GitHub Actions success is not a signature. A public Git repository is not automatically cryptographically signed. No repository or release may be labelled signed until clients can verify its signature.

## 9. Current implementation boundary

Current sources include an Archiso live-preview scaffold, early Plasma layout/theme files, original branding, a Python GTK live preview and read-only storage planner, plus early Rust prototypes. The GUI installer, complete first-party application set, production update transaction path, signed Ready OS package repository, signed releases and VM-validated installed-system GRUB are not complete.

The beta is KDE-only. XFCE and Openbox packages/profile choices are deferred until the KDE release path, installer, updates and application library are stable.

## 10. Validation

Every change must pass the relevant code and package tests. Before a release candidate:

- SVG parsing, icon lookup and light/dark contrast checks.
- Plasma layout script execution and visual screenshots at two resolutions and scaling levels.
- Runtime control tests against the actual NetworkManager, BlueZ, PipeWire and KScreen services.
- Rust formatting, tests, compilation and Clippy per crate.
- Arch package build, dependency/conflict and signature verification.
- ISO build and live-boot VM tests.
- Installer storage-plan vs actual partition-table diff in disposable VMs.
- GRUB boot/recovery tests in UEFI and legacy BIOS where supported.
- Update discovery, notification persistence, package transaction, interruption and rollback tests.

Do not claim a feature is complete because its source file exists or CI compiles it.
