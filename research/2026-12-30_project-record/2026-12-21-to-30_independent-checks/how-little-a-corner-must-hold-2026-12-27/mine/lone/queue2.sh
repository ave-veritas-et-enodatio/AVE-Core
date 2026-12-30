cd /home/user/audit43/mine/lone; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for n in kelvin diamond; do STEP=1.5 python3 lone5.py $n 5 5=.5,4.5=.5,4=.6,3.5=.6 -1; STEP=2 python3 lone5.py $n 5 7=.4,6.5=.4,6=.5 -1; done > l5_big.out 2>&1
STEP=.75 python3 lone5.py diamond 6 3=.6,2=.7,1.377=.8,1=.9,.5=1.1,0=1.2,-.5=1.3 -1 > d6_75.out 2>&1
STEP=.75 python3 lone5.py kelvin 5 3=.6,2=.7,1.377=.8,1=.9,.49=1.1,0=1.2,-.5=1.3,-1=1.5 -1 > k5_75.out 2>&1
echo all > queue2.done
