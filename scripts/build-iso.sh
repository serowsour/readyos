#!/usr/bin/env bash
set -Eeuo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
ARCHISO_RELENG="${ARCHISO_RELENG:-/usr/share/archiso/configs/releng}"
BUILD_ROOT="${READYOS_BUILD_ROOT:-$ROOT_DIR/.build}"
WORK_DIR="$BUILD_ROOT/work"
OUT_DIR="$BUILD_ROOT/out"
EXTRA_PACKAGES="$ROOT_DIR/iso/packages.x86_64"

fail() {
  printf 'ERROR: %s\n' "$*" >&2
  exit 1
}

info() {
  printf '\n==> %s\n' "$*"
}

[[ "$(uname -m)" == "x86_64" ]] || fail "Ready OS currently targets x86_64."
[[ "$EUID" -eq 0 ]] || fail "Run this build script as root (for example, with sudo)."
command -v mkarchiso >/dev/null 2>&1 || fail "mkarchiso is missing. Install the archiso package on Arch Linux."
[[ -d "$ARCHISO_RELENG" ]] || fail "Archiso releng profile not found at: $ARCHISO_RELENG"
[[ -f "$EXTRA_PACKAGES" ]] || fail "Missing package list: $EXTRA_PACKAGES"

mkdir -p -- "$BUILD_ROOT" "$OUT_DIR" "$WORK_DIR"
PROFILE_DIR="$(mktemp -d "$BUILD_ROOT/profile.XXXXXX")"
trap 'rm -rf -- "$PROFILE_DIR"' EXIT

info "Preparing an isolated build profile"
cp -a -- "$ARCHISO_RELENG/." "$PROFILE_DIR/"

info "Adding Ready OS packages"
while IFS= read -r package || [[ -n "$package" ]]; do
  package="${package%%#*}"
  package="${package//[[:space:]]/}"
  [[ -z "$package" ]] && continue
  grep -Fxq -- "$package" "$PROFILE_DIR/packages.x86_64" || printf '%s\n' "$package" >> "$PROFILE_DIR/packages.x86_64"
done < "$EXTRA_PACKAGES"

info "Applying Ready OS image metadata"
# The date expression is intentionally written into profiledef.sh for mkarchiso to evaluate.
# shellcheck disable=SC2016
sed -i \
  -e 's/^iso_name=.*/iso_name="readyos"/' \
  -e 's/^iso_label=.*/iso_label="READYOS_$(date --date="@${SOURCE_DATE_EPOCH:-$(date +%s)}" +%Y%m)"/' \
  -e 's|^iso_publisher=.*|iso_publisher="Ready OS Project"|' \
  -e 's|^iso_application=.*|iso_application="Ready OS Live Environment"|' \
  "$PROFILE_DIR/profiledef.sh"

info "Building the ISO"
mkarchiso -v -w "$WORK_DIR" -o "$OUT_DIR" "$PROFILE_DIR"

info "Build finished"
printf 'ISO output directory: %s\n' "$OUT_DIR"
find "$OUT_DIR" -maxdepth 1 -type f -name '*.iso' -printf '%f\n'
