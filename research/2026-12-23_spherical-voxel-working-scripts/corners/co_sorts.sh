#!/usr/bin/env bash
# Question 157t: which unit of turning can a light line's end carry at all? (section 9MH): CO_OUT=/some/new/place bash co_sorts.sh [python]
# About a minute on four cores. A run that is there already is left out, so it can be started again after a stop.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:?a place for the outputs}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/sorts_$1"; [ -e "$L.done" ] || { "$PY" -B co_sorts.py "$1" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $1"; }; }; export -f job
xargs -P 4 -I{} bash -c 'job {}' <<< "$(printf '%s\n' ties kelvin even price wire check hand energy)"
for x in speeds least steps; do job $x; done                    # these take four cores each by themselves
"$PY" -B co_sorts.py table
