#!/usr/bin/env bash
# Question 157r: what does a change of neighbors ask of the count at a corner? (section 9MG): CO_OUT=/some/new/place bash co_recut.sh [python]
# Some two minutes on four cores. A run that is there already is left out, so it can be started again after a stop.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:?a place for the outputs}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/recut_$(echo "$*" | sed 's/ /_/g')"; [ -e "$L.done" ] || { "$PY" -B co_recut.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
xargs -P 4 -I{} bash -c 'job {}' <<< "$(printf '%s\n' signs both weight 'drift evened 24 1 12' 'drift fell 24 1 12' 'born evened 24 1 20' 'born fell 24 1 20' 'alone evened 24 1 12' 'alone fell 24 1 12' 'film evened 24 1' toss onerule check)"
"$PY" -B co_recut.py sums > "$CO_OUT/table_recut.txt"
# what the independent check of 27 December asked (S3, S4, S9), tried again: some three minutes more
check() { L="$CO_OUT/log/recut_check_$(echo "$*" | sed 's/[ :]/_/g')"; [ -e "$L.done" ] || { "$PY" -B co_recut_check.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f check
xargs -P 4 -I{} bash -c 'check {}' <<< "$(for r in flip plus_ep plus_ud plus_all one oneeach; do for n in 0 1; do echo "place $r $n voxel 10000"; done; for n in 0 1 2; do echo "place $r $n swap 100 10000"; done; done
for f in 0 1 2; do echo "grow $f lot"; echo "grow $f best"; done
for m in 4 5 6; do echo "one $m bare 8"; echo "one $m swell 8"; done
for n in 60 200 400; do echo "reach $n 0 lot"; echo "reach $n 1 lot"; done
echo "reach 60 0 best"; echo "reach 200 0 best"
echo positron)"
cat "$CO_OUT"/log/recut_check_{place,grow,one,reach,positron}*.txt > "$CO_OUT/table_recut_check.txt"; "$PY" -B co_recut_check.py gather
