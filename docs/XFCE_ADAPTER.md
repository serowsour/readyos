# Ready OS XFCE Adapter — Oh My PC

**Status:** Initial session package integration; visual adapter and runtime test pending.

## Design

Oh My PC uses upstream XFCE components rather than a custom desktop shell. The first integration provides an XFCE session alongside the existing KDE Plasma session. SDDM remains the display manager.

The initial package selection includes the session, panel, window manager, desktop manager, settings, terminal, application finder, Thunar, thumbnail support, GVfs, power management and notifications.

## Current limitations

- No custom Ready OS XFCE panel layout has been applied yet.
- No automatic hardware-based profile switching is enabled.
- No XFCE visual screenshot or interaction test has been completed.
- The KDE Regular Plasma layout script is not reused by XFCE.
- XFCE must be selected explicitly from the SDDM session chooser; KDE remains the default.

## Next steps

1. Boot the updated image in a disposable VM.
2. Select XFCE from SDDM and verify the session, panel, file manager, terminal, notifications and network applet.
3. Build an original Ready OS XFCE panel preset using upstream XFCE panel plugins.
4. Verify switching between XFCE and Plasma does not overwrite the user's desktop configuration.
