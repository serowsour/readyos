# readyos-plymouth

Arch package recipe for the original Ready OS Plymouth theme. The startup screen uses the white night wordmark on a near-black background. The original source is the transparent SVG in `branding/logos/ReadyOS/readyos-logo-night.svg`; package/build assembly renders it to PNG with `rsvg-convert`, which is the raster format used by the Plymouth script image loader.

The ISO build also integrates the `plymouth` initramfs hook and boot flags, while keeping an Escape path to verbose boot messages.

The package recipe alone does not configure initramfs hooks or kernel command-line arguments on another system; that integration is handled separately by the Ready OS Archiso build. Graphical boot behaviour still needs a disposable VM test.
