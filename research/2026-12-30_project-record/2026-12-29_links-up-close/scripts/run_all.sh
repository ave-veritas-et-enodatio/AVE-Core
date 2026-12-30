#!/bin/sh
# Runs every sum of this folder again. Needs numpy, scipy, mpmath. About 20 seconds. Nothing is stepped in time.
# Use: sh run_all.sh   (s2 goes first, because s1 and s6 read its two pure numbers; s7 was added after the check of December 29, 2026)
cd "$(dirname "$0")" && mkdir -p out
python s2_cut_empty_space.py > out/s2_cut_empty_space.txt
for s in s1_closed_formulas s3_energy_counts_links s4_a_place_kept_in_links s5_energy_through_a_link s6_a_wall_of_our_voxels s7_after_the_check
do python $s.py > out/$s.txt & done
wait
