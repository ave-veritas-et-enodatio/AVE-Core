"""For Q2669: what light's noise makes evened foams pay for sliding, voxels carried along evenly. The sum of section 9UD (bending/bd_slide.py) on foams of 125 voxels
whose corners were moved K times to the middle of their rooms; the independent check had 1.956, 1.173 and 0.900 for 10, 60 and 200.

gs_slide.py K FOAMS      adds to out/slide.json"""
import json
import os
import sys
from multiprocessing import Pool

import gs_lib as gs
import numpy as np
import bd_slide as bs                                                         # noqa: E402


def one(j):
    k, seed = j
    return bs.look(gs.even("flat", gs.bd.throw("flat", 125, 400000 + seed, 0.8), k))


if __name__ == "__main__":
    k, m = int(sys.argv[1]), int(sys.argv[2])
    with Pool(4) as p:
        r = np.array(p.map(one, [(k, s) for s in range(m)], chunksize=1))
    name = f"{gs.OUT}/slide.json"
    d = json.load(open(name)) if os.path.exists(name) else {}
    d[str(k)] = dict(foams=m, sliding=r[:, 3].mean(), error=r[:, 3].std(ddof=1) / m ** .5, on_small_walls=r[:, 4].mean())
    json.dump(d, open(name, "w"), indent=1)
    print(k, d[str(k)])
