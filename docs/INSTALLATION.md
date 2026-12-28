# Ready OS — Installation Status

**There is no supported Ready OS graphical installer yet.**

The current project produces experimental Archiso live media. It is not a supported installer, and the current storage planner is read-only. Do not use it to create, resize, format or erase partitions on a real disk.

## Current beta target

- Arch Linux x86_64 live media.
- KDE Plasma 6 only.
- NetworkManager and PipeWire/WirePlumber.
- Original Ready OS branding, icons, Plasma theme and layout under development.
- Temporary live account; this is not an installed user account.
- Upstream Dolphin, Konsole, Spectacle, Gwenview and VLC remain available.

XFCE / Oh My PC and Openbox / Potato are deferred and are not part of this beta.

## Intended graphical installer

The installer will be a Rust/GTK 4 wizard. Archinstall is the engine candidate; the graphical application will own the user flow and show a reviewable plan, while Archinstall performs the supported Arch installation steps.

The exact Archinstall configuration schema must be pinned and validated before the install action is enabled. Its general configuration and credential configuration are separate inputs. Credential data must be short-lived, stored only on a temporary filesystem with mode 0600, excluded from logs and removed on every exit path.

The planned flow is:

1. Welcome, language and accessibility.
2. Keyboard, locale and time zone.
3. Network readiness.
4. Hardware and firmware compatibility report.
5. User account and host name.
6. Disk selection and layout proposal.
7. Filesystem, Btrfs subvolumes and optional LUKS2 encryption.
8. KDE Plasma and the Ready OS system application selection.
9. GRUB bootloader configuration.
10. Review every proposed disk and partition change.
11. Explicit final confirmation.
12. Install progress, completion and first boot.

## Storage safety requirements

- Identify each disk by model, serial, path and capacity.
- Show the full existing partition table and exact changes before installation.
- Reuse an existing EFI System Partition without formatting by default.
- Never silently resize, reformat or delete Windows/data partitions.
- Refuse ambiguous, unsupported, mounted, removable or insufficient-space layouts.
- Require explicit confirmation for every destructive action.
- Do not use a snapshot on the same physical disk as a substitute for an external backup.

The existing Python storage planner only inspects disks and generates a proposal. It is not connected to a graphical installer or destructive execution path.

## Bootloader requirements

GRUB is the requested installed-system bootloader. The GRUB menu in the live ISO is not proof that GRUB has been installed correctly to a target disk. The installed VM must boot independently in UEFI and legacy BIOS modes where supported, and fallback/recovery paths must be tested.

## Release gate

Before any installer build can be called usable, it must pass disposable VM tests for:

- blank UEFI/GPT disk;
- existing EFI System Partition;
- Windows/data dual boot with unchanged protected partitions;
- multiple disks and incorrect target selection;
- optional LUKS2 encryption;
- insufficient space and unsupported partition layouts;
- interrupted download, package installation and power loss;
- GRUB boot, fallback and recovery.

No installer should be advertised as supported until those tests pass and the exact Archinstall config contract has been checked against the pinned version.
