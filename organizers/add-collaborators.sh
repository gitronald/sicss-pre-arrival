#!/usr/bin/env bash
# Add collaborators to the repo, validating each username first.
#
# Usage:
#   ./organizers/add-collaborators.sh USERNAME [USERNAME...]
#   ./organizers/add-collaborators.sh $(cat ~/handles.txt)
#
# Environment overrides:
#   REPO        owner/repo (default: repo of the current directory)
#   PERMISSION  pull | triage | push | maintain | admin (default: push)
#
# Validates every username against the GitHub users API and aborts without
# sending any invitations if one is missing (catches typos before a stranger
# gets invited). Requires an authenticated `gh`.

set -euo pipefail

if [ "$#" -eq 0 ]; then
    echo "Usage: $0 USERNAME [USERNAME...]" >&2
    exit 1
fi

REPO="${REPO:-$(gh repo view --json nameWithOwner -q .nameWithOwner)}"
PERMISSION="${PERMISSION:-push}"

echo "Repo: $REPO (permission: $PERMISSION)"
echo
echo "Checking usernames..."
missing=0
for user in "$@"; do
    if name=$(gh api "users/$user" --jq '.login + " | " + (.name // "-")' 2>/dev/null); then
        echo "  OK       $name"
    else
        echo "  MISSING  $user"
        missing=1
    fi
done

if [ "$missing" -ne 0 ]; then
    echo
    echo "Aborting: fix the missing username(s) above; no invitations were sent." >&2
    exit 1
fi

echo
echo "Sending invitations..."
for user in "$@"; do
    gh api -X PUT "repos/$REPO/collaborators/$user" -f permission="$PERMISSION" --silent
    echo "  invited  $user"
done

echo
echo "Pending invitations:"
gh api "repos/$REPO/invitations" --paginate --jq '.[] | "  " + .invitee.login + " (" + .permissions + ")"' | sort
