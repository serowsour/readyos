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


## 2026-12-28 — Owner clarification: default first-party apps and verified Ready OS library

**Work type:** Product-scope clarification and package-management architecture  \
**Status:** Decision recorded; implementation not started

### Owner clarification
- The first-party applications listed in `docs/READY_APPS.md` are intended to be part of the predefined Ready OS system application set, not merely a list of optional apps. This supersedes the earlier wording that suggested prioritising a small subset and treating the rest as optional. Their implementation and inclusion must still be staged and tested; entries marked **Available soon** or **Coming soon** remain placeholders until implemented.
- Ready OS first-party applications will be distributed through a separate Ready OS-owned application library/repository, distinct from both the main `serowsour/readyos` source repository and `serowsour/readyupdates`.
- Applications from this first-party library are intended to receive a **Ready OS verified** designation in the App Center. The badge and verification workflow are not implemented yet; they must be based on provenance, source review, signed packages, release ownership and a controlled update path, not simply on being listed in the library.
- The owner will create the separate application-library repository. Its final repository name and URL are not yet known and must not be guessed or documented as created.
- The selected user-facing package command is the Ready OS-branded command-line interface (Ready CLI), backed by pacman/libalpm for package transactions. The setup/configuration flow should expose the optional AUR integration choice; AUR helpers such as yay must remain separate, optional and clearly identified as community tooling. Do not replace pacman or bypass its signature and full-upgrade safeguards.
- Ready OS defaults and first-party application choices must be represented in the installer/configuration profile, while the actual package source and trust category remain visible to the user.

### Scope and implementation boundary
- This entry records product direction only. No application library was created, no store badge was implemented, no package manager or configuration screen was changed, and no application was newly included in an ISO by this log entry.
- Keep the existing distinction between default system applications, first-party Ready OS applications, official Arch packages, third-party/Flatpak packages, AUR/community recipes and proprietary add-ons.
- Update `docs/READY_APPS.md`, the installer package manifest and App Center design when implementation begins, reconciling earlier statements that described some first-party apps as optional.
- Before publishing the new library, define repository ownership, branch protection, release process, package signing, key custody, reproducible build expectations, dependency review and vulnerability-response procedure.

### Validation
- Read the current `docs/DEVLOG.md` and `docs/READY_APPS.md` before recording this clarification.
- No code, package, ISO, UI, CI or VM tests were run because this is a documentation-only decision record.
- Re-read the updated development log after the GitHub commit and confirm the new entry is present.

## 2026-12-28 — Phase 6 planned: Ready OS desktop refinement, boot identity, updates and application foundation

**Work type:** Plasma 6 visual system, original branding and icon completion, boot splash, control-centre design, safe update notification architecture, Rust application workspace and installer planning  
**Status:** Planned; implementation not started

### Owner requirements captured from the latest review

- Keep KDE Plasma 6 as the flagship desktop and preserve the existing Arch Linux foundation and upstream credits.
- Refine the interface using the supplied Plasma desktop reference as visual direction only. Create original Ready OS geometry and artwork; do not copy the screenshot, third-party logos, icon shapes or trade dress.
- Replace the oversized standalone desktop clock with a compact panel clock. It must not be enclosed in a separate heavy card.
- Use two genuinely separated, floating panels: a compact top information/status panel and an independent bottom application dock/taskbar. Avoid window-title labels crowding or overlapping the taskbar.
- Use opaque, rounded, layered gel surfaces with restrained highlight, edge and shadow. Do not equate gel with generic blur/transparency. Make panel, launcher, system tray and quick-settings surfaces share the same tokens and corner language.
- Create one Ready OS quick-settings entry point for brightness, volume, Wi-Fi, Bluetooth, display selection and related controls. Delegate device control to NetworkManager, BlueZ, PipeWire/WirePlumber, KScreen and supported kernel interfaces; do not replace drivers or bypass polkit.
- Create an original Ready OS brand mark and wordmark. The boot splash should place Ready OS branding above a loading indicator and include a small truthful “Based on Arch Linux” credit below it. Preserve an escape path to verbose boot diagnostics.
- The owner explicitly selects GRUB for the installed-system bootloader. Treat the live ISO boot menu and installed-system bootloader as separate implementations; inspect both and test actual boot paths rather than claiming the ISO menu proves the installed bootloader.
- Build a small startup update checker that runs in the user session, not a heavyweight privileged daemon. It must use safe read-only update discovery, show a desktop notification when updates exist, and keep a Ready OS update indicator in the top panel after the notification is dismissed. No update may be installed without user confirmation.
- Keep package operations on pacman/libalpm and enforce complete system upgrades. Do not use partial upgrades, auto-install packages, or store/pipe user passwords.
- Implement the Ready OS-owned applications listed in docs/READY_APPS.md as a staged Rust/GTK 4 application family. Prioritise functional, testable foundations (Settings, Calc, Gallery, Capture, Notes, Clock and Recorder); continue with Touch, Input Recovery, Layout Studio, Credits, Help, Chess and Cards. Infinite Stories remains a clearly marked coming-soon item until original content exists.
- Keep Dolphin, Konsole and VLC as chosen upstream defaults/fallbacks while first-party alternatives are built and tested. Do not remove a working upstream application before its Ready OS replacement reaches feature parity.
- Complete and validate the first-party icon family for application, action, status, device and place contexts, including battery levels/charging/low state, Wi-Fi, Bluetooth, volume, microphone, brightness, display/output, notifications, updates, power and app shortcuts.
- Continue installer work as a distinct release gate. The existing Python storage planner is read-only planning code, not an installer. A supported installer requires a reviewed UI/bridge, a pinned and validated Archinstall API, explicit target-device review, GRUB integration, encryption and account handling, and destructive-path testing in disposable UEFI/BIOS VMs only.

### Implementation sequence and boundaries

1. Reconcile this request with READY_OS_MASTER_PLAN.md, docs/READY_APPS.md, docs/ARCHITECTURE.md, the current icon theme, Plasma layout and Plymouth package recipe.
2. Add original brand SVGs and update the Plymouth theme to use those assets; validate the source and package staging.
3. Rebuild the Plasma panel background as an opaque gel nine-slice theme, define floating-panel margins/shadow hints, simplify the clock and separate the top bar from the bottom task dock.
4. Add a desktop adapter and control-centre entry point while preserving native Plasma applets as the hardware control authorities. Any control not implemented and runtime-tested must open the relevant upstream settings module and be labelled honestly.
5. Implement safe update discovery with a user-session systemd service/timer and persistent StatusNotifierItem indicator. Use checkupdates/a separate sync database for discovery; package transactions remain a separate explicitly confirmed action.
6. Establish reusable Rust application structure and create/test small first-party applications in dependency order. Keep the existing Ready Settings prototype until its replacement has parity.
7. Bring the installer plan and UI forward only after validating the exact Archinstall 4.x config contract, and retain the fail-closed storage planner until independent review.
8. Add automated source, SVG/XML, QML, shell, JSON and Rust checks; rebuild the ISO only after profile validation, then request owner VM verification.

### Mandatory acceptance tests

- Every SVG parses as XML, all index.theme names resolve, and all icons remain distinguishable at panel sizes and in high-contrast mode.
- Plymouth source/package includes the original mark and wordmark, displays the Ready OS name above its indicator and a truthful Arch credit below; verbose fallback remains possible.
- Plasma's floating panel background uses the documented nine-slice IDs and floating margins. The two panels have a real gap from screen edges; the clock is compact; taskbar text does not overlap.
- Test the theme and layout on at least one current Plasma 6 VM at multiple resolutions and fractional scaling; visually inspect screenshots before marking the UX complete.
- Each quick-setting control either reports real device state and changes it through the supported API or opens the corresponding native settings page. No fake toggles or optimistic success states.
- The update checker handles no-network, metered/unknown network, no updates, many updates, notification dismissal, repeated checks and service restarts. It never writes the pacman sync database directly and never performs a package transaction during discovery.
- The tray indicator remains visible while updates are pending and offers an explicit route to review/update; it clears only after a fresh successful check reports no updates or after an acknowledged successful update.
- Each Rust application has focused unit tests, accessible labels, keyboard navigation, reduced-motion support, safe file handling and no unnecessary root privileges.
- Installer tests compare the planned and resulting partition tables in disposable virtual disks; existing ESPs are reused without formatting by default; Windows/data partitions remain unchanged; unsupported layouts fail closed.
- GRUB is verified by booting the installed VM in UEFI and legacy BIOS modes where supported, with rescue/rollback and Secure Boot status documented. Do not infer this from a live ISO menu.
- No new ISO, installed-system image, update repository or application is called release-ready before its own build and runtime tests pass.

### Current baseline and limitations

- The active branch is phase5-installer-recovery; PR #1 remains a draft/unmerged.
- The latest confirmed ISO is the earlier Preview 0.1 artifact. Preview 0.2 previously failed in the mkinitcpio hook integration; no new ISO build or VM validation is claimed for this phase.
- The repository already contains 102 SVG files across the ReadyOS icon theme contexts, a Plasma theme/layout/clock, a Plymouth script theme, a Python GTK live-preview prototype, an early Rust Ready Settings shell, and a read-only Python installer storage planner with unit-test source.
- The other first-party apps do not yet have complete functional application implementations. Existing SVGs are artwork, not proof that their apps exist.
- There is no signed Ready OS package repository or production update transaction path. The user-session update checker planned here is discovery/notification only until signing, publication and safe transaction flows exist.
- No change is made to other repository visibility or source licensing in this phase.

### Planned validation

- Inspect the exact existing Plasma SVG/QML assets, Archiso build configuration, boot arguments, icon PKGBUILD, Rust CI and installer planner before implementation.
- Use official KDE Plasma 6 theme and applet APIs, Arch bootloader/Archinstall documentation, GTK Rust bindings and pacman-contrib documentation as technical references.
- Record exact source commits, CI run IDs, commands and VM test results after implementation. Re-read this DEVLOG after recording actual results.


## 2026-12-28 — Phase 6 initial implementation tranche

**Status:** Source changes applied on phase5-installer-recovery; final CI and live-image validation pending.

### Implemented in source

- Added original Ready OS mark and wordmark SVGs under branding/brand, dedicated under CC0-1.0.
- Reworked the Plymouth script to place the Ready OS mark and wordmark above a compact animated progress indicator, with a truthful “Based on Arch Linux” credit below. Added an Escape-to-verbose comment and build-time SVG-to-PNG conversion using librsvg.
- Updated the build script to stage the mark and wordmark for the installed desktop and the Plymouth theme, and updated the build workflow to install librsvg.
- Reworked the Plasma panel background SVG with opaque normal/floating nine-slice variants, floating margin hints and bounded shadow hints.
- Reworked the Regular Plasma layout into two independent floating panels. The top panel uses a compact native Plasma digital clock and a System Tray configured for Plasma volume, NetworkManager, Bluetooth, battery/brightness and notifications. The lower panel is an independent icon-only task dock.
- Added original SVG status/action icons for brightness states, battery alert, microphone mute, aircraft/VPN status, update attention, notifications, night-light, power profiles, display layouts, quick settings and the control centre.
- Added a Rust update-discovery/tray service prototype. It uses checkupdates, checks NetworkManager's metered status before automatic checks, keeps a StatusNotifierItem while packages are pending, sends a desktop notification, and only opens a user-confirmed full pacman -Syu terminal action. It never performs an automatic package transaction or handles user passwords.
- Added initial Rust/GTK 4 sources for Ready Calc, Ready Gallery, Ready Notes and Ready Clock. Ready Calc has an arithmetic parser with unit tests; Gallery uses the native file chooser and GTK image preview; Notes uses explicit Open/Save As and a 5 MiB input limit; Clock includes a local clock and stopwatch.
- Updated Ready Settings with functional section selection, honest Coming soon states, native KDE System Settings delegation, the original project mark and an opaque gel-style stylesheet.
- Extended the Rust app CI to format, test, check and lint the new crates.
- Added pacman-contrib, libnotify, brightnessctl and kscreen to the live image package list where missing.

### Not yet completed or verified

- The Update Agent source has not yet been packaged or enabled in the live/installed image. Its update discovery currently covers Arch packages only; the signed Ready OS major/minor release channel is not integrated.
- Ready CLI, a graphical Ready Update Center transaction flow, signed package metadata and signing-key distribution are not implemented.
- Ready Capture, Ready Recorder, Ready Touch, Ready Input Recovery, Ready Layout Studio, Ready Credits, Ready Help, Ready Chess, Ready Cards and Infinite Stories remain unimplemented or planned. Icons are not functional apps.
- The installer remains a read-only Python storage planner/prototype. No destructive install path was added. GRUB remains the requested installed-system bootloader choice, but installed-system GRUB boot has not been validated in disposable UEFI/BIOS VMs.
- The revised Plasma layout and theme have not yet been visually inspected in a running Plasma 6 VM. The new ISO has not yet been boot-tested. The latest CI run must pass before this tranche is called compile-verified.
- No production ISO, package release, mirror, domain or public hosting is claimed.

### Validation plan

Wait for the latest branch CI to complete all Rust formatter/test/check/Clippy tasks and the SVG validator. Then inspect the Archiso build result, verify the generated Plymouth PNG is present, and run a disposable Plasma 6 VM at more than one resolution. Record the exact workflow run, ISO checksum and any visual/runtime issues in a subsequent DEVLOG entry. Do not copy planned outcomes into the completed-work section.
