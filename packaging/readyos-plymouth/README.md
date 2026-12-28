# readyos-plymouth

Arch package recipe for the original Ready OS Plymouth theme. The ISO build also integrates the `plymouth` initramfs hook and boot flags, while keeping an Escape path to verbose boot messages.

The package recipe alone does not configure initramfs hooks or kernel command-line arguments on another system; that integration is handled separately by the Ready OS Archiso build.
