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


## 2026-12-28 — Phase 3 implementation: system utility prototypes and XFCE preparation

**Work type:** GTK 4 system applications, Archiso package integration, XFCE session preparation and tester documentation  
**Status:** Source and package integration committed; CI rebuild required after a packaging-script correction; GUI runtime not yet verified

### What changed
- Added a shared GTK 4 system utility module with three entry points:
  - Ready OS Welcome;
  - Ready OS Hardware & Diagnostics;
  - Ready OS Optimizer.
- The Hardware page reports OS, kernel, architecture, processor string, memory, root filesystem capacity and failed systemd units.
- The Optimizer is deliberately read-only. It reports load average, memory and storage observations and gives conservative recommendations. It does not kill processes, disable services, edit kernel parameters, change power profiles, clear caches or delete files.
- Added desktop launchers for the three utilities and wired them to the shared module.
- Added GTK 4, Python/GObject and the initial XFCE/Oh My PC session components to the Archiso package list. KDE remains the default; XFCE is intended to be selected explicitly from SDDM.
- Extended profile checks to require the GTK/XFCE packages and utility files.
- Extended the live build workflow to byte-compile the Python utility sources.
- Added documentation for the system apps, XFCE adapter, live-preview testing and current installation status.
- Updated the README and roadmap to describe the actual prototype scope and limitations.

### Files created
- `apps/readyos-center/readyos_center.py`
- `apps/readyos-center/README.md`
- `iso/airootfs/usr/bin/readyos-welcome`
- `iso/airootfs/usr/bin/readyos-hardware`
- `iso/airootfs/usr/bin/readyos-optimizer`
- `iso/airootfs/usr/lib/readyos/readyos_center.py`
- `iso/airootfs/usr/share/applications/readyos-hardware.desktop`
- `iso/airootfs/usr/share/applications/readyos-optimizer.desktop`
- `docs/SYSTEM_APPS.md`
- `docs/XFCE_ADAPTER.md`
- `docs/GETTING_STARTED.md`
- `docs/INSTALLATION.md`

### Files updated
- `iso/packages.x86_64`
- `scripts/build-iso.sh`
- `scripts/check-profile.sh`
- `.github/workflows/build-beta.yml`
- `README.md`
- `docs/ROADMAP.md`
- `docs/DEVLOG.md`

### Validation actually performed
- GitHub Actions run 30 / build run ID `52325743525` was cancelled as a superseded build.
- GitHub Actions Ready OS Live Beta Build run 31 / run ID `52325759179` failed in `scripts/build-iso.sh` while applying Archiso file permissions. The failure was caused by incorrectly escaped line continuations in the newly extended `sed` insertion block.
- Corrected the sed block and confirmed by fetching the script back from GitHub that each inserted line now has a single continuation backslash. This is a source inspection, not yet a successful rerun.
- The same failed build log confirms that the package preflight, `check-profile.sh`, catalog validation and desktop-file validation completed before the packaging-script failure.
- The build log emitted desktop category warnings for the two new launchers; those entries were corrected to use a single main category after that run.
- A fresh build after the correction and a Python byte-compilation result are still pending. No new ISO build success is claimed here.
- No graphical launch test, XFCE session test, performance benchmark or installer test has been performed.

### Limitations and next work
- Re-run the live ISO build and confirm the corrected file-permission block.
- Confirm the Python compilation step and package resolution for GTK 4, Python/GObject and XFCE.
- Boot the rebuilt image in a disposable VM and test all three Ready OS utilities under Plasma.
- Select XFCE from SDDM and test its session, panel, file manager, terminal, notifications and network applet.
- Build an original XFCE panel preset only after the stock XFCE session is stable.
- The first Optimizer is advisory only. Any future system-changing optimization requires a separate threat/safety review, explicit user confirmation and recovery design.
- There is still no Ready OS installer. The installation guide explicitly describes this limitation rather than presenting live media as installable.

### Key commit references
- Phase 3 planned entry: `9b7ec3b464fd53a9b89f3bbea20649c5a415198b`
- Shared utility source and GTK prototype correction: `a58fdd51078e8d7b774a7de7f8326211adbbeaee`
- Installed utility module: `257674b5f55f2b91032d19e6011ed2cd433b2cc2`
- Utility launchers: `edd07a12e2d1149ed2b9b5fb613ab09cf276fe02`, `5452942864abaecbb7c546d444421fb2f29f151b`, `edead214a9512837c472d11cb97038476e647336`
- GTK and XFCE package set: `b859f034d4a22f0d9696d480d70262a7592a78ec`
- System utility and XFCE docs: `3f55bf2341488da5dfba23696e7d345368c461de`, `bed4c44501aeaa9e8dd9e0d745e9a67718b1cff4`
- Build executable-mode correction: `32f8be58878b710a113301817d7ec0b49b6b9a21`
- Profile validation extension: `391cfe615bb271532116b20390c941ad88444514`
- Build-script sed correction: `47dc15cdcb7cd12dae0be95b5b93306d793d4d09`
- Getting Started and Installation guides: `8f8ef74a6383ad709e8e2d2367847e58d5f23890`, `0ea0627d5c757ab43e3d3dcd9f0e8a9cd5dbc9fd`


### Follow-up CI status
- After correcting the permission insertion and touching the package manifest to request a fresh build, GitHub Actions reported Ready OS CI run 144 (ID `52326032880`) queued/in progress and Ready OS Live Beta Build run 37 (ID `52326032777`) pending at the time of this log update.
- These runs have not yet returned a final conclusion. The earlier run 31 failure remains the last completed live-image build result for this phase.
- The package-manifest follow-up commit is `4076f9c50723d2436bb4856cebd2efb2be27249f`.


### Validation update — GitHub Actions run 144
- The validation job's substantive steps completed successfully: shell syntax, profile checks and ShellCheck all passed. The job was still finishing post-job cleanup when checked.
- The separate live ISO build run 37 remained queued; no successful rebuilt ISO is claimed yet.


## 2026-12-28 — Phase 4 planned: Ready OS visual identity and live-session polish

**Work type:** Original SVG icon family, wallpaper set, Plasma clock widget/layout, native Welcome app, boot splash preparation and bootloader review  
**Status:** Planned; implementation not yet started

### Goal
Turn the existing functional KDE live preview into a calmer, more cohesive Ready OS visual preview without replacing the upstream desktop or risking the live boot path.

### Planned scope
- Expand the original CC0 ReadyOS SVG icon theme with readable dual-tone icons for apps, panel/status indicators and common system actions. Icons must remain visible on dark and light backgrounds and must not reproduce upstream brand artwork.
- Add a small original SVG wallpaper collection with subdued contrast and consistent teal/graphite palette.
- Add a large date/time desktop widget positioned above the vertical center, with legible typography and a restrained translucent surface.
- Refine the Plasma layout toward rounded, uncluttered panels and a dock without application-name labels where the Plasma task-manager API supports it.
- Replace the browser-launched HTML live welcome page with a native Ready OS GTK 4 Live Preview window. Keep the HTML only as separate future website material; stop auto-launching it in the live session.
- Investigate Plymouth as the graphical boot splash for the live ISO. Preserve an escape path to detailed boot logs and verify the actual Archiso initramfs/bootloader integration before claiming animated boot.
- Review GRUB support in Archiso. Distinguish the live ISO boot menu from the installed-system bootloader; do not make unsupported profile changes merely to claim GRUB is the default.
- Remove Firefox from the live package selection and prepare a transparent Brave installation path. Brave for Arch is delivered through community/AUR packaging rather than an official Arch repository package; do not silently add an unreviewed AUR helper or disable package review.
- Keep Dolphin and Konsole as core visible applications.
- Record the ownership/licensing status of new first-party UI source separately from the licenses of upstream packages.
- Reconcile README, roadmap, installation and live-test documentation with the actual preview scope.

### Safety and technical constraints
- Never apply automatic destructive cleanup, process termination or service disabling as an "optimizer".
- Never run pacman partial upgrades. AUR helper convenience must not bypass full-upgrade discipline or PKGBUILD review.
- Do not silently include proprietary binaries, unreviewed AUR packages or third-party repositories in the FOSS-first base.
- Keep the existing temporary live account boundary. Do not copy its passwordless sudo policy into an installed system.
- Prefer a safe boot fallback if Plymouth/KMS or a custom theme is unavailable.
- Do not claim a tested GRUB boot path for the installed system based only on the ISO boot menu.

### Validation planned
- Parse all SVG assets with an XML parser and verify icon-theme paths.
- Run Python compilation and desktop-entry validation.
- Run the existing profile and ShellCheck CI.
- Run an Archiso package-resolution/build check.
- Inspect actual CI results before claiming success.
- Mark all graphical/VM tests as pending until an updated ISO is tested by the project owner in VirtualBox.

## 2026-12-28 — Phase 4 implementation recorded: Ready OS visual refresh

**Work type:** Original SVG icon family, wallpaper collection, Plasma 6 theme/widget, Plymouth boot animation, native GTK live preview, packaging recipes and testing/documentation updates  
**Status:** Source implementation committed; rebuilt ISO and graphical verification still pending

### Actual changes
- Expanded the icon theme from the original application set into five icon contexts: apps, actions, status, devices and places. Added dual-tone light/teal artwork for volume, microphone, battery, network, Bluetooth, power, notifications, folders and peripherals.
- Added three original 1920x1080 SVG wallpapers, a Ready OS color scheme, a Plasma 6 clock plasmoid and first rounded Plasma theme assets.
- Reworked the KDE Regular layout to place the localized clock near the upper third, set the wallpaper and use the upstream Icons-Only Task Manager.
- Added a script-based Plymouth theme and initramfs/boot-argument integration logic.
- Replaced the HTML-launched live welcome page with a native GTK 4 Live Preview app, removed the HTML overlay and obsolete Firefox launcher, and removed Firefox from the live package set.
- Added PKGBUILD recipes for icons, wallpapers, Plasma assets and Plymouth.
- Added visual-asset validation, extended CI checks and refreshed documentation.
- Recorded the separate Brave/AUR decision. Brave and yay are not bundled because their packaging source and trust chain require separate review.

### Validation actually observed
- Ready OS CI run 269 passed shell syntax, profile checks and ShellCheck before all subsequent source changes.
- Ready OS CI run 292 also passed shell syntax, profile checks and ShellCheck.
- The visual-asset validator reported PASS for 83 SVG icons, 3 wallpapers, the Plasma clock/theme and Plymouth in live build run 152.
- The live build run 152 failed while preparing mkinitcpio: the actual Archiso baseline hook line is HOOKS=(base udev modconf archiso block filesystems), so the previous integration script incorrectly assumed that a kms token already existed. No ISO artifact was uploaded.
- The live Preview 0.2 is therefore not built yet. The initial Preview 0.1 ISO run 18 remains the last confirmed successful image build.
- No GTK/QML/Plymouth runtime test, Arch package build or fresh VirtualBox boot has been recorded.

### Files and source areas
- Updated: branding/icons/ReadyOS (index.theme, README and five SVG contexts); branding/plasma/ReadyOS-Regular/contents/layout.js; branding/plasma/ReadyOS-Clock; branding/plasma/ReadyOS-Theme; branding/colors/ReadyOS.colors; branding/wallpapers/ReadyOS; branding/plymouth/ReadyOS; apps/readyos-center/readyos_center.py; live GTK module and launchers; iso/packages.x86_64; scripts/build-iso.sh; scripts/check-profile.sh; scripts/validate-visual-assets.py; both CI workflows; README and visual-preview docs.
- Added: packaging/readyos-wallpapers, packaging/readyos-plasma, packaging/readyos-plymouth and docs/BRAVE_AND_AUR.md.
- Removed from the live overlay: the HTML welcome page and Firefox browser launcher. The source of the future website remains a later project step.

### Follow-up correction
- The next build must insert the mkinitcpio hooks at a position supported by the actual baseline: after modconf and before archiso, adding both kms and plymouth if absent. The exact generated config must be checked and the result boot-tested. Never claim splash functionality until that test passes.


## 2026-12-28 — Phase 5 planned: installer, recovery, update repository and essential desktop tools

**Work type:** Architecture, installer implementation, update distribution design, data protection, desktop utilities and reliability tests  
**Status:** Planned; implementation not yet started

### Product requirements captured
- Boot menu presents two paths: Try Ready OS (default/recommended) and Install Ready OS (minimal installer environment).
- The normal live desktop should be comfortable to explore and includes the browser when its distribution/licensing path is approved; the minimal installation path must avoid starting the full KDE desktop.
- The installer must configure language, keyboard, locale/timezone, network, account, desktop/hardware profile, visual preset, core applications, storage, encryption and bootloader.
- Installation completion offers Restart into Ready OS or Continue using the live session.
- The user explicitly requested Dolphin and Konsole as the default file manager and terminal. Add only the requested core tools: Spectacle, Gwenview, VLC and a light calculator; enable integrated NetworkManager and Bluetooth management.
- Keep the installer and installed login manager open-source and visually customizable. SDDM is the existing KDE-integrated candidate; compare it with a genuinely lighter greetd/greeter path before switching.
- Unified system settings should reuse KDE System Settings for KDE settings and expose Ready OS configuration as an integrated layer.
- Use KDE Discover/PackageKit as the candidate application-store frontend. Show official Arch-signed packages as verified; label third-party/AUR sources separately. Never pipe a user's password into a terminal or store it in app settings; privileged operations must use polkit/PackageKit authorization.
- The Optimizer must be small and must not run a permanent heavyweight daemon. Prefer a short-lived startup health-check/oneshot design and event-driven recommendations. Automatic actions are limited to safe, reversible, measured changes; never kill arbitrary processes, disable essential services or delete user data. The 12 MiB target is a measurement target, not a claim.

### Installer engineering decision to validate
- Calamares is not selected: its upstream GitHub repository is archived.
- Evaluate the official Archinstall 4.x library/CLI as the installation engine, with a Ready OS graphical front end and generated/validated configuration. Archinstall is available in the official Arch Extra repository, but its own manual-partitioning documentation warns about overlap/alignment risks; add independent storage preflight and VM tests.
- Default storage plan candidate: GPT/UEFI where firmware supports it, a reusable EFI System Partition (never format it by default), a Btrfs root with separate system/home subvolumes, optional LUKS2, and a dedicated recovery destination whose size is based on actual user-data estimation. Preserve existing partitions unless the user selects an explicit destructive action.
- Dual-boot must not resize or format an existing Windows partition silently. If no suitable unallocated space or explicitly selected target is available, stop and explain rather than guess.
- Never promise zero bugs or guaranteed backup. The backup screen and documentation must explain capacity limits, same-disk failure risk and the need for a separate external backup for genuine device-failure protection.

### Update and recovery design
- The separate GitHub repository is serowsour/readyupdates (not serowsour/ready-updates); it currently exists but is empty. The main Ready OS repository remains the source for the OS and installer code. Only Ready OS package recipes, signed package archives, repository metadata and channel manifests belong in readyupdates.
- Candidate channels: testing first, stable only after VM validation. Pacman remains the package manager and updates always use complete transactions (never partial upgrades).
- Package and repository databases must be PGP-signed. No private signing key may be committed to either repository or embedded in the ISO. Publication is blocked until a protected signing procedure and public key are configured.
- Before a supported update, create a system snapshot and a user-data recovery copy where configured, verify the backup, record its identifier and retain it until the user confirms the system/data are correct. A failed or interrupted update must leave recovery material and a documented rescue path.
- Btrfs snapshots protect against package-level/system changes, not physical drive failure; a recovery partition on the same drive is not an external backup. Do not promise restoration when destination space or integrity checks fail.
- Metered-network state must be read from NetworkManager when known; otherwise ask the user. Post-install full updates are automatic only on an explicitly unmetered connection or after user approval.

### Website
- Defer the public website redesign until the installer and update workflow are established, as requested. The website will be a separate later deliverable and should not be generated from generic AI landing-page templates.

### Validation planned
- Fix and rebuild the visual Preview 0.2 ISO first.
- Validate the installer in disposable UEFI and BIOS virtual machines with blank disks, existing Windows/EFI partitions, multiple disks, insufficient free space, encryption, power interruption and network loss.
- Verify partition-table diffs and device identity before/after each run; no physical-disk destructive tests.
- Test backup creation, capacity exhaustion, corrupted snapshot, interrupted update, rollback and explicit user confirmation.
- Test update signature rejection, stale repository metadata, full-upgrade behavior and metered-network handling.
- Measure optimizer startup time and peak/steady-state RSS on defined VM configurations.


## 2026-12-28 — Product direction addendum and first Rust UI prototype

**Work type:** Product architecture, Rust/GTK 4 proof of concept, original application icons, installer package-plan update, privacy/touch/security research  
**Status:** Source changes committed on `phase5-installer-recovery`; Rust CI green; no ISO build or VM runtime validation claimed

### Product requirements recorded
- Visible product identity is Ready OS. About/Credits and documentation must say that Ready OS is based on Arch Linux, without implying endorsement or erasing upstream attribution.
- New Ready OS-owned desktop utilities default to stable Rust and GTK 4 Rust bindings. Existing Python Live Preview remains a prototype until a Rust replacement has feature parity and passes VM testing.
- First-party application family is specified in `docs/READY_APPS.md`: Ready Settings, Capture, Gallery, Calc, Notes, Clock, Recorder, Touch, Input Recovery, Layout Studio, Credits, Help, Chess, Cards and Infinite Stories (coming soon).
- Proposed additional desktops are GNOME (touch-oriented) and LXQt (lightweight). They are proposals, not implemented adapters.
- Touch feedback, on-screen keyboard, keyboard-first input recovery and camera/microphone activity indicators must use upstream input/session interfaces and preserve reduced-motion/accessibility support.
- Dolphin remains the default file manager; Konsole remains the default terminal; VLC remains the default video player. LibreOffice, Wine and Rust are included in the developing installed-system package plan, not the live ISO. Steam, Discord and Minecraft are optional catalogue recommendations with explicit source/licence labels.
- Firewall direction is firewalld with KDE Plasma Firewall, subject to network regression tests. ClamAV is only a possible file scanner, not a complete endpoint suite. ESET NOD32 Linux Desktop is not selected because the consumer desktop product is end of life.
- Help/FAQ stays Available soon until reviewed material exists. Website work remains deferred.

### Source changes in this branch
- Added `docs/READY_APPS.md` and ADR-013 through ADR-019 in `docs/DECISIONS.md`.
- Added the product addendum to `READY_OS_MASTER_PLAN.md`, the new milestones to `docs/ROADMAP.md`, Rust/touch/security sections to `docs/ARCHITECTURE.md`, proprietary-source guidance to `docs/LICENSING_POLICY.md`, and the product direction to `README.md`.
- Added 14 individual Ready OS application SVG icons: Capture, Gallery, Calc, Notes, Clock, Recorder, Touch, Input Recovery, Layout Studio, Credits, Help, Chess, Cards and Stories.
- Added a first Rust GTK 4 `Ready Settings` prototype in `apps/ready-settings/`. It opens KDE System Settings as the current user without invoking a shell or elevating privileges. Its navigation is still placeholder UI; it does not change system settings.
- Added `.github/workflows/rust-apps.yml` to check formatting, compile, run Clippy and validate SVG assets.
- Updated the live Preview UI identity from “ARCH LINUX · LIVE PREVIEW” to “READY OS · LIVE PREVIEW”; its base description still states that Ready OS is based on Arch Linux.
- Extended the installer configuration draft with Wine, LibreOffice Fresh and the Italian language pack, Rust, Plasma Keyboard, firewalld and Plasma Firewall. The draft is not integrated into the boot image or an installer UI; firewall service activation remains blocked on network tests.

### Validation observed
- Rust CI run 1 (ID `52340380052`) failed at compile time because the GTK Rust binding did not expose `load_from_string` with the selected default feature set. Formatting had passed.
- The CSS provider call was changed to the API actually exposed by the pinned gtk4-rs version, with the deprecation allowance limited to that call.
- Rust CI run 2 (ID `52340704334`) passed all steps: GTK development setup, Rust toolchain, `cargo fmt --check`, `cargo check --all-targets`, Clippy with warnings denied, and Ready OS SVG visual-asset validation.
- This is compile/static validation only. Ready Settings has not been run in a KDE VM or on touch hardware.
- The earlier live ISO build run 153 (ID `52333160318`) was cancelled by subsequent pushes. No newer ISO artifact is claimed.
- The installer storage planner and its unit-test source remain unintegrated and have not been run against an Archinstall version or disposable VM. No installation or disk-write test is claimed.
- No firewall, antivirus, camera/microphone monitor, on-screen keyboard integration, touch blob animation or desktop adapter has been runtime tested.

### Repository and release boundary
- All work is on branch `phase5-installer-recovery`; it is not merged into `main`.
- The main `serowsour/readyos` repository is public. A proprietary licence and confidential source hosting are different choices; do not put confidential source in this public repository.
- The separate update repository is `serowsour/readyupdates`, currently empty. No signed package repository, signing key or production Update Center is available.
- Do not publish an ISO from this branch until its build and VM validation are complete. Do not describe the installer or first-party application family as release-ready.

### Next steps
1. Add and commit a Cargo lockfile after confirming the resolved GTK/Rust dependency graph.
2. Run Ready Settings in a disposable KDE Wayland VM and fix layout, scaling, keyboard focus and desktop launch behavior.
3. Build a reusable Rust/GTK 4 component layer before creating additional utilities.
4. Add automated tests for the installer plan and keep all destructive execution disabled until independent review and VM tests.
5. Configure and validate firewalld/Plasma Firewall policies before enabling the service by default.
6. Re-run the Archiso visual Preview build; test the image before making it available to download.


### Review checkpoint
- Draft pull request #1: https://github.com/serowsour/readyos/pull/1
- The PR is open, unmerged and currently reported by GitHub as mergeable with a clean branch/base state. It remains a draft pending runtime and installer validation.
- Rust CI run 2 is green. No new ISO build was started after the product/app additions, and no ISO artifact is available from this branch.


### Package-size estimate update
- Recorded current Arch package metadata for the planned installed-system set: LibreOffice Fresh 424.5 MB installed, Italian language pack 36.3 MB, Wine 592.9 MB and Rust 409.9 MB. Combined, these primary packages add approximately 1.46 GB before the rest of the system and other dependencies. These values are a point-in-time planning estimate, not the finished system's total disk usage.
- Keep the live ISO separate and lean; these larger packages are selected for the installed system and should be downloaded during installation.


## 2026-12-28 — CI audit, application lint fix and ISO build verification

**Work type:** CI investigation, lint cleanup and release-artifact audit  
**Status:** Source lint correction committed; post-fix application CI and VM boot validation remain pending

### Audit findings
- GitHub confirms PR #1 was merged into `main` at merge commit `4cb41f8e762413db0c255eb5fb5f51e9b2ccd8c7`. The older review checkpoint above that says the PR is open/unmerged is historical and superseded by this entry.
- The merged Ready OS commit has successful GitHub Actions runs: Ready OS CI run 302, Ready OS Rust Apps CI run 8, and Ready OS Live Beta Build run 156.
- Live Beta Build run 156 completed successfully and uploaded artifact `readyos-live-preview-0.2` (artifact ID `18072960297`, 1,602,389,114 bytes; SHA-256 `b9cec3e8a8ce30544bd711100f9762269d30ae487ba01cdc62dbfa5a833b1481`). This confirms an ISO build and artifact upload, not a successful graphical boot or installer test.
- The latest Ready Apps workspace run 10 (commit `1faf328a7d00df73e23b6fc410d2dedb024fd424`) failed only at Clippy after formatting, catalog validation, desktop-entry validation, unit tests and workspace compilation passed.
- Exact Clippy failure: unused `gtk::prelude::*` import in `crates/readyos-ui/src/lib.rs`. Cargo also warned that release profiles declared in member crates are ignored because the repository is a workspace.

### Changes committed to `serowsour/ready_apps`
- Removed the unused GTK prelude import from `crates/readyos-ui/src/lib.rs`.
- Removed ignored per-package `[profile.release]` blocks from Ready Calc, Gallery, Notes, Clock and Update Agent manifests.
- Moved the release profile to the workspace root `Cargo.toml`.
- Commits: `a6f9f0c7feb557cebd2fabd94a570fdd66298009`, `86fafe6424d4b91b5e2aa5b51d70112634928df2`, `b6d81a0be12032c54aba4d7db5b09916f1ec1348`, `fa76ffac88d44174d8cc5dba88cf00b9e3cb3ad6`, `d65f674bd82bc0b9517d5495272a1425d8985072`, `ef5d1a2e74d674b9b2e334df3edd855f8641b3ed`, `c5e22aa29778f911ad24d07c4ec0ec52a06dc21c`, and `f344183fcbfe545a41ef60c22d6f87a0147c07de`.
- A subsequent run for the first lint-fix commit was cancelled by later pushes. No green post-fix workspace CI result has yet been confirmed.

### Runtime and screenshot limitations
- The current execution environment has Chromium and Xvfb, but no `qemu-system-x86_64`, `virt-install` or `/dev/kvm`.
- Therefore the ISO has not been booted here and no screenshot of a real Ready OS session has been captured. Do not substitute a mockup or browser page for a VM screenshot.

### Next validation gates
1. Confirm a fresh full Ready Apps CI run on the final workspace commit and resolve any remaining Clippy/test failures.
2. Download and verify the Preview 0.2 artifact against its published SHA-256.
3. Boot the ISO in a disposable UEFI VM on a host with QEMU/KVM; capture the boot splash, live desktop, panel/system tray, application windows and installer.
4. Test installer partition discovery and all destructive paths only against disposable virtual disks.
5. Keep the image labelled as a preview until runtime, installer, update and recovery tests pass.


## 2026-12-28 — KDE-only preview scope and documentation reconciliation

**Work type:** Desktop-scope cleanup and product-documentation correction  
**Status:** Source changes committed; validation workflows were running at the time of this entry

### Changes
- Deferred XFCE and Openbox from the current preview, as requested. KDE Plasma is the only desktop target in the current preview.
- Removed XFCE session packages and the XFCE network applet from `iso/packages.x86_64`; retained `gvfs` for shared file integration.
- Updated `scripts/check-profile.sh` so its required package checks match the KDE-only preview and refer to the compact clock widget.
- Updated `README.md`, `docs/INSTALLATION.md`, `docs/GETTING_STARTED.md`, `docs/ROADMAP.md`, `docs/ARCHITECTURE.md` and `READY_OS_MASTER_PLAN.md` to distinguish current KDE scope from deferred desktop profiles.
- Corrected the documentation to record that Preview 0.2 was successfully built and uploaded by GitHub Actions run 156, while keeping VM boot validation explicitly pending.
- Updated `docs/READY_APPS.md` and `READY_OS_MASTER_PLAN.md`: the Ready OS first-party app family is the intended default system bundle; implementation and inclusion are staged behind functional, accessibility, packaging and runtime test gates. External/specialist software remains optional.

### Validation status observed
- Ready OS CI run 305 was in progress after the package/check-profile changes.
- Ready OS Live Beta Build run 198 was in progress after the package changes.
- Ready Apps CI run 18 was in progress after the workspace lint cleanup; formatting, catalog validation, desktop-entry validation and unit tests had passed, while workspace compilation and Clippy had not yet completed.
- These are in-progress statuses, not passing results. Recheck all three workflows before treating this session's changes as validated.

### Runtime limitation
- No VM or KVM device is available in this execution environment. No graphical boot, installer test or genuine desktop screenshot was captured.


### Follow-up audit note — Ready Apps Clippy findings

- Ready Apps CI run 18 passed formatting, catalog validation, desktop-entry validation, unit tests and workspace compilation, then failed Clippy.
- Additional findings were `collapsible_if` in Ready Gallery and Ready Notes file-chooser callbacks, plus a redundant `PathBuf::from(std::env::temp_dir())` in a Notes test.
- Updated the Gallery and Notes callbacks to use explicit accepted-file handling and removed the redundant conversion.
- Commits: Ready Gallery `7acb338e7d395e085f79b904c6a4157e7be40d89`; Ready Notes `57d4fbd9ad1811c45590e08e8783285251d52f9e`.
- Ready Apps CI run 20 was queued/in progress for the follow-up changes when this note was written. Do not claim the lint fixes are verified until that run completes successfully.


### Validation status refresh

- Ready OS CI run 305 completed successfully, including shell syntax, profile checks and ShellCheck after XFCE/Openbox were removed from the current preview package list.
- Ready OS Live Beta Build run 198 was still running; no artifact result is claimed for that run yet.
- Ready Apps CI run 18 completed with a Clippy failure. Follow-up fixes were committed, and Ready Apps CI run 20 was still running; no post-fix pass is claimed yet.


## 2026-12-28 — Cross-repository source audit and application CI formatting correction

**Work type:** Source inspection, CI-log analysis, limited source correction and audit documentation  
**Status:** Audit recorded; formatting corrections committed; post-correction CI and runtime validation remain pending

### Planned scope and sequencing note

- Inspect the active KDE-only live-media source, ISO builder, package list, validation workflow, installation status and the Rust application workspace.
- Read the actual failing Actions job log before changing source.
- Correct only the formatting errors confirmed by the run log, then record functional/data-loss risks separately.
- Sequencing deviation: the initial formatting corrections were committed during the immediate CI investigation before this cross-repository audit entry was added. This is recorded rather than backdated.

### CI evidence and correction

- Ready Apps workspace run 20 (ID `52387846292`) on commit `57d4fbd9ad1811c45590e08e8783285251d52f9e` failed in `cargo fmt --all -- --check`.
- Its job log showed formatting differences in the accepted-file handler in `apps/ready-gallery/src/main.rs` and in both Open/Save handlers in `apps/ready-notes/src/main.rs`.
- Because the first step failed, catalog validation, desktop-entry validation, unit tests, workspace compilation and Clippy were skipped. Run 20 is not evidence that those later steps failed.
- Corrected Gallery formatting in commit `f4205b5a3c3f2d6fb780201d013236130e640a38`.
- Corrected Notes formatting in final commit `28ac6cd0ed888daedb742727dd969c754307aefb`. An intermediate formatting attempt, `1e9b72efc4e681a89dd012b4539c5f553a53ebc1`, was superseded.
- No post-correction Actions run or successful status check was returned for the final corrections during this session. The source fix is therefore unverified until a new full workflow completes.

### Code audit findings

- Added `docs/CODE_AUDIT.md` to this repository with source-level findings for the Archiso builder, profile checks, package list, live-session overlay, installer boundary, update/signing and recovery paths.
- Added `docs/CODE_AUDIT.md` to `serowsour/ready_apps` with application-by-application findings for Ready Settings, Calc, Gallery, Notes, Clock, Update Agent, shared GTK style and workspace/packaging.
- Ready Notes has a high-priority unsaved-data-loss path: New clears the buffer and Open replaces it without confirming unsaved changes. Direct `fs::write` also truncates the target before the save is known to have completed.
- Ready Calc's `±` control changes the sign at the beginning of the whole expression rather than toggling the current operand; entering a digit immediately after `=` also appends to the previous result.
- Ready Gallery's production image filter is MIME-based, while its current extension tests duplicate a separate list and do not test the actual production filter. The preview has no explicit decode-failure feedback path.
- Ready Clock refreshes the wall-clock/date display every 100 ms even though it only needs second-level updates; countdown timers and alarms are not yet implemented.
- Ready Settings is still a navigation shell. Its KDE launch action opens generic System Settings rather than deep-linking to specific modules; Privacy and Touch/Input remain inactive.
- Update Agent is not packaged or installed by the current ISO profile. The live package list does not include `pacman-contrib`, so `checkupdates` is not guaranteed to be present. The agent checks Arch package updates only, not Ready OS release manifests or major/minor OS updates.
- Update Agent state persistence records only the pending count, uses non-atomic writes and can fall back to `/tmp`; notifications are based on count increases, command calls have no timeout, and the follow-up check timer begins after spawning the terminal rather than after the update process exits.
- Workspace `Cargo.lock` and application PKGBUILDs were not found. The catalog explicitly marks current app sources as prototypes/planned, and the default app bundle as planned.
- The current shared GTK stylesheet uses a fixed dark palette; light-theme and wallpaper-accent adaptation are not implemented.
- The ISO builder and profile checks are static build logic. They do not prove graphical correctness, real hardware handling, successful installed-system GRUB configuration, safe installation, update behavior or recovery.

### Existing release evidence and limitations

- The development log already records Live Beta Build run 156 and Preview 0.2 artifact `readyos-live-preview-0.2`, artifact ID `18072960297`, size `1,602,389,114` bytes, recorded SHA-256 `b9cec3e8a8ce30544bd711100f9762269d30ae487ba01cdc62dbfa5a833b1481`.
- This is evidence of an ISO build and artifact upload only, not a successful live boot, installer test or screenshot.
- Current `docs/INSTALLATION.md` correctly states there is no supported graphical installer yet.
- `iso/packages.x86_64` still has a stale comment mentioning the deferred XFCE session. The current ISO package list also does not include the Ready Apps packages or the update agent.
- Product documentation needs reconciliation: the master plan still records UFW as the firewall direction while the later product addendum records firewalld/Plasma Firewall as the current candidate. Older Calamares wording also needs reconciliation with the later Archinstall-engine evaluation.

### Commands and tests actually run in this environment

- Read the exact GitHub Actions run 20 job log and identified the formatter-only failure described above.
- Checked local tool availability: `rustc`, `cargo`, `qemu-system-x86_64` and `shellcheck` are unavailable; GTK 4 development files are not installed; `/dev/kvm` is absent.
- No local Rust compilation, unit-test execution, GTK launch, ISO build, VM boot or genuine desktop screenshot was performed.
- GitHub confirmed the source/document commits listed above. No post-fix app CI pass is claimed.

### Next required work

1. Run the full Ready Apps workflow on the final app-repository head and fix subsequent test/compile/Clippy errors before touching more app behavior.
2. Fix Ready Notes' unsaved-data-loss and safe-save behavior, then test failure paths.
3. Fix Ready Calc operand-sign handling and post-equals input state; add parser/input limits.
4. Implement Gallery decoding errors and tests that exercise the production filter.
5. Reduce unnecessary Clock wakeups and implement timers/alarms only with persistence and notification tests.
6. Redesign Update Agent state, command timeouts, packaging and session integration; keep Arch package updates separate from signed Ready OS release updates.
7. Reconcile the master plan with the current firewall and installer-engine decisions.
8. Keep the graphical installer, signed Ready OS repository, installed-system GRUB path and recovery system blocked from release claims until implemented and tested in disposable VMs.
9. Capture genuine screenshots only from a successfully booted exact ISO artifact; do not use concept images as evidence of a running system.



## 2026-12-28 — Follow-up application fixes and Plasma panel validator correction

**Work type:** Application bug fixes, upstream API verification, Plasma layout correction, CI verification and documentation  
**Status:** Calc, Notes, Clock, Gallery, Update Agent hardening, and Plasma layout validator changes merged; Konsole process-lifetime follow-up is under CI; latest ISO rebuild was in progress at this entry.

### Planned scope and sequencing note

- Continue the cross-repository code audit by checking source and actual CI job logs rather than relying on summaries.
- Fix concrete behavior defects in the first-party apps and Plasma layout.
- Verify API assumptions against upstream KDE source before making the CI validator enforce them.
- Sequencing deviation: several small source corrections and PR merges happened while investigating the failing workflows; this DEVLOG entry consolidates the exact observed result after the work rather than pretending the plan was recorded before every individual patch.

### Ready Apps fixes merged and verified

All of the following PR-head workflows completed formatting, catalog validation, desktop-entry validation, unit tests, workspace compilation and Clippy successfully:

- Ready Calc — PR #2, head `4de88aff9c97f5cb2982b01de66b6376cca6466e`, merge commit `8d615a7ceb04e73ac75375fd63b13ce6e0156fab`, CI run 30 (ID `52390017952`). Fixed operand-level sign toggling, the post-equals input state and decimal-entry behavior; added focused tests.
- Ready Notes — PR #1, head `95b7071f4863e8b15eebbcefde9f8008a5942b61`, merge commit `bdd27d1cb5839e1351f1c73ec0bb200ea256de99`, CI run 31 (ID `52390144676`). Added dirty-buffer confirmation before New/Open, bounded file reads, invalid UTF-8 reporting and temp-file/sync/rename saving.
- Ready Clock — PR #3, head `a0b2c82ab8566a78aa03c39b255b999a630c60fb`, merge commit `1283dc8a486519b70b25f3baf3d5676cd7a10f81`, CI run 35 (ID `52390798054`). The wall clock now refreshes once per second; the stopwatch's 100 ms timer exists only while it is running and is removed on Pause/Reset.
- Ready OS Update Agent — PR #5, head `d23c33aca605de8c8f86e60c90e5428a52bf8be8`, merge commit `810f8edfd3b3391270bdebbc6f9ebf405ba6bf3e`, CI run 40 (ID `52391274344`). Added helper-command timeouts with process cleanup, package/version snapshots, last-check timestamp, atomic user-state persistence and a follow-up check after the user-initiated terminal transaction process ends.
- Ready Gallery — mainline-based PR #6, head `7fb661f2e67b043415b10a1d5ee543222392675b`, merge commit `119ba1788bda1269b1d1fa436f425f48e1323729`, CI run 42 (ID `52391735450`). Shared the production MIME list with tests, rejects non-local/non-regular file selections, imposes a 64 MiB compressed-file limit and reports decode failures while preserving the previous preview.

The post-merge Ready Apps main-branch workflow run 44 (ID `52392159533`) was cancelled during unit tests by later pushes; workspace compilation and Clippy were skipped on that particular run. The individual PR-head runs above did complete successfully, so those are the verified checks for these merged changes.

### Update Agent follow-up: Konsole process lifetime

- Further source review found that the agent waited for the child process launched by `konsole`, but did not request a dedicated process instance.
- KDE's current Konsole handbook defines `--separate` / `--nofork` as running the new instance in a separate process: https://docs.kde.org/stable_kf6/en/konsole/konsole/command-line-options.html
- Added `--separate` before `-e` in the user-initiated `sudo pacman -Syu` launch. PR #7: https://github.com/serowsour/ready_apps/pull/7
- Head commit: `eeaa3f3085d06cb7533efa873b820a74e0bf1de8`. CI run 46 (ID `52392944469`) had passed formatting, catalog and desktop-entry validation and was running unit tests when this log was written; workspace compilation and Clippy had not yet completed. Do not mark the PR merged or verified until all stages finish.
- The agent still checks Arch package updates only. It is not packaged into the ISO and does not check Ready OS release manifests/channels.

### Plasma compact clock and floating panel correction

- The earlier Plasma clock/panel change (root PR #3, merge commit `79bc09f4b9b8d03461eef044a786ef5e74bd5464`) made the desktop widget 268×76 and removed its drawn background, but source inspection found that the top panel still added KDE's own digital-clock widget. This created a duplicate clock.
- The earlier profile validator also contained an incorrectly escaped/inverted condition that did not correctly validate the use of `floating` and `opacity`, so a green check did not prove the desired panel properties.
- Inspected upstream KDE `plasma-workspace/shell/scripting/panel.h` and `panel.cpp`. The current `WorkspaceScripting::Panel` API explicitly exposes `floating` and `opacity` properties and setters; the correct layout values are `floating = true` and `opacity = "adaptive"`.
- Fixed the layout to remove the duplicate digital clock and apply floating/adaptive properties directly to both the top panel and bottom dock.
- Replaced the incorrect profile condition with explicit checks for both panel properties, no duplicated `org.kde.plasma.digitalclock`, a no-background clock and the expected 268×76 size.
- Root PR #4 was merged at `434c003fd28c991f159c3c76a5ad9d492a6d3b68`. PR CI run 338 (ID `52392621893`) passed shell syntax, profile checks and ShellCheck. Root post-merge CI run 339 (ID `52392808986`) also passed all three validation steps.
- Static CI does not execute Plasma Shell, render QML or prove the panels visually float on the target Plasma build. VM validation is still required.

### Current ISO build

- Root Live Beta Build run 202 (ID `52392808956`) was triggered on the updated main branch after the Plasma validator/layout merge.
- At the time of this entry, the workflow was still in the `Build ISO in an official Arch Linux container` step; upload had not started. No new artifact, hash or build success is claimed here.
- The previous confirmed artifact remains run 200: `readyos-live-preview-0.2`, artifact ID `18088264945`, size `1,569,758,514` bytes, SHA-256 `dc7e7ba73b366d4213ffede8e8cc75b490762aca921cd2600cfb7110ea6b9577`, built from source commit `a336d4493649f5053cb071726871e6cdc02abbd7`. That artifact predates the compact clock/panel source changes and must not be presented as containing them.

### Documentation and audit files

- Updated `docs/CODE_AUDIT.md` to record the merged Plasma validator correction, the new ISO build status and the static/runtime validation boundary (commit `3ff7d42ae2237b68241d2ad9af0c024312c34489`).
- The separate application audit in `serowsour/ready_apps/docs/CODE_AUDIT.md` records the app-by-app code findings and the above merged PRs.
- Product docs now describe KDE Plasma as the only current desktop target. XFCE/Openbox are deferred; GNOME/LXQt are proposals.
- The public website repo remains deferred; no website work was performed in this session.

### Remaining release blockers

- No graphical Ready OS installer has been implemented or tested.
- No installed-system GRUB configuration, encrypted install, partition preflight, cancellation/recovery or dual-boot workflow has passed disposable-VM tests.
- The first-party applications are not yet packaged as signed Arch packages, and the complete default app bundle remains marked `planned` in `apps/catalog.json`.
- Ready Gallery remains a single-image preview; zoom, rotate, directory navigation, EXIF handling and decompressed pixel-dimension limits are missing.
- Ready Clock still has no alarms or countdown timers.
- Ready Settings is still a navigation shell; Privacy and Touch/Input are inactive and enabled links do not yet open specific KDE modules.
- Ready Notes still needs failure-path tests for failed write/rename cleanup, dirty-dialog responses and preserving file permissions on overwrite.
- Ready Calc still needs a defined precision/rounding policy and an expression-length limit.
- Update Agent still needs its separate-process Konsole PR #7 CI result, package recipe, dependency integration (including `pacman-contrib`), login-session service/autostart and signed Ready OS release checking.
- The shared GTK design remains dark-palette-only; light mode, wallpaper-derived accent, contrast, high-DPI, screen-reader and reduced-motion validation are not complete.
- `readyupdates` still has no published signed package database, package artifacts, protected signing key or tested snapshot/rollback workflow.
- No detached ISO signature is published; SHA-256 is only an integrity checksum.
- The execution environment has no local Rust/Cargo/GTK development toolchain, QEMU or KVM device. No local GUI launch, VM boot, installer test or genuine desktop screenshot was performed.

### Next required work

1. Recheck Ready Apps CI run 46 and merge PR #7 only if every stage, including Clippy, passes.
2. Recheck Ready OS Live Beta Build run 202 and record the uploaded artifact/hash only if the workflow completes.
3. Boot the exact latest ISO in disposable UEFI and BIOS virtual machines and capture genuine screenshots; do not present a mockup as runtime evidence.
4. Implement package recipes for the default first-party app set and integrate the packages only after runtime tests and signature verification.
5. Implement the Ready OS GUI installer as a separate guarded project with storage preflight and disposable-disk test coverage before any destructive disk operation is enabled.
6. Implement signed Ready OS release manifests and update repository publication; preserve pacman full-upgrade semantics and recovery guarantees.
7. Keep every item labelled beta/prototype until the corresponding runtime and security gates pass.



### Validation status update — 2026-12-28

- Ready Apps Update Agent PR #7 passed every workspace CI stage in run 46 (ID `52392944469`), including unit tests, workspace compilation and Clippy. It was merged as commit `43dbc9c95b36b58c6b1225775d6a8fe0f34b863e`.
- Updated `serowsour/ready_apps/docs/CODE_AUDIT.md` to record the merged process-lifetime fix and run 46 (commit `af409b07d076b2943d2d0c0b7c754ee93ca540a7`).
- Root Ready OS CI run 338 (PR validation) and run 339 (post-merge validation) both passed shell syntax, profile checks and ShellCheck.
- Root Live Beta Build run 202 (ID `52392808956`) subsequently completed successfully and uploaded artifact `readyos-live-preview-0.2` (ID `18091552009`, 1,569,767,206 bytes; SHA-256 `c65fb828178ddd86c691e916289da533ce6ba6d578f0be5b0288f81c92d1d04b`) from source commit `434c003fd28c991f159c3c76a5ad9d492a6d3b68`. This does not constitute a VM boot test.
- The current readyos/main source has the new duplicate-clock guard and explicit floating/adaptive panel checks. The current ready_apps/main source has the merged `--separate` Konsole process launch. Both still require runtime validation on the built ISO in a disposable KDE VM.


## 2026-12-29 — Planned: black-botanical identity, logo variants and adaptive Plasma panels

**Work type:** Brand assets, icon-theme adaptation, Plymouth splash, Plasma layout and documentation  
**Status:** Planned; implementation not yet started

### Scope
- Replace the current blue/teal-heavy palette with near-black graphite and restrained forest-green/sage accents.
- Create original flat SVG brand assets with transparent backgrounds: white night logo, black day logo and a standalone Ready R for the application launcher.
- Use the white wordmark lockup in Plymouth; load it as a PNG generated from the source SVG because Plymouth's script Image() loader uses PNG assets.
- Configure the Kickoff launcher to display only the standalone Ready R; remove the Ready Welcome shortcut from the bottom dock so the brand mark is not duplicated as an application tile.
- Keep one continuous top Plasma panel, floating/adaptive on the desktop, with its adaptive surface becoming solid against windows; set the bottom dock to dodge windows. Validate behavior in a VM before claiming fullscreen behavior is correct.
- Refresh the existing three wallpapers toward near-black and forest green, and add one restrained minimal option.
- Add a build-time SVG normalization step so Ready OS-owned icons use currentColor rather than hard-coded teal/violet/white colors, allowing the icon foreground to follow the active KDE palette. Preserve upstream application brand icons.
- Keep Brave out of the ISO for now; retain its existing AUR/provenance review note and only recommend the future packaging path.

### Validation plan
- Parse every SVG and JSON/config file; verify logo fill variants, alpha transparency (no background rectangle), icon normalization and wallpaper dimensions/palette.
- Unit-test the SVG normalization transform and run Bash syntax/profile/ShellCheck checks.
- Check the generated Plymouth PNG dimensions and verify the splash script loads the PNG asset, not rasterized text.
- Run the Archiso build workflow after source validation; distinguish CI build success from actual Plymouth/Plasma graphical boot verification.
- Re-read this log after recording observed implementation/test results.

### Explicit non-goals
- Do not add Brave or an AUR helper to the live ISO in this change.
- Do not claim VM screenshots or runtime fullscreen behavior without a real VM boot.
- Do not add unnecessary animated gradients, glow effects or a new custom shell.

## 2026-12-29 — Implementation: near-black identity and Plasma branding

**Branch:** `visual/black-botanical-branding`  
**Pull request:** #5 — `feat(branding): introduce the near-black Ready OS identity`  
**Status:** Source implementation and static validation completed; visual VM verification remains pending.

### Implemented
- Added transparent, flat SVG logo variants for day/night: white and black wordmarks, matching standalone marks, and a theme-aware `readyos-r.svg` Kickoff glyph.
- Updated Plymouth to load the white night wordmark from a PNG rendered from the SVG source with `rsvg-convert`; removed the typed letter mark from the splash.
- Reworked the KDE color scheme, tooltip and panel surfaces to near-black graphite and restrained forest/sage. Disabled BlurBehind by default.
- Added both floating and solid nine-slice panel SVG assets so Plasma can switch to a solid surface when an adaptive panel touches a window.
- Configured Kickoff to use the standalone Ready R, kept Kickoff + System Tray within one top panel, set the bottom dock to `dodgewindows`, and removed the Ready Welcome pin from the dock.
- Refreshed the three existing wallpaper SVGs and added `still-forest.svg` (four original 1920×1080 dark wallpapers total).
- Added `scripts/normalize_icons.py` and four unit tests. The build/package staging normalizes Ready OS-owned SVG paint to `currentColor`; third-party app logos are deliberately left untouched.
- Updated Arch packaging recipes and project documentation. Brave remains a recommended future default target but is not included in this branch's ISO, and no AUR helper was added.

### Code review and validation
- GitHub Actions Ready OS CI run 345 (ID `52411188731`) passed after an initial ShellCheck failure identified two doubled line-continuation backslashes in the new `rsvg-convert` call. Both were corrected in a follow-up commit before the passing run.
- In the passing CI run, profile checks passed; four normalizer tests passed; visual asset validation passed for 98 SVG icons, four wallpapers, day/night logo variants, the near-black palette, both Plasma panel surfaces and Plymouth sources; ShellCheck passed.
- Ready OS Rust Apps CI run 57 was still running when this entry was written; it is unrelated to the branding code and is monitored separately.
- No Archiso run from this branch, Plymouth raster output inspection, Plasma visual runtime, fullscreen panel test, VM boot or screenshot has been completed here. Do not mark the visual experience as runtime verified.
- The black day logo variant is installed as a brand asset for light surfaces, but automatic day/night switching of every logo consumer is not implemented.

### Remaining work
1. Inspect the day/night logo render at real sizes, and test the launcher icon contrast in Kickoff.
2. Build the new branch ISO after integration, then test Plymouth and Plasma in disposable UEFI/BIOS VMs.
3. Verify top-panel adaptive transparency/flush transition and bottom-dock fullscreen avoidance at several display scales.
4. Implement a Ready Capture app only after deciding whether Spectacle remains the capture engine; Spectacle is still the screenshot utility in the live package set.
5. Package Brave only after the pinned vendor source, signature, licensing and redistribution review is complete.

 
## 2026-12-29 — Planned: full-width floating top bar with integrated clock

**Branch:** `visual/full-width-topbar`  
**Status:** Planned; implementation not started.

### Goal
Align the Plasma shell with the approved desktop reference: a single full-width floating top surface with the Ready R launcher at the left, the Ready OS clock centered within the same panel, and the system tray at the right. When Plasma detects a window touching the adaptive panel, its background should become opaque and lose its floating inset. The bottom dock continues to dodge windows and should disappear behind fullscreen content.

### Technical approach
- Use one Plasma panel with `lengthMode = "fill"`, not a compact fit-to-content capsule.
- Arrange Kickoff, two expandable native `org.kde.plasma.panelspacer` applets, the Ready OS clock and System Tray in the same panel.
- Make the Ready OS clock's compact representation panel-sized and keep its localized date in the tooltip.
- Remove any legacy desktop-level Ready OS clock instances so there is never a duplicate.
- Preserve the existing dark forest color scheme, solid/floating panel SVGs and bottom dock behavior.

### Validation plan
- Extend profile checks to require a fill-width single top panel, panel spacers, in-panel Ready OS clock and no desktop clock creation.
- Re-run visual asset validation, Python tests, shell syntax and ShellCheck.
- Verify KDE Plasma scripting compatibility via official documentation/examples; do not claim fullscreen runtime behavior without a VM test.
- Build a fresh ISO after merge and test the actual panel in a disposable VM.

### Non-goals
- Do not create another panel or custom shell.
- Do not add Brave or other packages in this change.
- Do not add decorative glass, blur or blue accent colors.


## 2026-12-29 — Implementation: full-width integrated Plasma top bar

**Branch:** `visual/full-width-topbar`  
**Pull request:** #6 — `fix(plasma): make the top bar full-width with an integrated clock`  
**Merge commit:** `2706547c8affba094aa20b8c2307e1140c0d8ec9`  
**Status:** Integrated into main; CI passed. Beta build 204 is running.

### Implemented
- Changed the single top Plasma panel from fit-to-content to full-width `fill`, while retaining `floating=true` and `opacity="adaptive"`.
- Arranged Kickoff (Ready R), two native expandable Plasma spacers, the Ready OS clock and System Tray in the same panel.
- Moved the clock into the panel, changed its compact size to 112×40 with 20px type, and removed legacy desktop-clock instances to avoid duplicates.
- Kept the bottom dock in `dodgewindows` mode.
- Added a Node syntax check for the Plasma layout script and assertions for the full-width panel, balanced spacer pair, in-panel clock and dock behavior.

### Validation
- Ready OS CI PR run 348 (ID `52412707741`) passed shell syntax, profile checks, ShellCheck, visual assets and JavaScript syntax.
- The previous main build 203 from commit `6b9ce3cbe4e9d497337001bdc43d3e210bd1f5b3` succeeded and uploaded artifact `readyos-live-preview-0.2` (ID `18097869173`, 1,569,884,150 bytes; archive SHA-256 `5ffec296ad390d02b3d633c16d69f6de3c0e3c34552d1854ea999ac7cfc8f251`). This contains the dark identity but predates the full-width panel change.
- Ready OS Rust Apps CI runs 57, 58 and 59 all completed successfully; run 59 is the post-merge check on the branding main commit.
- Live Beta Build run 204 (ID `52412978094`) is queued after the full-width panel merge. Record its artifact only after the workflow completes.
- Native Plasma spacers centre the clock in the available space between the launcher and tray; because tray contents can change width, pixel-perfect absolute centring must be checked visually.
- No VM boot, fullscreen interaction test or genuine desktop screenshot has been completed. Do not mark the panel/splash as visually verified until the exact build is booted in a disposable VM.


## 2026-12-29 — Planned: native Ready Capture, loading watermark and wallpaper refresh

**Work type:** Rust/GTK application implementation, original SVG wallpaper assets and Plymouth branding review  
**Status:** Planned; implementation not yet started

### Goal
Begin a staged, testable implementation of first-party Ready OS applications in Rust while preserving KDE Plasma's native Breeze theme, Breeze icons, standard window decorations and existing two-panel layout. Add original near-black wallpaper options and a restrained Ready OS loading watermark.

### Planned sequence
1. Inspect the current Rust workspace, shared GTK style, application catalog and existing Archiso/Plymouth resource paths.
2. Implement the first missing native app, Ready Capture, as a small GTK 4 Rust frontend over the existing Spectacle capture engine. Do not duplicate screenshot capture functionality or invoke a shell.
3. Add unit tests for command construction and input validation, and wire the app into the workspace and catalog as a prototype until package/runtime gates pass.
4. Add original, low-distraction near-black/forest-green SVG wallpaper sources and a restrained loading watermark asset compatible with the existing Plymouth path. Preserve the native KDE desktop theme and icons.
5. Update application and distribution documentation with exact files, commands and observed CI results.

### Validation plan
- Run cargo fmt --all -- --check, cargo test --workspace --all-targets, cargo check --workspace --all-targets, and cargo clippy --workspace --all-targets -- -D warnings in the existing CI workflow.
- Validate new SVG files as XML, check viewBox and dimensions, and assert the wallpapers contain no blue palette values or text baked into the wallpaper artwork.
- Validate app catalog JSON and desktop entry metadata.
- Do not claim GTK runtime, Spectacle invocation, Plymouth rendering, ISO inclusion or visual correctness without a real Arch/Plasma environment and VM boot.

### Non-goals
- Do not replace KDE Breeze theme, Breeze icon theme, native Plasma launcher or native window decorations.
- Do not build every planned app in one unreviewed patch. Implement in small, testable vertical slices.
- Do not add Brave or other unreviewed AUR packages to the ISO in this task.
- Do not label prototypes as release-ready or preinstalled before packaging and runtime gates pass.


## 2026-12-29 — Implementation update: loading watermark and expanded wallpaper collection

**Work type:** Plymouth branding and original SVG desktop assets  
**Status:** Source changes committed; visual boot verification pending.

### Implemented
- Added three original 1920×1080 SVG wallpapers: `black-canopy.svg`, `monolith.svg` and `low-tide.svg`. They use near-black graphite and restrained forest-green accents, with no text, logo or embedded UI.
- Updated the wallpaper README to document all seven original SVG options and the CC0-1.0 dedication.
- Updated the Plymouth script to place a very low-opacity (0.055) oversized Ready R mark behind the existing white Ready OS wordmark.
- Updated `scripts/build-iso.sh` to render the existing transparent night mark to `readyos-mark-night.png` alongside the existing wordmark PNG. The script already installs the entire wallpaper directory, so the new SVGs are included automatically on the next ISO build.
- Extended `scripts/validate-visual-assets.py` to require the watermark source and its restrained opacity.

### Validation
- Ready OS CI run 357 (ID `52423193758`) passed on commit `70cf8c9f9165745a9c4e0e69e835f794d526d823`; it validated the new wallpaper assets and existing profile checks. This run predates the subsequent Plymouth watermark edits.
- Live Beta Build run 211 (ID `52423238776`) was still in progress at the last inspection, on commit `fe8ba8b4e534d7e98df10da13db1ca987eac3c19`. No build success or new ISO artifact is claimed until it completes.
- No Plymouth runtime rendering, VM boot or screenshot was performed. The opacity and placement are source-level choices, not visually verified results.

### Exact files changed
- `branding/wallpapers/ReadyOS/black-canopy.svg` (new)
- `branding/wallpapers/ReadyOS/monolith.svg` (new)
- `branding/wallpapers/ReadyOS/low-tide.svg` (new)
- `branding/wallpapers/ReadyOS/README.md` (updated)
- `branding/plymouth/ReadyOS/readyos.script` (updated)
- `scripts/build-iso.sh` (updated)
- `scripts/validate-visual-assets.py` (updated)

### Commits
- `6d51c68719181dff63900a32643ec910ee825c5a` — black-canopy wallpaper
- `fc21868ca7013fdc1f1519245ab9bfa6a15d0720` — monolith wallpaper
- `70cf8c9f9165745a9c4e0e69e835f794d526d823` — low-tide wallpaper
- `b9a9b4fb744e1db53f7cda65e99a7a913ed1d1bf` — Plymouth watermark
- `0ca1ef97ef68213e74f0c0f5271753278876b3c2` — build-time watermark rendering
- `7763fca1d8b71a4667cd945e20d6ae771ef13659` — wallpaper documentation
- `fe8ba8b4e534d7e98df10da13db1ca987eac3c19` — visual asset validator

### Limitations and next work
- Wait for build run 211 and record the result/artifact only after confirmation.
- Review the watermark and new wallpapers in an actual Plymouth/Plasma boot before accepting their visual balance.
- The generated splash concept image is not itself installed as a raster wallpaper or Plymouth background; the implemented boot watermark uses the existing vector Ready R mark rendered from SVG at build time.
- The Ready Capture prototype is tracked separately in `serowsour/ready_apps` PR #8 and is not included in the ISO.
