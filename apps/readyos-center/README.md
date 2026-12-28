# Ready OS System Center

The first system-utility prototype is a small GTK 4 application designed to run on both KDE Plasma and XFCE.

## Entry points

- `readyos-welcome` — project introduction and current preview limitations.
- `readyos-hardware` — read-only operating-system, kernel, memory, storage and failed-unit overview.
- `readyos-optimizer` — read-only observations and conservative recommendations.

All three entry points use the shared `readyos_center.py` module.

## Safety boundary

The Optimizer is intentionally advisory in this version. It does not kill processes, disable services, edit sysctl values, change CPU governors, clear caches, remove files or invoke privileged commands. System information is gathered through fixed, read-only queries. No shell is used to execute subprocess commands.

This is an early prototype, not a finished Settings Center, update manager or installer. GTK runtime behavior must be tested in the live image and in both desktop environments.
