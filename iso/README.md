# ISO build strategy

The first Ready OS image is a **live/rescue foundation**, not the finished desktop distribution.

To avoid maintaining copied bootloader and live-system configuration prematurely, the build script starts from the installed upstream Archiso `releng` profile and adds the packages listed in `packages.x86_64`. It then applies Ready OS image metadata.

This means the upstream Archiso profile remains the source of truth for live boot mechanics while Ready OS gradually adds its own configuration.

## Build requirements

- An x86_64 Arch Linux build environment.
- The `archiso` package installed.
- Network access to the configured Arch mirrors.
- Sufficient free disk space for downloaded packages, the work directory and ISO output.
- A Linux filesystem for the build directory (avoid building in a Windows/NTFS shared folder).

## Build

From the repository root:

```bash
bash scripts/check-profile.sh
sudo bash scripts/build-iso.sh
```

The generated ISO is placed in `.build/out/`. Temporary build files are stored in `.build/work/`.

To use a different installed releng profile:

```bash
sudo ARCHISO_RELENG=/path/to/releng ./scripts/build-iso.sh
```

The script deletes only its generated `.build/profile` directory before recreating it. It does not erase the work directory or output directory.

## Current limitations

- The image uses the upstream Archiso live environment.
- No Ready OS desktop session or installer is included yet.
- The package additions are command-line and hardware/storage utilities only.
- No custom package repository or signing keys are configured.
- The ISO has not yet been built or boot-tested; treat it as an experimental development artifact.
