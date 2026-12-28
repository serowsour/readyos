// SPDX-License-Identifier: CC0-1.0
// Ready OS Regular preview layout for KDE Plasma 6.
// Uses upstream KDE widgets plus the original Ready OS clock plasmoid.
// The dock uses Icons-Only Task Manager so window names never appear under icons.

const requiredWidgets = [
    "org.kde.plasma.kickoff",
    "org.kde.plasma.panelspacer",
    "org.kde.plasma.systemtray",
    "org.kde.plasma.digitalclock",
    "org.kde.plasma.icontasks",
    "org.readyos.clock"
];

const missingWidgets = requiredWidgets.filter(function (name) {
    return !knownWidgetTypes.includes(name);
});

if (missingWidgets.length > 0) {
    throw new Error("Ready OS layout skipped; missing Plasma applets: " + missingWidgets.join(", "));
}

const originalPanelIds = panelIds.slice();
const createdPanels = [];
const createdDesktopWidgets = [];
const wallpaperPath = "file:///usr/share/backgrounds/ReadyOS/quiet-fjord.svg";

try {
    // Top bar: application menu, flexible space, system tray and a compact clock.
    const topBar = new Panel();
    createdPanels.push(topBar);
    topBar.location = "top";
    topBar.alignment = "left";
    topBar.lengthMode = "fill";
    topBar.height = 42;
    topBar.hiding = "none";
    topBar.addWidget("org.kde.plasma.kickoff");
    topBar.addWidget("org.kde.plasma.panelspacer");
    topBar.addWidget("org.kde.plasma.systemtray");
    topBar.addWidget("org.kde.plasma.digitalclock");

    // Bottom dock: official KDE Icons-Only Task Manager, with no text labels.
    const dock = new Panel();
    createdPanels.push(dock);
    dock.location = "bottom";
    dock.alignment = "center";
    dock.lengthMode = "fit";
    dock.height = 62;
    dock.hiding = "none";

    const tasks = dock.addWidget("org.kde.plasma.icontasks");
    tasks.currentConfigGroup = ["General"];
    tasks.writeConfig("fill", false);
    tasks.writeConfig("iconSpacing", 2);
    tasks.writeConfig("maxStripes", 1);
    tasks.writeConfig("showOnlyCurrentDesktop", false);
    tasks.writeConfig("showOnlyCurrentScreen", false);
    tasks.writeConfig(
        "launchers",
        "applications:readyos-welcome.desktop,applications:org.kde.dolphin.desktop,applications:org.kde.konsole.desktop,applications:systemsettings.desktop,applications:org.kde.plasma-systemmonitor.desktop"
    );
    tasks.reloadConfig();

    // Put the large localized clock near the upper third, centered per monitor.
    // The positions are based on the real screen geometry rather than fixed coordinates.
    desktops().forEach(function (desk) {
        desk.wallpaperPlugin = "org.kde.image";
        desk.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
        desk.writeConfig("Image", wallpaperPath);
        desk.reloadConfig();

        if (desk.widgets("org.readyos.clock").length === 0) {
            const screen = screenGeometry(desk.screen);
            const width = Math.min(640, Math.round(screen.width * 0.62));
            const height = 188;
            const x = Math.round(screen.x + (screen.width - width) / 2);
            const y = Math.round(screen.y + screen.height * 0.18);
            const clock = desk.addWidget("org.readyos.clock", x, y, width, height);
            createdDesktopWidgets.push(clock);
        }
    });

    // Remove the stock Plasma panel only after both Ready OS panels and desktop
    // widgets have been created successfully.
    originalPanelIds.forEach(function (id) {
        const oldPanel = panelById(id);
        if (oldPanel) {
            oldPanel.remove();
        }
    });

    print("READYOS_REGULAR_LAYOUT_V2_APPLIED");
} catch (error) {
    // Roll back our new widgets and panels; never leave a half-built shell.
    createdDesktopWidgets.forEach(function (widget) {
        if (widget) {
            widget.remove();
        }
    });
    createdPanels.forEach(function (panel) {
        if (panel) {
            panel.remove();
        }
    });
    throw error;
}
