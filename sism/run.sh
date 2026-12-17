#!/usr/bin/env bash
set -eo pipefail

if [ "$#" -ne 1 ]; then
    echo "Usage: bash run_model.sh <model>" >&2
    exit 1
fi

root="$(cd -- "$(dirname -- "$0")" && pwd)"
source "$root/mesa-env.sh"
cd "$root/models/$1"

./mk
./rn 2>&1 | tee run.log

if ! grep -Eq 'termination code[[:space:]]*:[[:space:]]*max_age' run.log; then
    echo "MESA did not report reaching max_age. Check run.log." >&2
    exit 1
fi