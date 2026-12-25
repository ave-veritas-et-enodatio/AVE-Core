numpy, scipy, matplotlib. Uses ../loop/walls.py and ../sponge/waves.py. Set OMP_NUM_THREADS=1 when several run at once.
  python3 halves.py D | K1 | K2 | G              2 to 5 minutes each, out/halves_*.txt (purity, top speed, four shares, offset in both phases, on the run)
  python3 patterns.py 100 5; python3 patterns.py 100 6      80 s each
  python3 mixing.py D 3; python3 mixing.py G 3; python3 mixing.py K1 3
  python3 light.py K1 5 6 1,3,6; python3 light.py K1 7 4 3  1 to 2 minutes
  python3 two.py ties; python3 two.py apart K1 17 3,6,12; python3 two.py apart D 21 3,6,12; python3 two.py label
  python3 highway.py                             reads out/halves_*.txt
  python3 picture.py
Random draws have fixed seeds.
