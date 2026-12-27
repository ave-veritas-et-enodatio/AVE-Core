#!/usr/bin/env bash
# Question 157w: how little must a corner hold to keep two electrons apart (section 9MJ), and the check of section 9ME tried again: CO_OUT=/some/new/place bash co_seats.sh [python]
# Some four hours on four cores. The runs of the last block take 10 GB each and go one after the other. A run that is there already is left out, so it can be started again after a stop.
# out/ holds all outputs but the nine of 'co_switch.py wp ...' (up to a megabyte each): their sums are there, and the parts can be made again in a few minutes each.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:?a place for the outputs}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/$(echo "$*" | sed 's/ /_/g' | cut -c1-200)"; [ -e "$L.done" ] || { "$PY" -B "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
WHOLE=switch_signs_whole_3_3_0_1_2_3.json; K0=switch_signs_kelvin_3_3_0_2_3.json; K1=switch_signs_kelvin_3_3_1.json; ALL="-4 -3 -2 -1 0 1 2 3 4 5 6 7 8"
xargs -P 4 -I{} bash -c 'job {}' <<< "co_seat.py check
co_seat.py seam
co_seat.py fit
$(for k in 1 2 3; do echo "co_seat.py kinds $k .75 $ALL"; echo "co_seat.py kinds $k .75 10 20 40"; done)
co_seat.py kinds 1 .75 1.377 .381 0 -.5 -1 -1.5 -2
$(for k in 1 2 3 4; do echo "co_seat.py weakest $k"; done)
co_seat.py pieces kelvin 5 2 3 2 1.5 1
co_seat.py pieces ports 5 1 3 2 1.5 1
co_seat.py pieces ports 5 3 3=.2 3=.4 3=.6 2=.4 2=.6 2=.8 1.5=.4 1.5=.6 1.5=.8 1=.6 1=.8 1=1
$(for n in "wp 6 2" "kelvin 6 1" "ports 6 1"; do echo "co_seat.py pieces $n 3=.6 2=.7 1.5=.8 1=.9"; done)
co_seat_box.py check
co_seat_box.py price two 1.2 1.4
co_seat_box.py rest two 3 2 0
co_seat_box.py rest ports10 3 2 1.377 .5 0
co_seat_box.py wave two .38109 .1 100 .2 100 .4 100 .2 111
co_switch.py check all
co_switch.py exact
co_switch.py dear 10
co_switch.py dear 10 96
$(for f in "kelvin 3" "wp 12" "wp 60" "wp2 3" "evened1 3" "evened2 3" "fell1 3"; do echo "co_switch.py loss $f"; done)
co_switch.py signs whole 3 3 0 1 2 3
co_switch.py signs kelvin 3 3 0 2 3
co_switch.py signs kelvin 3 3 1
co_switch.py lone 2 10 20 40
co_switch.py lone 2 all
co_switch.py lone 1 all
$(for m in wall:24:--:1 wall:24:++:1 wall:24:++:-1 dear:48:0:0 dear:48:0:5 dear:48:2:8 dear:48:20:20 alone share:kelvin:ports4; do echo "co_heaps.py ${m//:/ }"; done)"
xargs -P 3 -I{} bash -c 'job {}' <<< "co_switch.py final 40 all 0 8 3 .3 $WHOLE
co_switch.py final 40 1 0 4 3 .3 $K1
co_switch.py final 40 2 0 2 3 .3 $K0
$(for i in 4 5 13 17 21 23; do echo "co_switch.py final 3$i 2 $i $((i + 1)) 3 .3 $K0"; done)
$(for l in .3 0; do for k in 0 1 2; do echo "co_switch.py wp 3 $l $k 3"; done; done)
$(for k in 0 1 2; do echo "co_switch.py wp 3 .3 $k 3 others"; done)
$(for k in 0 1; do echo "co_switch.py foam-rest wp 3 .3 4 160 $k 4"; done)
co_switch.py foam-best kelvin 3 .3 1 plain 8 1
co_switch.py foam-best kelvin 3 .3 1 plain 30 1 3 lot1
$(for r in "1 quarter" "-1 quarter" "-1 plain"; do echo "co_switch.py foam-best kelvin 3 .3 $r 6 1 3"; done)
$(for j in "kelvin 2 loss 40" "kelvin 2 one 40" "kelvin 2 lot0 40" "kelvin 1 loss 40" "kelvin 1 one 40" "wp 2 loss 60" "wp 1 loss 60"; do echo "co_waves.py foam $j"; done)"
for j in "wp-sum 3 .3 3" "wp-sum 3 .3 3 others" "wp-sum 3 0 3" "foam-best wp 3 .3 1 plain 14 3 3" "foam-best wp 3 .3 1 plain 40 3 3 lot1" "foam-best wp 3 .3 1 plain 40 3 3 lot2" \
         "foam-best wp 3 .3 -1 quarter 40 3 3 lot1" "closings switch_final_40_2_0_2_3_.3_$K0.json 2 3" "closings switch_final_40_1_0_4_3_.3_$K1.json 1 3"; do job co_switch.py $j; done
# 10 GB each
for j in "final 12 all 0 1 0 0 switch_final_40_all_0_8_3_.3_$WHOLE.json" "final 2 2 0 1 0 0 switch_final_40_2_0_2_3_.3_$K0.json" "final 1 1 0 1 0 0 switch_final_40_1_0_4_3_.3_$K1.json" \
         "nostep 3 0" "closings switch_final_40_2_0_2_3_.3_$K0.json 2 0"; do job co_switch.py $j; done
job co_waves.py closed switch_final_12_all_0_1_0_0_switch_final_40_all_0_8_3_.3_$WHOLE.json.json switch_final_40_1_0_4_3_.3_$K1.json switch_final_2_2_0_1_0_0_switch_final_40_2_0_2_3_.3_$K0.json.json
"$PY" -B co_seats_picture.py
