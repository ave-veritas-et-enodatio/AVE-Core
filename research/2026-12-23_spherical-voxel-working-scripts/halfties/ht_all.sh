#!/usr/bin/env bash
# Everything in this folder, on four cores in some six minutes: bash ht_all.sh [python]
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1; mkdir -p out
job() { "$PY" -B "$@" > "out/$(echo "$*" | sed 's/^ht_//; s/\.py//; s/ /_/g').txt" 2>&1 || echo "failed: $*"; }; export -f job
side() { xargs -P "$1" -I{} bash -c 'job {}'; }
job ht_one.py held 8 A &                                   # needs some 8 GB, so only light ones run beside it
side 3 <<< "ht_same.py
ht_price.py even A 40
ht_one.py held 8 B
ht_one.py held 8 C
ht_one.py held 9 B
ht_one.py held 9 C
$(for m in A B C; do echo "ht_price.py crowd $m $([ $m = A ] && echo 3 || echo 40)"; for z in 4 5; do echo "ht_two.py $z $m 0 60"; done; for z in 4 5 6; do echo "ht_one.py vacuum $z $m"; done; done)
$(for m in B C; do echo "ht_price.py even $m 40"; for z in 8 9; do echo "ht_one.py vacuum $z $m"; done; done)"
wait
side 4 <<< "$(for m in A B C; do echo "ht_price.py firm $m"; for d in 0 3 6 9; do echo "ht_two.py 6 $m $d $((d+3))"; done; done)
ht_one.py vacuum 8 A
ht_one.py held 9 A"
"$PY" -B ht_table.py | tee out/table.txt
