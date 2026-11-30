#!/usr/bin/env bash
# List participants who haven't opened a setup-test pull request yet.
#
# Usage:
#   ./organizers/missing-setup-tests.sh USERNAME [USERNAME...]
#   ./organizers/missing-setup-tests.sh $(cat ~/handles.txt)
#
# Environment overrides:
#   REPO  owner/repo (default: repo of the current directory)
#
# A participant counts as submitted once they have opened a pull request, in any
# state, that touches the setup test's participants-output/ folder. Handles are
# compared case-insensitively. Prints one missing handle per line and a count on
# stderr. Requires an authenticated `gh`.

set -euo pipefail

if [ "$#" -eq 0 ]; then
    echo "Usage: $0 USERNAME [USERNAME...]" >&2
    exit 1
fi

REPO="${REPO:-$(gh repo view --json nameWithOwner -q .nameWithOwner)}"
OUTPUT_DIR="pre-arrival/tasks/01-setup-test/participants-output/"

submitted=$(gh pr list -R "$REPO" --state all --limit 1000 --json author,files \
    --jq ".[] | select(any(.files[]; .path | startswith(\"$OUTPUT_DIR\"))) | .author.login | ascii_downcase" \
    | sort -u)

missing=0
for user in "$@"; do
    lower=$(printf '%s' "$user" | tr '[:upper:]' '[:lower:]')
    if ! grep -qxF "$lower" <<< "$submitted"; then
        echo "$user"
        missing=$((missing + 1))
    fi
done

echo "$missing of $# have no setup-test pull request yet ($REPO)." >&2
