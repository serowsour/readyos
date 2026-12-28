# Ready OS

Ready OS is a desktop Linux project built on Arch. The aim is simple: a system that feels considered from the first boot, stays understandable, and lets people choose the tools and desktop that suit their computer.

The project is being built in small, testable steps. This repository contains the live preview, original visual assets and the system tools we are developing around KDE Plasma and XFCE.

## The current live base

- Arch Linux and the upstream Archiso live environment.
- KDE Plasma as the main desktop, with Dolphin and Konsole kept close at hand.
- NetworkManager and PipeWire for networking and audio.
- XFCE session packages prepared for the **Oh My PC** profile; the XFCE session still needs its own VM test.
- A temporary live account. This is not an installed user profile.

## The next visual preview, in source

- A native GTK 4 Ready OS Live Preview window. The live session is being changed so it no longer opens the HTML welcome page.
- A larger original SVG icon family for applications, volume, battery, network, Bluetooth, power, devices and folders.
- Three quiet desktop wallpapers, a dark teal color scheme, a large localized clock widget and a rounded Plasma theme.
- A Plymouth startup animation, with the upstream Archiso bootloader configuration retained (GRUB for UEFI; the upstream BIOS path).

These visual changes are in the source tree. They are **not yet verified in a rebuilt ISO** and still need a fresh VM test.

## What is not ready yet

This is live media, not an installer. There is no supported disk installation, Update Center, signed Ready OS package repository or recovery system yet.

Firefox has been removed from the live package set. Brave is the intended browser, but its Arch packaging path uses the community AUR rather than an official Arch repository package. We are keeping the base image free of unreviewed AUR build scripts; the optional Brave and AUR-helper route is described in [Brave and AUR support](docs/BRAVE_AND_AUR.md), and is not installed yet.

The Optimizer currently reports system information and offers read-only suggestions. It does not kill processes, disable services or change kernel settings.

## Project structure

- `apps/readyos-center/` — source for the current Python GTK Welcome, Hardware and Optimizer prototype.
- `apps/ready-settings/` — first Rust/GTK 4 Ready Settings prototype (not yet packaged in the ISO).
- `branding/icons/ReadyOS/` — scalable application and system icons.
- `branding/wallpapers/ReadyOS/` — original desktop backgrounds.
- `branding/plasma/` and `branding/colors/` — Plasma clock, theme, layout and color scheme.
- `branding/plymouth/ReadyOS/` — animated startup theme.
- `iso/` and `scripts/` — Archiso overlay, package selection and build checks.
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
- GNOME and LXQt as proposed additional desktop choices after the current Openbox, XFCE and KDE adapters;
- an application catalogue that clearly distinguishes official signed packages, Ready OS packages, community sources and proprietary add-ons.

These are product decisions and proposals, not features already present in the ISO. The live preview and installation status above remains unchanged until each component passes CI and virtual-machine testing.

## Branding and upstream credits

The interface uses the **Ready OS** name. About and Credits will say **“Ready OS is based on Arch Linux”**, identify the upstream projects and licences, and avoid any suggestion that Arch Linux endorses or sponsors Ready OS. Upstream names remain intact where required in technical files, package metadata and legal notices.
