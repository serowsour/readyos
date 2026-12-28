# Ready Settings — Rust prototype

**Status:** UI prototype only. Not a complete settings application and not part of an ISO yet.

This is the first small Ready OS-owned Rust/GTK 4 desktop application. It establishes:
- a reusable Ready OS visual direction;
- a normal, unprivileged graphical process;
- a safe launch of KDE System Settings without a shell or privilege escalation;
- a clear boundary between Ready OS-specific preferences and KDE-owned system configuration.

## Build prerequisites

- Rust stable and Cargo;
- GTK 4 development libraries;
- a graphical session with a D-Bus user bus.

From this directory:

```sh
cargo check
cargo run
```

## Current limitations

- Navigation entries are visual placeholders; only the KDE System Settings launch button is functional.
- Privacy monitoring, camera/microphone state, touch feedback, input recovery, profile changes and system-wide settings have not been implemented.
- No privileged operation is performed.
- Runtime testing on Plasma Wayland, X11, high-DPI screens and touch devices is still required.

The GTK 4 Rust bindings are used under their own MIT licence. GTK and every transitive dependency keep their respective upstream licences. The final package must ship the required notices.
