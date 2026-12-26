#!/bin/sh
# Everything for lines Q2145 to Q2149 (section 9PP). Usage: ev_all.sh [how many at a time, 3] [all|walls|seams|larger|along|costs|twostates|pairs|mirror]
# Results go to out/, or to the folder named in EV_OUT. The part "along" takes some two hours on three cores, all the rest about one.
cd "$(dirname "$0")" || exit 1
export OMP_NUM_THREADS=1
MANY=${1:-3}
PART=${2:-all}

walls() {
    for x in two seam corner; do echo "ev_exact.py $x"; done
    for s in .5 .7 .85 1 1.5; do for c in one 001 111; do echo "ev_rings.py repeats alike $s $c"; done; done
    for s in .5 .7 .849 1 1.5; do for c in one 001 111; do echo "ev_rings.py repeats area $s $c"; done; done
    for c in 001 111; do echo "ev_rings.py cells walls alike .85 $c"; echo "ev_rings.py cells walls area .849 $c"; done
    for k in 0 1 2 3; do
        for f in kelvin 1 2 3; do echo "ev_rings.py search walls $f 16 alike .85 50 $k"; echo "ev_rings.py search walls $f 16 area .849 50 $k"; done
        for s in .5 .7 1 1.5; do echo "ev_rings.py search walls kelvin 16 alike $s 50 $k"; echo "ev_rings.py search walls kelvin 16 area $s 50 $k"; done
    done
}

seams() {
    for c in 001 111; do echo "ev_rings.py cells seams alike .75 $c"; echo "ev_rings.py cells along alike .75 $c"; done
    for f in kelvin 1 2; do for k in 0 1 2 3 4 5 6 7; do echo "ev_rings.py search seams $f 16 alike .75 25 $k"; done; done
}

larger() {                          # added after the lines: the same walls and seams on 54 voxels, and a net of cubes
    echo "ev_cubic.py"
    for f in kelvin 1; do echo "ev_rings.py search walls $f 54 alike .85 10 0"; echo "ev_rings.py search walls $f 54 area .849 10 0"; done
    for f in kelvin 1; do for k in 0 1 2 3 4; do echo "ev_rings.py search seams $f 54 alike .75 2 $k"; done; done
}

along() {
    for k in $(seq 0 49); do for f in kelvin 1 2; do echo "ev_rings.py search along $f 16 alike .75 4 $k"; done; done
}

asks() {
    echo "ev_cost.py corner"
    for f in kelvin 1 2 3; do for w in alike area; do for x in 0.9 0.94 0.98 1.02; do echo "ev_cost.py ask $f $w $x"; done; done; done
}

levels() {
    for w in alike area; do
        echo "ev_cost.py level kelvin $w 1,2,4,8,24 fixed"
        echo "ev_cost.py level kelvin $w 1 flywheel"
        for f in 1 2 3; do echo "ev_cost.py level $f $w 1 fixed"; echo "ev_cost.py level $f $w 1 flywheel"; done
        for j in 5 10 20; do echo "ev_cost.py ledger kelvin $w 1 $j"; done
    done
    echo "ev_flywheel.py alike 1 20,22,24"; echo "ev_flywheel.py area 1 18.5,20,22"
    echo "ev_flywheel.py alike 2 9.5,10.5,11.5"; echo "ev_flywheel.py area 2 8.8,9.8,10.8"
    echo "ev_flywheel.py alike 4 4.4,4.9,5.4"; echo "ev_flywheel.py area 4 4,4.5,5"
    echo "ev_flywheel.py alike 8 2,2.2,2.5"; echo "ev_flywheel.py area 8 1.7,1.9,2.2"
    echo "ev_flywheel.py alike 24 .45,.55,.65"; echo "ev_flywheel.py area 24 .4,.46,.52"
}

nexts() {                           # added after the lines; reads what the levels found
    for w in alike area; do echo "ev_cost.py next $w"; done
}

twostates() {                       # added after the lines: what two more half units may cost a corner, by a rough sum that is tried on walls first
    for x in 1 1.1 1.3 1.6; do
        for f in kelvin 1 2 3; do echo "ev_twostates.py walls $f 16 alike .85 $x"; echo "ev_twostates.py walls $f 16 area .849 $x"; done
        for f in kelvin 1 2; do echo "ev_twostates.py seams $f 16 alike .75 $x"; done
    done
    echo "ev_twostates.py seams kelvin 54 alike .75 1 6 1"
    for f in kelvin 1 2; do echo "ev_twostates.py along $f 16 alike .75 1 20 1"; echo "ev_twostates.py along $f 16 alike .75 1.3 6 1"; echo "ev_twostates.py along $f 16 alike .75 2.2 6 1"; done
}

pairs() {                           # added after the lines: the two other ways to make the electron's pairs along the seams
    echo "ev_twostates.py speed"
    for n in ends apart; do
        for c in 001 111; do echo "ev_rings.py cells $n alike .75 $c"; done
        for f in kelvin 2 3; do for k in 0 1 2; do [ "$f$k" = kelvin2 ] || echo "ev_rings.py search $n $f 16 alike .75 2 $k"; done; done
        for f in kelvin 2 3; do echo "ev_twostates.py $n $f 16 alike .75 1 20 1"; echo "ev_twostates.py $n $f 16 alike .75 1.3 6 1"; echo "ev_twostates.py $n $f 16 alike .75 1.6 6 1"; done
    done
}

mirror() {                          # added after the lines: what the proof by mirrors rests on
    for s in .5 .75 1; do echo "ev_mirror.py seams $s 40"; done
    for s in .75 1 3 10; do echo "ev_mirror.py seams $s 24 0"; done
    for n in along ends apart; do echo "ev_mirror.py $n .75 6"; done
}

go() { xargs -P "$MANY" -I{} sh -c 'python3 {} || echo "FAILED: {}"'; }

case $PART in
    all) (walls; seams; larger; asks; twostates; mirror; pairs; along) | go; levels | go; nexts | go; python3 ev_table.py | tee "${EV_OUT:-out}/table.txt" ;;
    costs) asks | go; levels | go; nexts | go ;;
    *) $PART | go ;;
esac
