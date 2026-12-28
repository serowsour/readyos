#!/usr/bin/env bash
set -Eeuo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
PACKAGE_LIST="$ROOT_DIR/iso/packages.x86_64"
OVERLAY="$ROOT_DIR/iso/airootfs"

fail() {
  printf 'FAIL: %s\n' "$*" >&2
  exit 1
}

[[ -f "$PACKAGE_LIST" ]] || fail "Package list not found."
[[ -d "$OVERLAY" ]] || fail "Archiso root filesystem overlay not found."

while IFS= read -r script; do
  bash -n "$script" || fail "Shell syntax check failed: $script"
done < <(find "$ROOT_DIR/scripts" -maxdepth 1 -type f -name '*.sh' -print)

bash -n "$OVERLAY/usr/local/lib/readyos/prepare-live-user" || fail "Live user setup script has invalid shell syntax."
bash -n "$OVERLAY/usr/local/lib/readyos/apply-plasma-layout" || fail "Plasma layout applier has invalid shell syntax."
bash -n "$OVERLAY/usr/local/lib/readyos/optimizer-scan" || fail "Ready OS health scanner has invalid shell syntax."

duplicates="$(grep -Ev '^[[:space:]]*(#|$)' "$PACKAGE_LIST" | sort | uniq -d || true)"
[[ -z "$duplicates" ]] || fail "Duplicate package entries found: $duplicates"

invalid="$(grep -Ev '^[[:space:]]*(#|$)' "$PACKAGE_LIST" | grep -Ev '^[a-zA-Z0-9@._+-]+$' || true)"
[[ -z "$invalid" ]] || fail "Invalid package name entries found: $invalid"

required_packages=(
  plasma-desktop
  sddm
  networkmanager
  plymouth
  pipewire
  pipewire-audio
  pipewire-pulse
  wireplumber
  dolphin
  konsole
  spectacle
  gwenview
  vlc
  kcalc
  bluez
  bluez-utils
  bluedevil
  systemsettings
  plasma-systemmonitor
  glib2
  gtk4
  python
  python-gobject
)
for package in "${required_packages[@]}"; do
  grep -Fxq -- "$package" "$PACKAGE_LIST" || fail "Required beta package is missing: $package"
done

required_files=(
  "$OVERLAY/etc/sddm.conf.d/10-readyos-live.conf"
  "$OVERLAY/etc/systemd/system/readyos-live-user.service"
  "$OVERLAY/etc/sudoers.d/10-readyos-live"
  "$OVERLAY/usr/local/lib/readyos/prepare-live-user"
  "$OVERLAY/usr/local/lib/readyos/apply-plasma-layout"
  "$OVERLAY/usr/local/lib/readyos/optimizer-scan"
  "$OVERLAY/etc/skel/.config/autostart/readyos-optimizer-scan.desktop"
  "$OVERLAY/etc/skel/.config/autostart/readyos-regular-layout.desktop"
  "$OVERLAY/etc/skel/.config/kdeglobals"
  "$OVERLAY/usr/share/readyos/beta-info.txt"
  "$OVERLAY/usr/share/applications/readyos-welcome.desktop"
  "$OVERLAY/usr/share/applications/readyos-hardware.desktop"
  "$OVERLAY/usr/share/applications/readyos-optimizer.desktop"
  "$OVERLAY/usr/bin/readyos-welcome"
  "$OVERLAY/usr/bin/readyos-hardware"
  "$OVERLAY/usr/bin/readyos-optimizer"
  "$OVERLAY/usr/lib/readyos/readyos_center.py"
  "$OVERLAY/etc/plymouth/plymouthd.conf"
  "$ROOT_DIR/branding/plasma/ReadyOS-Clock/metadata.json"
  "$ROOT_DIR/branding/plasma/ReadyOS-Clock/contents/ui/main.qml"
  "$ROOT_DIR/branding/plasma/ReadyOS-Theme/metadata.json"
  "$ROOT_DIR/branding/plasma/ReadyOS-Theme/widgets/panel-background.svg"
  "$ROOT_DIR/branding/plasma/ReadyOS-Theme/solid/widgets/panel-background.svg"
  "$ROOT_DIR/branding/wallpapers/ReadyOS/misted-ridges.svg"
  "$ROOT_DIR/branding/plymouth/ReadyOS/readyos.script"
  "$ROOT_DIR/branding/logos/ReadyOS/readyos-logo-night.svg"
  "$ROOT_DIR/branding/logos/ReadyOS/readyos-logo-day.svg"
  "$ROOT_DIR/branding/logos/ReadyOS/readyos-mark-night.svg"
  "$ROOT_DIR/branding/logos/ReadyOS/readyos-mark-day.svg"
  "$ROOT_DIR/branding/icons/ReadyOS/scalable/actions/readyos-r.svg"
  "$ROOT_DIR/scripts/normalize_icons.py"
  "$ROOT_DIR/scripts/tests/test_normalize_icons.py"
  "$ROOT_DIR/scripts/validate-visual-assets.py"
  "$ROOT_DIR/branding/wallpapers/ReadyOS/quiet-fjord.svg"
  "$ROOT_DIR/branding/colors/ReadyOS.colors"
  "$ROOT_DIR/branding/plymouth/ReadyOS/readyos.plymouth"
  "$ROOT_DIR/branding/plymouth/ReadyOS/readyos.script"
  "$OVERLAY/usr/share/applications/readyos-hardware.desktop"
  "$OVERLAY/usr/share/applications/readyos-optimizer.desktop"
  "$OVERLAY/usr/lib/readyos/readyos_center.py"
  "$OVERLAY/usr/bin/readyos-welcome"
  "$OVERLAY/usr/bin/readyos-hardware"
  "$OVERLAY/usr/bin/readyos-optimizer"
  "$ROOT_DIR/apps/readyos-center/readyos_center.py"
  "$ROOT_DIR/branding/plasma/ReadyOS-Regular/metadata.json"
  "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js"
)
for file in "${required_files[@]}"; do
  [[ -f "$file" ]] || fail "Required live overlay file is missing: $file"
done

grep -Fq 'User=readyos' "$OVERLAY/etc/sddm.conf.d/10-readyos-live.conf" || fail "SDDM must autologin the temporary readyos account."
grep -Fq 'Session=plasma' "$OVERLAY/etc/sddm.conf.d/10-readyos-live.conf" || fail "SDDM must start the Plasma session."
grep -Fq 'Theme=ReadyOS' "$OVERLAY/etc/skel/.config/kdeglobals" || fail "New live users must receive the ReadyOS icon theme."
grep -Fq 'ColorScheme=ReadyOS' "$OVERLAY/etc/skel/.config/kdeglobals" || fail "New live users must receive the ReadyOS color scheme."
grep -Fq 'Theme=ReadyOS' "$OVERLAY/etc/plymouth/plymouthd.conf" || fail "The Ready OS Plymouth theme is not selected."
grep -Fq 'Image("readyos-logo-night.png")' "$ROOT_DIR/branding/plymouth/ReadyOS/readyos.script" || fail "Plymouth must load the white Ready OS night logo asset."
grep -Fq 'X-KDE-autostart-after=panel' "$OVERLAY/etc/skel/.config/autostart/readyos-regular-layout.desktop" || fail "ReadyOS layout must run after the Plasma panel."
grep -Fq 'gdbus call' "$OVERLAY/usr/local/lib/readyos/apply-plasma-layout" || fail "ReadyOS layout applier must use gdbus."
grep -Fq 'org.kde.plasma.kickoff' "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js" || fail "ReadyOS top bar must include the KDE launcher."
grep -Fq 'topBar.lengthMode = "fill";' "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js" || fail "ReadyOS top bar must span the screen."
grep -Fq 'org.kde.plasma.panelspacer' "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js" || fail "ReadyOS top bar must use native Plasma spacers."
[[ $(grep -Fc 'addExpandingSpacer(topBar);' "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js") -eq 2 ]] || fail "ReadyOS top bar must use a balanced pair of expandable spacers."
grep -Fq 'topBar.addWidget("org.kde.plasma.systemtray")' "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js" || fail "ReadyOS system tray must remain inside the unified top bar."
grep -Fq 'topBar.addWidget("org.readyos.clock")' "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js" || fail "ReadyOS clock must be inside the top panel."
grep -Fq 'launcher.writeConfig("icon", "readyos-r")' "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js" || fail "ReadyOS launcher must show only the standalone R mark."
grep -Fq 'org.kde.plasma.icontasks' "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js" || fail "ReadyOS bottom dock must use the icons-only task manager."
grep -Fq 'dock.hiding = "dodgewindows";' "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js" || fail "ReadyOS dock must hide behind windows."
if grep -Fq 'applications:readyos-welcome.desktop' "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js"; then
  fail "The Ready OS welcome app must not occupy a second launcher slot in the dock."
fi
grep -Fq 'org.readyos.clock' "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js" || fail "ReadyOS top panel must include the clock."
if grep -Fq 'desk.addWidget("org.readyos.clock"' "$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js"; then
  fail "ReadyOS clock must not be duplicated as a desktop widget."
fi
LAYOUT_JS="$ROOT_DIR/branding/plasma/ReadyOS-Regular/contents/layout.js"
CLOCK_QML="$ROOT_DIR/branding/plasma/ReadyOS-Clock/contents/ui/main.qml"

# Plasma's WorkspaceScripting::Panel exposes floating and opacity properties.
# Validate both panels use the supported adaptive floating surface.
for panel_name in topBar dock; do
  grep -Fq "$panel_name.floating = true;" "$LAYOUT_JS" \
    || fail "Ready OS $panel_name must use Plasma's floating panel API."
  grep -Fq "$panel_name.opacity = \"adaptive\";" "$LAYOUT_JS" \
    || fail "Ready OS $panel_name must use adaptive Plasma panel opacity."
done

if grep -Fq 'addWidget("org.kde.plasma.digitalclock")' "$LAYOUT_JS"; then
  fail "The standard KDE digital clock must not be duplicated beside the Ready OS clock."
fi

grep -Fq 'Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground' "$CLOCK_QML" \
  || fail "Ready OS desktop clock must not draw a background card."
grep -Fq 'implicitWidth: 112' "$CLOCK_QML" \
  || fail "Ready OS panel clock width must remain compact."
grep -Fq 'implicitHeight: 40' "$CLOCK_QML" \
  || fail "Ready OS panel clock height must match the top bar."
grep -Fq 'font.pixelSize: 20' "$CLOCK_QML" \
  || fail "Ready OS panel clock must use readable compact typography."
if grep -Fq 'Rectangle {' "$CLOCK_QML"; then
  fail "Ready OS desktop clock must not draw a boxed background."
fi
if grep -Fxq 'firefox' "$PACKAGE_LIST"; then
  fail "Firefox must not be included in the Ready OS live package set."
fi
grep -Fq 'NOPASSWD' "$OVERLAY/etc/sudoers.d/10-readyos-live" || fail "The live sudoers rule is missing."
grep -Fq 'live image only' "$OVERLAY/etc/sudoers.d/10-readyos-live" || fail "The live sudoers rule must be labelled as live-only."

# No explicit proprietary apps or separate firmware bundles may be added here.
for forbidden in steam reaper openssh cloud-init systemd-networkd linux-firmware linux-firmware-amdgpu linux-firmware-intel linux-firmware-marvell amd-ucode intel-ucode sof-firmware; do
  if grep -Fxq -- "$forbidden" "$PACKAGE_LIST"; then
    fail "Package list explicitly includes a proprietary app/firmware bundle: $forbidden"
  fi
done

printf 'PASS: shell syntax, package list, desktop packages and live overlay checks completed.\n'
