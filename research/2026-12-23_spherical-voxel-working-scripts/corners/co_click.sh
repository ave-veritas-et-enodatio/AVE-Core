#!/usr/bin/env bash
# Questions 157g and 157h, how exact a corner's click has to be and what two ends do at one and the same corner (section 9CY): bash co_click.sh [python] [light]
# light: only the first list, some twenty minutes on four cores. A run that is there already is left out, so it can be started again after a stop.
# The second list takes 3 to 5 GB and up to an hour a run, so three at a time.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:-$PWD/out}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/$(echo "$*" | sed 's/^co_//; s/\.py//; s/[ :]/_/g')"; [ -e "$L.done" ] || { "$PY" -B "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
side() { grep . | xargs -P "$1" -I{} bash -c 'job {}'; }
there="120 105 90 75 60" back="120 135 150 165"
side 4 <<< "co_corner.py through 0 45 60 75 90 105 120 135 150 165 180
co_corner.py touch 20
co_corner.py worst 120 120 0 90 150 0 90 150 10 90 150 20 90 150 25 90 150 30 90 150 35
co_gear.py share
co_gear.py table
co_gear.py level 3
co_kinds.py check
co_kinds.py 8 16 8 6 4 3 2 1.5 1.2247 1 0.6124
co_kinds.py 10 2 1.2247 0.6124
co_kinds.py 12 0.6124
co_corner.py alike ports 0 2 3 4 5
co_corner.py alike kelvin 0 1 2 3 4
co_corner.py unlike ports 2 3 4 5
$(for f in 1 2 3; do echo "co_loose.py many $f 60 75 90 105 120 135 150 165"; done)
co_loose.py alike 3 6
co_loose.py alike 3 6 room
co_loose.py alike 6 prism room
co_loose.py four 3 6
co_loose.py hands 3 6
co_loose.py kept four 2 3 0 2 $there 45 30 15 $back 180 tight
co_loose.py crooked four 2 3 0 2 20 25
$(for p in 3 6; do for h in "" " hands"; do echo "co_loose.py crooked whole 2 $p 1 1 20 25 room$h"; done; done)
$(for m in 2 0; do for p in 3 6; do for c in 1 2; do echo "co_loose.py kept whole $m $p $c 1 $there 45 $back room tight"; done; done; done)"
[ "$2" = light ] && exit
side 3 <<< "$(for c in 1 2; do echo "co_loose.py kept whole 2 6 $c 1 $there $back"; echo "co_loose.py kept whole 0 6 $c 1 $there $back"; echo "co_loose.py kept whole 2 6 $c 1 $there $back plus"; done)
$(for c in 0 3; do echo "co_loose.py kept whole 2 3 $c 10 $there 15"; echo "co_loose.py kept whole 2 3 $c 10 $back"; echo "co_loose.py kept whole 0 3 $c 6 $there"; echo "co_loose.py kept whole 0 3 $c 6 $back"; done)
co_loose.py kept prism 2 6 0 1 120 105 90 120 135 150 room"
"$PY" -B co_click_picture.py; "$PY" -B co_table.py click | tee "$CO_OUT/table_click.txt"
