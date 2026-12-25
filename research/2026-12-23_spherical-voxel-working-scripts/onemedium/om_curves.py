"""For the picture: the electron's weight against the voxels' share of space, with one strength as it is and 5 per cent more. Usage: om_curves.py a <M factor> | b. Writes curve_*.json here."""
import sys
if sys.argv[1] == "a":
    from om_ends import *
    k = float(sys.argv[2]); s = Ends(5, M=6 * k, Kv=cost(-.5, 6., 3.), Kg=cost(.5, 6., 3.)); r = []
    for sh in (.34, .40, .46, .52): w = Worked(s, s.side(s.at_share(sh))); r.append([sh, float(-w.e[:2].mean() * w.R)])
    json.dump(r, open(os.path.join(HERE, "curve_a_%g.json" % k), "w")); print(k, r)
else:
    from om_slip import *
    s = Slipped(14, .5); o = {}
    for k in (1., 1.05): o[str(k)] = [[float(sh), (0. if abs(sh - .5) < 1e-9 else float(np.sign(sh - .5) * Worked(s, s.side(s.at_share(sh)), .5 * k).weight()))] for sh in (.42, .46, .5, .54, .58)]
    json.dump(o, open(os.path.join(HERE, "curve_b.json"), "w")); print(o)
