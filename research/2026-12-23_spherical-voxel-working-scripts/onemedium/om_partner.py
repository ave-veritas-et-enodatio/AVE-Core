"""The easy merger: Spec A's electron and a partner for which voxel and gap have changed places, at exactly equal shares. Usage: om_partner.py <R>. Writes partner_<R>.json here."""
import sys
from om_ends import *
R = int(sys.argv[1]); out = {}
for name, low, high in (("electron", -.5, .5), ("partner", .5, -.5)):
    s = Ends(R, low=low, high=high); f = s.side(0.); w = Worked(s, f); out[name] = {"share": s.share(0.), "signed level, v/R": float(w.e[:2].mean() * w.R), "next": float(abs(w.e[2]) * w.R)}
json.dump(out, open(os.path.join(HERE, "partner_%d.json" % R), "w"), indent=1); print(R, out)
