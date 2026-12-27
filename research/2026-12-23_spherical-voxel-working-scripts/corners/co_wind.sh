#!/usr/bin/env bash
# Question 157k: does the vacuum's flicker wind a corner up by itself? (section 9MB): bash co_wind.sh [python]
# A run that is there already is left out, so it can be started again after a stop.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:-$PWD/out}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/wind_$(echo "$*" | sed 's/ /_/g; s/=//g')"; [ -e "$L.done" ] || { "$PY" -B co_wind.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
xargs -P 4 -I{} bash -c 'job {}' <<< "$(
for n in ports2 foam2 1 2 3; do for d in 0 1 2; do echo "many $n 3 $d each"; echo "many $n 3 $d"; done; done
for d in 0 1 2 3; do for n in four ports4; do echo "one $n 3 -1 $d"; done; done
for n in ports2 foam2 1; do for d in 0 1; do echo "many $n 3 $d each opposite"; done; done
for n in ports2 foam2 1 2 3; do for d in 0 1; do echo "many $n 3 $d seams"; done; done
for d in 0 1; do for n in four ports4; do echo "one $n 3 1 $d"; echo "one $n 3 -1 $d stiff=0.1"; done; done
for n in ports2 foam2 1; do for d in 0 1 2; do echo "many $n 3 $d new"; echo "many $n 3 $d new stiff=0.2"; done; for d in 0 1; do echo "many $n 3 $d stiff=0.2"; echo "many $n 3 $d seed stiff=0.2"; done; done
)"
# Without a line, added after the runs above were seen: signs that don't settle, other prices, smaller new places, how stiff is too stiff, a hot start
xargs -P 4 -I{} bash -c 'job {}' <<< "$(
for n in ports2 foam2 1; do for s in 0 0.2 0.6; do echo "many $n 3 0 hot stiff=$s"; done; for k in 0 1; do echo "many $n 3 0 new steps=$k stiff=0.2"; done; done
for s in 0.4 0.6 0.8 1.2; do echo "many ports2 3 0 new steps=0 stiff=$s"; done
for n in ports2 1; do for s in 0.02 0.05 0.1; do echo "many $n 3 0 new stiff=$s"; done; for s in 0.001 0.005 0.02; do echo "many $n 3 0 stiff=$s"; done; done
for n in ports2 foam2 1; do echo "many $n 3 0 own"; done
for n in ports2 foam2; do for p in 1.5 6; do echo "many $n $p 0"; done; done
)"
# After the independent check, its points tried again: ten minutes more
again() { L="$CO_OUT/log/wind_check_$(echo "$*" | sed 's/ /_/g')"; [ -e "$L.done" ] || { "$PY" -B co_wind_check.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: check $*"; }; }; export -f again
again two whole                                                 # four cores by itself
xargs -P 3 -I{} bash -c 'again {}' <<< "$(echo tilt; echo "two four"; echo "two ports4"; echo "own four 340 1"; echo "own ports4 340 1"; echo "own ports4 10 1")"
"$PY" -B co_wind_check.py table
