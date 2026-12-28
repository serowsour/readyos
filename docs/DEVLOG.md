# Ready OS Development Log

This file is the chronological record of work performed in the Ready OS repository.

## Mandatory workflow

Before every development session:
1. Read this file from top to bottom.
2. Read the relevant sections of READY_OS_MASTER_PLAN.md and related architecture/decision documents.
3. Inspect the current repository state before editing.
4. Add a short planned task entry before implementation work begins.

After each development session:
1. Record what was actually changed and why.
2. List exact files created, edited or removed.
3. Record commands/tests actually executed and their observed results.
4. Record failures, limitations and follow-up work.
5. Include the commit SHA or link once GitHub confirms the commit.
6. Re-read this file after updating it.

Do not write expected results as if they were observed results. Do not claim a build, test, deployment or upload succeeded unless confirmed. Planning and documentation changes must be distinguished from software implementation.

---

## 2026-12-28 — Initial product plan recorded

**Work type:** Planning/documentation only  
**Status:** Completed

### Goal
Record the owner's latest product direction as the central Ready OS specification, and establish the mandatory development logging process.

### Decisions captured from owner
- Add separate Gamer and Streamer user modes.
- Streamer mode should provide a gaming/streaming control panel and reduce avoidable background activity without disabling essential services.
- Provide three visual presets. Simple and Regular are owner-specified; Custom is proposed as the third pending approval.
- Simple should use familiar desktop conventions but original artwork and composition, not a Windows 10 copy.
- Regular should use an original dark, futuristic/glass visual identity with a top bar and bottom bar/dock; KDE Plasma is the flagship target.
- Brave is the proposed default browser; Firefox is optional.
- Keep the default application set minimal; users select optional applications during installation or the first-run guide.
- UFW is the owner's preferred firewall direction; validate its Arch/nftables integration and do not run competing firewall managers.
- Credits must acknowledge Arch Linux and all actual upstream software/assets shipped.
- The owner likes the proposed Nightly / Testing / Stable release-channel model.
- The owner requested an update repository model that does not require a self-managed physical server.

### Technical clarifications included
- A pacman repository can be hosted on static object storage; a self-managed server is not required.
- GitHub Actions builds and tests packages but is not itself the package manager.
- Old package archives can be pruned from the download repository after a safe retention period; this is separate from user data on installed systems.
- Pacman transactions replace package-owned files; user data and user configuration must remain outside package-owned paths and must not be removed by package hooks.
- Gamer/Streamer performance policies must be reversible and must not indiscriminately terminate processes or disable essential services.
- Package/repository signatures and protected signing-key custody are required before production distribution.

### Files
- READY_OS_MASTER_PLAN.md — created as the central draft specification.
- docs/DEVLOG.md — created to establish the required development record.

### Tests
- No software tests were run. This was a documentation-only change.
- GitHub confirmed the initial file creation commits: READY_OS_MASTER_PLAN.md = f0ad9496d9833363c70e0aaf2ece609b56fc9825; docs/DEVLOG.md = 593836d8750c25e4208b6fb6fed1fa9509ff825b.

### Outstanding
- Owner approval or revision of the master plan.
- Confirm the third visual preset and remaining open decisions listed in the master plan.
- No implementation work was performed as part of this entry.


## 2026-12-28 — Phase 1 planned: Ready OS icon system and licensing guardrails

**Work type:** Visual exploration, original vector assets, licensing documentation  
**Status:** Planned; implementation not yet started

### Planned task
- Establish an original Ready OS application-icon language from the generated concept reference.
- Create a first coherent set of standalone, scalable SVG icons and freedesktop icon-theme metadata.
- Document a FOSS-first intake and redistribution policy so no third-party component is included without a recorded license and compliance review.
- Keep generated concept artwork separate from production SVGs; the production icons will be authored as independent vector files.

### Sequence disclosure
A generated visual concept sheet was created before this planned entry was added. It is an exploratory reference only, is not being committed as a production asset, and is not being represented as a third-party licensed icon pack. This sequencing deviation is recorded explicitly.

### Planned validation
- Parse every SVG and the theme metadata as XML.
- Check every icon has the expected viewBox and independent vector content.
- Review paths, names and license metadata before committing.
- Re-read this log after recording the actual results.

### Scope boundary
This phase does not implement a desktop shell, installer, package manager, ISO, update client or full OS. No performance, security or bootability claims are made.


### Planned packaging extension (recorded before package-recipe implementation)
- Add a small Arch PKGBUILD for the ReadyOS icon theme, installing the theme metadata and the 16 standalone SVGs under `/usr/share/icons/ReadyOS`.
- Check the recipe's shell syntax.
- Do not claim a package archive was built unless `makepkg` is available and the build succeeds.


## 2026-12-28 — Phase 1 implemented: ReadyOS icon set and FOSS-first groundwork

**Work type:** Original visual assets, Arch package recipe, licensing documentation and project documentation  
**Status:** Initial icon deliverable completed; package build and desktop integration remain pending

### What was created
- Generated one original visual concept sheet for the icon direction. It is an exploratory reference only and was not committed as a production asset.
- Created 16 standalone SVG application icons in `branding/icons/ReadyOS/scalable/apps/`: Welcome, Settings, App Center, Update Center, Security, System Monitor, Theme Studio, Gaming, Streamer, Backup, Diagnostics, Profile Manager, Terminal, Browser, Files and About.
- Added the freedesktop `index.theme` metadata and an icon-theme README.
- Applied `CC0-1.0` to the 16 original SVG artwork files. This is limited to those SVG files, not the Ready OS project as a whole.
- Added `packaging/readyos-icons/PKGBUILD` (source file marked `0BSD`; packaged icon artwork marked `CC0-1.0`) and build-status documentation.
- Added `docs/LICENSING_POLICY.md` defining FOSS-first intake, source/license inventories, asset and trademark review, and a release gate.

### Project and roadmap updates
- Updated the root README to show the actual icon/theme and package-recipe status.
- Updated READY_OS_MASTER_PLAN.md to version 0.3-draft, mark implementation as authorized, record the first icon set, and clarify FOSS browser/firmware handling.
- Added ADR-008 for the FOSS-first release policy in docs/DECISIONS.md.
- Updated docs/ROADMAP.md to distinguish the completed initial SVG set and package recipe from the still-pending real package build and desktop integration.
- The initial browser candidate is now Firefox, subject to exact package review. Steam and REAPER are excluded from the official FOSS image/repository because they are proprietary. Firmware, microcode, codecs and DRM components require separate review and are not assumed to be FOSS.

### Files created
- `branding/icons/ReadyOS/index.theme`
- `branding/icons/ReadyOS/README.md`
- `branding/icons/ReadyOS/scalable/apps/readyos-welcome.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-settings.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-app-center.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-update-center.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-security.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-system-monitor.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-theme-studio.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-gaming.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-streamer.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-backup.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-diagnostics.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-profile-manager.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-terminal.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-browser.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-files.svg`
- `branding/icons/ReadyOS/scalable/apps/readyos-about.svg`
- `docs/LICENSING_POLICY.md`
- `packaging/readyos-icons/PKGBUILD`
- `packaging/readyos-icons/README.md`

### Files updated
- `README.md`
- `READY_OS_MASTER_PLAN.md`
- `docs/DECISIONS.md`
- `docs/ROADMAP.md`
- `docs/DEVLOG.md`

### Validation actually performed
- Fetched all 16 SVGs back from GitHub. A lightweight structural check found balanced opening/closing tags and verified the SVG namespace, 128×128 viewBox and CC0-1.0 SPDX marker on every file. This was **not** a full standards-compliant XML parser run.
- Read back `index.theme` and confirmed the scalable application directory metadata is present.
- Ran `bash -n /mnt/data/readyos-icons-pkg/PKGBUILD`: passed.
- Ran a `package()` smoke test against 16 fixture SVG files and fixture theme metadata: passed; the expected theme files were staged under the expected package paths.
- Checked for `makepkg`; it is not installed in the current environment. No Arch package archive was built.
- No KDE/XFCE/Openbox visual test, ISO build, VM boot test or installer test was run.

### Limitations and next work
- Run a full XML parser and visual asset review as part of CI or an Arch build environment.
- Build `readyos-icons` with `makepkg` on Arch and inspect the resulting package.
- Install and test the icon theme in KDE Plasma first, then XFCE and Openbox.
- Create the wider Ready OS design system: brand mark, palette/tokens, wallpapers, panels, widgets and themes.
- Continue the package-by-package license/firmware/codec audit before claiming a FOSS-only ISO. The policy reduces avoidable licensing risk but cannot guarantee that no legal claim or fine is possible.

### Confirmed commit references
- Phase plan log entry: ce7ed140c4a229053a12ae8aa43f36aa61473fbd
- Packaging extension plan entry: bbcc669fc9483f013563757cc17d8d5afafc8ab1
- SVG icons (one new-file commit per icon, in filename order listed above):
  - b2ac8a099b8a0efb4b0818c1892cdebde38ae67f
  - 921c9de5b3e1e9db75a449d34d3b348442df5d8a
  - 2176a6af8e4e95932c11be7b473bb90d70a5d047
  - 1982e232ac5368b1dbc28a175950ff45d0589574
  - db111846c6c8ca79d62d33b1518688b2d249f89d
  - eb3ba60b7f85198c317ad288c128aac74d17cb75
  - e3495d627fe0a7a6f98441549c486dbb634151e7
  - 115d069d8a5f18dd39d4d6a648c41ef20d77f2f4
  - 5f4dc89e6cccd6f2492c6388c9dfe030ad7c9de8
  - 9978e24bed56a8bbb197dea955c00a47c4b0c387
  - 7b5b7673a8cc9a74d3ac6fd618665f1d9a932b7d
  - 69e97ed5533746725c234b460f974bc73f61a056
  - c9e771d92c9e01b45d93ccf563924f5a4fad78ed
  - ccfdc4b51840e128adf1c6a881c33cb481a3bc97
  - b16e66d52133e5c9842a8ead2dc211fb090774d5
  - 6c5db867359aebe5083da550d3872ba9f5b51b3d
- Icon theme metadata: fa3a6b49827e8f134d60ea49aec47c52001ee359
- Icon theme README: 768e58cb37567e2db57a39a46e0c88feede909d8
- Licensing policy: 2125916cf3d51a3b3c95451aab2bfaa7ccb95a04
- PKGBUILD: c165b30080adc29db9c96491effbdd5e9ca7d874; diagnostic fix: c99f7c3c019e9f9abdbd6bae203700ec3b7ea741
- Package README: 6593b4bbe2f06ce50d6b3ac5e741dc00b8592328
- Root README final update: d1b16f4a29352533eb364deacbf3fc6610d4b705
- Master plan final update: 3894ca3ba5f754acce525b6f3ff9501a98b56f96
- FOSS-first ADR: 0f000628586c03819b877cc9315ef37c0f2da6c3
- Roadmap final update: 10cbb6191ad3e47d29a4674e343997f0da5f8c00


## 2026-12-28 — Phase 2 planned: Archiso KDE Live Beta 0.1

**Work type:** Archiso profile implementation, live desktop configuration and CI build automation  
**Status:** Planned; implementation not yet started

### Goal
Turn the current command-line/rescue ISO scaffold into a bootable, FOSS-first Ready OS live desktop preview based on official Arch Linux packages and Archiso.

### Implementation plan
- Use the installed upstream Archiso `baseline` profile as the source for boot infrastructure.
- Keep Arch Linux repositories and pacman package management unchanged.
- Add a curated x86_64 KDE Plasma Wayland desktop package set from official Arch repositories.
- Add SDDM autologin for a temporary live-only account created at boot, with passwordless wheel access restricted to the ephemeral live medium.
- Enable NetworkManager and use PipeWire/WirePlumber for the live session.
- Overlay the ReadyOS icon theme and a local Welcome page with launchers for installed desktop tools.
- Keep non-free firmware and proprietary applications out of the explicit Ready OS package additions; do not claim a fully audited FOSS image until the exact resolved package/license manifest is reviewed.
- Add checks for required profile files and package entries.
- Add a manually triggered GitHub Actions workflow on an Arch Linux container to build and upload the ISO artifact.

### Safety and scope
- This is a live desktop preview, not yet a Ready OS installer.
- Do not provide or add automatic disk partitioning/formatting.
- Do not call generic Archinstall an installer for the Ready OS custom profile.
- The live account and passwordless sudo are ephemeral and must not be copied to an installed system.
- Never add a permanently enabled SSH server.
- Do not remove any existing build or output directory outside the Ready OS `.build` workspace.

### Validation planned
- Run Bash syntax checks, profile structure checks and Python catalog checks.
- Validate JSON and XML/desktop-entry text structures locally where possible.
- Run ShellCheck if available.
- Do not claim an Arch ISO was built or booted unless the actual build/VM test succeeds.


### Planned visual extension: KDE Regular two-panel preview
- Use KDE's documented Plasma Desktop scripting API, not an external dock/shell, to provide an initial top information bar and bottom centered task dock.
- Add a reusable Plasma Layout Template so the same arrangement can be manually recreated from Plasma's Add Panels UI.
- Apply the layout automatically only in the ephemeral live user's first session, after Plasma has started.
- Check every required built-in widget exists before changing any existing panel; retain the upstream layout if a required widget is unavailable.
- Do not claim visual correctness until a VM screenshot and interaction test are performed.


## 2026-12-28 — Phase 2 implementation: Archiso KDE Live Beta scaffold

**Work type:** Archiso profile overlay, KDE live-session configuration, Plasma layout template, catalog validation and CI build automation  
**Status:** Source scaffold implemented; ISO build and boot validation are still pending

### Architecture implemented
- Reuse the installed official Archiso `baseline` profile for bootloader, kernel, live-media and package infrastructure. The Ready OS build copies this upstream profile into a temporary workspace; it does not fork Arch Linux or replace pacman.
- Preserve Arch pacman configuration, official repositories and package signature policy inherited from the Archiso profile.
- Add an explicit x86_64 KDE Plasma/Wayland package set with SDDM, NetworkManager, PipeWire/WirePlumber, Firefox, core KDE apps, diagnostics and the ReadyOS icon theme.
- Remove the baseline `openssh` and `cloud-init` package entries, SSH unit enablement and permissive SSH config, plus the baseline `systemd-networkd`/`systemd-resolved` service/socket/wait-online enablement. Enable NetworkManager as the live desktop's network manager.
- Create a temporary `readyos` live account (UID 1000) before SDDM starts. Passwordless wheel sudo is deliberately limited to the live image; it is not an installed-system policy.
- Configure SDDM autologin to the Plasma session, provide the ReadyOS icon theme and a local Welcome page, and add shortcuts for the included desktop tools.
- Add an initial Ready OS Regular Plasma layout template: top information panel and bottom centered task dock, using built-in KDE widgets. The first-run layout applier runs only in the temporary live account, checks required widgets before panel replacement, and preserves the stock panel if widget prerequisites are missing.
- The panel script uses only properties documented by the Plasma scripting API. Panel opacity/floating is not set by the script; a separate Plasma Style is still required for the final glass appearance.
- Use `gdbus` from Arch's `glib2` package for the Plasma D-Bus call, avoiding a separate Qt development-tools package solely to obtain `qdbus6`.
- Extend the profile catalog with Gamer and Streamer modes, optional gaming/streaming bundles and Simple/Regular/Custom visual-layout identifiers.

### Files created
- `iso/airootfs/etc/sddm.conf.d/10-readyos-live.conf`
- `iso/airootfs/etc/systemd/system/readyos-live-user.service`
- `iso/airootfs/etc/sudoers.d/10-readyos-live`
- `iso/airootfs/etc/skel/.config/kdeglobals`
- `iso/airootfs/etc/skel/.config/autostart/readyos-welcome.desktop`
- `iso/airootfs/etc/skel/.config/autostart/readyos-regular-layout.desktop`
- `iso/airootfs/usr/local/lib/readyos/prepare-live-user`
- `iso/airootfs/usr/local/lib/readyos/apply-plasma-layout`
- `iso/airootfs/usr/share/readyos/beta-info.txt`
- `iso/airootfs/usr/share/readyos/welcome.html`
- ReadyOS desktop launchers in `iso/airootfs/usr/share/applications/`
- `branding/plasma/ReadyOS-Regular/metadata.json`
- `branding/plasma/ReadyOS-Regular/contents/layout.js`
- `docs/BETA_TESTING.md`
- `.github/workflows/build-beta.yml`

### Files updated
- `scripts/build-iso.sh`
- `scripts/check-profile.sh`
- `scripts/validate-catalog.py`
- `iso/packages.x86_64`
- `profiles/catalog.json`
- `branding/icons/ReadyOS/index.theme`
- `README.md`
- `READY_OS_MASTER_PLAN.md`
- `docs/ARCHITECTURE.md`
- `docs/DECISIONS.md`
- `docs/ROADMAP.md`
- `iso/README.md`
- `docs/BETA_TESTING.md`
- `.github/workflows/build-beta.yml`
- `docs/DEVLOG.md`

### Validation actually performed
- The profile catalog parsed as JSON and its references passed a custom structural check: 3 hardware profiles, 5 experience modes, 3 desktop adapters, 5 application bundles and 3 visual layout presets.
- GitHub Actions `Ready OS CI` run 109 completed successfully on commit `c0579e17ef10d8c945fe48ca198e94b64c5a7e87`. Its steps for Bash syntax, profile checks and ShellCheck passed.
- GitHub Actions `Ready OS CI` run 108 also completed successfully on commit `3551932581c3cd42d149c2814ce4aa90dcbc87c6`.
- The Ready OS Live Beta Build run `52317864620` (run 18, commit `3551932581c3cd42d149c2814ce4aa90dcbc87c6`) completed with conclusion `success` at 2026-12-28 14:51:32 UTC. The `Build ISO in an official Arch Linux container` and `Upload ISO and checksum` steps both completed successfully.
- GitHub Actions artifact `readyos-live-beta-0.1` was created (artifact ID `18058758443`, size 1,612,522,675 bytes, created 2026-12-28 14:51:28 UTC, expiry 2027-01-04 14:50:36 UTC). GitHub reported artifact archive digest `sha256:263fc73854b51e77ef5760684fa308346a8255f7de08844aae220c8b6e4b6c2d`; this is the ZIP artifact digest, not the ISO's internal SHA-256 checksum.
- The workflow's `mkarchiso` build and artifact upload are now confirmed successful. The artifact archive was not downloaded and unpacked in this session, so the exact ISO filename and its internal checksum have not been independently inspected here.
- No QEMU/VM boot, graphical screenshot, audio/network runtime test or physical hardware test has been performed.
- No Ready OS installer, Update Center, signed Ready OS repository, recovery flow or finished translucent Plasma Style is implemented.

### Important limitations
- This is an experimental live desktop preview scaffold, not a complete installable beta.
- The live user/passwordless sudo configuration is temporary and must never be copied into an installed system.
- The FOSS-first package list is not a full legal audit. The complete resolved package list, firmware, fonts, browser components, codecs, trademarks and third-party notices still require review before a FOSS-only distribution claim.
- The current two-panel layout is a first Plasma scripting implementation. Its rendering and rollback behavior must be verified in a disposable VM.
- The build depends on the exact current upstream Archiso baseline profile and official Arch repositories; a successful CI build must still be followed by a VM boot test.

### Key commit references
- Phase 2 plan: `0d1c81e91cbf4179d6c0ef9f7680fcc3ddb7e0d7`
- ReadyOS live package list: `c7c04decf03132bc1c33dd3ccdab7a4b2e11d8f6`
- Archiso build script: `1425eca65ac439064afff50ac9739aa8bce51203` (initial); later hardening included `81fec7210b0893ff19867b5843a4e806773f21f8`, `eb7b866690765012a5c94fd40595c3c55a14cd6c`, `5a110d23085c70afca549255317b2bdf51d63591`, `5319fb3ab2e26fa60c5a84ed2980f2feeee420f8`
- Live account and Welcome overlay: see the individual file commits beginning `1e2c522e2e79999bd6c88f2e7862a035ddab7f53` through `bc2e1d3d7a18cbcffdeda4c30270891c6c9465d1`.
- Catalog and catalog checks: `f755fba25e080358e69ab471f0485ac205150ca3`, `dcc1ecd09266caf65380c9ec1583d693639322d2`, `a680fc55c6f4b9ba0a19e5885dd31a2129a1ce0e`
- Archiso service hardening: `81fec7210b0893ff19867b5843a4e806773f21f8`, `eb7b866690765012a5c94fd40595c3c55a14cd6c`
- Beta workflow initial setup: `5030f2fb2b7b233deb63ad49584748507b90ba64`
- Plasma layout metadata/script: `d5c02197b2a871e2c1bcfe66e786d6790d017275`, `4be7e9029fd5b1ed558fa07ebb5730b5691028de`
- Plasma layout first-session runner and autostart: `2efa031a2894b4a942a746e3b3809bbc3de55ebf`, `a0452c68311ab59ca7d93e09276ac9905576ae64`
- Plasma API correction: `8f293e69c71523f47ec59affb10e041aed03e90d`
- Lightweight GLib D-Bus switch: `c7c04decf03132bc1c33dd3ccdab7a4b2e11d8f6`, `751ea7f838018013306e8363e50b6037803f2942`, `86f09dc150e4948f76c505361a0d8ab90a7654aa`
- Latest beta workflow concurrency control: `4430c40cff7b3d4ac8ce166fa6fae3325b59c10b`
- Latest known Ready OS CI success: run 109, `c0579e17ef10d8c945fe48ca198e94b64c5a7e87`
- Latest known live ISO build status: run 18, ID `52317864620`, completed successfully; artifact `readyos-live-beta-0.1` (ID `18058758443`) is available until 2027-01-04.

### Next required release gates
1. Confirm or repair the Archiso build until a reproducible ISO and SHA-256 artifact exist.
2. Boot the ISO in a disposable UEFI VM and test SDDM, account creation, KDE, panels, network, audio, browser and shutdown.
3. Fix all runtime failures and repeat the build/VM test.
4. Only then consider an installer design and separately test storage operations in disposable VMs.
5. Produce a complete resolved-package SPDX SBOM and third-party notice set before making FOSS/legal compliance claims.


## 2026-12-28 — Phase 3 planned: first system utilities and XFCE adapter

**Work type:** System application foundation, desktop-profile integration and documentation  
**Status:** Planned; implementation not yet started

### Goal
Begin the system-utility layer requested by the project owner while preparing the XFCE (Oh My PC) desktop option. Keep the first applications conservative, transparent and safe.

### Planned scope
- Add a small GTK 4-based Ready OS system-app foundation that can run under both KDE Plasma and XFCE.
- Implement initial Welcome, Optimizer and Hardware/Diagnostics utilities. Initial optimization behavior must be observational and advisory; no automatic service disabling, process killing, kernel tuning or destructive cache cleanup.
- Add XFCE session packages and a documented Oh My PC adapter baseline without replacing the existing KDE default.
- Keep optional third-party applications out of the default image. Network-dependent optional software remains a later App Center/install-flow concern.
- Add package recipes or direct image integration only where the packaging boundary is clear; do not claim a full installer exists.
- Update the development log with exact implementation and validation results after work.

### Validation planned
- Run Python compilation and static checks available in CI.
- Validate desktop-entry files and package-list resolution through the existing CI workflow.
- Validate GTK application imports in an Arch build environment if possible; a source-level compile check alone does not prove GUI runtime behavior.
- Do not claim XFCE boot/session or GUI runtime success without a VM test.
