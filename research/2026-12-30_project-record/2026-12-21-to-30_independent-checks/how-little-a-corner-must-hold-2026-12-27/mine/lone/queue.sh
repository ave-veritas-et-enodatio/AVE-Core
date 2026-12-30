cd /home/user/audit43/mine/lone; export PYTHONPATH=/home/user/audit43/tree/research/2026-12-23_spherical-voxel-working-scripts/corners OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 CO_OUT=/home/user/audit43/mine/lone/out
STEP=1 python3 lone5.py kelvin 6 2=.8,1.5=.9,1=1,.5=1.1 -1 > k6_1.out 2>&1
STEP=1 python3 lone5.py diamond 6 2=.8,1.5=.9,1=1,.5=1.1 -1 > d6_1.out 2>&1
STEP=1.25 python3 lone5.py kelvin 6 3=.6,2.5=.7,2=.8 -1 > k6_125.out 2>&1
STEP=1.25 python3 lone5.py diamond 6 3=.6,2.5=.7,2=.8 -1 > d6_125.out 2>&1
STEP=.75 python3 lone5.py kelvin 6 3=.6,2=.7,1.377=.8,1=.9,.5=1.1,0=1.2,-.5=1.3 -1 > k6_75.out 2>&1
STEP=.75 python3 lone5.py diamond 6 3=.6,2=.7,1.377=.8,1=.9,.5=1.1,0=1.2,-.5=1.3 -1 > d6_75.out 2>&1
STEP=1 python3 -B co_seat_step.py pieces wp 6 1 1.5=.9 1.25=.95 1=1 > wp6_1.out 2>&1
STEP=1.25 python3 -B co_seat_step.py pieces wp 6 1 3=.6 2.5=.7 > wp6_125.out 2>&1
STEP=1 python3 -B co_seat_step.py pieces ports 6 1 1.5=.9 1=1 > p6_1.out 2>&1
STEP=1.25 python3 -B co_seat_step.py pieces ports 6 1 3=.6 2.5=.7 > p6_125.out 2>&1
STEP=1.25 python3 -B co_seat_step.py pieces kelvin 6 1 3=.6 2.5=.7 > kk6_125.out 2>&1
echo all > queue.done
