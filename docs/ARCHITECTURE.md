# Ready OS Architecture

**Status:** Proposed baseline, version 0.1  
**Base:** Arch Linux, x86_64 initially

## 1. Product model

Ready OS composes an installation from three independent dimensions:

- **Experience profile:** Beginner, Regular GUI, or Producer specialization.
- **Hardware profile:** Potato, Oh My PC, or Normal.
- **Software selection:** core applications plus optional bundles.

The installer must explain the effect of each choice and allow manual overrides. Hardware detection must never silently remove user choice.

### Experience profiles

#### Beginner
A familiar, Windows-like workflow for people new to Linux:
- clear application launcher and taskbar;
- discoverable settings and file management;
- friendly first-run guidance;
- conservative defaults and clear terminology.

#### Regular GUI
The standard Ready OS visual experience. It is not a separate desktop environment. It is a configurable composition of panels, launcher, dock, widgets, window behavior, theme, icons, and effects.

Customization levels:
- **Simple:** layout presets, accent color, wallpaper, dock position.
- **Advanced:** panel contents, widgets, shortcuts, animations, window behavior.
- **Expert:** supported component settings and advanced desktop configuration.

Regular GUI must use desktop-specific adapters. A KDE implementation must not assume that Openbox or XFCE exposes the same APIs.

#### Producer
A task-oriented experience with selectable specializations:
- **Developer:** editors/IDEs, Git, language toolchains, SDKs, containers/VM tools where selected.
- **Artist:** image, vector, 3D, video, and audio applications, chosen as separate bundles.
- Future specializations can be added without changing the base system.

Producer is an experience and software composition, not necessarily a new desktop environment. The initial implementation should reuse the selected desktop stack.

### Hardware profiles

| Profile | Default desktop stack | Intent |
| --- | --- | --- |
| Potato | Openbox plus a minimal panel, launcher, file manager and settings tools | Low-resource hardware |
| Oh My PC | XFCE | Balanced hardware |
| Normal | KDE Plasma | Full desktop experience |

Openbox is a window manager, not a complete desktop environment. The Potato profile must explicitly supply the missing desktop components.

Hardware recommendations should consider CPU, memory, graphics capability, storage and detected driver support. Exact thresholds must be established through testing, not guessed. Users can choose a different profile.

## 2. Installation and live environment

The current ISO is an experimental live preview, not an installed user profile. Its scope is deliberately limited to:
- a live desktop for testing hardware, connectivity and the Ready OS visual layer;
- a native Live Preview application and read-only system diagnostics;
- a safe path to verbose boot messages and troubleshooting.

There is no installer entry point in the current preview. Disk installation, recovery and update infrastructure are future milestones and must not be implied by the live image.

The installer flow should cover:
1. language and locale;
2. keyboard layout;
3. network status;
4. experience profile;
5. hardware profile (recommended and manually overridable);
6. application bundles and optional components;
7. disk and filesystem configuration;
8. bootloader and encryption choices;
9. user account and security settings;
10. review, install, and completion.

Destructive disk operations must show the target disk and planned changes clearly and require explicit confirmation.

## 3. Desktop and visual architecture

Create a shared design system for typography, spacing, colors, iconography, sounds and motion. Implement desktop-specific integration layers for Openbox, XFCE and KDE Plasma.

Do not attempt to control all desktop environments through one brittle universal script. Prefer:
- declarative profile configuration;
- per-desktop packages and adapters;
- upstream settings tools where possible;
- reversible configuration changes;
- user-level settings unless a system-level change is genuinely required.

Original icon assets should use open formats such as SVG where practical. Include attribution and license records for all third-party assets.

## 4. Services and performance

The target is not the smallest possible process count. The target is a system with no unnecessary services or autostart applications.

Classify components as:
- required system services;
- hardware- or feature-dependent services;
- user-session services;
- optional services, disabled until requested.

Examples:
- NetworkManager is available for network management.
- PipeWire and its session manager are enabled for graphical audio sessions.
- Printing services are optional and can be activated when printing is needed.
- SSH server is not enabled by default.
- Bluetooth support is installed/enabled according to the selected hardware and user choice.

Never disable a service without checking dependencies and user-facing consequences. Measure boot time, idle memory, CPU wakeups and session startup on representative hardware.

## 5. Applications and utilities

Use curated bundles rather than forcing every application onto every installation.

Initial bundle candidates:
- **Core:** file manager, terminal, browser, archive manager, text editor, image viewer, calculator, settings and screenshot tool.
- **Developer:** Git, editor/IDE, selected language runtimes and toolchains.
- **Artist:** separately selectable graphics, photo, 3D, video and audio tools.
- **Gaming:** Steam and related components as opt-in packages; GPU/Vulkan support selected for detected hardware.
- **Multimedia:** media player and optional capture/streaming tools.

The exact package list must be reviewed for licensing, size, maintenance and upstream availability before inclusion.

Planned Ready OS utilities:
- Welcome Center;
- Profile Manager;
- Update Center;
- Application Center;
- System Information/Monitor;
- Security and Firewall settings;
- About and Credits.

## 6. Updates and package distribution

Use pacman/libalpm rather than inventing a package manager.

Proposed distribution pipeline:
1. maintain package recipes and source code in Git;
2. build packages in GitHub Actions;
3. run lint, reproducibility/integrity checks where feasible, and VM tests;
4. sign repository databases and packages with a dedicated offline-controlled signing key;
5. publish repository artifacts to static object storage or another suitable static host;
6. publish ISO images and release notes as GitHub Releases assets;
7. have the client check signed repository metadata and use pacman for complete system transactions.

GitHub Actions is CI/CD, not the package manager. GitHub Releases can distribute ISO images and early prototype artifacts. A dedicated package repository is preferable for routine package updates. Cloud object storage is a later deployment option, not a prerequisite for the first prototype.

Important safety rules:
- never perform partial Arch upgrades;
- never trust unsigned repository metadata;
- do not embed signing private keys in the repository or CI logs;
- use a privileged backend with a narrow interface; the GUI must not run as root;
- show transaction details and ask for confirmation;
- handle interrupted transactions and recovery carefully;
- provide update history and useful error messages.

The update client should initially be a thin, safe frontend over pacman/libalpm, not a replacement for it.

## 7. Security baseline

- Use upstream security updates.
- Enable a firewall policy with sensible defaults and explicit user controls.
- Do not enable inbound remote-access services by default.
- Keep privileged operations in a small, auditable backend.
- Verify package signatures.
- Avoid unnecessary background daemons.
- Document the threat model and recovery behavior before public releases.

## 8. Credits and licensing

The About/Credits experience must identify:
- Ready OS contributors;
- upstream projects and their contributors where required;
- third-party applications and assets;
- licenses and links to source projects.

Do not imply that Arch Linux, KDE, XFCE, Openbox or other upstream projects are developed by Ready OS. Follow each project's trademark and redistribution requirements.

## 9. Initial implementation boundary

The first prototype now targets a live desktop preview assembled from the installed upstream Archiso `baseline` profile:
- x86_64 Archiso boot infrastructure retained from Arch;
- one desktop profile (Normal/KDE) initially;
- official Arch repository packages with pacman and package-signature policy retained;
- NetworkManager and PipeWire for the live desktop;
- a temporary `readyos` live account, SDDM autologin and Ready OS Welcome page;
- an original ReadyOS icon theme;
- a reproducible profile-overlay build script and CI workflow.

The first Archiso live image was built successfully in GitHub Actions (run 18), and the project owner subsequently reported a first VM start. The current source tree adds a native GTK Live Preview app, an expanded SVG icon family, three wallpapers, a Plasma 6 clock widget and theme, XFCE session packages, and a Plymouth splash integration. The updated visual preview ISO has not yet been rebuilt and tested; those new features remain unverified.

The upstream baseline's remote-access, cloud-init and systemd-networkd/resolved startup presets are removed by the Ready OS build script before enabling NetworkManager. The temporary passwordless live account is not an installed-user template. Do not copy it to a future installed system.
