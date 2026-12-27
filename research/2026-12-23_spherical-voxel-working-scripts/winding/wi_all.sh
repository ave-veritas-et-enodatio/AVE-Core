#!/bin/sh
# Runs everything, four at a time, then the tallies and the picture (some 20 minutes on four cores). Results go to out/.
cd "$(dirname "$0")" && mkdir -p out && export OMP_NUM_THREADS=1
{
    for n in 5 4 3 2 1 0; do for net in "kelvin 0" "foam 0" "foam 4"; do echo "wi_sense.py $net $n"; done; done
    for n in 1 2 3 4; do echo "wi_ports.py foam 0 3000 $n"; done
    for n in "foam 0" "foam 1" "kelvin 0" "cubic 0"; do echo "wi_ports.py $n"; done
    for n in mirror cubic plain; do echo "wi_copy.py $n"; done
    for n in 0 1 2 3 4 5; do echo "wi_foam.py $n"; done
    for s in both one; do for n in "foam 0" "foam 1" "foam 2" "foam 3" "foam 4" "foam 5" "kelvin 0" "cubic 0" "mirror 0" "plain 0"; do echo "wi_free.py $s $n"; done; done
    for n in cubic mirror plain; do echo "wi_bulk.py $n"; echo "wi_curves.py $n"; echo "wi_bias.py $n"; done
    for n in "cubic 8" "plain 8" "mirror 3"; do echo "wi_light.py $n"; done
    for n in free light pushes; do echo "wi_wall.py $n"; done
    for n in "45 1 4" "30 0.6 2" "60 2 1"; do echo "wi_cube.py one $n"; echo "wi_cube.py both $n"; done
    for n in kelvin cubic; do echo "wi_twin.py $n"; done
    echo wi_speed.py
    echo wi_sponge.py
} | xargs -P 4 -I{} sh -c 'python3 {} > /dev/null || echo "failed: {}"'
python3 wi_numbers.py && python3 wi_picture.py
