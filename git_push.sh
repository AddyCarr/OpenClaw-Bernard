#!/bin/bash

if [ -z "$GITHUB_TOKEN" ]; then
    echo "Error: GITHUB_TOKEN is not set. Cannot push to GitHub." >&2
    exit 1
fi

REPO_USER="addycarr"
REPO_NAME="OpenClaw-Bernard"
GIT_BRANCH="main"

echo "Pushing changes to GitHub..."
git push origin $GIT_BRANCH

echo "Pushing tags to GitHub..."
git push origin --tags
