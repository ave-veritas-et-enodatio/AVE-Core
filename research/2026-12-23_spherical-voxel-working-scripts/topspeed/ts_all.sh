#!/bin/bash
# All numbers of question 259's third part, about twenty minutes on four cores. Usage: ts_all.sh [folder for the output]
set -e
cd "$(dirname "$0")"
export TS_OUT="${1:-$PWD/out}" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
mkdir -p "$TS_OUT"
run() { xargs -P 4 -L 1 sh -c 'python3 "$0" "$@" > "$TS_OUT/$(echo ${0%.py} $* | tr " " "_").txt"'; }
run <<'LIST'
ts_cap.py
ts_uneven.py
ts_check.py
LIST
run <<'LIST'
ts_balance.py alike cap floor
ts_balance.py area cap floor
ts_balance.py alike 1 floor
ts_balance.py area 1 floor
ts_balance.py alike cap kinds
ts_balance.py area cap kinds
ts_balance.py alike cap inertia
ts_balance.py area cap inertia
ts_balance.py alike all steps
ts_balance.py area all steps
ts_balance.py alike 1 kinds
ts_balance.py area 1 kinds
ts_balance.py alike 1 inertia
ts_balance.py area 1 inertia
ts_limit.py
ts_dressed.py alike cap
ts_dressed.py area cap
LIST
{ echo "ts_still.py"
  for w in alike area; do
    for r in .5 .7 .85 1 1.25 1.5 1.75 2; do echo "ts_map.py $w $r"; done
    echo "ts_foams.py kelvin $w cap"
    for f in 0 1 2; do for r in cap own 1; do echo "ts_foams.py $f $w $r"; done; done
  done
} | run
echo "all done"
