export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
tail --pid=$(cat runs2.pid) -f /dev/null
timeout 7000 python3 foamtree.py evened 8 1 2 1 5,9 mmm+,mmp+,pmp-,pmp+ own
timeout 7000 python3 foamtree.py evened 8 1 1 1 5,9 mmm+,pmp+ own
