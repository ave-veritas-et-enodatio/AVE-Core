#!/usr/bin/env bash
# Everything in this folder, on four cores in some twenty minutes: bash ht_all.sh [python]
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
# the lines of section 8 of the test note (Q1863 to Q1867), and what was looked at after them: the trade in a crowded voxel, and other ways to pull
side 4 <<< "$(for m in A B C; do for d in 0 15; do echo "ht_count.py 5 $m $d $((d+15))"; done; done; for m in B C; do for d in 0 4; do echo "ht_count.py 6 $m $d $((d+4))"; done; done)
$(for n in 2 4 6; do echo "ht_count.py 4 B 0 20 $n"; done)
ht_count.py 4 A 0 10 2
$(for z in 5 6 8; do echo "ht_count.py walk $z"; done; for z in 5 6; do echo "ht_turn.py $z"; done)
ht_crowd.py why
ht_three.py
ht_dark.py
ht_dark.py crowd
ht_order.py
$(for m in X A B; do for e in 2 3; do echo "ht_more.py 4 $m $e 5"; done; for e in 2 3 4; do echo "ht_more.py 5 $m $e 5"; done; done)
ht_more.py 6 B 3 2
ht_more.py 6 B 4 2
$(for a in '5 2 like' '5 2 unlike' '6 2 like' '7 2 like'; do echo "ht_arrows.py $a"; done)
ht_crowd.py draw A 0 200
ht_crowd.py draw A 1 200
ht_crowd.py draw A 2 60
ht_crowd.py exact B 0 0 1
$(for p in 0 1 2 3; do echo "ht_crowd.py exact B 1 $p 4"; echo "ht_crowd.py exact B 2 $p 4"; echo "ht_crowd.py draw B 3 250 $p"; done)
$(for k in near8 near16 far4 far16 thread loop ring turned turned2 bisector normal; do echo "ht_pulls.py $k 150"; done)"
side 2 <<< "ht_count.py 6 A 0 2
ht_count.py 6 A 2 4"
job ht_crowd.py table; "$PY" -B ht_picture.py
"$PY" -B ht_table.py | tee out/table.txt
