# Ready OS Live Beta 0.1 — Test Plan

**Status:** Test plan only. No test result is implied by this document.

## Purpose

This checklist verifies that the Archiso-based live preview boots and that its desktop components work. It does not certify the image for installation or production use.

## Test environment

Use disposable virtual machines. Record:

- host operating system and version;
- CPU model and allocated vCPUs;
- allocated RAM;
- virtual graphics adapter and video memory;
- virtual disk size (no guest OS installation is required for the live test);
- firmware mode (UEFI or BIOS);
- ISO filename and SHA-256 checksum;
- build commit SHA and build timestamp.

Do not use a physical disk containing personal data for destructive installation experiments.

## Boot and desktop

- [ ] ISO checksum matches the generated .sha256 file.
- [ ] ISO boots in a UEFI virtual machine.
- [ ] ISO boots in a BIOS virtual machine where that mode is supported by the selected Archiso baseline profile.
- [ ] SDDM starts without a login loop.
- [ ] The temporary `readyos` account is created before SDDM starts.
- [ ] Plasma Wayland session starts.
- [ ] Keyboard and pointer work.
- [ ] Screen resolution and scaling are usable.
- [ ] Reboot and shutdown complete without an emergency shell.
- [ ] The live session does not expose a Ready OS installer or suggest that installation is supported.

## Network

- [ ] NetworkManager service is active.
- [ ] Plasma network applet is visible.
- [ ] A wired network connection can be established in the VM.
- [ ] Wi-Fi behavior is recorded as unsupported/not available where the VM or host requires firmware that is not included.
- [ ] OpenSSH is absent from the resolved package manifest and no `sshd.service`/`sshd.socket` unit is active.
- [ ] `systemd-networkd`, `systemd-resolved` and `cloud-init` are not started; NetworkManager is the sole enabled network manager.

## Audio and desktop applications

- [ ] PipeWire is running in the live user session.
- [ ] WirePlumber is running in the live user session.
- [ ] Playback works with an available virtual audio device.
- [ ] Firefox starts and displays the local Welcome page.
- [ ] Dolphin opens the home directory.
- [ ] Konsole opens a terminal.
- [ ] Kate opens a text file.
- [ ] System Settings opens.
- [ ] Plasma System Monitor opens.
- [ ] ReadyOS icon names resolve and missing icons fall back cleanly to Breeze/hicolor.
- [ ] The Ready OS Regular layout creates a top panel with Kickoff, system tray and clock.
- [ ] The layout applier uses the `gdbus` CLI from `glib2` and does not add Qt development tools solely for D-Bus.
- [ ] The bottom dock contains the Plasma task manager and is centered.
- [ ] No duplicate stock panel remains after the layout is applied.
- [ ] If the required Plasma widgets are unavailable, the original Plasma panel remains intact and the session is usable.
- [ ] The initial layout is recognized as a geometry/widget preview; the custom translucent Plasma Style is still pending.

## Live-user privilege boundary

- [ ] SDDM autologin uses only the temporary `readyos` account.
- [ ] The live account has UID 1000 and a home directory.
- [ ] Passwordless sudo works only in the live image as documented.
- [ ] The sudoers drop-in is not included in any installed-system package.
- [ ] The live account and its credentials are not reused for a future installed system.

## Package and source verification

- [ ] Build log records exact Archiso package version and package manifest.
- [ ] No extra repository is configured in the image.
- [ ] Package signatures are enforced by the inherited Arch pacman configuration.
- [ ] Full resolved package list is captured from the built image.
- [ ] SPDX SBOM and third-party notice inventory are generated.
- [ ] Firmware, microcode, codec, font, browser component and trademark exceptions are reviewed before using a FOSS-only claim.

## Results reporting

For each test, record PASS, FAIL, BLOCKED or NOT RUN, plus the test environment and log excerpt. A test is not a PASS because the relevant package appears in the package list.

The following are separate release gates and cannot be inferred from a live desktop test:

- Ready OS installer correctness;
- destructive storage flow safety;
- signed Ready OS repository and update transaction safety;
- rollback/recovery;
- full legal/license compliance;
- Gamer/Streamer performance claims;
- support across physical GPUs, Wi-Fi adapters and laptops.
