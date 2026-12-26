#!/usr/bin/env bash
# The laptop's theme goes to the GitHub profile, never the other way round.
# Presses "Switch theme" on GitHub when Plasma's theme is another one than the last one sent from here.
# So a switch made on GitHub stays until the desktop changes again.
set -euo pipefail

REPO=ganeshak11/ganeshak11
STATE="${XDG_STATE_HOME:-$HOME/.local/state}/profile-theme/sent"
PLASMARC="${XDG_CONFIG_HOME:-$HOME/.config}/plasmarc"

desktop() {
    local name
    name=$(sed -n '/^\[Theme\]/,/^\[/s/^name=//p' "$PLASMARC" 2>/dev/null | head -1)
    case "${name,,}" in frost|ivory) echo "${name,,}" ;; esac    # any other theme: the profile stays as it is
}

mkdir -p "$(dirname "$STATE")"
while sleep "${PROFILE_THEME_WAIT:-5}"; do        # let a switch finish, and look again after sending
    now=$(desktop)
    [ -n "$now" ] && [ "$now" != "$(cat "$STATE" 2>/dev/null || true)" ] || exit 0
    gh workflow run switch-theme.yml --repo "$REPO" --ref main -f theme="$now"      # fails when offline: systemd tries again
    echo "$now" > "$STATE"
    echo "Profile: $now"
done
