# Ready OS — Architecture Decision Records

## ADR-001: Use Arch Linux as the base
**Status:** Accepted

Ready OS will use Arch Linux as its initial base, targeting x86_64. This provides a flexible rolling-release foundation and access to upstream packages. Ready OS must clearly document that Arch requires complete system upgrades and ongoing maintenance.

## ADR-002: Separate user experience from hardware profile
**Status:** Accepted

Beginner, Regular GUI and Producer describe the user's preferred workflow. Potato, Oh My PC and Normal describe the default desktop stack and resource target. Keeping these dimensions separate avoids coupling a user's skill or profession to hardware capability.

## ADR-003: Reuse upstream desktop environments
**Status:** Accepted

Initial desktop stacks:
- Potato: Openbox with the additional components needed for a usable desktop.
- Oh My PC: XFCE.
- Normal: KDE Plasma.

Ready OS will customize and integrate these environments before considering a wholly independent shell.

## ADR-004: Use pacman/libalpm for package management
**Status:** Accepted

Ready OS will not create a new package manager. The Update Center will be a user interface and orchestration layer over supported Arch package-management mechanisms.

## ADR-005: Build and publish through managed infrastructure
**Status:** Proposed

GitHub hosts source, issues, releases and CI workflows. A static package repository can be hosted on object storage or another suitable static host. Package and repository signatures are mandatory before general distribution.

## ADR-006: Do not optimize by blindly disabling services
**Status:** Accepted

Services must be classified by dependency and feature. Performance claims must be measured on defined hardware rather than based on a raw process count.

## ADR-007: Start with one tested configuration
**Status:** Accepted

The first bootable prototype will target Normal/KDE with a minimal Regular GUI preset. Other combinations are added after the base image is reproducible and tested.


## ADR-008: Adopt a FOSS-first release policy
**Status:** Accepted

The default Ready OS image and official Ready OS package repository will contain only software and assets whose exact versions, licenses, provenance and redistribution conditions have been reviewed. Copyleft licenses are allowed when their obligations are met; proprietary applications and assets are not part of the FOSS default. Firmware or other non-free hardware-compatibility exceptions, if ever offered, must be separately identified and opt-in. The repository-wide Ready OS code license remains a separate decision. See `docs/LICENSING_POLICY.md`.


## ADR-009: Build the first desktop preview from Archiso baseline
**Status:** Accepted

Ready OS will reuse the installed upstream Archiso `baseline` profile for bootloader, kernel, live-medium and pacman infrastructure, then apply a Ready OS package list and root-filesystem overlay. The first target is Normal/KDE Plasma. The Ready OS build removes baseline SSH, cloud-init and systemd-networkd/resolved startup presets and enables NetworkManager for the desktop. It keeps official Arch repositories and pacman; Ready OS is a layer over Arch, not a fork or replacement package manager.

The first deliverable is an ephemeral live desktop preview, not an installer. It must not be described as a validated beta until the ISO is built and passes the disposable-VM test plan.


## ADR-010: Keep the live preview native and desktop-specific
**Status:** Accepted

The live Ready OS introduction is a native GTK 4 application, not a local HTML page opened in a browser. The HTML welcome page may be reused later as website content, but it is not the live desktop shell. The first visual refresh targets KDE Plasma 6 and reuses upstream panel and task-manager applets, with an independent XFCE session adapter.

The KDE Regular preview uses the official Icons-Only Task Manager, a Ready OS clock plasmoid, an original color scheme, a rounded desktop theme and original wallpapers. A desktop-specific adapter must not be reused across XFCE/Openbox unless those desktop APIs explicitly support it.

## ADR-011: Use Plymouth for the live boot animation; keep boot diagnostics available
**Status:** Proposed pending boot validation

The live image may use an original script-based Plymouth theme. The build integrates the Plymouth initramfs hook after the Archiso graphics/KMS hook and adds quiet/splash arguments to the upstream GRUB UEFI and BIOS boot configuration. Escape-to-verbose behavior and a fallback path are release requirements. The installed-system bootloader choice is a separate future installer decision; the live ISO boot menu alone does not establish that.

## ADR-012: Keep Brave and AUR helpers outside the unreviewed base image
**Status:** Accepted

Firefox is removed from the live package selection. Brave is the intended browser, but its Arch packaging route currently uses community AUR packaging rather than an official Arch repository package. AUR helpers such as yay do not make AUR PKGBUILDs official or automatically trusted. Brave and yay may be offered later as an explicit optional component after the exact PKGBUILD, upstream source, checksum/signature path, license notices and update lifecycle are reviewed. The base live image must not silently install unreviewed AUR scripts or proprietary binaries.
