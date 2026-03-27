#!/bin/bash
# KOS-Basic GitHub Setup Script
# Run this once from Terminal to create the repo and push all files
# Usage: bash create-github-repo.sh

set -e

ORG="solutiongate-learn"
REPO="kos-basic"
DESCRIPTION="Knowledge Operating System — Basic Edition. Free, open-source, Obsidian-first personal knowledge management with blockchain-inspired architecture."

echo ""
echo "╔══════════════════════════════════════════════════════╗"
echo "║   KOS-Basic → GitHub Setup                          ║"
echo "║   Repo: github.com/$ORG/$REPO         ║"
echo "╚══════════════════════════════════════════════════════╝"
echo ""

# Move to the script's directory (KOS-Basic root)
cd "$(dirname "$0")"

# Check git is available
if ! command -v git &>/dev/null; then
  echo "❌  git not found. Install Xcode Command Line Tools: xcode-select --install"
  exit 1
fi

# ── Option A: gh CLI ──────────────────────────────────────────────────────────
if command -v gh &>/dev/null; then
  echo "✅  GitHub CLI (gh) found. Using it to create repo..."
  gh repo create "$ORG/$REPO" \
    --public \
    --description "$DESCRIPTION" \
    --source=. \
    --remote=origin \
    --push
  echo ""
  echo "🎉  Done! Your repo is live at:"
  echo "    https://github.com/$ORG/$REPO"
  exit 0
fi

# ── Option B: Personal Access Token via curl ──────────────────────────────────
echo "GitHub CLI (gh) not found. Using Personal Access Token instead."
echo ""
echo "You need a GitHub PAT with 'repo' scope."
echo "Create one at: https://github.com/settings/tokens/new"
echo "  → Scopes: ✅ repo  (full control of private repositories)"
echo ""
read -r -s -p "Paste your GitHub Personal Access Token: " TOKEN
echo ""

if [ -z "$TOKEN" ]; then
  echo "❌  No token provided. Exiting."
  exit 1
fi

# Get authenticated username
GH_USER=$(curl -s -H "Authorization: token $TOKEN" https://api.github.com/user | python3 -c "import sys,json; print(json.load(sys.stdin).get('login',''))" 2>/dev/null)
if [ -z "$GH_USER" ]; then
  echo "❌  Token authentication failed. Check your token and try again."
  exit 1
fi
echo "✅  Authenticated as: $GH_USER"

# Create the repo under the org
echo "Creating repo $ORG/$REPO..."
HTTP_STATUS=$(curl -s -o /tmp/gh_response.json -w "%{http_code}" \
  -X POST \
  -H "Authorization: token $TOKEN" \
  -H "Accept: application/vnd.github.v3+json" \
  "https://api.github.com/orgs/$ORG/repos" \
  -d "{\"name\":\"$REPO\",\"description\":\"$DESCRIPTION\",\"private\":false,\"auto_init\":false}")

if [ "$HTTP_STATUS" = "201" ]; then
  echo "✅  Repository created: https://github.com/$ORG/$REPO"
elif [ "$HTTP_STATUS" = "422" ]; then
  echo "ℹ️   Repository may already exist — continuing with push."
else
  echo "❌  Failed to create repo (HTTP $HTTP_STATUS):"
  cat /tmp/gh_response.json
  exit 1
fi

# Add remote and push
if git remote get-url origin &>/dev/null; then
  git remote set-url origin "https://$GH_USER:$TOKEN@github.com/$ORG/$REPO.git"
else
  git remote add origin "https://$GH_USER:$TOKEN@github.com/$ORG/$REPO.git"
fi

echo "Pushing to GitHub..."
git push -u origin main

echo ""
echo "🎉  Done! Your repo is live at:"
echo "    https://github.com/$ORG/$REPO"
