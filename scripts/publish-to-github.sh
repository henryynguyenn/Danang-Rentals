#!/usr/bin/env bash
# Copies the DanangRentals project into the GitHub repository and pushes it.
# Usage:  bash publish-to-github.sh "/path/to/unzipped/DanangRentals"
# Needs: git, and a GitHub login (the first push asks you to sign in in the browser).
set -e
REPO_URL="https://github.com/henryynguyenn/Danang-Rentals.git"
SRC="${1:?Give the path of the unzipped DanangRentals folder}"
DEST="$HOME/Danang-Rentals"

if [ ! -d "$DEST/.git" ]; then
  git clone "$REPO_URL" "$DEST"
fi
cd "$DEST"
git pull --ff-only origin main || true

# copy everything, including hidden files such as .github (not the .git folder itself)
cp -R "$SRC"/. "$DEST"/
rm -rf "$DEST/.git.bak"

git add -A
git commit -m "Upload DanangRentals project (app, demo site, docs, tests)" || echo "Nothing new to commit."
git push -u origin main
echo "Done. Next: GitHub > Settings > Pages > Source = GitHub Actions."
