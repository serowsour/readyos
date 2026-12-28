// SPDX-License-Identifier: CC0-1.0
// Ready OS Regular preview layout for KDE Plasma 6.
// Uses upstream KDE widgets plus the original Ready OS clock plasmoid.
// The dock uses Icons-Only Task Manager so window names never appear under icons.

const requiredWidgets = [
    "org.kde.plasma.kickoff",
    "org.kde.plasma.systemtray",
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
    // Top bar: a compact floating launcher/tray surface. The desktop clock
    // sits separately in the upper centre, so there is no duplicate clock.
    const topBar = new Panel();
    createdPanels.push(topBar);
    topBar.location = "top";
    topBar.alignment = "center";
    topBar.lengthMode = "fit";
    topBar.height = 40;
    topBar.hiding = "none";
    try {
        topBar.floating = true;
        topBar.opacity = "adaptive";
    } catch (panelStyleError) {
        print("Ready OS: floating top-panel styling is unavailable on this Plasma version: " + panelStyleError);
    }
    topBar.addWidget("org.kde.plasma.kickoff");
    topBar.addWidget("org.kde.plasma.systemtray");
    topBar.addWidget("org.kde.plasma.digitalclock");

    // Bottom dock: official KDE Icons-Only Task Manager, with no text labels.
    const dock = new Panel();
    createdPanels.push(dock);
    dock.location = "bottom";
    dock.alignment = "center";
    dock.lengthMode = "fit";
    dock.height = 56;
    dock.hiding = "none";
    try {
        dock.floating = true;
        dock.opacity = "adaptive";
    } catch (panelStyleError) {
        print("Ready OS: floating dock styling is unavailable on this Plasma version: " + panelStyleError);
    }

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

    // A compact, background-free clock sits just below the top panel.
    // Update existing instances too: the old preview used a 640 x 188 card.
    desktops().forEach(function (desk) {
        desk.wallpaperPlugin = "org.kde.image";
        desk.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
        desk.writeConfig("Image", wallpaperPath);
        desk.reloadConfig();

        const screen = screenGeometry(desk.screen);
        const width = 268;
        const height = 76;
        const x = Math.round(screen.x + (screen.width - width) / 2);
        const y = Math.round(screen.y + 50);
        const clocks = desk.widgets("org.readyos.clock");

        if (clocks.length === 0) {
            const clock = desk.addWidget("org.readyos.clock", x, y, width, height);
            createdDesktopWidgets.push(clock);
        } else {
            clocks[0].geometry = new QRectF(x, y, width, height);
            for (let index = 1; index < clocks.length; index += 1) {
                clocks[index].remove();
            }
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
