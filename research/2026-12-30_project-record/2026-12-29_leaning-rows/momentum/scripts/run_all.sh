#!/bin/sh
# Everything behind momentum/result.md. Run in a copy of this folder. About ten minutes, up to 6 GB. Needs: numpy scipy sympy, pip install pypardiso
python3 winding.py > winding.txt; python3 meet.py > meet.txt; python3 sizes.py > sizes.txt
python3 mov_shell.py 15 3 > mov_shell_space.txt; python3 mov_shell.py 15 2 > mov_shell_plane.txt; python3 mov_reach.py > mov_reach.txt
python3 mov_count.py 60 0,0.1,0.2 3 > mov_count.txt; python3 mov_count.py 120 0,0.1,0.2 3 >> mov_count.txt
: > mov_count3.txt; for j in "10 1" "12 2" "14 2" "15.5 1" "17 1" "18.5 1" "20 1" "22 1" "24 1"; do set -- $j; python3 mov_count3.py $1 0,0.2 $2 >> mov_count3.txt; done
python3 mov_sum.py > mov_sum.txt
# after the check, 18:28 UTC: other ways of laying the moving hole on the rows, and links that hold the whole momentum
python3 ways.py > ways.txt; python3 tol.py > tol.txt; python3 outrun_own.py > outrun_own.txt; python3 selfpull.py > selfpull.txt
(python3 exact3.py 2 60 near 0,0.1,0.2 3; python3 exact3.py 2 120 near 0,0.1,0.2 1; python3 exact3.py 2 60 whole 0,0.1,0.2 3 8; python3 exact3.py 2 90 whole 0,0.2 1 12; python3 exact3.py 3 17,20 near 0,0.2 1) > exact3.txt
# after the whole check, 19:00 UTC: a way out of bill 3, waves that split, electrons against light, what's left over of the noise
python3 stretch.py > stretch.txt; python3 split_own.py > split_own.txt; python3 electron_pace.py > electron_pace.txt; python3 noise_own.py > noise_own.txt; python3 three_more.py > three_more.txt; python3 electron_flat.py > electron_flat.txt; python3 pumped.py > pumped.txt
