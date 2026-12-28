import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.components as PlasmaComponents

PlasmoidItem {
    id: root

    implicitWidth: 640
    implicitHeight: 188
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
    }

    fullRepresentation: Item {
        anchors.fill: parent

        Rectangle {
            anchors.fill: parent
            radius: 30
            color: "#76101f25"
            border.width: 1
            border.color: "#6655d8c2"
        }

        ColumnLayout {
            anchors.fill: parent
            anchors.leftMargin: 30
            anchors.rightMargin: 30
            anchors.topMargin: 14
            anchors.bottomMargin: 16
            spacing: 2

            Text {
                Layout.fillWidth: true
                Layout.fillHeight: true
                text: Qt.formatTime(root.currentTime, "HH:mm")
                color: "#edf7f3"
                font.family: "Noto Sans"
                font.pixelSize: Math.min(92, root.height * 0.49)
                font.weight: Font.DemiBold
                font.letterSpacing: -2
                horizontalAlignment: Text.AlignHCenter
                verticalAlignment: Text.AlignVCenter
            }

            Text {
                Layout.fillWidth: true
                text: Qt.formatDate(root.currentTime, "dddd, d MMMM")
                color: "#b8d5cc"
                font.family: "Noto Sans"
                font.pixelSize: 20
                font.weight: Font.Medium
                horizontalAlignment: Text.AlignHCenter
                verticalAlignment: Text.AlignVCenter
            }
        }
    }
}
