#!/usr/bin/env bash
# No publication, no scientific execution. Use already provisioned Chromium.
set -euo pipefail
repo="$(cd "$(dirname "$0")/../../../../../../.." && pwd)"
cd "$repo"
V=discovery_labs/episodes/bob-ross/research/visualization
out="$(realpath -m "${1:-qa-browser-evidence}")"
mkdir -p "$out"
chromium="${CHROMIUM_EXECUTABLE:-$(python -c 'from playwright.sync_api import sync_playwright; p=sync_playwright().start(); print(p.chromium.executable_path); p.stop()')}"
test -x "$chromium"
export CHROMIUM_EXECUTABLE="$chromium" PCA_CHROMIUM="$chromium"
# Atlas's existing harness locates Chromium on PATH.
bindir="$(mktemp -d)"; trap 'rm -rf "$bindir"' EXIT
ln -s "$chromium" "$bindir/chromium"
export PATH="$bindir:$PATH"
failed=0
check() { echo "=== $*"; "$@" || { echo "FAIL: $*"; failed=1; }; }
check python discovery_labs/shared/visualization/tests/browser_qa.py --chromium "$chromium" --screenshots "$out/shared"
check python "$V/associations/tests/test_browser.py"
check python "$V/atlas/tests/browser_qa.py" --screenshots "$out/atlas"
check python "$V/clusters/tests/browser_qa.py" --chromium "$chromium" --screenshots "$out/clusters"
# PCA test file defines unittest without main; use discovery to actually execute it.
check python -m unittest discover -s "$V/pca/tests" -p test_browser.py -v
check python "$V/integration/browser_qa.py" --chromium "$chromium" --screenshots "$out/integration"
check python "$V/integration/qa/browser_current.py" --chromium "$chromium" --out "$out/current"
check python "$V/integration/qa/reader_qa.py" --chromium "$chromium" --out "$out/reader"

exit "$failed"
