#!/bin/sh
# All runs of this step, about 18 minutes on four cores. Needs numpy, scipy and matplotlib. Usage: PY=python3 sh wl_all.sh
cd "$(dirname "$0")" && mkdir -p out; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
$PY wl_sums.py > /dev/null & $PY wl_survey.py > /dev/null & $PY wl_gap.py > /dev/null & (for s in wl_run wl_run2 wl_dust wl_spring wl_ohms; do $PY $s.py > /dev/null; done) & wait
printf '%s\n' 16 54 edge face corner edge24 face24 corner24 | xargs -P 4 -n 1 $PY wl_grip.py make
$PY wl_grip.py read > /dev/null & $PY wl_other.py ordered grip86 grip97 grip126 > /dev/null & $PY wl_other.py ordered room10 room3 spring7 spring10 spring15 > /dev/null & $PY wl_other.py ordered spring0 spring1 spring2 spring3 spring4 spring5 spring20 > /dev/null & wait
$PY wl_far.py > /dev/null & for k in small shapes dust pool; do $PY wl_bubble.py $k > /dev/null & done; wait
{ for l in grip86 room10 spring5 spring10 spring20; do for a in 0 5 10 15; do echo $l $a $((a + 5)); done; done
  echo grip126 0 4; for l in grip86 room10 spring10; do echo $l 0 2 24; for a in 2 5 8 11 14 17; do echo $l $a $((a + 3)) 24; done; done
  for l in bubble1 bubble2; do for a in 0 5 10 15; do echo $l $a $((a + 5)) 24; done; done; for a in 0 5; do echo bubble0.8 $a $((a + 5)) 24; done; echo wave1 0 5 24; echo bubble5 0 5 24; } | xargs -P 4 -L 1 $PY wl_other.py chance > /dev/null
for n in 16 24; do for l in grip86 grip126 room10 spring5 spring10 spring20 bubble0.8 bubble1 bubble2 bubble5 wave1; do if ls out/wl_chance${n}_${l}_*.txt > /dev/null 2>&1; then cat out/wl_chance${n}_${l}_*.txt > out/wl_chance${n}_${l}.txt; rm out/wl_chance${n}_${l}_*.txt; fi; done; done
printf 'corner %s\n' grip86 spring5 spring10 spring20 room3 room10 bubble0.8 bubble0.9 bubble1 bubble2 wave1 | xargs -P 4 -L 1 $PY wl_birth.py > /dev/null
$PY wl_birth.py split room10 > /dev/null & $PY wl_birth.py held > /dev/null & $PY wl_sway.py > /dev/null & wait
for c in net springs survey; do $PY wl_check.py $c > /dev/null & done; wait
$PY wl_picture.py data > /dev/null && $PY wl_picture.py draw
