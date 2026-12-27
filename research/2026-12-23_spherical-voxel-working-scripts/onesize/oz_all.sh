#!/bin/sh
# all runs of test 10, some five minutes on four cores. Python with numpy and scipy; the first argument is the interpreter
P=${1:-python3}; cd "$(dirname "$0")" && mkdir -p out && {
$P oz_ident.py
$P oz_check.py
for a in "liquid 24 1 16" "liquid 32 1 24" "liquid 48 1 12" "liquid 64 1 8" "evened 24 1 12" "evened 32 1 16" "evened 64 1 8"; do $P oz_rest.py $a; done
for a in "liquid 32 1 12" "liquid 24 1 12" "evened 32 1 8"; do $P oz_moving.py $a; done
for a in "liquid 32 1 12 1 6" "evened 32 1 8 1 6"; do $P oz_best.py $a; done
for a in "kelvin 54 1 1 1 1" "evened 32 1 8 2 1" "liquid 32 1 8 2 1" "kelvin 54 1 1 1 2" "evened 32 1 4 1 2" "liquid 32 1 12 1 2"; do $P oz_spare.py $a 0,1000,10000000; done
for a in "kelvin 54 1 1 1 0 1e-8" "kelvin 54 1 1 1 1 1e-8" "evened 32 1 8 8 0 1e-8" "liquid 32 1 12 8 0 1e-8" "liquid 32 1 12 8 0 1e-3"; do $P oz_drag.py $a; done
$P oz_electron.py liquid 32 1 24
$P oz_electron.py evened 32 1 8
$P oz_top.py liquid 32 1 12
$P oz_sloppy.py liquid 32 1 8
$P oz_sloppy.py evened 32 1 4
$P oz_ends.py
$P oz_lines.py
$P oz_picture.py
} 2>&1 | tee out/all.log
