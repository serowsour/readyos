# Ready OS Plymouth theme

A deliberately plain black splash with the white, transparent Ready OS wordmark and a small three-dot activity indicator.

The wordmark is authored as SVG in `branding/logos/ReadyOS/readyos-logo-night.svg`. The Archiso build and PKGBUILD render that source to a PNG with `rsvg-convert`, because Plymouth's script image loader consumes raster image files. The original SVG remains available as the source of truth.

The theme keeps the Escape path to verbose boot messages. KMS/Plymouth hook order and quiet boot arguments are handled by the Archiso build script.

This is source integration only until the rebuilt image has been boot-tested in VirtualBox with both normal and verbose boot. The splash must not be described as visually verified before that test.
