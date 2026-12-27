#!/bin/bash
# everything of this step in order, some 35 minutes on four cores. PY: a python with numpy, scipy and matplotlib
cd "$(dirname "$0")" && mkdir -p out && export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; PY=${PY:-python3}
LAWS="room300 room30 room10 room3 room2.67 film7 film5 film2 film1 film0.85 wave1 spring19 spring10"
for t in 1.39 1; do $PY kn_curve.py one $t; $PY kn_curve.py patch $t; $PY kn_light.py near $t; $PY kn_pair.py pair $t; $PY kn_pair.py all $t; done      # Q2537 to Q2539, Q2541, Q2542
$PY kn_known.py; $PY kn_kelvin.py; $PY kn_light.py kelvin                                          # Q2540, Q2543
$PY kn_walls.py $LAWS spring6.25; $PY kn_loads.py held $LAWS spring6.25                            # Q2544 to Q2546
$PY kn_offset.py even; $PY kn_offset.py $LAWS; $PY kn_offset.py whole room10 film1; $PY kn_gears.py # Q2547 to Q2550
$PY kn_let_go.py spring6.25 30 42 3 & $PY kn_let_go.py spring7 40 70 5 plain & $PY kn_let_go.py spring8 45 70 5 plain & $PY kn_let_go.py spring19 60 60 1 release & wait
$PY kn_walls2.py pin spring6.25; $PY kn_walls2.py own film1 room3 spring10 spring8; $PY kn_walls2.py kick film1 room10 spring10; $PY kn_walls2.py box film1 room3 spring10 film5; $PY kn_walls2.py where spring6.25
$PY kn_second.py 1.39 4 1; $PY kn_second.py 1.39 6 1; $PY kn_second.py 1.39 5 5; $PY kn_second.py 1 5 1          # the count a second way
$PY kn_ledger.py; $PY kn_picture.py                                                                # Q2551, Q2552
