# Brave browser and Arch packaging

**Status:** Brave is the selected default-browser target for Ready OS and is intended to be preinstalled in the ISO. It is not included in the current image yet.

Brave's current Linux installation guide says that the Arch path requires an AUR helper and points users to the community `brave-bin` package. This is not an official Arch repository package. The ArchWiki describes AUR build files as unofficial, not thoroughly vetted and requiring manual inspection before building. See the [Brave installation guide](https://brave.com/linux/) and the [ArchWiki AUR guidance](https://wiki.archlinux.org/title/Arch_User_Repository).

## Recommended Ready OS approach

Do **not** put `yay`, `paru` or another general AUR helper in the live ISO merely to install the browser.

Instead, maintain a narrow Ready OS-owned package recipe for the exact stable Brave release:
1. Pin the reviewed packaging source and its revision. Inspect every build/install script and every downloaded source.
2. Fetch only from the vendor's official distribution endpoint. Verify the vendor's cryptographic signature where supplied; otherwise pin and verify a SHA-256 value obtained through a trusted, separately verified release process.
3. Review the browser's component licences, trademarks, redistribution rights and required notices before placing its binaries inside the ISO. The existence of an AUR recipe does not grant Ready OS redistribution rights.
4. Build the package in a clean Arch container as an unprivileged build user, with no signing key or release secret available to the build script.
5. Publish the resulting package through the future signed Ready OS package repository and integrate it into the ISO only after signature verification, upgrade tests and the redistribution review pass.

If redistribution is not clearly permitted, the safe fallback is a first-boot installer that fetches the browser directly from Brave after the user approves it. That is less convenient than preinstallation, so the redistribution check is a release blocker rather than something to assume.

## Current implementation boundary

- Firefox has been removed from the live package selection.
- Brave is not silently replaced by an arbitrary AUR binary.
- No AUR helper is installed in the ISO.
- This document is a packaging recommendation, not an implemented browser package or an assertion that Brave is already present.

## Upstream references

- Brave: https://brave.com/linux/
- ArchWiki — Arch User Repository: https://wiki.archlinux.org/title/Arch_User_Repository
- ArchWiki — AUR helpers: https://wiki.archlinux.org/title/AUR_helpers
