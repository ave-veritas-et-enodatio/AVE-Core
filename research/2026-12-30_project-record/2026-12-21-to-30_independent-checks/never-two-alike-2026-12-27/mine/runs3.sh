export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
(ulimit -v 5000000
timeout 1500 python3 treeg.py -1 -1 ST 0.1 3 1 5 0.1,10
timeout 1500 python3 treeg.py 1 1 ST 0.1 3 1 5 0.1
timeout 1500 python3 treeg.py 1 -1 ST 0.1 3 1 5 0.1
timeout 1500 python3 treeg.py -1 -1 ST 0.1 6 1 5 0.1
timeout 1500 python3 treeg.py 1 -1 ST 0.1 6 1 5 0.1)
