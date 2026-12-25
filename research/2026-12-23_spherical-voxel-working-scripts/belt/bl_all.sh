#!/bin/sh
# Everything of this step, some 25 minutes on four cores; nearly all of it is the slow cooling of signs and quarters.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
mkdir -p out
FOAMS='1 48
2 56
3 64
4 72
5 80
6 96'
for part in random field signs quarters; do echo "$FOAMS" | sed "s/\$/ $part 30/"; done | xargs -P 4 -L 1 python3 bl_foam.py | sort > bl_foam_output.txt
echo "$FOAMS" | sed 's/$/ turns 45/' | xargs -P 4 -L 1 python3 bl_foam.py | sort >> bl_foam_output.txt
{ for part in longsigns longquarters; do echo "$FOAMS" | sed "s/\$/ $part 20/"; done
  for s in 11 12 13 14 15 16; do echo "$s 48 longsigns 20"; echo "$s 48 longquarters 20"; done
  echo '7 150 random 45'; echo '7 150 longsigns 20'; } | xargs -P 4 -L 1 python3 bl_foam.py | sort >> bl_foam_output.txt
{ echo "$FOAMS"; echo '7 150'; } | xargs -P 4 -L 1 sh -c 'python3 bl_read.py $0 $1 > out/read_$0.txt'; cat out/read_?.txt > bl_read_output.txt
{ echo "$FOAMS"; for s in 11 12 13 14 15 16; do echo "$s 48"; done; } | sed 's/^/quarters /' | xargs -P 4 -L 1 python3 bl_points.py | sort -k2,2 -V > bl_points_output.txt
{ echo "$FOAMS"; echo '7 150'; for s in 11 12 13 14 15 16; do echo "$s 48"; done; } | sed 's/^/signs /' | xargs -P 4 -L 1 python3 bl_points.py | sort -k2,2 -V >> bl_points_output.txt
{ for s in 11 12 13 14 15; do echo "signs 60 $s"; done; for s in 21 22 23; do echo "phases 100 $s"; done; for s in 31 32; do echo "rotations 40 $s"; done; } | xargs -P 4 -L 1 python3 bl_count.py | sort > bl_count_output.txt
{ echo 'kelvin 2 40'; echo 'kelvin 3 6'; echo 'weaire 1 40'; echo 'weaire 2 5'; echo 'alike 64 8'; } | xargs -P 1 -L 1 python3 bl_order.py > bl_order_output.txt
python3 bl_facing.py > bl_facing_output.txt &
python3 bl_turns.py > bl_turns_output.txt &
python3 bl_hold.py > bl_hold_output.txt &
python3 bl_noise.py > bl_noise_output.txt &
wait
python3 bl_pays.py > bl_pays_output.txt
python3 bl_picture.py
