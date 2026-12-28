# READY OS — Master Product Plan

**Status:** Active working specification; implementation authorized; unresolved product decisions remain provisional  
**Version:** 0.5-draft  
**Base:** Arch Linux, initially x86_64  
**Repository:** https://github.com/serowsour/readyos

> This document describes the intended product. It does not claim that planned features have already been implemented or tested.

## 1. Vision

Ready OS is a custom Arch Linux-based distribution for everyday use, programming, creative work, gaming and streaming. It should combine a distinctive, polished interface with a lean system and maintainable updates.

Principles:
- User choice instead of forced application bundles.
- Minimal background activity without disabling essential system functions.
- Independent choices for user workflow, visual layout and application bundles. KDE Plasma 6 is the only desktop target in the current beta.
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

### 2.2 Desktop target for the current beta

**Normal / KDE Plasma 6** is the only supported desktop target for this beta. The live image, desktop theme, two-panel layout, settings integration, application launchers and installer acceptance tests must all target the same Plasma 6 release.

XFCE / Oh My PC and Openbox / Potato are deferred. They are not selectable profiles, are not installed into the current beta image, and must not appear in the beta installer. They can return as separate projects after the KDE release path, installer, package updates and first-party applications are stable. GNOME and LXQt remain later proposals.

Hardware detection may report CPU, memory, graphics, storage and driver information and recommend compatible settings. It must not silently switch desktop environments or remove user choice.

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
- Dark theme by default.
- Original futuristic visual language: controlled glass/translucency, depth, typography, spacing, iconography and animations.
- KDE Plasma is the first flagship target.
- Not a macOS clone: no Apple branding, exact menu-bar/dock design, icons, artwork, sounds or distinctive trade dress. The two bars must have original geometry, behavior and visual identity.

#### Custom
- Proposed third preset; name and exact behavior await owner approval.
- Highly configurable layout builder.
- Users can add, remove, reposition and configure supported panels, docks, widgets and shortcuts.
- Presets remain available as starting points.
- Simple, Advanced and Expert editing levels.
- Changes must be reversible and exportable/importable as user configuration.

### 2.4 Application selection

The installed-system baseline includes the complete Ready OS first-party system application family as those applications reach their release gates. This is distinct from the live ISO: large or optional third-party applications are selected during installation or from the first-run Welcome Guide.

- Keep the live ISO lean; do not embed every development tool, game or creative suite.
- Include Ready OS-owned system utilities by default in the installed system when they are packaged and tested.
- Present third-party application categories and bundles clearly.
- Allow optional third-party applications and specialist bundles to be skipped.
- Keep the App Center available after installation.
- Do not silently install proprietary or AUR-sourced applications.

## 3. Desktop implementation

The current beta implements one desktop adapter: KDE Plasma 6 with KWin. Ready OS settings, panel layout, clock, system tray, notifications, input and display entry points must use supported Plasma/KDE interfaces. Device state remains owned by NetworkManager, BlueZ, PipeWire/WirePlumber and KScreen.

The top information panel and bottom dock are separate Plasma panels. The clock is compact and centered in the top panel. Status icons are palette-aware transparent SVGs. XFCE and Openbox are deferred and must not be pulled into the current ISO or installer by accident.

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

Only the minimum third-party desktop tools are installed automatically. The current supported desktop is KDE Plasma 6:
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

- **Default browser candidate: Firefox**, subject to auditing the exact Arch package, bundled components, trademark conditions and required notices.
- Brave is not part of the initial FOSS default; any later inclusion requires a component-level license and trademark review of the exact build.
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

**Applications**
- readyos-welcome
- readyos-settings
- readyos-profile-manager
- readyos-app-center
- readyos-update-center
- readyos-security-center
- readyos-system-monitor
- readyos-theme-studio
- readyos-gaming-panel
- readyos-streamer-panel
- readyos-backup
- readyos-about
- readyos-diagnostics

**Current desktop target**
- readyos-desktop-plasma

Openbox/Potato and XFCE/Oh My PC metapackages are deferred and must not be referenced by the beta installer or ISO package set.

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

The owner's preferred firewall frontend is **UFW**. Proposed implementation:
- UFW as the user-facing firewall manager;
- nftables as the underlying packet-filtering framework where supported by the selected UFW package/configuration;
- deny unsolicited incoming connections by default;
- allow outgoing connections by default unless a deliberate policy changes this;
- expose clear controls for individual services and ports;
- do not run UFW and firewalld simultaneously;
- validate UFW/nftables behavior on the target Arch release before enabling by default.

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
6. confirm the KDE Plasma desktop target (other desktop options are deferred);
7. visual layout selection (Simple, Regular, Custom);
8. application and bundle selection;
9. disk, filesystem and encryption choices;
10. account and security configuration;
11. summary and explicit confirmation;
12. installation and completion.

A first-run Welcome Guide must offer the same application-selection and personalization choices if skipped during installation.

The selected engine candidate is Archinstall behind a custom Rust/GTK 4 graphical wizard. Archinstall's general configuration and credentials are separate inputs; the exact versioned schema must be validated before enabling installation. As of 2026-12-28, Arch's package repository lists archinstall 4.5-1. Disk operations must clearly identify the target disk and planned changes and require explicit confirmation. Destructive installation testing must occur only in disposable virtual machines.

Live previews should not require every desktop and application bundle to be packed into the ISO. The Live image can provide one supported preview and visual previews for other configurations.

## 10. Visual identity and originality

Default theme: dark.

Ready OS must create an original identity rather than directly recreating Windows or macOS. General desktop conventions such as taskbars, docks, top bars and launchers can be used, but Ready OS must create its own:
- logo and brand assets;
- icon set (expanded original SVG family across applications, actions, status, devices and places; package recipe exists, visual runtime validation pending);
- panel geometry and behavior;
- typography and spacing;
- colors and accent system;
- animations and transitions;
- widgets and control center;
- wallpapers and optional sounds.

Regular layout is the flagship KDE experience: two original bars, top and bottom, with a modern dark glass/futuristic aesthetic. Transparency and blur must be configurable and reduced or disabled on hardware that cannot handle them well.

Simple layout should be familiar and clear, but use original artwork and a distinct composition rather than copying Windows 10.

## 11. Credits, licensing and attribution

Ready About & Credits must distinguish Ready OS work from upstream projects.

Credits should include, where applicable:
- Arch Linux;
- KDE Plasma and KDE projects;
- future desktop components only if actually shipped;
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
- Rust stable and GTK 4 Rust bindings for Ready OS first-party graphical applications;
- KDE Plasma 6 as the only current desktop adapter; XFCE/Openbox adapters are deferred;
- TOML or JSON for versioned declarative configuration;
- polkit and a small privileged backend for authorized operations;
- GitHub Actions for CI/build automation;
- static package hosting for repository distribution;
- VM-based integration tests.

Avoid a monolithic privileged daemon. Keep application interfaces separate from system operations and document the configuration schema.

## 14. Repository and development discipline

### Repository responsibilities and development order

The project uses four repositories with separate responsibilities:

1. **readyos** — distribution core, architecture/master plan, Archiso profile and build, Plasma integration, installer source, system configuration, packaging recipes and CI.
2. **ready_apps** — source for first-party Ready OS applications, shared Rust/GTK components, app-specific tests and application metadata.
3. **readyupdates** — conventional pacman repository with signed Ready OS package archives, repository database, signing metadata and testing/stable channels. It is not the application source repository.
4. **ready** — public project website, site source and site devlogs, versioned OS/app release manifests, release notes and links to GitHub Releases and the configured mirror.

Publishing order: change source in readyos/ready_apps → CI/tests and package build → review dependencies/licenses/SBOM → sign package archives and repository database → publish to readyupdates → build/sign ISO → publish ISO asset and mirror copy → update release manifest in ready. Website manifests are not a replacement for pacman repository metadata.

The website catalogue may use folders such as releases/os/v0.1.0/updates/v0.1.1 and releases/os/v0.2.0/updates/v0.2.1. Those are release-history manifests. The readyupdates pacman repository instead uses package versions (pkgver/pkgrel) and its signed database. See docs/ARCHITECTURE.md for the full responsibility matrix.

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
9. Future desktop adapters (XFCE/Openbox only if explicitly re-approved);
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

The repository contains an Archiso KDE live-preview scaffold and a successful first live ISO build (GitHub Actions run 18). The project owner has reported that the first image started in VirtualBox; the complete VM test checklist was not yet recorded as passed. The source also contains a GTK 4 Live Preview/Hardware/Optimizer prototype, early Rust GTK application prototypes, a Plasma 6 clock plasmoid, theme/layout assets, SVG icons, three wallpapers and a Plymouth theme. The current beta target is KDE Plasma only; XFCE/Openbox are deferred. The new visual source set has not yet passed a complete updated ISO build and VM test. Firefox has been removed. Brave is the intended browser but is not bundled yet because its Arch packaging route uses community AUR packaging; it is being kept separate as an optional non-free component until reviewed. There is still no Ready OS installer, Update Center, signed Ready OS repository, finished Gamer/Streamer integration, Openbox/Potato profile or release-grade SBOM/legal audit. Do not call the project installable or the new visual preview validated until the new build and test checklist pass.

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

New first-party apps are intended to be part of the default installed-system Ready OS application family, with implementation and publication staged one app at a time. Their source belongs in the separate ready_apps repository; readyos owns platform integration and package recipes. Third-party dependencies retain their own licences. Do not claim an app is included until its package is built, tested, signed and included in the installation selection.

### Touch and privacy
- Reuse libinput, GTK/KDE touch event handling and the selected desktop's input system.
- Implement subtle original touch feedback, accessible controls, reduced motion and a keyboard path.
- Provide a keyboard-only Input Recovery shortcut before offering any function that can disable a pointing device.
- Surface microphone/camera use from reliable system information, with a clear active status and settings link. A software indicator is informative, not a protection guarantee; hardware shutters/LEDs remain important.
- Offer an on-screen keyboard entry point and validate it across login, Plasma Wayland and applications.

### Desktop choices
Use KDE Plasma 6 as the only current desktop. XFCE/Oh My PC and Openbox/Potato are deferred and excluded from the beta packages and installer. GNOME and LXQt remain later proposals. Proposed additional desktop adapters:
- GNOME as a touch-oriented option.
- LXQt as an ultra-light option.
They remain proposals until each adapter has packaging, first-login, network, Bluetooth, audio, accessibility, theme and VM validation.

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
