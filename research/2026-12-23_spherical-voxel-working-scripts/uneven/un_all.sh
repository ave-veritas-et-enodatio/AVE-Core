#!/bin/sh
# Runs this step again, four processes at a time, about three minutes in all. Outputs go to out/.
cd "$(dirname "$0")" && export OMP_NUM_THREADS=1
python3 un_voxel.py > /dev/null & python3 un_swap.py > /dev/null & python3 un_thread.py > /dev/null & python3 un_order.py > /dev/null & wait
for m in 0.25 0.1 0.04; do python3 un_light.py cubic 48 $m > /dev/null & done; python3 un_light.py ports 48 > /dev/null & wait
for p in 0 1 2 3; do python3 un_push.py $p 4 > /dev/null & done; wait
python3 un_label.py ports 2 0.003125 > /dev/null & python3 un_label.py ports 3 0.00625 > /dev/null & python3 un_label.py ports 4 0.0125 0.05 > /dev/null &
(python3 un_label.py ports 4 0.025 0.1 0.2; python3 un_label.py cubic 4 0.2 0.1 0.05 0.025 0.0125 0.00625) > /dev/null & wait
for w in ports cubic cubic-slant inner; do python3 un_walls.py $w > /dev/null & done; wait
python3 un_numbers.py > /dev/null; python3 un_picture.py
