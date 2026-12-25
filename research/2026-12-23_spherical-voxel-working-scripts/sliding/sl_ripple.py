"""Q2014. A sideways ripple of the voxels themselves runs through foams without order: which walls
open and shut on its front flank, and how many for each voxel and strain. By shape alone."""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "handover"))
import ho_common as h                                                   # noqa: E402
import sl_common as s                                                   # noqa: E402

t0 = time.time()
rows = []
for seed in range(6):
    pts, side = h.fn.throw(200, 40 + seed)
    ax, al = seed % 3, (seed + 1) % 3
    q = 2 * np.pi / side
    size = 0.06 / q                                                     # largest strain 0.06
    to = pts.copy()
    to[:, ax] += size * np.sin(q * pts[:, al])
    got = h.changes(pts, to, side, 40)
    w = np.array([g[-1] for g in got])
    strain = 0.06 * 2 / np.pi                                           # its mean over the ripple
    rows.append(((w == 1).sum(), (w == -1).sum(), (w == 0).sum(), len(got) / 200 / strain))
    print(f"foam {seed}: opened {rows[-1][0]}, shut {rows[-1][1]}, not told apart {rows[-1][2]}; "
          f"for each voxel and a strain of one {rows[-1][3]:.2f}; {time.time() - t0:.0f} s", flush=True)
r = np.array(rows)
o, c = r[:, 0].sum(), r[:, 1].sum()
print(f"all: opened {o:.0f}, shut {c:.0f}, ratio {o / c:.3f} (by chance alone within {np.sqrt(1 / o + 1 / c):.3f}); "
      f"for each voxel and a strain of one {r[:, 3].mean():.2f} +- {r[:, 3].std() / np.sqrt(len(r)):.2f}")
s.save("sl_ripple.json", dict(rows=r, opened=o, shut=c, each=r[:, 3].mean()))
