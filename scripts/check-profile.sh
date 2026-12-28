#!/usr/bin/env bash
set -Eeuo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
PACKAGE_LIST="$ROOT_DIR/iso/packages.x86_64"

fail() {
  printf 'FAIL: %s\n' "$*" >&2
  exit 1
}

[[ -f "$PACKAGE_LIST" ]] || fail "Package list not found."

while IFS= read -r script; do
  bash -n "$script" || fail "Shell syntax check failed: $script"
done < <(find "$ROOT_DIR/scripts" -maxdepth 1 -type f -name '*.sh' -print)

duplicates="$(grep -Ev '^[[:space:]]*(#|$)' "$PACKAGE_LIST" | sort | uniq -d || true)"
[[ -z "$duplicates" ]] || fail "Duplicate package entries found: $duplicates"

invalid="$(grep -Ev '^[[:space:]]*(#|$)' "$PACKAGE_LIST" | grep -Ev '^[a-zA-Z0-9@._+-]+$' || true)"
[[ -z "$invalid" ]] || fail "Invalid package name entries found: $invalid"

printf 'PASS: shell syntax and package list checks completed.\n'
