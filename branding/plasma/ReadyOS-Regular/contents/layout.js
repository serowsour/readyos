// SPDX-License-Identifier: CC0-1.0
// Ready OS Regular preview layout for KDE Plasma 6.
// All widgets are upstream KDE Plasma applets.
// This scripting API configures panel geometry and widgets; translucent glass styling
// will be supplied by a separate Plasma Style package, not by unsupported panel fields.
const requiredWidgets = [
    "org.kde.plasma.kickoff",
    "org.kde.plasma.panelspacer",
    "org.kde.plasma.systemtray",
    "org.kde.plasma.digitalclock",
    "org.kde.plasma.taskmanager"
];

const missingWidgets = requiredWidgets.filter(function (name) {
    return !knownWidgetTypes.includes(name);
});

if (missingWidgets.length > 0) {
    throw new Error("Ready OS layout skipped; missing Plasma applets: " + missingWidgets.join(", "));
}

const originalPanelIds = panelIds.slice();
const createdPanels = [];

try {
    // Top bar: app launcher on the left, status tray and clock on the right.
    const topBar = new Panel();
    createdPanels.push(topBar);
    topBar.location = "top";
    topBar.alignment = "left";
    topBar.lengthMode = "fill";
    topBar.height = 38;
    topBar.hiding = "none";
    topBar.addWidget("org.kde.plasma.kickoff");
    topBar.addWidget("org.kde.plasma.panelspacer");
    topBar.addWidget("org.kde.plasma.systemtray");
    topBar.addWidget("org.kde.plasma.digitalclock");

    // Bottom dock: a centered task manager using Plasma's native applet.
    const dock = new Panel();
    createdPanels.push(dock);
    dock.location = "bottom";
    dock.alignment = "center";
    dock.lengthMode = "fit";
    dock.height = 62;
    dock.hiding = "none";
    dock.addWidget("org.kde.plasma.taskmanager");

    // Remove the stock Plasma panel only after both Ready OS panels exist.
    originalPanelIds.forEach(function (id) {
        const oldPanel = panelById(id);
        if (oldPanel) {
            oldPanel.remove();
        }
    });

    print("READYOS_REGULAR_LAYOUT_APPLIED");
} catch (error) {
    // Roll back newly created panels and leave the original Plasma panel intact.
    createdPanels.forEach(function (panel) {
        if (panel) {
            panel.remove();
        }
    });
    throw error;
}
