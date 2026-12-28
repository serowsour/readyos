import QtQuick
import QtQuick.Layouts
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
        color: PlasmaCore.Theme.textColor
        font.pixelSize: 20
        font.weight: Font.Medium
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter
    }

    fullRepresentation: Item {
        anchors.fill: parent

        ColumnLayout {
            anchors.fill: parent
            anchors.leftMargin: 2
            anchors.rightMargin: 2
            anchors.topMargin: 1
            anchors.bottomMargin: 1
            spacing: 0

            Text {
                Layout.fillWidth: true
                Layout.fillHeight: true
                text: Qt.formatTime(root.currentTime, "HH:mm")
                color: PlasmaCore.Theme.textColor
                font.pixelSize: Math.min(42, root.height * 0.56)
                font.weight: Font.Medium
                font.letterSpacing: -0.5
                horizontalAlignment: Text.AlignHCenter
                verticalAlignment: Text.AlignVCenter
            }

            Text {
                Layout.fillWidth: true
                text: Qt.formatDate(root.currentTime, "dddd, d MMMM")
                color: PlasmaCore.Theme.disabledTextColor
                font.pixelSize: 12
                font.weight: Font.Normal
                horizontalAlignment: Text.AlignHCenter
                verticalAlignment: Text.AlignVCenter
            }
        }
    }
}
