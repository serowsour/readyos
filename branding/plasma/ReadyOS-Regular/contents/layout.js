// SPDX-License-Identifier: CC0-1.0
// Ready OS Regular layout for KDE Plasma 6.
// Two independent floating panels. Hardware controls remain upstream Plasma applets.
// The desktop clock widget is intentionally not installed: the panel clock is compact.

const requiredWidgets = [
    "org.kde.plasma.kickoff",
    "org.kde.plasma.panelspacer",
    "org.kde.plasma.systemtray",
    "org.kde.plasma.digitalclock",
    "org.kde.plasma.icontasks"
];

const missingWidgets = requiredWidgets.filter(function (name) {
    return !knownWidgetTypes.includes(name);
});

if (missingWidgets.length > 0) {
    throw new Error("Ready OS layout skipped; missing Plasma applets: " + missingWidgets.join(", "));
}

const originalPanelIds = panelIds.slice();
const createdPanels = [];

function configureReadySystemTray(systemTrayWidget) {
    const containmentId = systemTrayWidget.readConfig("SystrayContainmentId");
    if (!containmentId) {
        throw new Error("Ready OS could not find the System Tray containment.");
    }

    const trayContainment = desktopById(containmentId);
    if (!trayContainment) {
        throw new Error("Ready OS System Tray containment is unavailable.");
    }

    trayContainment.currentConfigGroup = ["General"];
    const requiredItems = [
        "org.kde.plasma.volume",
        "org.kde.plasma.networkmanagement",
        "org.kde.plasma.bluetooth",
        "org.kde.plasma.battery",
        "org.kde.plasma.notifications"
    ];
    const configured = trayContainment.readConfig("extraItems").split(",").filter(Boolean);
    requiredItems.forEach(function (item) {
        if (configured.indexOf(item) === -1) {
            configured.push(item);
        }
    });
    trayContainment.writeConfig("extraItems", configured.join(","));
    trayContainment.reloadConfig();
}

try {
    const wallpaperPath = "file:///usr/share/backgrounds/ReadyOS/quiet-fjord.svg";

    // Top information/control panel. It is an independent Plasma panel and
    // uses the opaque floating variant of the Ready OS nine-slice theme.
    const topBar = new Panel();
    createdPanels.push(topBar);
    topBar.location = "top";
    topBar.alignment = "left";
    topBar.lengthMode = "fill";
    topBar.height = 44;
    topBar.hiding = "none";
    topBar.floating = true;

    topBar.addWidget("org.kde.plasma.kickoff");
    topBar.addWidget("org.kde.plasma.panelspacer");
    const clock = topBar.addWidget("org.kde.plasma.digitalclock");
    clock.currentConfigGroup = ["Appearance"];
    clock.writeConfig("showDate", false);
    clock.writeConfig("showSeconds", false);
    clock.writeConfig("fontWeight", 500);
    clock.reloadConfig();
    topBar.addWidget("org.kde.plasma.panelspacer");
    const tray = topBar.addWidget("org.kde.plasma.systemtray");
    configureReadySystemTray(tray);

    // Bottom task dock is a separate floating panel; its task applet shows
    // application icons only, so no task titles can collide with window content.
    const dock = new Panel();
    createdPanels.push(dock);
    dock.location = "bottom";
    dock.alignment = "center";
    dock.lengthMode = "fit";
    dock.height = 66;
    dock.hiding = "none";
    dock.floating = true;

    const tasks = dock.addWidget("org.kde.plasma.icontasks");
    tasks.currentConfigGroup = ["General"];
    tasks.writeConfig("fill", false);
    tasks.writeConfig("iconSpacing", 3);
    tasks.writeConfig("maxStripes", 1);
    tasks.writeConfig("showOnlyCurrentDesktop", false);
    tasks.writeConfig("showOnlyCurrentScreen", false);
    tasks.writeConfig(
        "launchers",
        "applications:readyos-welcome.desktop,applications:readyos-calc.desktop,applications:readyos-gallery.desktop,applications:readyos-notes.desktop,applications:org.kde.dolphin.desktop,applications:org.kde.konsole.desktop,applications:systemsettings.desktop"
    );
    tasks.reloadConfig();

    desktops().forEach(function (desk) {
        desk.wallpaperPlugin = "org.kde.image";
        desk.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
        desk.writeConfig("Image", wallpaperPath);
        desk.reloadConfig();
    });

    // Remove the stock panel only after our two new panels were created.
    originalPanelIds.forEach(function (id) {
        const oldPanel = panelById(id);
        if (oldPanel) {
            oldPanel.remove();
        }
    });

    print("READYOS_REGULAR_LAYOUT_V3_APPLIED");
} catch (error) {
    createdPanels.forEach(function (panel) {
        if (panel) {
            panel.remove();
        }
    });
    throw error;
}
