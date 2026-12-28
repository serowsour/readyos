# Ready OS — First-party applications and interaction design

**Status:** Product architecture draft, 2026-12-28. This is a specification, not a claim that the applications already exist.

## 1. Product and ownership model

Ready OS will use upstream projects for mature system foundations and build a small, distinctive set of first-party applications for the parts of the experience that define the product.

“Proprietary” and “private source” are separate choices:
- A Ready OS application may be first-party software under a proprietary licence while still being developed in a public repository.
- A genuinely confidential source tree must live in a private repository or private workspace. The current `serowsour/readyos` GitHub repository is public. Do not put source that the owner expects to keep secret in this repository until the repository/licensing decision has been made.
- A proprietary application may still use open-source GTK, Rust crates and system libraries, provided every dependency licence and its obligations are respected. Do not relicense upstream components as Ready OS code.

New first-party desktop applications should be written in **stable Rust** by default. Keep the existing Python GTK Live Preview prototype until a Rust replacement has feature parity, automated tests and a successful runtime test; do not rewrite working code merely for a language badge.

## 2. UI technology

Candidate implementation stack:
- Rust stable + Cargo workspace for first-party applications and shared libraries.
- GTK 4 through the safe `gtk4-rs` Rust bindings for compact first-party apps.
- GTK CSS and a shared Ready OS design-token layer for color, spacing, typography, radii, focus states and motion.
- GTK gesture/event controllers for pointer and touch input.
- D-Bus/portals and narrow system interfaces for integration; do not run the graphical application as root.
- polkit for operations that genuinely need elevated privileges.

The GTK 4 Rust bindings are documented as safe Rust bindings. GTK's `GestureClick` reports both pointer clicks and touch presses/releases, so touch feedback can be implemented in the same widget system rather than by adding a second input stack. The actual UI must be tested under Plasma Wayland, X11 where supported, XFCE and touch hardware before it is considered complete.

The Ready OS applications should look coherent with KDE Breeze without impersonating KDE applications. Use a shared palette and component language, not an incompatible custom widget toolkit in every app. Reduced-motion and high-contrast settings must be respected.

## 3. First-party application family

The following names are the planned Ready OS first-party system application family. The installed-system Ready OS application bundle is intended to include this family by default. Implementation and publication are staged: an app is included only after its code, package, tests, licenses and runtime behavior pass their release gates. The live ISO remains lean and is not required to embed every app binary.

| Working name | Responsibility | First milestone |
|---|---|---|
| Ready Settings | Ready OS-specific preferences, profiles, theme, input and privacy entry points; open native KDE System Settings for KDE-owned settings | navigation shell and links |
| Ready Capture | simple screenshots, region capture, annotation only if it stays small | capture and save |
| Ready Gallery | simple image viewer, zoom, rotate and folders | viewer |
| Ready Calc | lightweight calculator | basic and scientific modes |
| Ready Notes | plain-text notes with safe autosave and export | local notes |
| Ready Clock | clock, alarms and timers | clock/timer |
| Ready Recorder | microphone recording with visible recording state and destination | record/stop/save |
| Ready Touch | touch settings and subtle touch/click feedback for Ready OS UI surfaces | feedback prototype |
| Ready Input Recovery | keyboard-first recovery screen to restore pointer/touchpad settings | discovery and safe reset |
| Ready Layout Studio | simple, reversible desktop layout editor | KDE Plasma adapter first |
| Ready Credits | upstream projects, contributors, licences and notices | provenance viewer |
| Ready Help | FAQ and help entry points; content marked **Available soon** until reviewed articles exist | placeholder only |
| Ready Chess | small offline chess game | rules and local play |
| Ready Cards | solitaire and a small set of offline card games | first card game |
| Infinite Stories | future original narrative game | **Coming soon** placeholder |

Dolphin remains the selected default file manager and Konsole remains the selected default terminal. VLC remains the default video player. LibreOffice is part of the full installed desktop selection. Spectacle/Gwenview may stay available as fallback tools while Ready Capture/Ready Gallery are still prototypes; do not remove a working upstream tool before the first-party replacement passes its test plan.

## 4. Touch, pointer and accessibility

- Reuse Linux input, libinput, KDE/KWin and GTK input handling. Ready OS must not ship a replacement mouse/touchscreen driver.
- Add a restrained “blob” or ripple response to Ready OS controls. It should confirm touch without hiding the control, lagging behind the finger or triggering duplicate actions.
- Use touch-sized hit targets, keyboard navigation, visible focus, screen-reader labels, scaling and reduced-motion behavior.
- Offer Plasma's virtual keyboard where supported and expose it in Ready Settings. The upstream `plasma-keyboard` package is a candidate; test SDDM, Plasma Wayland and application text fields separately.
- A keyboard-only **Input Recovery** shortcut should open a recovery panel and provide a safe way to restore pointer/touchpad settings. Do not globally disable/re-enable hardware through an untested privileged script.
- Keep a keyboard navigation path available when a pointer is accidentally disabled. Test the shortcut on supported desktop sessions before advertising it.

## 5. Camera and microphone privacy

Ready OS should display a persistent, understandable privacy state when microphone or camera use is detected:
- show which device is active where the platform can reliably identify it;
- provide a one-action route to the relevant privacy/settings controls;
- make recording state unmistakable in Ready Recorder;
- use desktop notifications for transitions into active use where reliable;
- expose a hardware privacy switch/shutter or hardware indicator in help material when the device provides one.

The indicator is a notification and user-awareness layer, not a guarantee against a compromised kernel, privileged malware or firmware-level access. Do not claim that a software overlay makes camera access impossible. Use PipeWire/desktop portal information where available and show “status unavailable” rather than guessing.

## 6. Desktop and settings integration

Ready Settings owns Ready OS preferences only. It must not pretend to replace KDE's own settings modules. On KDE it should deep-link to System Settings for display, input devices, network, Bluetooth, audio, users and other upstream-managed controls.

**KDE Plasma 6 / Normal is the only supported desktop in the current beta.** XFCE / Oh My PC and Openbox / Potato are deferred and must not be added to the beta ISO, package set or installer. GNOME and LXQt remain future proposals. Each additional desktop needs its own adapter and full validation matrix; do not reuse KDE layout scripts on another desktop.

## 7. App Center, application trust and payment/licensing labels

The App Center must distinguish:
1. **Arch official** — package from a configured official Arch repository, with the package signature verified by pacman.
2. **Ready OS official** — package from the separately signed Ready OS repository.
3. **Flatpak / verified publisher** — publisher and remote shown explicitly, with verification criteria explained.
4. **Community / AUR** — community build recipe; never label it as official or verified merely because an AUR helper can install it.
5. **Proprietary add-on** — explicit non-free label and upstream licence/source information.

Use pacman/libalpm for official Arch package transactions. Do not build a store around an assumed Arch PackageKit backend without validating its support: Arch documentation cautions against PackageKit for managing Arch system updates. Privileged work must use a reviewed authorization mechanism such as polkit; never capture a password in Ready OS settings, paste it into a terminal process, or log it.

“Verified” must be a defined status based on the source, signature, publisher and update path, not a decorative badge.

## 8. Security baseline

- Integrate KDE's `plasma-firewall` control panel with a maintained backend, evaluating firewalld first. Validate default incoming policy, DNS, DHCP, VPN, Bluetooth and local network discovery before enabling it by default.
- Keep package signature verification and full-system update discipline.
- Offer ClamAV for on-demand file/archive scanning only after resource and false-positive testing. ClamAV describes itself as a scanning toolkit, not a complete endpoint-security suite. On-access prevention can affect performance on commonly accessed directories.
- Do not bundle the discontinued ESET NOD32 Linux Desktop product. ESET lists that home product as End of Life and says desktop updates stopped in August 2022. A business endpoint product is a separate licensing/deployment discussion, not a drop-in consumer desktop antivirus.
- Do not advertise malware protection as complete. The security UI must describe exact coverage and limitations.

## 9. Installed applications and image-size policy

Target installed size: **10–15 GB** is a design target, not a promise. Measure the actual root filesystem after installation, excluding user data and package cache, and publish the exact measurement and test profile.

The live ISO has a separate target: aim for approximately **2 GB**, but do not sacrifice boot reliability or remove required accessibility/network/storage functionality to hit a headline number.

Keep the ISO lean and let the installer download larger applications after installation:
- Full installed desktop: LibreOffice, Wine, Rust toolchain and the chosen media utilities.
- Wine is a compatibility layer for running some Windows applications, not a guarantee that every Windows app or game works.
- Steam, Discord and Minecraft are optional catalogue recommendations with clear proprietary/licensing and account requirements; they are not silently included in the FOSS base.
- The owner requested Rust to be installed by default. Include the official Arch Rust toolchain package in the installed-system package set, then measure installed size.
- Avoid putting LibreOffice and Wine in the live ISO merely to make the ISO appear feature-rich. Current Arch package records list LibreOffice Fresh at about 424.5 MB installed, its Italian language pack at about 36.3 MB, Wine at about 592.9 MB and Rust at about 409.9 MB. Together these main packages are roughly 1.46 GB installed before considering the rest of the system; package versions and dependency totals change.

## 10. Art and games

- Ready OS application icons should be original vector artwork (SVG) with transparent backgrounds, consistent optical weight, light/dark variants where useful and exact application naming.
- A generated icon sheet is a visual direction reference only; production icons must be separated into individual assets and pass alpha/transparency, SVG validation, theme lookup and accessibility contrast checks.
- Ready Chess and Ready Cards should be original, offline-first games. Infinite Stories remains a clearly marked coming-soon tile until it has original art, content and a reviewed design.
- All wallpaper, illustrations, sound and game art must be original or have a recorded redistribution licence.

## 11. Credits and help

Ready Credits must be generated from the exact shipped package and asset manifest. Each record should contain project name, version, upstream URL, licence identifier, copyright/attribution and what Ready OS uses it for. Distinguish:
- upstream system and desktop projects;
- third-party applications;
- libraries and runtime dependencies;
- Ready OS first-party code and artwork;
- trademarks and brand assets.

The Help entry can exist now as a shell, but FAQ articles remain **Available soon** until they are written and reviewed. Do not invent answers or link users to an unfinished website.

## 12. Delivery sequence

1. Branding, credits metadata and icon specification.
2. Rust workspace skeleton and one tiny GTK 4 application prototype.
3. Reusable UI tokens/components and touch interaction demo.
4. Ready Settings navigation and privacy/input recovery prototypes.
5. Capture/Gallery/Calc/Notes/Clock/Recorder one at a time.
6. Credits and Help shells.
7. Chess and Cards.
8. GNOME and LXQt adapters.
9. App Center trust model and proprietary add-on channel.
10. Package-size, startup-RSS, touch, accessibility, licensing and VM acceptance tests.

Do not remove upstream fallbacks until replacements pass.


## Phase 6 implementation status — 2026-12-28

This section records source-code work currently present in the phase5-installer-recovery branch. It does not imply that these apps are packaged, installed by default, signed, included in a published ISO, or ready for general use.

### Initial Rust/GTK 4 app implementations

| App | Current source status | Remaining release gate |
| --- | --- | --- |
| Ready Settings | Navigation and delegated KDE settings links have an initial Rust/GTK 4 implementation. | Compile/test the latest UI, verify the installed logo asset and visually test the window at multiple sizes. |
| Ready Calc | Initial Rust/GTK 4 calculator with a dedicated arithmetic parser and unit tests. | Verify CI, add keyboard input/accessibility polish, package and run on Plasma. |
| Ready Gallery | Initial Rust/GTK 4 image viewer using the native file chooser and GTK image display. | Verify CI, test supported image formats, very large images and file errors, then package. |
| Ready Notes | Initial Rust/GTK 4 text/Markdown editor with explicit Open and Save As actions and a 5 MiB read limit. | Verify CI, add dirty-document protection and keyboard shortcuts, then package. |
| Ready Clock | Initial Rust/GTK 4 local clock and stopwatch. | Verify CI, add a countdown timer and accessibility testing, then package. |
| Ready Update Agent | Initial Rust/StatusNotifierItem user-session update discovery service. | Verify CI and DBus behavior, create a reproducible package, install its user unit, and validate on a Plasma session. |

### Still planned or not functionally implemented

Ready Capture, Ready Recorder, Ready Touch, Ready Input Recovery, Ready Layout Studio, Ready Credits, Ready Help, Ready Chess, Ready Cards and Infinite Stories are not complete functional implementations in this branch. Their existing icons or roadmap entries must not be presented as proof that the applications are implemented. Infinite Stories remains a coming-soon item until original content exists.

### Integration boundary

The new Rust app sources are not yet installed by the live ISO or the installed-system package transaction. The first-party Ready app repository and signed package publication workflow must be completed before these apps are treated as predefined installed system applications. Upstream Dolphin, Konsole, Spectacle, Gwenview and VLC remain available as the dependable desktop tools until Ready OS replacements reach tested feature parity.

The Update Agent currently discovers Arch package updates using pacman-contrib. It does not yet consume a signed Ready OS major/minor release feed, and it does not install updates automatically. The tray's manual fallback opens an explicit full system upgrade in Konsole; Ready CLI and the graphical Update Center are still planned.
