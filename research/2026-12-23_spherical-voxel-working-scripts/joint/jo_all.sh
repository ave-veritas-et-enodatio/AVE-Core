#!/bin/sh
# Everything of this step, some 14 minutes on four cores. Each part takes one to two minutes at most.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
mkdir -p out
python3 jo_turns.py &
python3 jo_history.py &
python3 jo_walls.py ordered &
python3 jo_speed.py &
wait
python3 jo_walls.py uneven 0 5 &
python3 jo_walls.py uneven 5 10 &
python3 jo_light.py kelvin &
python3 jo_light.py like &
wait
for s in 0 1 2 3; do python3 jo_light.py uneven $s 30 & done; wait
# the index half a hop or so under and over each balance, a quarter of the waves at a time
for at in "0 5.70" "1 5.87" "2 5.75" "3 5.74" "0 6.84" "1 6.97" "2 6.86" "3 6.84"; do
  set -- $at
  for q in 0 1 2 3; do python3 jo_light.py index $1 30 $2 4 $q 4 & done; wait
done
for s in 0 1 2 3; do python3 jo_light.py larger $s 60 & done; wait
python3 jo_crossing.py kelvin
for s in 0 1 2 3; do
  python3 jo_crossing.py uneven $s 30 $(python3 -c "import json; print(json.load(open('out/light_uneven_${s}_30.json'))['balance'])") &
  python3 jo_crossing.py uneven $s 60 $(python3 -c "import json; print(json.load(open('out/light_larger_${s}_60.json'))['balance'])") &
done; wait
python3 jo_vacuum.py kelvin &
for s in 0 1; do python3 jo_vacuum.py uneven $s 30 & done; wait
for s in 2 3 4 5; do python3 jo_vacuum.py uneven $s 30 & done; wait
# added after the lines were fixed
python3 jo_sign.py count & python3 jo_sign.py steps & python3 jo_sign.py slide & wait
for q in 0 1 2 3; do python3 jo_sign.py levels $q 4 & done; wait
for q in 1 2 4 8; do python3 jo_sign.py lopsided $q & done; wait
for q in 1.2 1.5 2 3; do python3 jo_seam.py kelvin $q & done; wait
for s in 0 1 2 3; do python3 jo_seam.py uneven $s 30 & done; wait
for q in 0 1 2 3; do python3 jo_nought.py $q 4 & done; wait
for q in 0 1 2 3; do python3 jo_nought.py window $q 4 & done; wait
python3 jo_picture.py
