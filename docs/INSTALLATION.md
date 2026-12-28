# Ready OS — Installation Status

**There is no supported Ready OS installer yet.**

The current project produces experimental Archiso live media for testing in disposable virtual machines. It must not be presented as an installable distribution.

## What is available

- Archiso live boot environment;
- temporary live user for the preview;
- KDE Plasma as the default desktop;
- initial XFCE session packages for the Oh My PC option;
- early Ready OS system utility prototypes.

## What is not available

- a Ready OS installation wizard;
- tested partitioning or formatting flows;
- installed-user account creation and privilege policy;
- supported encryption setup;
- installed-system bootloader configuration;
- installation recovery or rollback.

## Before an installer can be offered

The live image must pass repeatable VM tests. The installer design must then be reviewed separately, with destructive storage operations tested only against disposable virtual disks. No guide should ask testers to use a real disk until those release gates are complete.
