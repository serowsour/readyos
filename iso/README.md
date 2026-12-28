# Ready OS Live Beta 0.1

**Target:** x86_64  
**Base:** Arch Linux  
**ISO builder:** upstream Archiso  
**Starting profile:** upstream `baseline` profile  
**Desktop:** KDE Plasma (Wayland)  
**Display manager:** SDDM  
**Package manager:** pacman using official Arch repositories

This is the first desktop preview, not a finished installable distribution.

## What is included

- An isolated copy of the installed Archiso `baseline` profile for bootloader, kernel and live-image infrastructure.
- KDE Plasma with SDDM and an ephemeral `readyos` live account.
- NetworkManager and the Plasma network applet.
- PipeWire, PipeWire ALSA/PulseAudio compatibility and WirePlumber.
- Firefox, Dolphin, Konsole, Kate, Ark, Spectacle, System Settings and Plasma System Monitor.
- The initial 16-icon ReadyOS SVG theme.
- Ready OS application shortcuts and a local Welcome page.
- Hardware and storage diagnostic tools from the official Arch repositories.

The Ready OS additions are listed in `packages.x86_64`. The build keeps Arch's pacman configuration, official repositories, package signatures, kernel, boot configuration and Archiso build pipeline. Ready OS does not fork or replace pacman. Before adding the desktop layer, the build removes the baseline profile's `openssh` and `cloud-init` packages plus its enabled `sshd`, `systemd-networkd`, `systemd-resolved` and associated wait/socket presets. NetworkManager is then enabled as the single desktop network manager.

## FOSS-first policy

The explicit Ready OS package additions do not request proprietary desktop applications or separate firmware/microcode bundles. That is not equivalent to a completed legal audit of every transitive dependency, every file shipped by the upstream baseline profile, firmware requirement, font, codec or trademark. Do not market this beta as a fully audited FOSS image until a package manifest and SPDX SBOM have been generated and reviewed.

The lack of a firmware bundle may reduce Wi-Fi, Bluetooth, audio or graphics compatibility on some machines. This is a deliberate limitation of the first FOSS-first preview, not a promise of universal hardware support.

## Build requirements

Build on an x86_64 Arch Linux system with:

- `archiso` installed;
- Git and the Ready OS repository checkout;
- network access to official Arch mirrors;
- sufficient free disk space for downloaded packages, the image root filesystem and temporary work files;
- a Linux filesystem for the build workspace.

## Build

From the repository root:

```bash
bash scripts/check-profile.sh
python3 scripts/validate-catalog.py
sudo bash scripts/build-iso.sh
```

The script uses `/usr/share/archiso/configs/baseline` by default, copies it into an isolated temporary profile under `.build/`, adds the Ready OS packages and overlay, then calls `mkarchiso`.

To use another installed Archiso profile for development comparison:

```bash
sudo READYOS_ARCHISO_PROFILE=/path/to/archiso/profile bash scripts/build-iso.sh
```

The older `ARCHISO_RELENG` environment variable remains accepted as a compatibility override, but the default is now `baseline`.

Output and checksum:

- `.build/out/readyos-live-*.iso`
- `.build/out/readyos-live-*.iso.sha256`

Each build uses a fresh temporary profile and work directory under `.build/`; both are removed when the build script exits. Previous files matching `readyos-live-*.iso` and their checksum sidecars in `.build/out/` are replaced so the output directory contains only the latest Ready OS ISO.

## Live account and privileges

The image creates the `readyos` account during boot and SDDM automatically opens a Plasma session for that account. The first-run layout helper uses `gdbus` from the standard Arch `glib2` package to call Plasma's documented scripting D-Bus method; it does not install Qt development tools solely to gain a D-Bus client. The live-only sudoers rule grants passwordless sudo to the wheel group to support local preview tasks. This is confined to the ephemeral live medium and must never be copied into an installed system.

The upstream baseline enables SSH by default and includes a permissive Archiso SSH configuration; the Ready OS build removes the `openssh` package, its enabled service link and that configuration drop-in. The same build removes cloud-init and baseline systemd-networkd/resolved startup links. This intended service state must still be confirmed in the VM test.

## Known limitations

- This image is a live desktop preview, not a Ready OS installer.
- Do not use it to repartition, format or install to a physical disk.
- No Ready OS installer, Update Center, Security Center, signed Ready OS repository or recovery system is present.
- An initial Ready OS Regular layout template creates a top information panel and a centered bottom task dock using upstream Plasma widgets. It is applied only to the ephemeral live user. The finished translucent/glass Plasma Style, custom panel artwork and full shell integration are not implemented; this preview still uses upstream Plasma styling and Breeze Dark defaults.
- Beginner, Producer, Gamer and Streamer experiences are not yet integrated into the booted desktop.
- XFCE/Oh My PC and Openbox/Potato profiles are not included yet.
- Hardware support is not universal; firmware has not been bundled.
- The ISO has not yet been built or boot-tested by the project owner. Treat it as an experimental artifact until the beta test checklist is completed.

See `docs/BETA_TESTING.md` before reporting a test result.
