Run in this order (numpy, scipy, matplotlib). Each within a minute, those with & at the same time:
  python3 sh_leak.py; python3 sh_port.py; python3 sh_sea.py; python3 sh_oneway.py; python3 sh_walls.py; python3 sh_depths.py
  python3 sh_net.py shells 0 2 & python3 sh_net.py shells 2 4 & python3 sh_net.py shells 4 6 & python3 sh_net.py shells 6 8 & wait
  python3 sh_net.py round -1 & python3 sh_net.py round 0 & python3 sh_net.py round 1 & python3 sh_net.py round 2 & wait
  python3 sh_net.py open 2 & python3 sh_net.py open 3 & python3 sh_net.py open 4 & python3 sh_net.py slice 3 & wait
  python3 sh_audit.py; python3 sh_picture.py; python3 sh_mknote.py
Outputs go to out/. Random draws have fixed seeds. sh_lib.py holds the measured inputs. sh_walls.py and sh_depths.py were added after the lines were fixed.
sh_mknote.py also reads one figure of the first step, ../lineend/out/bill.json.
sh_audit.py repeats the points of the independent check (section 15 of the result note). sh_picture.py takes the 15.5 depths from it (redrawn 2026-12-25, 23:02Z).
