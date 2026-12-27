#!/usr/bin/env bash
# Question 157m: does the flip rule still win where walls have five sides? (section 9MC): bash co_five.sh [python] [runs at a time]
# Half an hour on four cores. A run that is there already is left out, so it can be started again after a stop. Then: python co_table.py five
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:-$PWD/out}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/five_$(echo "$*" | sed 's/ /_/g; s/=//g')"; [ -e "$L.done" ] || { "$PY" -B co_five.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
xargs -P "${2:-4}" -I{} bash -c 'job {}' <<< "$(
echo nets; echo "carried 3 6"; echo "hand .25 .75 1.5"; for n in 3 4 5; do echo "wall $n 3 6"; done
echo "exact 3 6"
for s in "" other; do for p in 0 1 2; do echo "pieces +-+ 5 $p 3 3 6 $s"; done; done
for s in "" other; do for w in +-+ +--; do echo "pieces $w 4 0 1 3 6 plain $s"; done; for p in 0 1; do echo "real +-+ 4 $p 2 3 6 $s"; done; done
echo "closed --- 0 1 3"; echo "closed +-+ 0 8 3 other"       # the smallest whole foam under another name, so eight levels are enough
for s in "" other; do for w in --+ +--; do echo "pieces $w 4 0 1 3 6 $s"; done; done
for w in mmm mmp pmm pmp; do echo "wall 6 =$w 3 6"; done; echo "wall 6 =pmp chair 3 6"
)"
# After the independent check, its points tried again: eight minutes more on four cores
again() { L="$CO_OUT/log/five_check_$(echo "$*" | sed 's/ /_/g')"; [ -e "$L.done" ] || { "$PY" -B co_five_check.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: check $*"; }; }; export -f again
xargs -P "${2:-4}" -I{} bash -c 'again {}' <<< "$(echo "closed whole 3 6"; echo "closed voxel 3 6"; echo "nobody 3 0"; echo "nobody 3 1")"
