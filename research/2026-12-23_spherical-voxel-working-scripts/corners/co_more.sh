#!/usr/bin/env bash
# Questions 156 to 159 and 157b to 157f with Grant's flip rule (section 9CX), some two hours on four cores: bash co_more.sh [python] [light]
# light: only the first list, some ten minutes. A run that is there already is left out, so it can be started again after a stop.
# The second list takes up to 5 GB a run, the third 9 GB, so three at a time and one at a time.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:-$PWD/out}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/$(echo "$*" | sed 's/^co_//; s/\.py//; s/[ :]/_/g')"; [ -e "$L.done" ] || { "$PY" -B "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
side() { grep . | xargs -P "$1" -I{} bash -c 'job {}'; }
all="0 30 60 90 120 150 180" fine="0 15 30 45 60 75 90 105 120 135 150 165 180"
side 4 <<< "$(for x in gearing loops walls nohand "rule four"; do echo "co_flip.py $x"; done)
co_windings.py check
co_windings.py many four .75 3 $all
co_windings.py many wall .75 3 $all
$(for b in foam1 foam2 ports2; do echo "co_windings.py many $b .75 3 $fine"; done)
co_angle.py slope 5
co_angle.py clean four 3 0 .1 .2 .25
co_angle.py clean four 6 0 .05 .1
co_angle.py kinds 24
co_angle.py wall 1 3 1.5
co_angle.py apart kelvin
$(for d in 0 1 2 3 4; do echo "co_angle.py drawn $d"; done)
$(for x in ".75 3 1" ".75 3 -1" ".75 1.5 -1" ".75 6 -1" ".5 2 -1" ".85 3.4 -1"; do echo "co_flip.py kinds four $x"; done)
$(for d in 0 1 2; do echo "co_flip.py drawn $d"; echo "co_flip.py gate drawn $d"; echo "co_flip.py gate drawn $d plain"; echo "co_signs.py mixed $d"; done)
co_signs.py mixed even
$(for f in "" "plain " "other " "plain other "; do echo "co_flip.py gate four .75 3 ${f}0 4"; done)
co_signs.py costly 0 .75 1.5
co_signs.py costly 0 .75 1.5 other
co_signs.py star 20 40 80
co_signs.py star 20 40 80 other
co_signs.py exact 3 6
co_signs.py exact 3 6 other
$(for p in ".75 3" ".5 2" ".85 3.4" ".75 2" ".75 4.5" ".75 1.4"; do echo "co_room.py best kelvin $p one"; done)"
[ "$2" = light ] && exit
side 3 <<< "co_smallest.py hold
co_smallest.py trade
co_smallest.py free 2
co_smallest.py free 4
co_smallest.py alike 2 .3 10
$(for x in ".3 5" ".3 5 5" ".45 5" "1.5 5" ".6 3" "1 3"; do echo "co_smallest.py alike 4 $x"; done)
$(for k in 0 1; do echo "co_angle.py curve four .75 3 -1 $k $all"; done)
$(for o in -1 1; do for k in 0 1 2 3; do echo "co_angle.py curve whole .75 3 $o $k $all"; done; done)
$(for p in ".5 2" ".85 3.4" ".75 6"; do for x in "0 120" "60 180" "90 150"; do echo "co_angle.py curve whole $p -1 0 $x"; done; done)
$(for k in 1 2 3; do echo "co_angle.py curve whole .75 6 -1 $k 90 120 150"; done)
co_angle.py wall 2 3 1.5
$(for r in .1 .2; do echo "co_angle.py clean whole 3 $r"; done)
co_windings.py many wall .75 1.5 0 60 110 120 130 180
co_windings.py many whole .75 3 $all
$(for b in none 0 01; do echo "co_windings.py mirrored whole .75 3 0 $b 60 90 120 150"; done)
co_flip.py rule ports4
$(for k in 0 1 2 3 4; do echo "co_flip.py kinds whole .75 3 -1 $k"; done)
co_flip.py gate four .75 3
co_flip.py gate ports4 .75 3
co_flip.py gate ports4 .75 3 plain 0 4
$(for f in "" " plain" " other"; do echo "co_signs.py eight four .75 3$f"; done)
co_signs.py eight ports4 .75 3
co_signs.py turned four
co_signs.py turned ports4
$(for f in "" " other"; do for w in --+ +-- +-+; do echo "co_signs.py ends whole $w 0 1$f"; done; for k in 0 1 2; do echo "co_signs.py pieces kelvin +-+ 5 $k 3 3 6$f"; done; echo "co_signs.py pieces ports +-+ 5 0 1 3 6$f"; done)
$(for n in kelvin ports; do for w in --+ +--; do echo "co_signs.py pieces $n $w 4 0 1 3 6"; done; done)
co_signs.py ends kelvin +-+ 0 2
co_signs.py ends kelvin +-+ 1 2
$(for m in 1 -1; do for p in 0 1 2; do echo "co_settle.py box .75 $m $p 3"; done; for p in 0 1; do echo "co_settle.py adding 5 $m $p 2"; done; done)
co_settle.py ways .75 1 ---++++ 0 1
$(for w in +++++++ +++---- +--++-- ++-+--+; do echo "co_settle.py ways .75 -1 $w 0 1"; done; for t in .5 .85; do for w in +++++++ +++----; do echo "co_settle.py ways $t -1 $w 0 1"; done; done)
$(for d in 0 1 2 3 4; do for m in 1 -1; do for w in +++++++ +++----; do echo "co_settle.py uneven $d $m $w"; done; done; done)
co_settle.py whole -1 0 1 3
$(for x in 3 .553; do for p in 0 1; do echo "co_room.py best ports .75 $x one $p 2"; done; done)
$(for p in 0 1 2 3; do echo "co_room.py best whole .75 3 halves $p 4"; done)
co_room.py light kelvin .75 one -2:6:.25
co_room.py light ports .75 one -2:6:.25
co_room.py light ports4 .75 one -2:3:.25
co_room.py light ports6 .75 one -2:3:.25
co_room.py light ports10 .75 one -1:2:.5
co_room.py light kelvin .75 1 1.7:2.9:.4
co_room.py light kelvin .75 2 1.7:2.9:.4
co_room.py light kelvin .75 4 1.3:2.5:.4
co_room.py light kelvin .75 8 1:2:.5
$(for x in "1.837 1" "1.803 2" "1.747 4" "1.662 8"; do echo "co_room.py some kelvin .75 $x 3,7 +++++++ ---++++"; done)
co_room.py runs kelvin .75 1.377 one 0 .1 .2 .4
co_room.py runs ports .75 .553 one 0 .1 .2 .4
$(for k in 0 1; do echo "co_angle.py room ports .75 3 $k 1 0 90 120 150"; done)"
side 1 <<< "$(for k in 0 1 2 3 4 5; do echo "co_flip.py gate whole .75 3 $k"; done)
co_flip.py gate whole .75 3 plain 0 5"
"$PY" -B co_flip_picture.py; "$PY" -B co_table.py more | tee "$CO_OUT/table_more.txt"
