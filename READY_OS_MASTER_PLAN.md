# READY OS — Master Product Plan

**Status:** Active working specification; implementation authorized; unresolved product decisions remain provisional  
**Version:** 0.4-draft  
**Base:** Arch Linux, initially x86_64  
**Repository:** https://github.com/serowsour/readyos

> This document describes the intended product. It does not claim that planned features have already been implemented or tested.

## 1. Vision

Ready OS is a custom Arch Linux-based distribution for everyday use, programming, creative work, gaming and streaming. It should combine a distinctive, polished interface with a lean system and maintainable updates.

Principles:
- User choice instead of forced application bundles.
- Minimal background activity without disabling essential system functions.
- Independent choices for user workflow, desktop/hardware profile, visual layout and applications.
- Reuse upstream projects where sensible.
- FOSS-first distribution: every shipped package, firmware blob, codec, font and visual asset must pass a documented license/redistribution review.
- Signed, testable updates.
- Honest documentation of what is planned, implemented and validated.

Ready OS is not a new kernel or a replacement for pacman.

## 2. Independent configuration dimensions

The installer must keep user workflow, hardware profile, visual layout and application selection separate.

### 2.1 User modes

Proposed modes:
1. **Beginner** — familiar, guided workflow for people new to Linux.
2. **Regular** — general-purpose Ready OS experience.
3. **Producer** — task-oriented software and workspace presets.
4. **Gamer** — gaming-focused utilities and session settings.
5. **Streamer** — streaming-focused workspace, controls and performance policy.

Modes are presets, not restrictions. Users may change them later and enable compatible features from multiple modes.

#### Beginner
- Familiar but original desktop layout.
- Clear launcher, taskbar, notifications and settings.
- Friendly first-run guidance.
- Optional Help Mode explaining settings in plain language.
- No copying Windows branding, logos, icons, exact artwork or proprietary assets.

#### Regular
- General-purpose everyday experience.
- Uses the selected visual layout and desktop adapter.
- Does not automatically install specialist software.

#### Producer
Selectable and combinable specializations:
- Developer;
- Artist / graphic design;
- 3D Artist;
- Video Creator;
- Music Producer / Audio;
- Content Creator;
- Data Science (possible future bundle).

A specialization selects application bundles and useful workspace defaults. It does not force a desktop environment.

#### Gamer
- Optional FOSS launchers such as Lutris and Heroic. Steam is proprietary and excluded from the official FOSS image and repository.
- Hardware-appropriate graphics and Vulkan support.
- Optional GameMode and MangoHud.
- Gaming shortcuts and a game-oriented dashboard/panel.
- Optional Gamescope where supported.
- Reversible session/per-game performance controls where practical.

Compatibility depends on the game, anti-cheat, GPU, drivers and upstream compatibility layers. Ready OS must not promise that every game works.

#### Streamer
A mode distinct from Gamer:
- Gamer/streamer control panel with shortcuts to OBS Studio, audio controls, capture tools, performance metrics and supported scene/recording integrations.
- Optional OBS Studio, audio tools, webcam/capture utilities and streaming overlays.
- Focus/session preset that can pause or defer selected nonessential user applications and notifications.
- Optional GameMode integration for a streamed game.
- Quick access to microphone, output device and PipeWire audio routing.
- No permanently enabled background daemons unless explicitly required and selected.

**Performance and safety rule:** Gamer and Streamer may reduce avoidable background user applications and selected optional services. They must never indiscriminately kill processes or disable essential networking, audio, display, input, security, update or system components. Any temporary changes must be visible, reversible and documented. Measure frame pacing, CPU/GPU load, memory, audio latency and dropped frames before claiming performance gains.

### 2.2 Hardware profiles

| Profile | Desktop/window manager | Intended use |
|---|---|---|
| Normal | KDE Plasma | Flagship desktop and current implementation target |
| Potato | Openbox plus lightweight desktop components | Deferred; not included in the current preview |
| Oh My PC | XFCE | Deferred; not included in the current preview |

Openbox is a window manager, not a complete desktop environment. Potato must include a panel, launcher, file manager, settings tools, notifications and session integration.

Hardware detection may recommend a profile based on CPU, memory, graphics, storage and driver support. Recommendations must be explained and manually overridable. Thresholds must be measured, not guessed from RAM alone.

### 2.3 Visual layout presets

The visual layout is separate from user mode and hardware profile.

#### Simple
- Familiar desktop arrangement with a taskbar and application menu.
- Original Ready OS layout, iconography, spacing, colors and interactions.
- Do not copy Windows 10 artwork, branding, exact composition, icons, sounds or protected assets.
- Prioritize clarity and discoverability.

#### Regular
- Signature Ready OS design.
- Two-bar composition: top information/control bar and bottom application dock/taskbar.
- Near-black graphite by default, with restrained forest-green and muted-sage accents. Avoid blue, neon and decorative glow.
- Keep surfaces simple and readable; blur is off by default and translucency is limited to the floating top panel.
- The top bar is one continuous floating surface. Plasma's adaptive panel state should remove its floating margin and become opaque when a window touches it; the bottom dock uses dodge-windows behavior and should stay out of fullscreen content.
- The launcher uses the standalone Ready R mark; the complete white night wordmark is used at boot, with a matching black day variant for light surfaces.
- Original typography, spacing, iconography and restrained transitions remain part of the design system.
- Not a macOS clone: no Apple branding, exact menu-bar/dock design, icons, artwork, sounds or distinctive trade dress. The two bars must have original geometry, behavior and visual identity.

#### Custom
- Proposed third preset; name and exact behavior await owner approval.
- Highly configurable layout builder.
- Users can add, remove, reposition and configure supported panels, docks, widgets and shortcuts.
- Presets remain available as starting points.
- Simple, Advanced and Expert editing levels.
- Changes must be reversible and exportable/importable as user configuration.

### 2.4 Application selection

The base installation must remain lean, but Ready OS's own predefined system-application bundle is part of the intended default experience. These first-party utilities are implemented and released in stages; an unfinished application must not be shipped as a fake or nonfunctional placeholder. External and specialist applications remain optional.

- Install the validated Ready OS system-application bundle by default.
- Present clear categories and bundle descriptions for external and specialist software.
- Allow individual application or bundle selection for optional software.
- Allow users to skip optional applications.
- Keep the App Center available after installation.
- Do not install every Producer, Gamer or Streamer application by default.

## 3. Desktop implementations

The long-term product retains the named desktop profiles, but the current implementation cycle is **KDE Plasma only**. Openbox/Potato and XFCE/Oh My PC are deferred and must not appear as installed or selectable profiles in the current preview or installer prototype. Future adapters require separate packaging and validation; do not assume KDE, XFCE and Openbox share settings interfaces.

### Potato / Openbox
Candidate components: Openbox, Tint2 or another lightweight panel, Rofi or comparable launcher, PCManFM, lightweight terminal and text editor, notification daemon, optional compositor configured conservatively.

### Oh My PC / XFCE
Candidate components: XFCE session and XFWM, XFCE Panel, Thunar, XFCE settings and terminal tools, optional dock and effects.

### Normal / KDE Plasma
Candidate components: KDE Plasma and KWin, Dolphin, Konsole, KDE System Settings, Ready OS panel/widget/theme integration.

KDE Plasma is the sole desktop target for the current preview and next implementation cycle. Openbox and XFCE are deferred, not removed from the long-term product vision.

## 4. Ready OS applications and utilities

These are proposed components. Initially, some may integrate existing Linux tools rather than reimplement mature functionality.

| Application | Purpose |
|---|---|
| Ready Welcome | First-run guide and setup |
| Ready Settings | Unified Ready OS settings |
| Ready Profile Manager | Change modes, desktop profile and presets |
| Ready App Center | Discover and install applications/bundles |
| Ready Update Center | Check, explain and apply system updates |
| Ready Security Center | Firewall and security status |
| Ready System Monitor | CPU, memory, GPU, storage and processes |
| Ready Theme Studio | Layout, theme, icons, wallpaper and widgets |
| Ready Gaming Panel | Gaming shortcuts, metrics and supported integrations |
| Ready Streamer Panel | Streaming controls, OBS/audio shortcuts and session focus |
| Ready Backup & Recovery | Backup, snapshots and recovery entry points |
| Ready About & Credits | Version, upstream projects, contributors and licenses |
| Ready Diagnostics | Local diagnostics and user-controlled report export |
| Ready Sync | Export/import non-secret configuration profiles |

Graphical applications must not run as root. Privileged operations use a narrow, auditable backend with polkit authorization where appropriate.

## 5. Application catalogue

### Essential base tools

Only the minimum needed for a usable installation is installed automatically. The exact set depends on the desktop:
- file manager;
- terminal;
- text editor;
- archive handling;
- image viewer;
- screenshot utility;
- settings and system information tools;
- network management;
- essential accessibility components;
- one browser.

Avoid duplicate applications unless the user chooses them.

### Browser policy

- **Default browser selected by the project owner: Brave.** The target is to preinstall it in the future live ISO; it is not bundled in the current image.
- Arch's documented Brave route uses a community AUR recipe, not an official Arch repository package. Ready OS must maintain/review a pinned package recipe, verify vendor source/signature, inspect the exact component licences and confirm redistribution rights before including the binary. Do not put an AUR helper in the base ISO.
- Do not preinstall proprietary DRM modules, codecs or extensions in the FOSS default. Firefox may obtain third-party content-decryption modules for some media features; keep these outside the FOSS image and disclose any user-selected external component separately.
- Do not silently add extra browsers.

### Optional application bundles

All items below are candidates, not mandatory defaults.

**Developer:** Git, GitHub CLI, editor/IDE choices such as VSCodium, selected runtimes/toolchains (Python, Node.js, GCC/Clang, Rust, Go), CMake/Ninja, debuggers, optional Podman/Docker/Distrobox, Qt Creator.

**Artist / Design:** Krita, GIMP, Inkscape, Blender, Darktable or RawTherapee, Scribus.

**Video Creator:** Kdenlive or Shotcut, FFmpeg, HandBrake, VLC or MPV.

**Music / Audio:** Audacity, Ardour, LMMS, MuseScore, PipeWire-compatible tools. REAPER is proprietary and excluded from the official FOSS image and Ready OS FOSS repository.

**Gaming:** Lutris, Heroic Games Launcher, MangoHud, GameMode, Gamescope, ProtonUp-Qt, Vulkan diagnostics, after package-by-package license review. Steam is proprietary and excluded from the official FOSS image and Ready OS FOSS repository.

**Streaming:** OBS Studio, audio routing/effects tools, optional webcam/capture utilities and supported chat/overlay integrations.

**Office / Productivity:** LibreOffice, Thunderbird, PDF reader, optional notes/calendar/sync applications.

**Accessibility:** screen reader, magnification, on-screen keyboard, high-contrast and reduced-motion options, and other assistive tools selected by the user.

The official Ready OS image and repository are FOSS-first and must not silently bundle proprietary applications or assets. The App Center must distinguish official Arch packages, Ready OS packages, Flatpak applications and community sources, and must display license/provenance information before installation. AUR packages must never be silently presented as trusted official packages; AUR support, if offered, is an explicit advanced choice with clear warnings.

## 6. Package architecture

Use pacman and Arch packaging conventions. Do not invent a separate package manager.

Proposed package families:

**Core and branding**
- readyos-base
- readyos-branding
- readyos-icons
- readyos-themes
- readyos-wallpapers

**First-party application library**
- The current implementation source of first-party desktop utilities is the separate `serowsour/ready_apps` repository.
- Its intended system bundle is defined by `apps/catalog.json` and `docs/READY_APPS.md`: Ready Settings, Capture, Gallery, Calc, Notes, Clock, Recorder, Touch, Input Recovery, Layout Studio, Credits, Help, Chess and Cards.
- The application catalog is still marked `planned`; implemented source folders are prototypes, not installable signed Arch packages.
- Each first-party application will have its own PKGBUILD and package version, plus a shared application API version and minimum supported Ready OS version.
- Do not claim or install the complete default app bundle until every included package has built, passed runtime/accessibility tests and been signed.

**Platform services and future application shells**
- readyos-base
- readyos-app-center
- readyos-update-center
- readyos-security-center
- readyos-system-monitor
- readyos-theme-studio
- readyos-gaming-panel
- readyos-streamer-panel
- readyos-backup
- readyos-diagnostics

These service/UI package names remain provisional. Avoid duplicating first-party app names from `ready_apps`; a Ready OS front end must use the shared Rust/GTK design system and call supported upstream/system interfaces.

**Desktop profiles**
- readyos-desktop-potato
- readyos-desktop-ohmypc
- readyos-desktop-normal

**Experience and bundle metapackages**
- readyos-mode-beginner
- readyos-mode-regular
- readyos-mode-producer
- readyos-mode-gamer
- readyos-mode-streamer
- readyos-bundle-developer
- readyos-bundle-artist
- readyos-bundle-video
- readyos-bundle-music
- readyos-bundle-gaming
- readyos-bundle-streaming
- readyos-bundle-office

Names are provisional. Metapackages declare dependencies and group related software; they do not need to contain application code.

## 7. Update Center and repository without a self-managed server

Ready OS does not require the owner to run a physical server. It does require a reliable public location for package files and repository metadata.

### Proposed pipeline
1. Source code and packaging recipes live in GitHub.
2. GitHub Actions builds packages and runs automated checks.
3. A controlled signing process signs packages and repository metadata.
4. Repository database and versioned package files are published to static hosting.
5. Clients use pacman to synchronize repository metadata and perform complete system transactions.
6. Ready Update Center provides the graphical interface, release notes, confirmation and progress reporting.

Potential hosting:
- GitHub Releases can distribute ISO images and release artifacts and can serve early prototypes.
- Static object storage such as Cloudflare R2 can host a conventional pacman repository without a self-managed server.
- GitHub Pages may host small static documentation/metadata, but should not be assumed to be a robust binary package host for a growing distribution.

Final host, bandwidth/cost limits, retention policy and domain await owner approval. Do not publish a production repository until signing and recovery procedures are tested.

### Package versions and old files

The pacman repository database lists the package versions currently available. Publishing a new package and updating the database makes the new version available to clients.

Old package archives can be pruned from the public download repository after a retention period, provided:
- repository metadata is updated atomically;
- packages required by rollback/recovery policy remain available somewhere;
- clients never see a database referencing a missing package;
- a known-good release is retained for recovery.

Removing old package archives from the download repository is not the same as deleting data from an installed user's computer. Pacman transactions replace package-owned files. User documents and settings must live in appropriate user data/configuration directories, not package-owned paths. Package removal scripts must not delete user data. Application migrations must preserve user data and be tested.

### Update safety
- Complete Arch system upgrades only; never partial upgrades.
- Verify repository database and package signatures.
- Keep signing private keys out of Git and ordinary CI logs.
- Use protected release/signing workflows with restricted access.
- Display transaction plan, package changes and disk-space implications.
- Require confirmation for system-changing transactions.
- Handle interrupted transactions and provide actionable errors.
- Keep the UI unprivileged; use a constrained privileged backend.
- Record update history and expose recovery guidance.
- Never silently downgrade or remove unrelated packages.

### Release channels

Proposed channels:
- **Nightly:** development builds.
- **Testing:** candidate packages and ISO builds.
- **Stable:** reviewed Ready OS packages.

Arch upstream updates still require a coherent full-system upgrade strategy. Ready OS channels should control Ready OS package promotion, not create unsafe partial Arch snapshots.

## 8. Firewall and system security

The current firewall candidate is **firewalld with KDE Plasma Firewall**, recorded in ADR-018 and the later product direction addendum. This supersedes the earlier UFW preference in the initial draft. It remains a candidate, not an enabled or validated default.

Implementation requirements:
- use one firewall manager only; do not run UFW and firewalld simultaneously;
- use nftables through the supported firewalld backend on the target Arch release;
- provide a clear default policy and understandable per-service/per-port controls;
- avoid silently changing existing network behavior;
- validate DNS, DHCP, Wi-Fi, VPN, Bluetooth, printing, discovery and application networking before enabling the service by default.
- keep the firewall UI unprivileged and use polkit for narrow privileged changes.

Additional baseline:
- no SSH server enabled by default;
- optional Bluetooth and printing services;
- NetworkManager for networking;
- PipeWire for desktop audio where selected;
- CPU microcode and other firmware only after exact package/license review; any non-free firmware is excluded from the FOSS default and may be offered only as a clearly separated opt-in compatibility exception;
- LUKS disk encryption offered during installation;
- Btrfs and ext4 as filesystem choices, with snapshot support designed separately;
- least-privilege polkit rules;
- signed packages and repository metadata;
- clear security status and user-facing explanations.

Security features must be tested, not inferred from package installation alone.

## 9. Installer and Live environment

The ISO should boot into a Live environment where users can test basic hardware and connectivity.

Proposed installer flow:
1. Welcome and language;
2. locale, time zone and keyboard;
3. network;
4. hardware detection and profile recommendation;
5. user mode selection (Beginner, Regular, Producer, Gamer, Streamer);
6. desktop/hardware profile selection (Normal/KDE Plasma in the current implementation; Potato/Openbox and Oh My PC/XFCE are deferred);
7. visual layout selection (Simple, Regular, Custom);
8. application and bundle selection;
9. disk, filesystem and encryption choices;
10. account and security configuration;
11. summary and explicit confirmation;
12. installation and completion.

A first-run Welcome Guide must offer the same application-selection and personalization choices if skipped during installation.

Calamares is no longer the selected candidate: its former GitHub upstream repository was archived and the project moved to Codeberg. The current candidate is the official Archinstall Python library/engine, wrapped by a Ready OS-owned graphical front end. Archinstall remains a candidate until the exact version, API, package configuration and storage behavior have been pinned and validated. Its manual partitioning limitations require an independent disk-layout preflight and additional tests. Do not expose the generic TUI as the finished Ready OS installer.

Disk operations must clearly identify the target disk and every planned change and require explicit confirmation. Preserve existing partitions by default; never format an existing EFI System Partition or resize Windows partitions silently. Destructive installation testing must occur only in disposable virtual machines.

Live previews should not require every desktop and application bundle to be packed into the ISO. The Live image can provide one supported preview and visual previews for other configurations.

## 10. Visual identity and originality

Default theme: near-black dark, with forest-green/sage accents and no blue. The design prioritises quiet contrast and plain, useful surfaces over a glass-heavy or futuristic appearance.

Ready OS must create an original identity rather than directly recreating Windows or macOS. General desktop conventions such as taskbars, docks, top bars and launchers can be used, but Ready OS must create its own:
- logo and brand assets (flat transparent SVGs with white night and black day wordmarks/marks, plus a standalone Ready R launcher icon);
- icon set (expanded original SVG family across applications, actions, status, devices and places; theme normalisation replaces fixed Ready OS icon paints with currentColor during packaging; visual runtime validation pending);
- panel geometry and behavior;
- typography and spacing;
- colors and accent system (near-black graphite, forest green and muted sage; no blue);
- restrained animations and transitions;
- widgets and control center;
- wallpapers and optional sounds.

Regular layout is the flagship KDE experience: one floating, continuous top bar and a bottom application dock. Use near-black graphite with restrained forest-green/sage accents, not blue. Plasma's adaptive panel mode should make the top bar opaque and flush with a window that touches it; the dock should dodge windows and disappear behind fullscreen content. Keep blur off and avoid glass-heavy effects.

Simple layout should be familiar and clear, but use original artwork and a distinct composition rather than copying Windows 10.

## 11. Credits, licensing and attribution

Ready About & Credits must distinguish Ready OS work from upstream projects.

Credits should include, where applicable:
- Arch Linux;
- KDE Plasma and KDE projects;
- XFCE;
- Openbox;
- Calamares if used;
- Linux kernel and foundational components;
- application projects actually included;
- third-party icon, theme, font, wallpaper and other asset authors;
- Ready OS developers and contributors.

The project follows docs/LICENSING_POLICY.md as a release gate. The final credits list must be generated from the actual shipped package/asset manifest, not just a generic static list. Include project names, upstream links, license identifiers and required notices. Respect trademark policies and redistribution terms. Do not imply that upstream projects are developed by Ready OS.

## 12. Performance and background services

The objective is a lean system, not an arbitrary minimum process count.

Classify services as essential system services, hardware-dependent services, desktop/session services and optional feature services.

Gamer and Streamer modes may pause selected user applications, notifications and optional session components, but all actions must be reversible and preserve essential system behavior.

Performance claims require repeatable tests on defined hardware:
- boot and login time;
- idle memory and CPU;
- background wakeups;
- game frame pacing and performance;
- streaming dropped frames;
- audio latency and stability;
- battery/power behavior where relevant.

## 13. Development technology candidates

Subject to prototype validation:
- Archiso for ISO construction;
- pacman and libalpm for package management;
- systemd for service management;
- stable Rust + GTK 4 Rust bindings for new Ready OS first-party desktop applications, with a shared component/token layer;
- native Plasma/KDE integration for KDE-owned desktop controls rather than reimplementing them;
- desktop-specific adapters for the currently supported KDE target; XFCE and Openbox remain deferred;
- TOML or JSON for versioned declarative configuration;
- polkit and a small privileged backend for authorized operations;
- GitHub Actions for CI/build automation;
- static package hosting for repository distribution;
- VM-based integration tests.

Avoid a monolithic privileged daemon. Keep application interfaces separate from system operations and document the configuration schema.

## 14. Repository and development discipline

GitHub is the source of truth for source code, specifications, packaging, release automation and development records.

Every development session must follow this protocol.

### Before changes
1. Read docs/DEVLOG.md in full.
2. Read relevant sections of this master plan and related architecture/decision records.
3. Inspect current repository files and Git state.
4. Record the planned task and expected outcome in the log.

### During changes
1. Work in small, reviewable steps.
2. Record meaningful decisions, files touched and issues found.
3. Run relevant syntax checks, tests and builds.
4. Never claim a test passed unless it was actually run and its result observed.

### After changes
1. Append a dated entry to docs/DEVLOG.md.
2. Include summary, files, tests and outcomes, unresolved issues and commit reference.
3. Re-read the updated DEVLOG and relevant specification.
4. Commit/push implementation and log together where practical.
5. Report exact commit and any untested parts.

Planning-only changes must be labelled as planning/documentation, not implementation. Never fabricate a log entry or claim a GitHub upload succeeded before confirmation.

## 15. Proposed implementation phases

1. Specification approval: approve this plan, clarify open choices, define naming/versioning and licensing.
2. Core ISO: reliable Archiso Live image and repeatable VM boot tests.
3. Normal + Regular on KDE: first complete desktop composition and minimal base.
4. Installer and profile schema: user mode, desktop profile, visual preset and application selection.
5. Ready OS utilities: Welcome, Settings, Profile Manager and About/Credits.
6. Application and package ecosystem: metapackages and App Center.
7. Update infrastructure: signed test repository, hosting and Update Center.
8. Beginner and Producer: experience configurations and specialist bundles.
9. Potato and Oh My PC: Openbox and XFCE adapters.
10. Gamer and Streamer: dashboards, session policies and measured performance integrations.
11. Security, backup and recovery: UFW integration, encryption, snapshots and recovery.
12. Release readiness: hardware matrix, licensing, documentation, ISO testing and Stable channel.

A milestone is complete only when acceptance criteria and tests are documented.

## 16. Open decisions requiring owner approval

- Exact name and behavior of the third visual preset (Custom is proposed).
- Whether user modes can be freely combined or one primary mode is selected with add-on features.
- Exact essential base application list.
- Final package hosting provider, domain and retention policy.
- Signing-key custody and release authorization.
- Btrfs snapshot/recovery design.
- Whether Flatpak is included by default, offered as optional infrastructure or deferred.
- Final Ready OS application technology after prototype validation.
- Branding, project license and supported hardware policy.
- Whether to offer a separately named hardware-compatibility add-on containing non-free firmware when required; it must never be confused with the FOSS default.

## 17. Current implementation status

Current state as of 2026-12-28:
- The project has a KDE Plasma-only Archiso live-preview source tree. XFCE/Oh My PC and Openbox/Potato remain long-term profiles but are deferred and are not part of the current preview.
- GitHub Actions Live Beta Build run 200 succeeded on source commit `a336d4493649f5053cb071726871e6cdc02abbd7` and uploaded artifact `readyos-live-preview-0.2` (artifact ID `18088264945`, 1,569,758,514 bytes). The recorded artifact SHA-256 is `dc7e7ba73b366d4213ffede8e8cc75b490762aca921cd2600cfb7110ea6b9577`.
- **Important source boundary:** run 200 was built before the later Plasma clock/panel change merged as `79bc09f4b9b8d03461eef044a786ef5e74bd5464`. The built ISO therefore does not contain that latest compact-clock/floating-panel source update. No VM boot or graphical runtime test has been recorded for artifact run 200.
- Root source includes the GTK 4 native Live Preview, Hardware and read-only Optimizer prototype, original SVG icon/theme/wallpaper assets, Plasma layout and clock, Plymouth source, Archiso profile and build scripts. CI validates shell syntax, profile checks and ShellCheck; this is not a desktop runtime test.
- The first-party Rust/GTK sources live in `serowsour/ready_apps`. Calc, Notes and Clock fixes have been merged after full workspace CI. Gallery and Update Agent have source-level fixes under CI/review; neither is yet packaged into the ISO or a signed Ready OS repository.
- `serowsour/readyupdates` contains the operational contract only. It has no published packages, pacman repository database or signing keys. No production package/repository signing has been configured.
- There is **no supported graphical installer**, no tested installed-system GRUB configuration, no disk partitioning/encryption flow, and no tested recovery/rollback system. The live Archiso boot menu is not evidence that an installed system boots correctly.
- Brave is the selected default-browser target but remains unbundled until the exact vendor package, signatures, component licences and redistribution rights have been reviewed. Do not install an AUR helper in the base ISO.
- Gamer/Streamer integration, Ready CLI, signed Ready OS major/minor update channels, App Center, backup/recovery, full first-party system app bundle, and release-grade SBOM/licensing audit remain incomplete.

Do not describe the project as installable, signed, VM-validated, or release-ready. The Preview 0.2 ISO artifact is a verified CI build, not a verified working installation.

This remains an active working specification with provisional decisions.


## 18. First-party applications, touch and expanded desktop direction (2026-12-28)

This addendum records the owner's latest product direction. It is intentionally a planning document: none of the new applications, desktop adapters, touch interactions or security indicators are represented as implemented until their individual acceptance tests pass.

### Product identity and upstream relationship
- The product name shown in the UI is **Ready OS**.
- State clearly that Ready OS is based on Arch Linux in About, legal and credits material.
- Keep Arch Linux, KDE, XFCE, GNOME, LXQt, Rust, GTK, Wine and other upstream project names intact wherever technically or legally required. Never imply endorsement or affiliation.
- Maintain a generated Ready Credits view containing the shipped project's version, upstream URL, licence and required notices.

### First-party application strategy
New simple Ready OS applications should default to stable Rust and GTK 4 Rust bindings. Reuse mature upstream system tools and frameworks rather than reimplementing display servers, input drivers, audio/video pipelines, file managers, terminals, package managers or KDE settings.

Working first-party app names and scope are specified in `docs/READY_APPS.md`: Ready Settings, Capture, Gallery, Calc, Notes, Clock, Recorder, Touch, Input Recovery, Layout Studio, Credits, Help, Chess and Cards. Infinite Stories is a coming-soon concept only.

New first-party apps may be proprietary under an explicit licence decision. Third-party dependencies retain their own licences. The main Ready OS repository is currently public; a confidential source model requires a separate private-repository decision. Do not silently change repository visibility.

### Touch and privacy
- Reuse libinput, GTK/KDE touch event handling and the selected desktop's input system.
- Implement subtle original touch feedback, accessible controls, reduced motion and a keyboard path.
- Provide a keyboard-only Input Recovery shortcut before offering any function that can disable a pointing device.
- Surface microphone/camera use from reliable system information, with a clear active status and settings link. A software indicator is informative, not a protection guarantee; hardware shutters/LEDs remain important.
- Offer an on-screen keyboard entry point and validate it across login, Plasma Wayland and applications.

### Desktop choices
Retain the profile names in the long-term product vision, but keep the active implementation cycle limited to **KDE Plasma / Normal**. Openbox/Potato and XFCE/Oh My PC are deferred, excluded from the current preview, and should not receive packages or installer choices during this cycle. Proposed future adapters:
- GNOME as a touch-oriented option.
- LXQt as a lightweight option.
All deferred/proposed adapters require their own packaging, first-login, network, Bluetooth, audio, accessibility, theme and VM validation before they can be enabled.

### Installed-system and live-image separation
- Target installed root filesystem size: 10–15 GB, measured on a named package manifest and test configuration. It is not a guaranteed size.
- Aim for a live ISO near 2 GB, but never compromise boot, recovery, storage, network or accessibility to hit that number.
- Keep the live ISO lean. Download large applications during installation rather than automatically embedding them in the ISO.
- The full installed system should include LibreOffice, Wine and the Rust toolchain as requested, after package resolution and runtime tests. Wine is a compatibility layer; it does not ensure every Windows application works.
- Steam, Discord and Minecraft are optional catalogue recommendations with explicit publisher/licence and installation-source labels, not unreviewed FOSS defaults.
- Dolphin remains the default file manager, Konsole the default terminal and VLC the default video player. Ready Capture and Ready Gallery may replace Spectacle/Gwenview only after parity and regression tests.

### Security
- Evaluate firewalld with the KDE Plasma Firewall module for the default firewall UI and policy.
- ClamAV is only an optional file/archive scanner with documented coverage limits; do not describe it as a complete endpoint suite.
- Do not ship the discontinued ESET NOD32 Linux Desktop product. A commercial endpoint-security product is a separate vendor, support, cost and licence decision.
- Continue complete signed pacman updates, minimal privileged helpers and polkit authorisation.

### Release sequencing
Build one small Rust/GTK app prototype, test it on KDE and touch input, then create the shared design system. Only after that should the first-party app family expand. UI branding, package names, translations, credits, support articles, application store and additional desktop adapters must advance with the actual implementation and test status.
