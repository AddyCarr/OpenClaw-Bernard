#!/bin/bash

if [ -z "$GITHUB_TOKEN" ]; then
    echo "Error: GITHUB_TOKEN is not set. Cannot push to GitHub." >&2
    exit 1
fi

REPO_USER="addycarr"
REPO_NAME="OpenClaw-Bernard"
GIT_BRANCH="main"

# Set up git credential helper for this push
git config --local credential.helper "!f() { echo \"username=${REPO_USER}\\npassword=${GITHUB_TOKEN}\"; }; f"

echo "Pushing changes to GitHub..."
git push origin $GIT_BRANCH

echo "Pushing tags to GitHub..."
git push origin --tags

# Unset the credential helper immediately after push
git config --local --unset credential.helper

