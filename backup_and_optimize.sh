#!/bin/bash

# Configuration
REPO_USER="addycarr"
REPO_NAME="OpenClaw-Bernard"
REPO_URL="https://github.com/${REPO_USER}/${REPO_NAME}.git"
GIT_BRANCH="main" # Assuming 'main' as the default branch as per modern Git conventions

# Capture title from argument or use default
TITLE="${1:-Automated system backup and optimization.}"

# --- Self-optimization (placeholder) ---
echo "Starting self-optimization..."
# Add your self-optimization logic here.
# Examples:
# - Review core files for redundancies
# - Improve confusing parts of documentation/scripts
# - Learn from mistakes and document them
# For now, this is a placeholder. You'll need to define specific steps.
# ----------------------------------------

# Ensure Git remote is set up
if ! git remote get-url origin > /dev/null 2>&1; then
    echo "Setting Git remote origin to ${REPO_URL}"
    git remote add origin "${REPO_URL}"
else
    # Update the remote URL if it's different
    CURRENT_REMOTE=$(git remote get-url origin)
    if [ "$CURRENT_REMOTE" != "$REPO_URL" ]; then
        echo "Updating Git remote origin from $CURRENT_REMOTE to $REPO_URL"
        git remote set-url origin "$REPO_URL"
    else
        echo "Git remote origin is already correctly set to $REPO_URL"
    fi
fi

# Fetch and rebase to ensure we are up-to-date before committing
echo "Fetching latest changes and rebasing..."
git fetch origin
git rebase origin/$GIT_BRANCH

# Determine next semantic version
CURRENT_VERSION=$(git tag --sort=v:refname | tail -n 1 | sed 's/^v//')
if [ -z "$CURRENT_VERSION" ]; then
    NEW_VERSION="0.1.0"
else
    # Increment minor version (e.g., v0.1.0 -> v0.2.0)
    MAJOR=$(echo "$CURRENT_VERSION" | cut -d. -f1)
    MINOR=$(echo "$CURRENT_VERSION" | cut -d. -f2)
    PATCH=$(echo "$CURRENT_VERSION" | cut -d. -f3)
    NEW_VERSION="${MAJOR}.$((MINOR + 1)).0"
fi
echo "New version will be v${NEW_VERSION}"

# Update CHANGELOG.md
CHANGELOG_ENTRY="## v${NEW_VERSION} - $(date '+%d-%m-%Y %H:%M:%S %Z')
- ${TITLE}
"
echo "$CHANGELOG_ENTRY" | cat - CHANGELOG.md > temp_changelog.md && mv temp_changelog.md CHANGELOG.md
echo "Updated CHANGELOG.md with v${NEW_VERSION}."

# Add relevant files to Git
echo "Adding relevant files to Git..."
git add "*.md" "memory/" "skills/" "scripts/" ".gitignore" "backup_and_optimize.sh" "SOUL.md" "USER.md" "IDENTITY.md" "TOOLS.md" "AGENTS.md" "HEARTBEAT.md"
git add .openclaw/ # This will include config.yaml and other important files

# Commit changes
COMMIT_MESSAGE="v${NEW_VERSION}: Automated system backup and optimization"
echo "Committing changes with message: "$COMMIT_MESSAGE""
git commit -m "$COMMIT_MESSAGE"

# Create Git tag
echo "Creating Git tag v${NEW_VERSION}"
git tag "v${NEW_VERSION}"

# Push to GitHub (requires authentication)
echo "Calling git_push.sh to push changes to GitHub..."
./git_push.sh

echo "Backup and optimization script finished (push to GitHub is currently disabled)."
