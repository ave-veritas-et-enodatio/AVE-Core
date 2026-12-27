#!/usr/bin/env bash
# Question 157q: does the flip rule still cost the vacuum least at uneven corners? (section 9MF): CO_OUT=/some/new/place bash co_uneven.sh [python]
# Some two hours on four cores; the whole voxels (box) take 2.4 GB each. A run that is there already is left out, so it can be started
# again after a stop. The parts of rivals and net make some 14 MB: give CO_OUT a place of its own. Only their sums (uneven_sums.json) are kept in out/.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:?a place for the outputs}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/uneven_$(echo "$*" | sed 's/ /_/g')"; [ -e "$L.done" ] || { "$PY" -B co_uneven.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
FOAMS="$(for k in evened fell; do for s in 0 1; do for t in area length; do echo "$k 12 $s $t"; done; done; done)"
xargs -P 4 -I{} bash -c 'job {}' <<< "$(
echo hand; echo "corners 1000"
while read -r k n s t; do echo "signs $k $n $s $t"; echo "ports $k $n $s $t $s"; done <<< "$FOAMS"
while read -r f; do for x in 1 2; do for p in 0 1 2 3 4 5 6 7 8 9; do echo "rivals $f $x $p 10"; done; done; done <<< "$FOAMS"
)"
RIVALS=("--+ 1" "--+ -1" "+-+ 1" "+-+ -1")
xargs -P 4 -I{} bash -c 'job {}' <<< "$(for t in length area; do for d in 2 1 3; do for w in "${RIVALS[@]}"; do echo "box $d $t $w low 4"; done; done; done)"
# Without a line, added after the first runs were seen: the even voxel, the same with one strong seam, the third rival; the endless nets of the stretched voxels,
# a seam that is all but gone, why some corners break the first condition, how ends run if positrons step the other way at some seams, fast electrons
xargs -P 4 -I{} bash -c 'job {}' <<< "$(
for w in "${RIVALS[@]}" "+-- 1" "+-- -1"; do echo "box 0 area $w every"; done
for w in "${RIVALS[@]}"; do echo "box strong100 area $w low 4"; for t in 3 10 30; do echo "box strong$t area $w low 1"; done; done
for t in length area; do for d in 2 1 3; do for m in 1 -1; do echo "box $d $t +-- $m low 2"; done; done; done
)"
xargs -P 4 -I{} bash -c 'job {}' <<< "$(
echo "fog 64 24"; echo "rooms 1000"; echo "creep evened 12 0 area"; echo "creep fell 12 1 length"; echo "gone .75 3 4 5 6"; echo "gone 8 10 30 100"
for x in "1 length +-+ -1" "2 length --+ 1" "3 length --+ 1" "1 length --+ 1" "2 length +-+ -1"; do for p in 0 1; do echo "net $x $p 2"; done; done
for w in "+-+ 1" "--+ 1" "+-+ -1" "--+ -1"; do for t in .75 3 10 30 100; do echo "swap $t $w"; done; done
)"
"$PY" -B co_uneven_ports.py term > /dev/null; "$PY" -B co_uneven_ports.py corners 1000 > /dev/null    # what two ports of one corner lose, added after
"$PY" -B co_uneven.py pack > /dev/null; "$PY" -B co_table.py uneven > "$CO_OUT/table_uneven.txt"; "$PY" -B co_uneven_picture.py
