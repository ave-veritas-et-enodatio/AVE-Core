cd /home/user/audit41/mine; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for v in 24 96 216; do for s in 1 2 3 4; do for k in evened fell; do python3 one_price.py $k $v $s area; done; done; done
for v in 24 96; do for s in 1 2; do for k in evened fell; do python3 one_price.py $k $v $s length; done; done; done
