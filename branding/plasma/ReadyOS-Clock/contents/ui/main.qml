import QtQuick
import org.kde.plasma.plasmoid
import org.kde.plasma.components as PlasmaComponents

PlasmoidItem {
    id: root

    // Compact desktop clock: no card, border, shadow or decorative background.
    // The panel clock is preferred for the default layout; this widget remains
    // available for users who choose to place a clock on the desktop.
    implicitWidth: 112
    implicitHeight: 34
    property date currentTime: new Date()

    toolTipMainText: "Ready OS Clock"
    toolTipSubText: "Time and date"

    Timer {
        interval: 1000
        repeat: true
        running: true
        triggeredOnStart: true
        onTriggered: root.currentTime = new Date()
    }

    compactRepresentation: PlasmaComponents.Label {
        text: Qt.formatTime(root.currentTime, "HH:mm")
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter
        font.pixelSize: 15
        font.weight: Font.Medium
    }

    fullRepresentation: PlasmaComponents.Label {
        anchors.fill: parent
        text: Qt.formatTime(root.currentTime, "HH:mm")
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter
        font.pixelSize: 16
        font.weight: Font.Medium
    }
}
