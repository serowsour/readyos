# Ready OS Plymouth theme

A small script-based Plymouth theme: graphite background, original typographic R, wordmark and a soft animated dot indicator.

The initramfs build uses the Plymouth hook after the Archiso graphics/KMS hook. The kernel command line requests `quiet splash`; pressing Escape during the splash switches to verbose boot messages.

This is source integration only until the rebuilt image has been boot-tested in VirtualBox with both normal and verbose boot.
