cd /home/user/audit42/mine; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 gears.py five_right 4
python3 gears.py box_right 6
python3 run_star.py 4 3 1 .1 .005 .18,.21,.24,.27 0 200
python3 run_star.py 4 3 1 .05 .00125 .18,.21,.24,.27 0 200
python3 closed2.py five right 4 3 .05 .005 .22,.24,.26,.28
python3 run_star.py 6 3 1 .05 .005 .05,.1,.12 0 900
python3 closed2.py five right 4 3 .05 .005 .02,.01 
python3 closed2.py five right 4 3 .05 .005 .03,.05 1
python3 closed2.py box right 6 3 .05 .005 .02,.01 
