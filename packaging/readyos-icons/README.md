# readyos-icons package

This is the initial Arch `PKGBUILD` recipe for the ReadyOS application icon theme.

## Build

Run `makepkg -f` from this directory in a complete Ready OS repository checkout. The recipe reads the theme metadata and SVG assets from `../../branding/icons/ReadyOS/` and installs them under `/usr/share/icons/ReadyOS/`.

The package is architecture-independent (`any`). Its artwork is CC0-1.0; the PKGBUILD source file is marked 0BSD. The `licenses` package is a runtime dependency so the system has the canonical license text available.

## Status

The recipe passes `bash -n` syntax validation. It has **not** been built with `makepkg`, because `makepkg` is not installed in the current development environment. Do not treat this as a published binary package.
