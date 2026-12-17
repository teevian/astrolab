#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
if [[ -f ../../exp/scripts/project_log.py ]]; then
    (cd ../.. && python3 exp/scripts/project_log.py render)
fi
bin="${TECTONIC:-$(command -v tectonic || true)}"
if [[ -z "$bin" ]]; then bin="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/tectonic/tectonic"; fi
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [[ -x "$bin" ]]; then
    "$bin" "$@" --outdir "$work" main.tex
else
    for pass in 1 2; do xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory="$work" main.tex; done
fi
cp "$work/main.pdf" main.pdf
