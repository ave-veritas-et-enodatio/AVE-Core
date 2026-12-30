cd /home/user/audit54/mine
for s in 1 2 3 4; do ./life.sh 4 0.7 0 3.2 400000 $s; ./life.sh 6 0.7 0 4.6 400000 $s; ./life.sh 8 0.7 0 6.0 400000 $s; done
for s in 1 2 3 4; do ./life.sh 4 1 0 3.2 800000 $s; ./life.sh 6 1 0 4.6 800000 $s; ./life.sh 8 1 0 6.0 500000 $s; done
