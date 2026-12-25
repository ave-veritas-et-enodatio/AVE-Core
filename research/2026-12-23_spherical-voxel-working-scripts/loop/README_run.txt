numpy, scipy, matplotlib. walls.py holds the sponges with walls that move along their normal; it uses ../sponge/waves.py and ../sponge/sea.py.
  python3 offset.py D | K1 | K2 | G        1 to 4 minutes each, out/offset_*.txt
  python3 strong.py K1 33 12,24; python3 strong.py D 35 12     2 minutes each, out/strong_*.txt
  python3 sea_gain.py K1 7 0.5,1,2,3,6,12; python3 sea_gain.py D 7 0.5,1,2,3,6,12; python3 sea_gain.py K1 9 1,6
  python3 area.py; python3 loop.py; python3 extra.py random | even | trim
  python3 flip.py 5 1,3,6                  2.5 minutes on 4 cores, added after the lines were fixed
  python3 picture.py loop | offset
Random draws have fixed seeds.
