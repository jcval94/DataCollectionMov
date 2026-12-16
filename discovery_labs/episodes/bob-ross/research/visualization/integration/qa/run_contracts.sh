#!/usr/bin/env bash
# Run suites in isolated interpreters to avoid build.py module-name collisions.
set -euo pipefail
repo="$(cd "$(dirname "$0")/../../../../../../.." && pwd)"
cd "$repo"
E=discovery_labs/episodes/bob-ross
V="$E/research/visualization"
for s in discovery_labs/shared/validators/tests "$E/tests" discovery_labs/shared/visualization/tests "$V"/{associations,atlas,clusters,hf-audit,pca}/tests; do
  printf '\n=== Python %s ===\n' "$s"
  pattern='test*.py'
  # Associations test_browser.py runs on import, not a unittest; execute independently in browser runner.
  [[ "$s" == "$V/associations/tests" ]] && pattern='test_data.py'
  python -m unittest discover -s "$s" -p "$pattern" -v
done
python "$V/integration/test_integration.py"
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT
PYTHONPATH="$V/pca/tests" python -c 'import fixture,json; print(json.dumps(fixture.fixture()))' > "$tmp"
for f in $(find discovery_labs/shared/visualization/tests "$V" -name '*.cjs' | sort); do
  printf '\n=== Node %s ===\n' "$f"
  if [[ "$f" == */pca/tests/test_viewer.cjs ]]; then node "$f" "$tmp"; else node "$f"; fi
done
node "$E/research/qa_guide.cjs"
python "$E/entry_pack/validate_pack.py"
python discovery_labs/shared/validators/validate_entry_pack.py --entry-pack "$E/entry_pack" --guide "$E/research_guide.html"
for v in "$E"/human_feedback/HF-*/v{01,02} "$E/human_feedback/HF-02/v03"; do
  python discovery_labs/shared/validators/validate_human_feedback.py --checkpoint "$v"
done
python "$V/integration/qa/test_review.py"
python -m unittest discover -s "$E/research/experiments/br09/annotation_audit" -p "test_*.py" -v
python "$V/integration/qa/static_qa.py"
