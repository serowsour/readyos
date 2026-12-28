# Ready OS

Ready OS is a desktop Linux project built on Arch. The aim is simple: a system that feels considered from the first boot, stays understandable, and lets people choose the tools and desktop that suit their computer.

The project is being built in small, testable steps. This repository contains the live preview, the original visual assets and the system tools we are developing around KDE Plasma and XFCE.

## What is in this preview

- Arch Linux and the upstream Archiso live environment.
- KDE Plasma as the main desktop, with Dolphin and Konsole kept close at hand.
- An XFCE session prepared for the **Oh My PC** profile.
- A native GTK 4 Ready OS Live Preview window. The live session no longer opens the HTML welcome page.
- A growing original SVG icon family for applications, volume, battery, network, Bluetooth, power, devices and folders.
- Three quiet desktop wallpapers, a dark teal color scheme, a large localized clock widget and a rounded Plasma theme.
- A Plymouth startup animation, with the upstream Archiso bootloader configuration retained (GRUB for UEFI; Syslinux for BIOS).

The new visual layer is in the source tree now. It still needs a successful rebuilt ISO and a fresh VM test before it can be considered part of a verified preview.

## What is not ready yet

This is live media, not an installer. There is no supported disk installation, Update Center, signed Ready OS package repository or recovery system yet.

Firefox has been removed from the live package set. Brave is the intended browser, but its Arch packaging path uses the community AUR rather than an official Arch repository package. We are keeping the base image free of unreviewed AUR build scripts; the optional Brave and AUR-helper route is documented separately and is not installed yet.

The Optimizer currently reports system information and offers read-only suggestions. It does not kill processes, disable services or change kernel settings.

## Project structure

- `apps/readyos-center/` — source for the native Welcome, Hardware and Optimizer pages.
- `branding/icons/ReadyOS/` — scalable application and system icons.
- `branding/wallpapers/ReadyOS/` — original desktop backgrounds.
- `branding/plasma/` and `branding/colors/` — Plasma clock, theme, layout and color scheme.
- `branding/plymouth/ReadyOS/` — animated startup theme.
- `iso/` and `scripts/` — Archiso overlay, package selection and build checks.
- `packaging/` — Arch PKGBUILD recipes for the Ready OS visual packages.
- `docs/` — architecture, testing, licensing and contributor notes.

## Testing

Use a disposable virtual machine. Do not attach a host disk containing personal data to installation experiments. See [Getting Started](docs/GETTING_STARTED.md), [Beta Testing](docs/BETA_TESTING.md) and [Installation Status](docs/INSTALLATION.md).

The build status and known limitations are recorded in [the Development Log](docs/DEVLOG.md). No graphical feature is marked as verified until it has been tested in a VM.
