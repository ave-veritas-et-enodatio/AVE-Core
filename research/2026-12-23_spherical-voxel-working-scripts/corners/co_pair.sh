#!/usr/bin/env bash
# Questions 157p and 157l: is "never two alike at one corner" a rule or only a price, and what must a corner hold inside? (section 9ME): bash co_pair.sh [python] [runs at a time]
# About two hours on four cores, up to 4 GB a run. A run that is there already is left out, so it can be started again after a stop. Then: python co_table.py pair; python co_pair_picture.py 12 19 (the independent check)
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:-$PWD/out}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/$(echo "$*" | sed 's/\.py//; s/ /_/g; s/:/-/g')"; [ -e "$L.done" ] || { "$PY" -B "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
xargs -P "${2:-4}" -I{} bash -c 'job {}' <<< "$(
echo "co_pair.py known"; echo "co_pair.py inside"; echo "co_pair_box.py check"; echo "co_pair.py ends 24"; echo "co_pair.py room 24"; for a in 2 3 4; do echo "co_pair.py hand $a 24"; done
# the two endless nets, all connected pieces: at most one open pair at a time, then any number, then with the electric push alone, then a price that does not ask how the half units stand
C="3:0:inf 3:0:12 3:0:24 3:6:inf 3:6:24 3:6:48 6:0:inf 6:0:36 6:0:72"; F="3:0:0 3:.1:.1 6:0:0 6:.1:.1 3:0:12 3:0:24 6:0:36"; P="3:.1:.1 6:.1:.1"; S="3:24:24 3:48:48 3:96:96"
for w in "-- 1" "++ -1" "++ 1"; do
  for net in kelvin ports; do for s in 1 2 3; do echo "co_pair.py pieces $net $s 1 $w 1 0 1 $C"; echo "co_pair.py pieces $net $s 1 $w 1 0 1 $S"; done; done
  for p in $(seq 0 15); do echo "co_pair.py pieces kelvin 4 1 $w 1 $p 16 $C"; done; for p in $(seq 0 6); do echo "co_pair.py pieces ports 4 1 $w 1 $p 7 $C"; done
  echo "co_pair.py pieces kelvin 4 1 $w 1 11 16 $S"; for p in $(seq 0 6); do echo "co_pair.py pieces ports 4 1 $w 1 $p 7 $S"; done
done
for w in "-- 1" "++ -1" "++ 1" "+- 1" "+- -1"; do
  for net in kelvin ports; do for s in 1 2; do echo "co_pair.py pieces $net $s 8 $w 1 0 1 $F"; done; done
  for p in 0 1 2 3 4; do echo "co_pair.py pieces kelvin 3 8 $w 1 $p 5 $F"; done; for p in 0 1 2; do echo "co_pair.py pieces ports 3 8 $w 1 $p 3 $F"; done
done
for w in "-- 1" "+- 1" "+- -1"; do
  for net in kelvin ports; do for m in 1 2; do for s in 1 2 3; do echo "co_pair.py pieces $net $s $m $w 1 0 1 $P"; done; done; done
  for p in $(seq 0 6); do echo "co_pair.py pieces ports 4 1 $w 1 $p 7 $P"; done
done
for w in "-- 1" "+- -1"; do                                 # with positrons alike the way without a turn lies higher, so it isn't worked any further
  for p in $(seq 0 6); do echo "co_pair.py pieces ports 4 2 $w 1 $p 7 $P"; done; for p in $(seq 0 7); do echo "co_pair.py pieces kelvin 4 1 $w 1 $p 8 $P"; done
done
for w in "-- 1" "++ -1" "++ 1"; do echo "co_pair.py electron ports4 1 $w 1 1 all 3.25:0:inf 3.25:0:26 3.25:0:52"; done
# small nets closed on themselves: all ring signs with open pairs barred, then the best ones with open pairs let in
for w in "-- 1" "++ -1" "++ 1" "+- 1" "+- -1"; do echo "co_pair.py closed ports4 0 $w 1 0 1 3:0:inf"; done
B="3:0:12 3:0:24 3:0:48 3:6:24 3:6:48 3:.1:.1 3:0:0 3:0:0:.5 3:0:0:.3333 3:0:0:.2 3:0:0:.1"
echo "co_pair_box.py ports4 8 -- 1 0 29 $B"; echo "co_pair_box.py ports4 8 ++ -1 0 30 $B"; echo "co_pair_box.py ports4 8 +- 1 0 30 3:.1:.1"; echo "co_pair_box.py ports4 8 +- -1 0 30 3:.1:.1"
echo "co_pair_box.py ports4 1 -- 1 0 29 3:0:12 3:0:24"; echo "co_pair_box.py ports4 1 ++ -1 0 30 3:0:12 3:0:24"
for w in "-- 1" "+- 1" "+- -1"; do echo "co_pair.py closed whole 0 $w 1 0 1 3:0:inf"; done
for r in "1 -- 1 0 13" "1 -- 1 0 12" "1 +- 1 0 1" "1 +- 1 0 0" "1 +- -1 0 0" "1 +- -1 0 1" "2 -- 1 0 13" "2 +- 1 0 1" "2 +- -1 0 0"; do echo "co_pair_box.py whole $r 3:.1:.1"; done
echo "co_pair_box.py whole 1 -- 1 0 13 3:0:6 3:0:12"; echo "co_pair_box.py whole 1 ++ -1 0 0 3:0:6 3:0:12"
# a second road to the endless nets: one box with every twist
for w in "-- 1 0" "++ -1 5" "++ 1 5" "++ -1 0"; do echo "co_pair_twist.py ports4 0 $w 4 3:0:0 3:6:0 6:0:0"; done
T="3:0:12 3:0:24 3:6:24 3:6:48"; for w in "-- 1 0" "++ -1 5" "++ 1 5"; do echo "co_pair_twist.py ports4 8 $w 4 $T"; echo "co_pair_twist.py ports4 8 $w 4 3:.1:.1 6:0:36 6:0:72 6:.1:.1"; done
echo "co_pair_twist.py ports4 8 ++ -1 0 4 3:0:12 3:0:24 3:.1:.1"; for w in "+- 1 5" "+- -1 5" "+- 1 0" "+- -1 0" "-- 1 5"; do echo "co_pair_twist.py ports4 8 $w 4 $P"; done
echo "co_pair_twist.py ports4 1 ++ -1 5 4 3:0:12 3:0:24"; echo "co_pair_twist.py ports4 1 -- 1 0 4 3:0:12 3:0:24"
for w in "-- 1 0" "++ -1 13" "++ 1 14"; do echo "co_pair_twist.py kelvin 1 $w 2 3:0:12"; echo "co_pair_twist.py kelvin 1 $w 2 3:0:24"; done
)"
