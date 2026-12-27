#!/usr/bin/env bash
# Question 157r: what does a change of neighbors ask of the count at a corner? (section 9MG): CO_OUT=/some/new/place bash co_recut.sh [python]
# Some two minutes on four cores. A run that is there already is left out, so it can be started again after a stop.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:?a place for the outputs}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/recut_$(echo "$*" | sed 's/ /_/g')"; [ -e "$L.done" ] || { "$PY" -B co_recut.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
xargs -P 4 -I{} bash -c 'job {}' <<< "$(printf '%s\n' signs both weight 'drift evened 24 1 12' 'drift fell 24 1 12' 'born evened 24 1 20' 'born fell 24 1 20' 'alone evened 24 1 12' 'alone fell 24 1 12' 'film evened 24 1' toss onerule check)"
"$PY" -B co_recut.py sums > "$CO_OUT/table_recut.txt"
