cd /home/user/audit43/mine/lone; export PYTHONPATH=/home/user/audit43/tree/research/2026-12-23_spherical-voxel-working-scripts/corners OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 CO_OUT=/home/user/audit43/mine/lone/out
STEP=1 python3 -B co_seat_step.py pieces wp 6 2 1=1 1.25=.95 > wp6_1.out 2>&1
STEP=1.25 python3 -B co_seat_step.py pieces wp 6 2 2.75=.65 > wp6_125.out 2>&1
STEP=1.5 python3 -B co_seat_step.py pieces wp 6 2 4.1=.6 > wp6_15.out 2>&1
STEP=1 python3 -B co_seat_step.py pieces kelvin 6 2 1=1 > kk6_1.out 2>&1
STEP=1 python3 -B co_seat_step.py pieces ports 6 2 1.5=.9 > pp6_1.out 2>&1
echo all > queue3.done
