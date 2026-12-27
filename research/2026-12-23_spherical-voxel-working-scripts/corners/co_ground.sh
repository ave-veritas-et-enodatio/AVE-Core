#!/usr/bin/env bash
# Question 157j: can a new corner come in without leaving a trace, and does it need a ground? (section 9MA): bash co_ground.sh [python]
# Some twenty-five minutes on four cores, 5 GB. A run that is there already is left out, so it can be started again after a stop.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:-$PWD/out}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/ground_$(echo "$*" | sed 's/[ :]/_/g')"; [ -e "$L.done" ] || { "$PY" -B co_ground.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
xargs -P 4 -I{} bash -c 'job {}' <<< "none four
none ports4
plain wall 1
lot four 1
lot ports4 1
$(for l in cos square; do echo "cost $l ports4 0.25 0.5"; echo "cost $l four 0.25 0.5 1 2 4 8"; echo "trade $l four 0.25 0.5 1 2 4 8"; echo "grow corners $l four 0.25"; for T in 0.25 0.5; do echo "grow voxels $l four $T"; done; done)
weak cos four 0.25 0.05
weak cos four 0.25 0.01"
"$PY" -B co_ground_picture.py; { "$PY" -B co_table.py ground; echo "   checks"; cat "$CO_OUT"/log/ground_{none,plain}_*.txt; } | tee "$CO_OUT/table_ground.txt"
# what the blind check of 27 December asked, tried again: some fifteen minutes more, at most 1.5 GB a run
check() { L="$CO_OUT/log/ground_check_$(echo "$*" | sed 's/[ :]/_/g')"; [ -e "$L.done" ] || { "$PY" -B co_ground_check.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f check
xargs -P 4 -I{} bash -c 'check {}' <<< "kept ports4
seam 3
seam 4
halves ports4 0.02 4 0 0.1 0.2 0.3 0.4 0.5 0.75 1
way ports4 0.02 none 0 4 0 0.05 0.1 0.15 0.2 0.3 0.4 0.5 0.75 1
way ports4 0.02 stays 0.02 4 0 0.05 0.1 0.15 0.2 0.3 0.4 0.5 0.75 1
way ports4 0.02 stays 0.002 4 0 0.05 0.1 0.15 0.2 0.3 0.4 0.5 0.75 1
way ports4 0.02 goes 2 4 0 0.05 0.1 0.15 0.2 0.3 0.4 0.5 0.75 0.9 1
way ports4 0.25 none 0 4 0 0.1 0.2 0.3 0.4 0.5 0.75 1
way ports4 0.25 stays 0.05 4 0 0.1 0.2 0.3 0.4 0.5 0.75 1
way ports4 0.25 stays 0.25 4 0 0.1 0.2 0.3 0.4 0.5 0.75 1"
cat "$CO_OUT"/log/ground_check_*.txt > "$CO_OUT/table_ground_check.txt"
