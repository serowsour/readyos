# Ready OS Roadmap

This roadmap is intentionally incremental. A milestone is complete only when its result is reproducible and tested.

## Milestone 0 — Project foundation
- [x] Create repository and initial architecture documentation.
- [ ] Decide project source-code license and contribution policy (separate from asset licenses).
- [x] Record FOSS-first component intake and redistribution policy.
- [ ] Define naming, versioning and supported hardware policy.
- [ ] Add issue templates and contribution guidance.

## Milestone 1 — Bootable base
- [ ] Create an Archiso profile for x86_64.
- [ ] Build a minimal live ISO.
- [ ] Boot-test it in a UEFI virtual machine.
- [ ] Verify networking, storage detection and shutdown/reboot.
- [ ] Document build requirements and limitations.

## Milestone 2 — Normal profile
- [ ] Add KDE Plasma and SDDM.
- [ ] Add the core application bundle.
- [ ] Add sensible service defaults.
- [ ] Add Ready OS branding and first-run welcome screen.
- [ ] Measure idle resource use and boot behavior.

## Milestone 3 — Experience system
- [ ] Define a versioned profile schema.
- [ ] Implement Beginner configuration for KDE.
- [ ] Implement Regular GUI configuration for KDE.
- [ ] Implement Producer specializations and package bundles.
- [ ] Add a Profile Manager with safe, reversible changes.

## Milestone 4 — Other hardware profiles
- [ ] Add XFCE/Oh My PC.
- [ ] Add Openbox/Potato with required desktop components.
- [ ] Implement hardware recommendations with manual override.
- [ ] Test all profile and experience combinations.

## Milestone 5 — Visual system and utilities
- [x] Create initial original ReadyOS SVG application icon theme (16 icons, v0.1).
- [x] Add an initial Arch PKGBUILD recipe for the icon theme (shell syntax and package-function smoke test; full package build pending).
- [ ] Build the icon package with makepkg in an Arch build environment.
- [ ] Visually test icon lookup in KDE Plasma, XFCE and Openbox.
- [ ] Create the complete visual theme package (panels, colors, widgets and wallpapers).
- [ ] Implement Welcome Center and About/Credits.
- [ ] Implement System Information and useful utilities.
- [ ] Add desktop-specific Regular GUI adapters.

## Milestone 6 — Updates and distribution
- [ ] Establish package build automation.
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
