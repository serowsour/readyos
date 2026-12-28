# Ready OS — System Applications

**Status:** Initial source prototype committed; graphical runtime validation pending.

## First utilities

| Application | Purpose | Current scope |
|---|---|---|
| Ready OS Welcome | Introduce the project and explain the preview | GTK 4 welcome page |
| Ready OS Hardware & Diagnostics | Show basic system information | Read-only OS, kernel, architecture, processor, memory, storage and failed-unit report |
| Ready OS Optimizer | Help users understand current resource conditions | Read-only load, memory and storage observations with conservative recommendations |

The applications share one GTK 4 module so the same code can run under KDE Plasma and XFCE.

## Optimizer safety boundary

The first version is deliberately advisory. It does not terminate processes, disable system services, edit kernel parameters, alter CPU power settings, clear caches or delete files. System queries run without a shell and without elevated privileges.

Any future action that changes the system must explain the change, require explicit confirmation, use a narrow privileged helper only when necessary, and provide a recovery path where possible.

No performance improvement is claimed without repeatable measurements on defined hardware.

## Not implemented yet

- Persistent Settings Center.
- App Center / package installation.
- Update Center and signed Ready OS repository.
- Installer and disk management.
- Automatic performance tuning.
- Full hardware recommendation engine.
- Gamer / Streamer runtime integrations.

The source and launcher entries do not prove GUI runtime behavior. Test in disposable VMs under both Plasma and XFCE.
