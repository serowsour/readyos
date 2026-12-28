# Brave and AUR support

**Status:** Planned optional component; not included in the live image yet.

Brave is the intended Ready OS browser. Its current Linux installation documentation directs Arch users to an AUR helper and the `brave-bin` package. That is different from installing a package from an official Arch repository.

The Arch User Repository contains community-maintained build recipes (PKGBUILDs), not official Arch binary packages. Arch warns that AUR build files are unofficial, are not thoroughly vetted and must be inspected before use. AUR helpers such as yay automate parts of this process, but they do not make a PKGBUILD trustworthy or turn an AUR package into an officially supported Arch package.

## Ready OS decision

- Firefox has been removed from the live package selection.
- Brave is not silently substituted with an unreviewed binary or third-party repository.
- The base live image remains built from reviewed official Arch packages.
- A future **Optional / Non-free applications** component may provide Brave after its exact packaging recipe, upstream source, checksum/signature path, license notices and update lifecycle have been reviewed.
- AUR support (including yay) must be explicit, user-controlled and must show the PKGBUILD/source review step. It must not bypass full system upgrades or run package build scripts as root.

## Upstream references

- Brave installation guide: https://brave.com/linux/
- Arch Wiki — Arch User Repository: https://wiki.archlinux.org/title/Arch_User_Repository
- Arch Wiki — AUR helpers: https://wiki.archlinux.org/title/AUR_helpers

This document describes project policy and does not provide a blanket endorsement of arbitrary AUR packages.
