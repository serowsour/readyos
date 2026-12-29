#!/usr/bin/env bash
set -Eeuo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
# Prefer the upstream baseline profile. The older ARCHISO_RELENG variable is
# still accepted as an override for developers who need to compare profiles.
ARCHISO_PROFILE="${READYOS_ARCHISO_PROFILE:-${ARCHISO_BASELINE:-${ARCHISO_RELENG:-/usr/share/archiso/configs/baseline}}}"
BUILD_ROOT="${READYOS_BUILD_ROOT:-$ROOT_DIR/.build}"
WORK_DIR=""
OUT_DIR="$BUILD_ROOT/out"
EXTRA_PACKAGES="$ROOT_DIR/iso/packages.x86_64"
OVERLAY_DIR="$ROOT_DIR/iso/airootfs"
ICON_THEME_DIR="$ROOT_DIR/branding/icons/ReadyOS"
LOGO_DIR="$ROOT_DIR/branding/logos/ReadyOS"
WALLPAPER_DIR="$ROOT_DIR/branding/wallpapers/ReadyOS"
CLOCK_PLASMOID_DIR="$ROOT_DIR/branding/plasma/ReadyOS-Clock"
PLASMA_THEME_DIR="$ROOT_DIR/branding/plasma/ReadyOS-Theme"
COLOR_SCHEME_FILE="$ROOT_DIR/branding/colors/ReadyOS.colors"
PLYMOUTH_THEME_DIR="$ROOT_DIR/branding/plymouth/ReadyOS"

fail() {
  printf 'ERROR: %s\n' "$*" >&2
  exit 1
}

info() {
  printf '\n==> %s\n' "$*"
}

[[ "$(uname -m)" == "x86_64" ]] || fail "Ready OS currently targets x86_64."
[[ "$EUID" -eq 0 ]] || fail "Run this build script as root (for example, with sudo)."
command -v pacman >/dev/null 2>&1 || fail "pacman is required; build on Arch Linux."
command -v mkarchiso >/dev/null 2>&1 || fail "mkarchiso is missing. Install the archiso package on Arch Linux."
[[ -d "$ARCHISO_PROFILE" ]] || fail "Archiso profile not found at: $ARCHISO_PROFILE"
[[ -f "$ARCHISO_PROFILE/profiledef.sh" ]] || fail "The selected Archiso profile has no profiledef.sh."
[[ -f "$ARCHISO_PROFILE/packages.x86_64" ]] || fail "The selected Archiso profile has no packages.x86_64."
[[ -f "$EXTRA_PACKAGES" ]] || fail "Missing package list: $EXTRA_PACKAGES"
[[ -d "$OVERLAY_DIR" ]] || fail "Missing Ready OS root filesystem overlay: $OVERLAY_DIR"
[[ -d "$ICON_THEME_DIR" ]] || fail "Missing ReadyOS icon theme: $ICON_THEME_DIR"
[[ -f "$LOGO_DIR/readyos-logo-night.svg" ]] || fail "Missing white Ready OS night logo."
[[ -f "$LOGO_DIR/readyos-logo-day.svg" ]] || fail "Missing black Ready OS day logo."
[[ -f "$ROOT_DIR/scripts/normalize_icons.py" ]] || fail "Missing theme-aware SVG icon normalizer."
command -v rsvg-convert >/dev/null 2>&1 || fail "librsvg (rsvg-convert) is required to render the Plymouth logo."
[[ -d "$WALLPAPER_DIR" ]] || fail "Missing Ready OS wallpapers: $WALLPAPER_DIR"
[[ -f "$CLOCK_PLASMOID_DIR/metadata.json" ]] || fail "Missing Ready OS clock metadata."
[[ -f "$CLOCK_PLASMOID_DIR/contents/ui/main.qml" ]] || fail "Missing Ready OS clock QML."
[[ -f "$PLASMA_THEME_DIR/metadata.json" ]] || fail "Missing Ready OS Plasma theme metadata."
[[ -f "$COLOR_SCHEME_FILE" ]] || fail "Missing Ready OS color scheme."
[[ -f "$PLYMOUTH_THEME_DIR/readyos.plymouth" ]] || fail "Missing Ready OS Plymouth theme."
[[ -f "$PLYMOUTH_THEME_DIR/readyos.script" ]] || fail "Missing Ready OS Plymouth script."

bash "$ROOT_DIR/scripts/check-profile.sh"

EXTRA_PACKAGE_NAMES=()
while IFS= read -r package || [[ -n "$package" ]]; do
  package="${package%%#*}"
  package="${package//[[:space:]]/}"
  [[ -z "$package" ]] && continue
  EXTRA_PACKAGE_NAMES+=("$package")
done < "$EXTRA_PACKAGES"
(("${#EXTRA_PACKAGE_NAMES[@]}" > 0)) || fail "Ready OS package list is empty."
pacman --config "$ARCHISO_PROFILE/pacman.conf" -Sp -- "${EXTRA_PACKAGE_NAMES[@]}" >/dev/null \
  || fail "One or more Ready OS packages could not be resolved from the selected Arch repositories."

mkdir -p -- "$BUILD_ROOT" "$OUT_DIR"
WORK_DIR="$(mktemp -d "$BUILD_ROOT/work.XXXXXX")"
PROFILE_DIR="$(mktemp -d "$BUILD_ROOT/profile.XXXXXX")"
trap 'rm -rf -- "$PROFILE_DIR" "$WORK_DIR"' EXIT

# Keep the output directory deterministic without accidentally selecting an old ISO.
for old_iso in "$OUT_DIR"/readyos-live-*.iso "$OUT_DIR"/readyos-live-*.iso.sha256; do
  [[ -e "$old_iso" ]] && rm -f -- "$old_iso"
done

info "Preparing an isolated copy of the upstream Archiso profile"
cp -a -- "$ARCHISO_PROFILE/." "$PROFILE_DIR/"

info "Removing baseline cloud-init, SSH and systemd-networkd presets"
sed -i -e '/^cloud-init$/d' -e '/^openssh$/d' "$PROFILE_DIR/packages.x86_64"

BASE_SYSTEMD_DIR="$PROFILE_DIR/airootfs/etc/systemd/system"
# The upstream baseline profile enables sshd with password/root login allowed.
# Remove SSH from this desktop preview and remove its permissive Archiso drop-in.
# It also enables systemd-networkd/resolved; Ready OS uses NetworkManager instead.
BASELINE_UNIT_LINKS=(
  "$BASE_SYSTEMD_DIR/multi-user.target.wants/sshd.service"
  "$BASE_SYSTEMD_DIR/multi-user.target.wants/sshd.socket"
  "$BASE_SYSTEMD_DIR/multi-user.target.wants/systemd-networkd.service"
  "$BASE_SYSTEMD_DIR/multi-user.target.wants/systemd-resolved.service"
  "$BASE_SYSTEMD_DIR/network-online.target.wants/systemd-networkd-wait-online.service"
  "$BASE_SYSTEMD_DIR/sockets.target.wants/systemd-networkd.socket"
)
for link in "${BASELINE_UNIT_LINKS[@]}"; do
  rm -f -- "$link"
done
rm -rf -- "$BASE_SYSTEMD_DIR/cloud-init.target.wants" "$BASE_SYSTEMD_DIR/systemd-networkd-wait-online.service.d"
rm -f -- "$PROFILE_DIR/airootfs/etc/ssh/sshd_config.d/10-archiso.conf"

if grep -Fxq 'openssh' "$PROFILE_DIR/packages.x86_64"; then
  fail "OpenSSH must not be included in the Ready OS desktop preview."
fi
for link in "${BASELINE_UNIT_LINKS[@]}"; do
  if [[ -L "$link" ]]; then
    fail "Conflicting SSH/networkd service enablement remains: $link"
  fi
done

info "Adding Ready OS packages from official Arch repositories"
while IFS= read -r package || [[ -n "$package" ]]; do
  package="${package%%#*}"
  package="${package//[[:space:]]/}"
  [[ -z "$package" ]] && continue
  grep -Fxq -- "$package" "$PROFILE_DIR/packages.x86_64" || printf '%s\n' "$package" >> "$PROFILE_DIR/packages.x86_64"
done < "$EXTRA_PACKAGES"

info "Applying Ready OS root filesystem overlay"
mkdir -p -- "$PROFILE_DIR/airootfs"
cp -a -- "$OVERLAY_DIR/." "$PROFILE_DIR/airootfs/"

info "Installing the original ReadyOS icon theme into the live image"
install -d -- "$PROFILE_DIR/airootfs/usr/share/icons"
cp -a -- "$ICON_THEME_DIR" "$PROFILE_DIR/airootfs/usr/share/icons/ReadyOS"
python3 "$ROOT_DIR/scripts/normalize_icons.py" "$PROFILE_DIR/airootfs/usr/share/icons/ReadyOS"

info "Installing the Ready OS wallpaper collection"
install -d -- "$PROFILE_DIR/airootfs/usr/share/backgrounds/ReadyOS"
install -m 0644 -- "$WALLPAPER_DIR"/*.svg "$PROFILE_DIR/airootfs/usr/share/backgrounds/ReadyOS/"

info "Installing the Ready OS Plasma clock widget and rounded desktop theme"
CLOCK_DEST="$PROFILE_DIR/airootfs/usr/share/plasma/plasmoids/org.readyos.clock"
install -d -- "$CLOCK_DEST"
cp -a -- "$CLOCK_PLASMOID_DIR/." "$CLOCK_DEST/"
PLASMA_THEME_DEST="$PROFILE_DIR/airootfs/usr/share/plasma/desktoptheme/ReadyOS"
install -d -- "$PLASMA_THEME_DEST"
cp -a -- "$PLASMA_THEME_DIR/." "$PLASMA_THEME_DEST/"
install -D -m 0644 -- "$COLOR_SCHEME_FILE" \
  "$PROFILE_DIR/airootfs/usr/share/color-schemes/ReadyOS.colors"

info "Installing the Ready OS Plymouth boot animation"
PLYMOUTH_DEST="$PROFILE_DIR/airootfs/usr/share/plymouth/themes/ReadyOS"
install -d -- "$PLYMOUTH_DEST"
cp -a -- "$PLYMOUTH_THEME_DIR/." "$PLYMOUTH_DEST/"
install -d -- "$PROFILE_DIR/airootfs/usr/share/readyos/branding"
install -m 0644 -- "$LOGO_DIR"/*.svg "$PROFILE_DIR/airootfs/usr/share/readyos/branding/"
rsvg-convert --width=640 \
  --output "$PLYMOUTH_DEST/readyos-logo-night.png" \
  "$LOGO_DIR/readyos-logo-night.svg"
rsvg-convert --width=720 --height=720 \
  --output "$PLYMOUTH_DEST/readyos-mark-night.png" \
  "$LOGO_DIR/readyos-mark-night.svg"

info "Installing the Ready OS Regular Plasma layout template"
PLASMA_LAYOUT_DIR="$ROOT_DIR/branding/plasma/ReadyOS-Regular"
[[ -f "$PLASMA_LAYOUT_DIR/metadata.json" ]] || fail "Missing Ready OS Plasma layout metadata."
[[ -f "$PLASMA_LAYOUT_DIR/contents/layout.js" ]] || fail "Missing Ready OS Plasma layout script."
install -d -- "$PROFILE_DIR/airootfs/usr/share/plasma/layout-templates"
cp -a -- "$PLASMA_LAYOUT_DIR" "$PROFILE_DIR/airootfs/usr/share/plasma/layout-templates/org.readyos.regular"

info "Configuring Plymouth in the Archiso initramfs"
MKINITCPIO_CONF="$PROFILE_DIR/airootfs/etc/mkinitcpio.conf.d/archiso.conf"
[[ -f "$MKINITCPIO_CONF" ]] || fail "Archiso mkinitcpio configuration was not found at $MKINITCPIO_CONF."
# The current upstream Archiso baseline starts with:
# HOOKS=(base udev modconf archiso block filesystems)
# It does not include KMS by default. Insert both hooks after modconf and
# before archiso. Fail closed if the profile's hook structure changes.
HOOKS_LINE="$(grep -E '^[[:space:]]*HOOKS=' "$MKINITCPIO_CONF" || true)"
[[ -n "$HOOKS_LINE" ]] || fail "No HOOKS= line found in the Archiso mkinitcpio configuration."

if ! grep -Eq '(^|[[:space:]])kms([[:space:]]|[)])' <<< "$HOOKS_LINE"; then
  grep -Eq '(^|[[:space:]])modconf([[:space:]]|[)])' <<< "$HOOKS_LINE" \
    || fail "Cannot safely insert KMS: the expected modconf hook is absent."
  sed -i -E '/^[[:space:]]*HOOKS=/ s/(modconf)([[:space:]]|\))/\1 kms\2/' "$MKINITCPIO_CONF"
  HOOKS_LINE="$(grep -E '^[[:space:]]*HOOKS=' "$MKINITCPIO_CONF")"
fi

if ! grep -Eq '(^|[[:space:]])plymouth([[:space:]]|[)])' <<< "$HOOKS_LINE"; then
  sed -i -E '/^[[:space:]]*HOOKS=/ s/(kms)([[:space:]]|\))/\1 plymouth\2/' "$MKINITCPIO_CONF"
  HOOKS_LINE="$(grep -E '^[[:space:]]*HOOKS=' "$MKINITCPIO_CONF")"
fi

grep -Eq 'modconf.*kms.*plymouth.*archiso' <<< "$HOOKS_LINE" \
  || fail "Expected mkinitcpio hook order modconf -> kms -> plymouth -> archiso, got: $HOOKS_LINE"

info "Enabling quiet animated splash in GRUB and Syslinux boot entries"
if ! grep -q 'uefi.*grub' "$PROFILE_DIR/profiledef.sh"; then
  fail "The selected Archiso baseline does not define GRUB for UEFI boot."
fi
for bootloader_dir in "$PROFILE_DIR/grub" "$PROFILE_DIR/syslinux"; do
  [[ -d "$bootloader_dir" ]] || continue
  while IFS= read -r -d '' boot_cfg; do
    sed -i -E '/^[[:space:]]*(linux[[:space:]]|APPEND[[:space:]])/ {
      /(^|[[:space:]])quiet([[:space:]]|$)/! s/$/ quiet/
      /(^|[[:space:]])splash([[:space:]]|$)/! s/$/ splash/
      /(^|[[:space:]])vt\.global_cursor_default=0([[:space:]]|$)/! s/$/ vt.global_cursor_default=0/
    }' "$boot_cfg"
  done < <(find "$bootloader_dir" -type f -name '*.cfg' -print0)
done

info "Enabling the live desktop services in the image"
SYSTEMD_DIR="$PROFILE_DIR/airootfs/etc/systemd/system"
install -d -- \
  "$SYSTEMD_DIR/graphical.target.wants" \
  "$SYSTEMD_DIR/multi-user.target.wants"

ln -sfn /usr/lib/systemd/system/graphical.target "$SYSTEMD_DIR/default.target"
ln -sfn /usr/lib/systemd/system/sddm.service "$SYSTEMD_DIR/display-manager.service"
ln -sfn /usr/lib/systemd/system/NetworkManager.service \
  "$SYSTEMD_DIR/multi-user.target.wants/NetworkManager.service"
# BlueZ is started only when the Bluetooth management stack is included.
if [[ -f "$PROFILE_DIR/airootfs/usr/lib/systemd/system/bluetooth.service" ]]; then
  ln -sfn /usr/lib/systemd/system/bluetooth.service \
    "$SYSTEMD_DIR/multi-user.target.wants/bluetooth.service"
fi
ln -sfn /etc/systemd/system/readyos-live-user.service \
  "$SYSTEMD_DIR/graphical.target.wants/readyos-live-user.service"

info "Applying Ready OS image metadata and file permissions"
# Keep the boot architecture, bootloaders, kernel hooks and pacman.conf from
# the selected upstream profile; only change the human-visible image identity.
# shellcheck disable=SC2016
sed -i \
  -e 's/^iso_name=.*/iso_name="readyos-live"/' \
  -e 's/^iso_label=.*/iso_label="READYOS_$(date --date="@${SOURCE_DATE_EPOCH:-$(date +%s)}" +%Y%m)"/' \
  -e 's|^iso_publisher=.*|iso_publisher="Ready OS Project"|' \
  -e 's|^iso_application=.*|iso_application="Ready OS Live Preview 0.3"|' \
  "$PROFILE_DIR/profiledef.sh"

sed -i '/^)/i\
  ["/etc/sudoers.d/10-readyos-live"]="0:0:440"\
  ["/usr/local/lib/readyos/prepare-live-user"]="0:0:755"\
  ["/usr/local/lib/readyos/apply-plasma-layout"]="0:0:755"\
  ["/usr/local/lib/readyos/optimizer-scan"]="0:0:755"\
  ["/usr/bin/readyos-welcome"]="0:0:755"\
  ["/usr/bin/readyos-hardware"]="0:0:755"\
  ["/usr/bin/readyos-optimizer"]="0:0:755"' \
  "$PROFILE_DIR/profiledef.sh"

info "Building the Ready OS Live Beta ISO with mkarchiso"
mkarchiso -v -w "$WORK_DIR" -o "$OUT_DIR" "$PROFILE_DIR"

mapfile -t ISO_FILES < <(find "$OUT_DIR" -maxdepth 1 -type f -name 'readyos-live-*.iso' -print | sort)
(("${#ISO_FILES[@]}" > 0)) || fail "mkarchiso returned without a Ready OS ISO in $OUT_DIR."

for iso_file in "${ISO_FILES[@]}"; do
  sha256sum "$iso_file" > "${iso_file}.sha256"
  printf 'ISO: %s\n' "$iso_file"
  printf 'SHA256: %s\n' "$(awk '{print $1}' "${iso_file}.sha256")"
done

info "Build finished"
printf 'ISO output directory: %s\n' "$OUT_DIR"
