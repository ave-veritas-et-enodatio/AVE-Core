cd /home/user/audit54/mine
for s in 1 2 3; do ./life.sh 8 0.1 0.3 6.0 600000 $s; ./life.sh 6 0.1 0.3 4.6 600000 $s; ./life.sh 8 0.3 0.2 6.0 400000 $s;  ./life.sh 6 0.3 0.2 4.6 400000 $s; done
for s in 1 2; do ./life.sh 8 0.3 0.4 6.0 1000000 $s; ./life.sh 8 0.1 0.4 6.0 1000000 $s; done
