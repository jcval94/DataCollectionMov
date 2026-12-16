#!/usr/bin/env bash
# Rasterize the actual stored SVGs at fixed widths; not a browser screenshot.
set -euo pipefail
A=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
E=$(cd "$A/../../.." && pwd)
mkdir -p "$A/evidence"
for f in "$E"/human_feedback/HF-0[012]/v01/charts/*.svg "$E"/research/figures/*.svg; do
  name=$(basename "$f" .svg)
  case "$f" in
    *human_feedback*) id=$(basename "$(dirname "$(dirname "$(dirname "$f")")")");;
    *) id=guide;;
  esac
  for width in 920 300; do
    inkscape "$f" --export-width="$width" --export-filename="$A/evidence/$id-$name-$width.png"
  done
done
