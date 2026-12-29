# Ready OS — Distribution and Integration Code Audit

**Audit date:** 2026-12-29  
**Repository:** [serowsour/readyos](https://github.com/serowsour/readyos)  
**Related source:** [ready_apps](https://github.com/serowsour/ready_apps), [readyupdates](https://github.com/serowsour/readyupdates)  
**Scope:** Current Archiso profile, ISO build and validation scripts, package selection, product/install documentation and integration boundaries.  
**Result:** Experimental live-media foundation. Not an installable or release-ready distribution.

## Findings by source area

### 1. `scripts/build-iso.sh`

- The script deliberately builds from a copy of the upstream Archiso baseline, keeps upstream boot infrastructure, adds Ready OS packages and overlays, and does not replace pacman. This is the correct architectural boundary.
- The script requires an Arch Linux x86_64 host, root, pacman and mkarchiso. It is not a portable build script for Ubuntu/macOS/Windows.
- It modifies initramfs hooks and boot arguments in the copied profile, then invokes mkarchiso. Shell syntax and profile checks do not prove that the resulting image boots on both UEFI and BIOS.
- The script writes a SHA-256 sidecar, but a checksum is not a cryptographic signature. Production publication still needs a detached signature and a protected signing process.
- It labels the image as Live Preview 0.2. It must not be relabelled as an installable release until an installer and installed-system boot path exist.
- Required work: build from a pinned/reviewed Archiso baseline; record the exact Arch package manifest and source commit; verify the ISO hash and signature; boot in disposable UEFI/BIOS VMs; test both live boot paths.

### 2. `scripts/check-profile.sh`

- It checks shell syntax, duplicate/invalid package names, required package names and expected overlay files.
- These are useful static checks, but they do not prove package resolution, service startup, Plasma layout behavior, hardware handling, app launch behavior or update safety.
- It requires the Python live-preview scripts and several overlay assets; the build job must keep those files and permissions synchronized with the profile.
- Required work: add tests for generated profile output and boot configuration, verify package resolution on Arch, and add VM smoke tests after the ISO artifact is built.

### 3. `iso/packages.x86_64`

- The current live list contains the KDE Plasma desktop and upstream tools such as Dolphin, Konsole, Spectacle, Gwenview, VLC and KCalc.
- It does not contain the compiled Rust Ready Apps packages or a graphical installer package. Source code in a separate repository does not make an application available in the ISO.
- The stale comment mentioning an “Oh My PC XFCE session” was corrected in commit `a496c57f888fd84d6f949fcf2274371dc8f23c29`. XFCE and Openbox remain deferred from the current KDE-only preview.
- The update agent requires `checkupdates` from `pacman-contrib`, but `pacman-contrib` is not present in the current live package list. The agent is not packaged or installed by this profile either.
- The stale XFCE package-list comment and stale Live Preview card have been corrected. The current source also has a compact desktop clock without a drawn background card and a separate floating-panel request; this has passed static profile CI but has not been tested inside Plasma Shell.
- Required work: only add first-party packages after package recipes, signatures and runtime checks exist; add dependencies and service/autostart integration together rather than listing source-only features.

### 4. Live-session overlay

- The image creates a temporary `readyos` account and a live-only passwordless sudo policy. This is an explicitly isolated live-media convenience and must never leak into an installed user account.
- SDDM autologin and the temporary account should be tested from a freshly built ISO. Static file existence checks cannot prove the systemd ordering or graphical session works.
- Ready OS branding, icons, Plasma assets and Plymouth are copied into the image; no real screenshot or Plasma runtime test is recorded by the current audit.
- Required work: test fresh live-user creation, reboot persistence expectations, session startup, logout/login, screen scaling, multiple monitors and failure behavior.

### 5. Installer and installed system

- `docs/INSTALLATION.md` correctly states that no supported Ready OS graphical installer exists.
- No tested partitioning, formatting, account creation, encryption setup, installed-system GRUB configuration, recovery or rollback path is available.
- The ISO bootloader is not the installed-system bootloader. The upstream Archiso UEFI GRUB menu does not prove that an installed Ready OS system has GRUB configured correctly.
- The product plan has been reconciled in `READY_OS_MASTER_PLAN.md`: firewalld/Plasma Firewall remains an unvalidated candidate, and the installer candidate is Archinstall behind a Ready OS GUI. The plan explicitly keeps both decisions provisional pending integration and VM tests.
- The master plan, app architecture and root README now explicitly state that KDE Plasma is the only current desktop target. XFCE/Openbox remain long-term deferred profiles; GNOME/LXQt are proposals.
- The official Archinstall documentation describes it as a Python library suitable for a custom front end, but ArchWiki warns that manual partitioning does not protect against overlapping/misaligned layouts. The installer must add an independent preflight and disposable-VM test suite. Calamares' former GitHub repository is archived and points contributors to its moved Codeberg project.
- Required work: settle these architecture decisions in one authoritative ADR; then implement a minimal, safe installer and test every partition action only against disposable virtual disks.

### 6. Updates, package repository and recovery

- The underlying package manager remains pacman, as it should for an Arch-based distribution. Complete transactions are required; partial upgrades must not be introduced.
- `readyupdates` does not yet provide a production signed package database, package archive publication, channel metadata or rollback-tested packages.
- The Ready Apps Update Agent now has merged source hardening (timeouts, atomic user-state persistence, full package/version snapshots and waiting for the pacman terminal process to finish). It still only checks Arch package updates, is not packaged/installed in this ISO and is not a Ready OS release manager.
- A checksum file is not a package signature, and Git commit signing does not sign pacman package payloads or repository metadata.
- No protected signing key, signed Ready OS repository, update transaction frontend, tested snapshots or restore workflow is available.
- Required work: implement package recipes and reproducible builds; configure protected offline/restricted signing; sign packages and repository metadata; validate signature rejection; implement update transaction and recovery tests.

## Verified artifacts and test boundaries

The latest completed Live Beta Build is run 203:
- Artifact: `readyos-live-preview-0.2`
- Artifact ID: `18097869173`
- Size: `1,569,884,150` bytes
- SHA-256 of the uploaded artifact archive: `5ffec296ad390d02b3d633c16d69f6de3c0e3c34552d1854ea999ac7cfc8f251`
- Source commit: `6b9ce3cbe4e9d497337001bdc43d3e210bd1f5b3`

This artifact contains the dark/forest identity, updated wallpapers and white Plymouth wordmark but predates the full-width panel integration. Build run 204 is in progress on commit `2706547c8affba094aa20b8c2307e1140c0d8ec9`. CI artifact production does **not** prove a successful live boot, correct graphics, working controls, installation or recovery.

The initial Plasma clock/panel PR #3 passed Ready OS CI run 331. The follow-up PR #4 corrected a duplicate digital clock and a broken property validator; its run 338 also passed shell syntax, profile checks and ShellCheck. Neither workflow executes Plasma QML or renders the desktop. The audit environment had no Rust/Cargo toolchain, GTK 4 development files, QEMU or KVM device. No local compile, VM boot or genuine desktop screenshot was performed during this session.

## Release gate

Ready OS must remain labelled as a beta/live preview until all of these are true:
1. the ISO is built from a documented source commit and its package manifest is reviewed;
2. UEFI and BIOS boot are tested in disposable VMs;
3. a graphical installer safely handles blank disks, existing EFI/Windows partitions, encryption, multiple disks, cancellation and errors;
4. installed-system boot through the selected bootloader is tested;
5. the predefined Ready Apps bundle has built, signed packages and runtime tests;
6. update signatures, full-upgrade transactions, interrupted updates, snapshots and recovery are tested;
7. a real VM screenshot documents the exact tested build.



## Integrated visual identity

PR #5 (`6b9ce3cbe4e9d497337001bdc43d3e210bd1f5b3`) integrated flat transparent day/night logos, the white Plymouth wordmark, four near-black forest wallpapers, Ready OS SVG icon normalization, the near-black KDE palette and the Ready R launcher. PR #6 (`2706547c8affba094aa20b8c2307e1140c0d8ec9`) changed the single top panel to full width and moved the clock into that panel, with native Plasma spacers and a dodge-windows lower dock. Ready OS CI runs 348 and 349 passed static checks. Build 204 is in progress. No disposable VM graphical test has been performed.
