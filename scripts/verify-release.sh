#!/bin/sh
# Run from a clean checkout before updating the release branch.
set -eu
cd "$(dirname "$0")/.."
python3 scripts/build-platform.py
python3 scripts/build_compatibility.py .
git diff --exit-code -- '*.html' robots.txt sitemap.xml
node --check assets/navigation.js
python3 scripts/check-release-rc.py
python3 scripts/check-links.py
export CHROMIUM="${CHROMIUM:-/usr/bin/chromium}"
python3 scripts/check_compatibility.py
python3 scripts/check-platform.py
