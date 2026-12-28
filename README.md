# Ready OS

**Ready OS** is a planned Arch Linux-based distribution focused on adaptable desktop experiences, sensible resource usage, useful preinstalled software, and maintainable updates.

> Project status: **architecture and early prototyping**. Ready OS is not yet a usable distribution. Do not install it on production hardware.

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
- `profiles/` — planned hardware and experience profile definitions.
- `packaging/readyos-icons/` — initial Arch PKGBUILD recipe for the icon theme; a binary package has not yet been built.
- `installer/` — planned installer configuration and implementation.
- `branding/icons/ReadyOS/` — initial set of 16 original SVG app icons and freedesktop theme metadata; not yet integrated into a desktop image.
- `docs/LICENSING_POLICY.md` — FOSS-first package, asset and trademark review policy.
- `apps/` — planned Ready OS applications and utilities.
- `.github/workflows/` — planned CI and release automation.

Some planned directories and applications do not exist yet. The initial icon theme is the first implemented visual asset set; the full desktop experience is still not implemented.

## Development principles

- Prefer upstream Arch packages and established components over maintaining forks.
- Never disable essential services just to advertise a lower process count.
- Never perform partial Arch system upgrades.
- Verify package signatures and use least-privilege service boundaries.
- Keep hardware detection advisory: users can override recommendations.
- Test changes in a VM and document known limitations.

## Status

The repository now includes an initial 16-icon ReadyOS SVG theme, an Arch PKGBUILD recipe (not yet built), and a draft FOSS-first licensing policy. A PKGBUILD recipe exists, but no binary package has been built and the icons have not yet been visually tested in KDE/XFCE/Openbox. No installer, custom desktop shell, signed package repository, or update client is implemented yet.
