#!/usr/bin/env bash
# Question 157v: every limit for what sits at a voxel's corner on one sheet, and one plain part that meets them all (section 9MI): CO_OUT=/some/new/place bash co_sheet.sh [python]
# Some hour and a half on four cores, 2 GB a run. A run that is there already is left out, so it can be started again after a stop.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:?a place for the outputs}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/sheet_$(echo "$*" | sed 's/ /_/g')"; [ -e "$L.done" ] || { "$PY" -B co_sheet.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
xargs -P 4 -I{} bash -c 'job {}' <<< "check
corner 0 1 2 5 10 20 30 45 60 90 120
trade 0.05 0.016
$(for n in four ports4; do for c in '0 0' '0.05 0' '0 0.016' '0.05 0.016'; do echo "once $n $c"; done; done)
$(for x in '0 0.2' '1 0.1' '1 0.3' '2 0.5' '3 0.05' '4 0.03' '5 0.25'; do echo "new ports4 0.05 0.005 1 2 $x"; done)"
while read -r x; do job $x; done <<< "first
dear 4 6
signs 0 120
body 0.05 0.004 2 4 0 5 $(seq -s " " 10 10 140)
gear 4 7 2.5 180
ports 4 4 .5 1 1.5 2
down 0.05 0.005 1.5 4 2 1 0.06 0.07 0.08 0.09 0.11 0.125 0.15 0.2
down 0.05 0.005 1.5 4 2 8 0.05 0.08
down 0.05 0.005 1.5 6 2 1-3 0.1
line edge 2 4 6 8
line six 2 4 6"                                                  # each of these takes four cores by itself
"$PY" -B co_sheet.py table && "$PY" -B co_sheet_picture.py
