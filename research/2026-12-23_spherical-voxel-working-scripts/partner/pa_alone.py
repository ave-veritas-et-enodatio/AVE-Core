"""Added after the lines were fixed, for the picture: one wave alone between two sides that are exactly alike, the medium of the last step (../boil/bo_medium.py) with its dial at nought, by the voxels' share of space.
Usage: pa_alone.py <part> <of> | gather          Writes alone_<part>.json, then alone.json."""
import glob, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "boil"))
if sys.argv[1] == "gather":
    rows = sorted(sum((json.load(open(f)) for f in glob.glob(os.path.join(HERE, "alone_*.json"))), [])); assert len(rows) == 13; json.dump({"grains in a radius": 7., "strength": .5, "share and weight, v/R": rows}, open(os.path.join(HERE, "alone.json"), "w"), indent=1)
    for f in glob.glob(os.path.join(HERE, "alone_*.json")): os.remove(f)
    print(rows)
else:
    from bo_medium import Turned
    s = Turned(14); part, of = int(sys.argv[1]), int(sys.argv[2]); rows = []
    for w in np.arange(.44, .5601, .01)[part::of]: c = 0. if abs(w - .5) < 1e-9 else s.at_share(w); rows.append([s.state(c)[1], float(s.least(0., c)[0])])
    json.dump(rows, open(os.path.join(HERE, "alone_%d.json" % part), "w"), indent=1)
