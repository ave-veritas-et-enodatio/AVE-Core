#!/bin/sh
# Everything behind result.md. Run in a copy of this folder: sh run_all.sh
# The small sums take some minutes together, the wide grids about an hour on 4 cores with 15 GB (one at a time). The faster ones need: pip install pypardiso
mkdir -p out
for p in s1_sign s2_s7 s3_makers s4_s6 d2 rho kicks shells_l; do python3 $p.py > out/$p.txt; done
python3 s1b_more.py > out/s1b_s8.txt
python3 checks.py one 20 > out/checks_one.txt; python3 checks.py outer 20 > out/checks_outer.txt; python3 checks.py beats 20 > out/checks_beats.txt
python3 rings2.py > out/rings2.txt; python3 shells3.py > out/shells3.txt
# one round of the runaway: two ways, closed form, light, shells at real widths, the count for every width, wide and real holes
for p in loopgain loopcut gain_checks light_l1 newcount shells_wide wide; do python3 $p.py > out/$p.txt; done
for w in space plane; do python3 counts.py $w > out/counts_$w.txt; done
for w in shells round lopsided; do python3 chartdata.py $w > out/chart_$w.txt; done
# plane, lopsided holes: near beat 0.3 c/R (big2d.py) and near beat 0 (planefast.py n)
for R in 20 28 40 56 80; do for s in 1 2 3 4 5 6; do python3 big2d.py gentle $R $s 1.5 60; done; done > out/big_a.txt
for s in 1 2 3 4; do python3 big2d.py gentle 113 $s 1.5 60; done >> out/big_a.txt
for s in 1 2 3; do python3 big2d.py gentle 160 $s 1.5 60; done > out/big_b.txt; cat out/big_a.txt out/big_b.txt > out/big.txt
for s in 1 2 3; do python3 planefast.py n 160 $s 60; done > out/plane_n0.txt; for s in 1 2 3 4; do python3 planefast.py n 113 $s 40; done >> out/plane_n0.txt
# plane, round holes
for R in 160 226 320 452; do for v in 1.45 1.5 1.55; do python3 planefast.py s $R 1 40 $v; done; done > out/plane_s.txt
# space, lopsided holes
for j in "8 1 60" "8 2 60" "10 1 70" "10 2 70" "10 3 70" "12 1 90" "12 2 80" "14 1 60" "14 2 60" "17 1 60" "17 2 60" "17 3 60" "20 1 60" "20 2 60" "20 3 60" "24 1 110" "24 2 110"; do python3 cubefast.py n $j; done > out/fast_n.txt
# space, round holes and holes with three mirrors
for R in 24 28 34 42 50 60 70 85; do for v in 1.45 1.5 1.55; do python3 cubefast.py s $R 1 40 $v; done; done > out/fast_sm.txt
for v in 1.45 1.5 1.55; do python3 cubefast.py s 100 1 48 $v; done > out/fast_sm100.txt     # 9 GB each, nothing else beside it
for j in "14 1" "14 2" "17 1" "17 2" "20 1" "20 2" "24 1" "24 2" "30 1" "36 1"; do python3 cubefast.py m $j 40; done >> out/fast_sm.txt
# growth away from beat 0
python3 beatscan.py 24 1.5 24 0,0.7,1.4,2.1,2.8,3.5 > out/beatscan24.txt; python3 beatscan.py 34 1.5 24 0,0.8,1.6,2.4,3.2 > out/beatscan34.txt; python3 beatscan.py 42 1.5 20 0,0.8,1.6,2.4,3.2 > out/beatscan42.txt; python3 beatscan.py 50 1.5 24 0,0.7,1.4,2.1,2.8 > out/beatscan50.txt
python3 s5_compare.py > out/s5_compare.txt
