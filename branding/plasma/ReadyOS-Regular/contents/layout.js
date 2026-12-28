// SPDX-License-Identifier: CC0-1.0
// Ready OS Regular layout for KDE Plasma 6.
// One full-width floating top panel; one dock that dodges windows.

const requiredWidgets = [
    "org.kde.plasma.kickoff",
    "org.kde.plasma.panelspacer",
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
const wallpaperPath = "file:///usr/share/backgrounds/ReadyOS/quiet-fjord.svg";

function addExpandingSpacer(panel) {
    const spacer = panel.addWidget("org.kde.plasma.panelspacer");
    spacer.currentConfigGroup = ["Configuration", "General"];
    spacer.writeConfig("expanding", true);
    spacer.reloadConfig();
    return spacer;
}

try {
    // All top controls live in one full-width surface. In its idle state it
    // floats; Plasma's adaptive mode makes it solid and flush when a window
    // touches the top edge.
    const topBar = new Panel();
    createdPanels.push(topBar);
    topBar.location = "top";
    topBar.alignment = "center";
    topBar.lengthMode = "fill";
    topBar.height = 40;
    topBar.hiding = "none";
    topBar.floating = true;
    topBar.opacity = "adaptive";

    const launcher = topBar.addWidget("org.kde.plasma.kickoff");
    launcher.currentConfigGroup = ["General"];
    launcher.writeConfig("icon", "readyos-r");
    launcher.reloadConfig();

    // Two native expanding spacers keep the clock in the middle of the bar.
    addExpandingSpacer(topBar);
    topBar.addWidget("org.readyos.clock");
    addExpandingSpacer(topBar);

    topBar.addWidget("org.kde.plasma.systemtray");

    // Bottom dock: official KDE Icons-Only Task Manager, with no text labels.
    const dock = new Panel();
    createdPanels.push(dock);
    dock.location = "bottom";
    dock.alignment = "center";
    dock.lengthMode = "fit";
    dock.height = 56;
    dock.hiding = "dodgewindows";
    dock.floating = true;
    dock.opacity = "adaptive";

    const tasks = dock.addWidget("org.kde.plasma.icontasks");
    tasks.currentConfigGroup = ["General"];
    tasks.writeConfig("fill", false);
    tasks.writeConfig("iconSpacing", 2);
    tasks.writeConfig("maxStripes", 1);
    tasks.writeConfig("showOnlyCurrentDesktop", false);
    tasks.writeConfig("showOnlyCurrentScreen", false);
    tasks.writeConfig(
        "launchers",
        "applications:org.kde.dolphin.desktop,applications:org.kde.konsole.desktop,applications:systemsettings.desktop,applications:org.kde.plasma-systemmonitor.desktop"
    );
    tasks.reloadConfig();

    // Apply the wallpaper and remove legacy desktop clocks. The only visible
    // Ready OS clock is now the one inside the unified top panel.
    desktops().forEach(function (desk) {
        desk.wallpaperPlugin = "org.kde.image";
        desk.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
        desk.writeConfig("Image", wallpaperPath);
        desk.reloadConfig();

        desk.widgets("org.readyos.clock").forEach(function (clock) {
            clock.remove();
        });
    });

    // Remove the stock Plasma panel only after the Ready OS panels exist.
    originalPanelIds.forEach(function (id) {
        const oldPanel = panelById(id);
        if (oldPanel) {
            oldPanel.remove();
        }
    });

    print("READYOS_REGULAR_LAYOUT_V3_APPLIED");
} catch (error) {
    // Roll back our panels if the new layout cannot be completed.
    createdPanels.forEach(function (panel) {
        if (panel) {
            panel.remove();
        }
    });
    throw error;
}
