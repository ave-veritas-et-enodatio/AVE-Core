#!/usr/bin/env bash
# Everything in this folder, on four cores in some twenty minutes: bash co_all.sh [python]. The six-cornered piece with four electrons needs 3 GB a run.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:-$PWD/out}"; mkdir -p "$CO_OUT"
job() { "$PY" -B "$@" > "$CO_OUT/$(echo "$*" | sed 's/^co_//; s/\.py//; s/ /_/g').txt" 2>&1 || echo "failed: $*"; }; export -f job
side() { xargs -P "$1" -I{} bash -c 'job {}'; }
side 4 <<< "co_rule.py
co_electron.py cap
co_electron.py foams
co_electron.py whole
co_electron.py whole 1
$(for f in kelvin 1 2 3; do echo "co_balance.py sea $f"; done)
$(for c in 0 1 2 3 4; do echo "co_few.py levels $c"; done)"
side 4 <<< "co_balance.py sums
co_balance.py whole
co_balance.py rims
co_third.py sums
co_third.py unlocked
$(for s in 0 1 2 3 4 5 6; do echo "co_third.py patterns kelvin $s"; done; for s in 0 1 2 3 4; do echo "co_third.py patterns 1 $s"; done)
$(for p in four five six; do for h in 0 10; do echo "co_few.py trade $p $h"; done; done)
$(for A in 0 .3 .45 1 3; do for h in 0 10; do for e in 2 3; do echo "co_few.py alike four $e $A 10 0 .6 $h"; done; for e in 2 3 4; do echo "co_few.py alike five $e $A 10 0 .6 $h"; done; done; done)
$(for t in 2.4 5 10 30; do echo "co_few.py alike five 4 .3 10 0 $t 0"; done; for A in .1 .15 .2; do echo "co_few.py alike five 4 $A 10 0 .6 0"; done)
$(for A in .6 .8; do echo "co_few.py alike five 4 $A 10 0 .6 10"; done; for h in 1 2 3 5; do echo "co_few.py alike five 4 .3 10 0 .6 $h"; done)
$(for h in 0 10; do for d in 0 5; do echo "co_few.py alike six 2 .3 5 $d .6 $h"; done; done; for d in 0 1; do echo "co_few.py alike six 2 0 1 $d .6 0"; done)"
side 3 <<< "$(for e in 4 3; do for d in 0 1 2 3 4 5 6 7 8 9; do echo "co_few.py alike six $e .3 1 $d .6 0"; done; for d in 0 1 2 3 4; do echo "co_few.py alike six $e .3 1 $d .6 10"; done
for d in 0 1 2; do echo "co_few.py alike six $e .45 1 $d .6 0"; done; for d in 0 1; do echo "co_few.py alike six $e 0 1 $d .6 0"; done; done)
$(for A in .6 1; do for d in 0 1; do echo "co_few.py alike six 4 $A 1 $d .6 10"; done; echo "co_few.py alike six 4 $A 1 0 .6 0"; done)"
"$PY" -B co_picture.py; "$PY" -B co_table.py | tee "$CO_OUT/table.txt"
