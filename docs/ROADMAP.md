# Ready OS Roadmap

This roadmap is intentionally incremental. A milestone is complete only when its result is reproducible and tested.

## Milestone 0 — Project foundation
- [x] Create repository and initial architecture documentation.
- [ ] Decide project source-code license and contribution policy (separate from asset licenses).
- [x] Record FOSS-first component intake and redistribution policy.
- [ ] Define naming, versioning and supported hardware policy.
- [ ] Add issue templates and contribution guidance.

## Milestone 1 — Bootable base
- [x] Add a repeatable x86_64 build script that layers Ready OS over the upstream Archiso `baseline` profile.
- [ ] Build the KDE live ISO in an Arch build environment.
- [ ] Boot-test it in a UEFI virtual machine.
- [ ] Verify networking, storage detection and shutdown/reboot.
- [x] Document build requirements, beta scope and limitations.

## Milestone 2 — Normal profile
- [x] Add the first KDE Plasma/SDDM package and live-session configuration (build/runtime verification pending).
- [x] Add the first core desktop application selection (not yet an installed-system package bundle).
- [x] Configure NetworkManager and PipeWire and remove conflicting baseline service presets (runtime verification pending).
- [x] Add the first Ready OS live Welcome page, shortcuts and icon theme.
- [ ] Measure idle resource use and boot behavior.

## Milestone 3 — Experience system
- [x] Define catalog schema v1 and register Beginner, Regular, Producer, Gamer and Streamer plus Simple/Regular/Custom layout IDs.

- [ ] Implement Beginner configuration for KDE.
- [ ] Implement Regular GUI configuration for KDE.
- [ ] Implement Producer specializations and package bundles.
- [ ] Add a Profile Manager with safe, reversible changes.

## Milestone 4 — Other hardware profiles
- [x] Add the initial XFCE/Oh My PC session package set (visual adapter and VM validation pending).
- [ ] Add Openbox/Potato with required desktop components.
- [ ] Implement hardware recommendations with manual override.
- [ ] Test all profile and experience combinations.

## Milestone 5 — Visual system and utilities
- [x] Create the original ReadyOS SVG icon family for apps, status, actions, devices and places (visual QA pending).
- [x] Expand the icon PKGBUILD to package all icon contexts (Arch package build and visual QA pending).
- [ ] Build the icon package with makepkg in an Arch build environment.
- [ ] Visually test icon lookup in KDE Plasma, XFCE and Openbox.
- [x] Add the first Ready OS visual package sources: rounded Plasma theme, teal color scheme, clock plasmoid and three original wallpapers (runtime polish pending).
- [x] Replace the HTML-launched welcome page with a native GTK 4 Live Preview window (runtime validation pending).
- [x] Add initial read-only Hardware/Diagnostics and Optimizer utility prototypes (runtime validation pending).
- [x] Add KDE Regular layout v2 with a responsive desktop clock, wallpaper selection and Icons-Only Task Manager (VM validation pending).
- [x] Add the first Plymouth splash theme and initramfs integration logic (boot test pending).

## Milestone 6 — Updates and distribution
- [x] Add a manual GitHub Actions Arch-container workflow for building and uploading the live ISO artifact (workflow execution and artifact verification pending).
- [ ] Define signing-key handling and repository trust.
- [ ] Publish a test package repository.
- [ ] Implement a safe Update Center frontend.
- [ ] Add update transaction tests and recovery documentation.
- [ ] Automate ISO release builds and checksums.

## Milestone 7 — Installer and release readiness
- [ ] Select and integrate an installer strategy.
- [ ] Implement language, disk, user, encryption and profile screens.
- [ ] Test destructive disk flows in disposable VMs only.
- [ ] Generate an SPDX SBOM and third-party notice inventory from the exact shipped package manifest.
- [ ] Complete package, firmware, asset and trademark review; publish all required source and license notices.
- [ ] Publish release notes, checksums and installation documentation.
- [ ] Produce a clearly labelled alpha release.

## Non-goals for the first prototype
- A custom Linux kernel.
- A replacement package manager.
- A fully independent desktop shell.
- Automatic hardware decisions that cannot be overridden.
- An untested installer that writes to physical disks.
