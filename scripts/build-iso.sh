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

info "Installing the Ready OS Regular Plasma layout template"
PLASMA_LAYOUT_DIR="$ROOT_DIR/branding/plasma/ReadyOS-Regular"
[[ -f "$PLASMA_LAYOUT_DIR/metadata.json" ]] || fail "Missing Ready OS Plasma layout metadata."
[[ -f "$PLASMA_LAYOUT_DIR/contents/layout.js" ]] || fail "Missing Ready OS Plasma layout script."
install -d -- "$PROFILE_DIR/airootfs/usr/share/plasma/layout-templates"
cp -a -- "$PLASMA_LAYOUT_DIR" "$PROFILE_DIR/airootfs/usr/share/plasma/layout-templates/org.readyos.regular"

info "Enabling the live desktop services in the image"
SYSTEMD_DIR="$PROFILE_DIR/airootfs/etc/systemd/system"
install -d -- \
  "$SYSTEMD_DIR/graphical.target.wants" \
  "$SYSTEMD_DIR/multi-user.target.wants"

ln -sfn /usr/lib/systemd/system/graphical.target "$SYSTEMD_DIR/default.target"
ln -sfn /usr/lib/systemd/system/sddm.service "$SYSTEMD_DIR/display-manager.service"
ln -sfn /usr/lib/systemd/system/NetworkManager.service \
  "$SYSTEMD_DIR/multi-user.target.wants/NetworkManager.service"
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
  -e 's|^iso_application=.*|iso_application="Ready OS KDE Live Beta 0.1"|' \
  "$PROFILE_DIR/profiledef.sh"

sed -i '/^)/i\\
  ["/etc/sudoers.d/10-readyos-live"]="0:0:440"\\
  ["/usr/local/lib/readyos/prepare-live-user"]="0:0:755"\\
  ["/usr/local/lib/readyos/apply-plasma-layout"]="0:0:755"\\
  ["/usr/bin/readyos-welcome"]="0:0:755"\\
  ["/usr/bin/readyos-hardware"]="0:0:755"\\
  ["/usr/bin/readyos-optimizer"]="0:0:755"' \\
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
