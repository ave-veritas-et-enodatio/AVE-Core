cd /home/user/audit42/mine; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 closed2.py five right 4 3 .05 .005 .1,.2,.3,.4,.05,.03,.5
python3 closed2.py box right 6 3 .05 .005 .1,.2,.3,.4,.05,.03,.5
python3 closed2.py five plain 4 3 .05 .005 .03,.05,.1,.2,.3
python3 closed2.py five plainq 4 3 .05 .005 .03,.05,.1,.2,.3
python3 closed2.py box plain 6 3 .05 .005 .03,.05,.1,.2,.3
