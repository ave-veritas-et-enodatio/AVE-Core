cd /home/user/audit42/mine; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 run_star.py 4 4 1 .05 .005 .03,.07,.13,.15,.17 0 400
python3 run_star.py 4 4 -1 .05 .005 .03,.07,.1,.13,.15,.17,.2 0 400
python3 run_star.py 4 4 1 .05 .005 .05,.1,.13,.15,.17 1 400
