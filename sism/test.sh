#!/bin/bash
set -eo pipefail

root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
source "$root/mesa-env.sh"
mkdir -p "$root/.runs"
run="$(mktemp -d "$root/.runs/smoke.XXXXXX")"
mkdir "$run/src" "$run/make"
cp "$root/inlist" "$root/inlist_pgstar" "$root/gyre.in" \
   "$root/history_columns.list" "$root/profile_columns.list" "$root/mk" "$run/"
cp "$root/src/run.f90" "$root/src/run_star_extras.f90" "$run/src/"
cp "$root/make/makefile" "$run/make/"
awk '
    /^[[:space:]]*&controls[[:space:]]*$/ {print; print "    max_model_number = 20"; next}
    /^[[:space:]]*max_model_number[[:space:]]*=/ {next}
    {print}
' "$root/inlist_project" > "$run/inlist_project"

cd "$run"
echo "Test directory: $run"
echo 'Compiling MESA...'
./mk > build.log 2>&1
echo 'Running 20 evolutionary models...'
./star > run.log 2>&1
grep -Eq '^[[:space:]]*termination code[[:space:]]*:[[:space:]]*max_model_number' run.log
test -s solar.mod
test -s solar.profile
test -s solar.mesa
awk '
    $1=="model_number" {data=1; next}
    data && $1 ~ /^[0-9]+$/ {last=$1}
    END {if(last!=20) exit 1; print "MESA: " last " models"}
' LOGS/history.data

echo 'Computing GYRE frequencies...'
"$GYRE_DIR/bin/gyre" gyre.in > gyre.log 2>&1
test -s freqs_summary.txt
awk '
    /Re\(freq\)/ { for(i=1;i<=NF;i++) {
        if($i=="Re(freq)") freq=i
        if($i=="l") degree=i
    }; next }
    freq && degree && NF && $freq ~ /^[+-]?[0-9.]+([Ee][+-]?[0-9]+)?$/ {
        if($freq<=0) exit 1
        counts[$degree]++; total++
    }
    END {
        if(!counts[0] || !counts[1] || !counts[2] || !counts[3]) exit 1
        printf "GYRE: %d frequencies (l=0: %d, l=1: %d, l=2: %d, l=3: %d)\n",total,counts[0],counts[1],counts[2],counts[3]
    }
' freqs_summary.txt
echo 'MESA/GYRE smoke test passed.'

