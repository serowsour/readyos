# Ready OS

**Ready OS** is an experimental Arch Linux-based distribution focused on adaptable desktop experiences, sensible resource usage, useful preinstalled software, and maintainable updates.

 Project status: **experimental Archiso live preview**. CI has built the image and the owner has reported a first VM start; complete desktop, hardware, installer and recovery validation remain pending. It is not yet an installable distribution.

## Project goals

- Offer distinct user experiences: **Beginner**, **Regular GUI**, **Producer**, **Gamer**, and **Streamer**.
- Adapt the desktop stack to hardware capability: **Potato** (Openbox), **Oh My PC** (XFCE), and **Normal** (KDE Plasma).
- Keep background services intentional and avoid unnecessary autostart processes.
- Provide a polished, consistent visual identity, including original icons and themes.
- Keep the default software set FOSS-first; every shipped package and asset must pass a documented license review.
- Ship curated application bundles and useful system utilities.
- Build a signed package repository and a safe update workflow.
- Test installation images in virtual machines before recommending real hardware.

## Core design

Ready OS separates three decisions:

1. **User experience** — how the user wants the computer to feel and what they do with it.
2. **Hardware profile** — which desktop stack and effects are appropriate for the machine.
3. **Software selection** — which application bundles and optional components are installed.

These choices are related, but they are not the same setting.

## Repository map

- `docs/ARCHITECTURE.md` — system architecture and design constraints.
- `docs/ROADMAP.md` — staged development plan.
- `docs/DECISIONS.md` — important technical decisions and their rationale.
- `profiles/` — hardware, experience and visual-layout catalog.
- `iso/` — Archiso baseline overlay, KDE package selection and live Welcome page.
- `docs/BETA_TESTING.md` — required VM verification checklist.
- `docs/GETTING_STARTED.md` — how to test the live preview.
- `docs/INSTALLATION.md` — current installer limitations and release gates.
- `docs/SYSTEM_APPS.md` — first system-utility prototypes.
- `docs/XFCE_ADAPTER.md` — Oh My PC/XFCE integration status.
- `packaging/readyos-icons/` — initial Arch PKGBUILD recipe for the icon theme; a binary package has not yet been built.
- `installer/` — planned installer configuration and implementation.
- `branding/icons/ReadyOS/` — 16 original SVG app icons and freedesktop theme metadata, included by the live image build.
- `branding/plasma/ReadyOS-Regular/` — initial two-panel Plasma layout template built from upstream KDE widgets; visual test pending.
- `docs/LICENSING_POLICY.md` — FOSS-first package, asset and trademark review policy.
- `apps/readyos-center/` — initial GTK 4 system-utility source (Welcome, Hardware/Diagnostics and read-only Optimizer).
- `.github/workflows/` — CI checks and manual Arch-container live ISO build workflow.

The live preview layers official Arch packages and Ready OS configuration over upstream Archiso `baseline`. The first GTK 4 utilities and XFCE session packages are now included in the source/build configuration; graphical runtime verification is pending. The installer, custom two-panel shell and full desktop suite are not implemented.

## Development principles

- Prefer upstream Arch packages and established components over maintaining forks.
- Never disable essential services just to advertise a lower process count.
- Never perform partial Arch system upgrades.
- Verify package signatures and use least-privilege service boundaries.
- Keep hardware detection advisory: users can override recommendations.
- Test changes in a VM and document known limitations.

## Status

The repository contains an Archiso KDE live-preview build scaffold, a 16-icon ReadyOS SVG theme, an icon PKGBUILD recipe, GTK 4 system utility prototypes, XFCE session packages, a FOSS-first licensing policy, VM test documentation and GitHub Actions workflows. The live ISO build has succeeded in CI and the owner has reported a first VM start; full runtime verification is pending. There is no Ready OS installer, signed Ready OS repository or Update Center yet.
