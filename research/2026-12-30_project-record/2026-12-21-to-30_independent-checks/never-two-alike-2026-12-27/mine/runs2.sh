export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
tail --pid=$(cat runs1.pid) -f /dev/null
python3 treeg.py 1 1 T 0 3 1 5,13 18,20,24,30
python3 treeg.py 1 1 T 0 6 1 5,13 44,50
