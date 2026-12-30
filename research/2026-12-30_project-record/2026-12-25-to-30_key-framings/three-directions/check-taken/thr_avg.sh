#!/bin/bash
# corners a voxel, averaged over 60 looks: laid out against threads, same setting (128 voxels; threads grown at g=0.1 for 20,000 rounds, then 12,000 at the setting)
cd /home/user/work/d59
one(){ g=$1;b=$2;kc=$3;s=$4
 a=$(MEAS=60 EVERY=100 ./nets 1 4 128 768 0 $kc 0 0.005 $b 5.1043 $g 14 1 3000 1 $s | grep AVERAGE | sed 's/(first.*//')
 t=$(PRE=20000 PREG=0.1 MEAS=60 EVERY=100 ./nets 1 4 128 768 0 $kc 0 0.005 $b 5.1043 $g 14 1 12000 1 $s | grep AVERAGE | sed 's/(first.*//')
 echo "g=$g b=$b kc=$kc seed=$s | laid out: ${a#AVERAGE voxels 128 } | threads: ${t#AVERAGE voxels 128 }"; }
export -f one
for x in "1 0 1.9" "0.3 0 1.9" "0.5 0 1.9" "0.3 0.2 0" "0.1 0.3 0" "0.3 0.4 0"; do for s in 1 2 3; do echo "$x $s"; done; done | xargs -P 4 -I{} bash -c 'one {}' | sort
