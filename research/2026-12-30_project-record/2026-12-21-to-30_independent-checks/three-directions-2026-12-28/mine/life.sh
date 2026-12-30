#!/bin/bash
# lifetimes at the same setting for several sizes: L g b thr max seed
cd /home/user/audit54/rerun/s
L=$1; g=$2; b=$3; thr=$4; mx=$5; seed=$6
echo "$L $g $b $seed $(STOPWAY=$thr nice -n 5 ./netsx 1 $L $((L*L*L*2)) $((L*L*L*12)) 0 0 0 0.005 $b 5.1043 $g 14 1 $mx 1 $seed | grep 'LEFT\|STILL')"
