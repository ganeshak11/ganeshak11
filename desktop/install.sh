#!/usr/bin/env bash
# Link this laptop's theme to the GitHub profile (needs `gh`, signed in).   Undo: desktop/install.sh --remove
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
UNITS="${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user"; APP="$HOME/.local/share/profile-theme"

if [ "${1:-}" = --remove ]; then
    systemctl --user disable --now profile-theme.path profile-theme.service || true
    rm -f "$UNITS"/profile-theme.{path,service} "$APP/profile-theme.sh"
    systemctl --user daemon-reload
    echo "Unlinked. The profile keeps the theme it has."; exit
fi
gh auth status >/dev/null
mkdir -p "$UNITS" "$APP"
install -m 755 profile-theme.sh "$APP/"
install -m 644 profile-theme.{path,service} "$UNITS/"
systemctl --user daemon-reload
systemctl --user enable --now profile-theme.path
systemctl --user enable profile-theme.service        # at login, for a change that couldn't be sent before
systemctl --user start --no-block profile-theme.service
echo "Linked. What it does: journalctl --user -u profile-theme"
