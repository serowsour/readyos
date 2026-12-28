import QtQuick
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PlasmaComponents

PlasmoidItem {
    id: root

    implicitWidth: 112
    implicitHeight: 40
    property date currentTime: new Date()

    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground

    toolTipMainText: "Ready OS Clock"
    toolTipSubText: Qt.formatDate(root.currentTime, "dddd, d MMMM")

    Timer {
        interval: 1000
        repeat: true
        running: true
        triggeredOnStart: true
        onTriggered: root.currentTime = new Date()
    }

    compactRepresentation: PlasmaComponents.Label {
        text: Qt.formatTime(root.currentTime, "HH:mm")
        color: PlasmaCore.Theme.textColor
        font.pixelSize: 20
        font.weight: Font.Medium
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter
    }
}
