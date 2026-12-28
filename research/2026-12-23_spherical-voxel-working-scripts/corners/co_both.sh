#!/usr/bin/env bash
# Question 157y: does a voxel's corner that has neither half of the flip rule get both by itself (section 9MK): CO_OUT=/some/new/place bash co_both.sh [python]
# Several hours on four cores. Later blocks start from the best mounts that earlier ones found, so their order matters. A run that is there already is left out, so it can be started again
# after a stop. The last block takes 5 GB. out/ holds all outputs.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:?a place for the outputs}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/$(echo "$*" | sed 's/ /_/g' | cut -c1-200)"; [ -e "$L.done" ] || { "$PY" -B "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
all() { xargs -P "$1" -I{} bash -c 'job {}'; }
# corner net around pairs starts way:degrees ...
at() { for x in "${@:5}"; do echo "co_both.py corner $1 $2 ${x%%:*} ${x#*:} $3 $4"; done; }
both() { for d in "$@"; do echo "+:$d -:$d"; done; }

job co_both.py signs whole 4
job co_both.py signs kelvin 4
all 4 <<< "co_both.py check
co_odd.py check
co_both_hand.py seams
co_both_hand.py patches
co_both_hand.py stars"

# the test lines: any phase at the ports of a corner that isn't finished
all 4 <<< "$(for n in whole kelvin; do at $n finished 2 '1 2' $(both 0 20 40 50 60 70 80 100 120); done)
$(for s in 0 1 2 3; do at kelvin plain 2 $s $(both 0 120); done)"
all 4 <<< "$(at kelvin finished 3 p2 $(both 0 40 50 60 120)) 
$(at whole finished 0 p2 $(both 0 60 120))
$(at kelvin plain 3 p2 +:0)"
all 3 <<< "$(at kelvin finished 4 p3 +:0 +:40 +:120 -:0 -:50)
$(at kelvin plain 4 p3 +:0)"

# straight ports, one closed voxel
all 4 <<< "$(at kelvin finished-straight 2 '1 2 3' $(both 0 120))
$(at kelvin plain-straight 2 '1 2 3' $(both 0 120))
$(at kelvin finished-straight 2 '1 2' +:20 +:30 +:40 +:50 +:60 -:30 -:40 -:50 -:60 -:90)
$(at whole finished-straight 2 '1 2' +:0 +:15 +:30 +:60 +:120 -:0 -:30 -:60)
co_both.py body whole + .05 .1 .005 1 2 0 5 10 20 30 45
co_both.py body whole - .05 .1 .005 1 2 120 60 30 20 10 0
co_both.py rules kelvin 1 2 + n+ 0 5 10 20
co_both.py rules whole 2 2 + n+ 0 20
co_both.py rules whole 3 2 + n+ 0
$(for k in 1 2; do for w in + -; do echo "co_both.py kinds whole $k 2 $w 0 20 40 60 90 120"; done; done)
co_both.py kinds whole 3 2 + 0 20 40 60 90
co_both.py kinds whole 3 2 - 0 20 40 60 120
$(for x in '+ 0' '+ 30' '- 30' '- 60' '- 120'; do echo "co_both.py kinds whole 2 3 $x"; done)"
all 4 <<< "$(at kelvin finished-straight 3 p2 +:0 +:20 +:30 +:40 +:120 -:0 -:30 -:40 -:60 -:90 -:120)
$(at whole finished-straight 0 p2 +:0 +:15 +:30 +:60 +:120 -:0 -:30 -:60)
co_both_hand.py slant whole 2 0 20 40 60 90 120
co_both_hand.py slant kelvin 2 20 30 40"

# what a port may add, all corners plain
all 4 <<< "co_both.py even whole none + 0 2 0 1 2 3
$(for s in none light alike any twist; do echo "co_both.py even kelvin $s + 0 3 1 2 3"; done)
co_both.py even kelvin signs + 0 2 1 2 3 4 5 6 7 8
co_both.py even kelvin signs.n+ + 0 2 1 2 3 4 5 6 7 8 9 10 11 12
co_both.py even kelvin none.n+ + 0 2 0 1 2 3 4 5 6
co_both.py even kelvin light.n+ + 0 2 1 2 3 4 5 6
$(for s in none none.n+ light light.n+ signs signs.n+ alike any twist; do echo "co_both_hand.py product $s 40"; done)
co_both_hand.py free kelvin spin 4
co_both_hand.py free kelvin both 5
co_both.py ports whole + 2 none 0 1 2 3
co_both.py ports whole - 2 none 1 2 3
co_both.py ports kelvin + 2 none 0 1
co_both_hand.py signs 12"
all 2 <<< "$(for s in signs signs.n+; do echo "co_both.py even kelvin $s + 0 2 m0 m1 m2 m3 m4"; done)"
all 2 <<< "$(for s in signs signs.n+; do echo "co_both.py even kelvin $s + 0 3 p2 m0"; done)"
all 4 <<< "co_both.py even kelvin signs + 0 3 p2 1 2 3 4
co_both.py even kelvin signs.n+ + 0 3 p2 1 2 3
co_both.py even kelvin none.n+ + 0 3 p2
co_both.py even kelvin light.n+ + 0 3 p2"
all 2 <<< "$(for s in signs none.n+ light.n+; do echo "co_both.py even kelvin $s + 0 4 p3"; done)"

# 24 kinds, and a few, on one corner with its four seams
TURNS="5 10 15 20 25 30 35 40 45 50 55 60 70 80 90 105 120"
all 4 <<< "co_both.py crowd 24 + 0 0 0 -.5 26 0 30 60 90 120
co_both.py crowd 24 - 0 0 0 -.5 26 0 30 60 90 120
$(for J in 1 2 .2 5; do echo "co_both.py crowd 24 - .05 $J .005 3.5 18 0 2 5 10 20 30 45 60"; done)
$(for j in .5 1 1.5 2 2.5; do echo "co_both.py gear 24 - $j 22 $TURNS"; done)
$(for x in '1 0' '1 1' '1.5 0' '2 0' '.7 0' '.7 1' '.5 0'; do echo "co_both.py free 24 .05 ${x% *} .005 2.5 18 ${x#* }"; done)
co_both.py few 1 2 .05 .1 .005 1.5 0
$(for x in '.05 .1 .005' '.05 .18 .005' '.1 .2 .01' '.05 .14 .01'; do echo "co_both.py few 2 2 $x 1.5 0"; done)
$(for w in + -; do for n in 0 1 2 3 4; do echo "co_both.py among $n 24 $w 0 0 0 -.5 18 0 10 20 30 40 50 60 90 120"; done; done)
$(for w in + -; do for n in 3 4; do for J in 1 1.5; do echo "co_both.py among $n 24 $w .05 $J .005 2 14 0 10 15 20 25 30 40 60 90 120"; done; done; done)
$(for J in 5 20; do echo "co_both.py among 4 24 - .05 $J .005 1 16 0 10 20 30 40 60 90 120"; done)
co_both.py among 4 24 + 0 0 0 -.5 22 0 10 20 30 40 60 90 120
co_both.py among 4 24 + .05 1 .005 2 22 0 10 20 30 60 120
co_both.py crowd 24 - .05 1 .005 1.5 24 0 10 30 60 120"

# patches of finished corners on one small closed net: overtaken by the means over closings below, kept for the record
for x in "whole 0 4" "whole 0 4 n+ n+" "whole 2 4" "whole 2 4 n+ n+" "whole 2 4 n+ q+" "whole 3 4" "kelvin 2 4" "kelvin 2 4 n+ n+" "kelvin 3 4" "kelvin 3 4 n+ n+" "kelvin 4 3"; do job co_both.py seeds $x; done

# the wide foam: one odd corner, then no corner or a few finished
job co_odd.py finished kelvin 3 0 2 4
for x in "3 2 free" "4 2 free" "4 0 2" "0 2 4" "0 2 4 free" "2 2 3 4" "3 3" "3 3 free"; do job co_odd.py finished kelvin $x; done
for x in "n+ 3 0 20 3 +:0 -:0 +:120" "n+ 3 2 20 4 +:0 +:20 +:40 +:120" "n+ 3 2 20 4 -:40 -:50 -:60 -:90" "q+ 3 2 20 4 +:0 +:20 +:40 +:60" "q+ 3 2 20 4 -:0 -:30 -:60 -:90 +:120" "q+ 3 2 20 4 -:40 -:50 +:50 +:30" \
         "n+ 4 2 6 3 p3 +:0 +:40 +:20" "q+ 4 2 6 4 p3 +:40 +:60 -:60 -:90"; do job co_odd.py path kelvin $x; done
all 3 <<< "$(for r in 'n+ none 2 2 25 0 1 2 3 4 5' 'q+ none 2 2 25 0 1 2' 'q+ none 2 2 25 0 3 4 5' 'q+ none 2 2 25 - 17 18 14 16' 'q+ none 2 2 25 01 1 2' 'q+ light 2 2 40 - 12 14 15 19'; do echo "co_odd.py some n+ $r"; done)"
all 3 <<< "$(for r in 'n+ none 3 2 25 0 p2' 'q+ none 3 2 25 0 p2 p2a' 'q+ none 3 2 25 - p2 p2a p2b' 'q+ none 3 2 25 01 p2' 'q+ light 3 2 10 - p2 p2a'; do echo "co_odd.py some n+ $r"; done)"
all 2 <<< "$(for r in 'q+ none 4 2 6 - p3' 'q+ none 4 2 6 0 p3'; do echo "co_odd.py some n+ $r"; done)"
# the other plain rules, and ports that may add a plus or minus; then the best mounts at other numbers of closings
all 3 <<< "$(for r in 'n- q+ none 2 2 25 - 0 1 2 3 4 5' 'q- q+ none 2 2 25 - 0 1 2 3 4 5' 'q- q+ none 2 2 25 - 6 7 8 9 10 11' 'q+ q+ signs 2 2 25 - m0 m1 m4' 'n+ q+ signs 2 2 25 - m1 m4'; do echo "co_odd.py some $r"; done)"
all 3 <<< "$(for r in 'n- q+ none 3 2 10 - p2' 'q- q+ none 3 2 10 - p2' 'q- q+ none 3 2 25 - p2a' 'q+ q+ signs 3 2 10 - p2' 'n+ q+ signs 3 2 10 - p2'; do echo "co_odd.py some $r"; done)"
all 2 <<< "$(for r in 'q- q+ none 4 2 6 - p3' 'q+ q+ signs 4 2 4 - p3'; do echo "co_odd.py some $r"; done)"
all 3 <<< "$(for r in 'n+_q+_none_2_2_25_-_17_18_14_16.json 0 3 4' 'n+_q+_none_3_2_25_-_p2_p2a_p2b.json 0 3' 'q-_q+_none_2_2_25_-_0_1_2_3_4_5.json 0 3 4' 'q-_q+_none_3_2_10_-_p2.json 0 3' 'q+_q+_signs_3_2_10_-_p2.json 0 3'
do echo "co_odd.py again odd_some_$r"; done)"
# mounts as found with fewer pairs: 27 ways to close, a test of what seeking them anew is worth, then all pairs
for x in "n+ 3 3 2 p3 +:0 +:40" "n+ 4 2 2 p3 +:0" "n+ 0 2 4 p4 +:0" "q+ 0 2 4 p4 +:40" "q+ 0 2 4 p3 -:40 -:60 -:90 +:20" "n+ 0 2 4 p4 +:40 +:20" "q+ 0 2 4 p3 +:0"; do job co_odd.py deep kelvin $x; done
"$PY" -B co_both_picture.py
