"""One supply for every part: works the lines on the four-port net. Usage: su_work.py lever <R> | window <change> [<change> ...] | shares <share> | speed | hops <change>. Uses om_ends.py of the folder onemedium/. Writes <arguments>.json here."""
import json, math, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "onemedium")]
from om_ends import Ends, Worked, cost
M, D, LW, T, PHI = 6., 3., 3., 6., math.pi / 4
GAIN = M + math.sqrt(2) * T * (2 + math.cos(PHI)) + 2 * LW                                        # standing cost E = K + GAIN
KV, KG = cost(-.5, M, D), cost(.5, M, D); EV, EG = KV + GAIN, KG + GAIN


def strengths(stand=0., hops=0.):
    """All standing costs and all hops higher by these shares."""
    a, b = 1 + stand, 1 + hops; return dict(M=M * b, D=D * b, LW=LW * b, Kv=EV * a - GAIN * b, Kg=EG * a - GAIN * b)


def weight(R, share, **k):
    s = Ends(R, **strengths(**k)); c = s.at_share(share) if abs(share - .5) > 1e-12 else 0.; w = Worked(s, s.side(c)); return w, (w.e[:4] * w.R).tolist()


def root(R, share, a, b, want=0., tol=1e-7):
    """The change of the standing cost at which the signed weight is as wanted, by secants."""
    f = lambda x: float(np.mean(weight(R, share, stand=x)[1][:2])) - want; fa, fb = f(a), f(b)
    for _ in range(8):
        c = b - fb * (b - a) / (fb - fa); a, fa, b = b, fb, c; fb = f(b)
        if abs(fb) < tol: break
    return b, fb


if __name__ == "__main__":
    t0 = time.time(); what, arg = sys.argv[1], sys.argv[2:]; name = "_".join(sys.argv[1:]); out = {"standing cost in voxels and gaps, in v over a grain": [EV, EG], "gain by the hops": GAIN}
    if what == "lever":
        R = int(arg[0]); sh = json.load(open(os.path.join(HERE, "..", "onemed" if os.path.isdir(os.path.join(HERE, "..", "onemed")) else "onemedium", "a_%d.json" % R)))["balance"]["share"]; f = lambda **k: float(np.mean(weight(R, sh, **k)[1][:2]))
        z = f(); up, dn = f(stand=1e-3), f(stand=-1e-3); al = f(stand=1e-3, hops=1e-3); out.update({"share": sh, "weight": z, "for each unit of share of change of the standing cost": (up - dn) / 2e-3, "up alone": (up - z) / 1e-3, "all parts 0.1 per cent higher": al - z})
    elif what == "window":
        out["equal shares"] = []
        for x in arg: l = weight(5, .5, stand=float(x) / 100)[1]; out["equal shares"].append({"change, per cent": float(x), "signed levels, v/R": l}); print(x, l, flush=True)
    elif what == "shares":
        sh = float(arg[0]); g = {.35: -.002, .5: .004, .65: .010}[sh]; x, r = root(5, sh, g - 5e-4, g + 5e-4); out.update({"share": sh, "balance at a change of, per cent": x * 100, "left over": r})
    elif what == "speed":                                                                         # the top speed at a weight of 0.025 v/R, and what the standing cost alone does to it
        R = 5; sh = json.load(open(os.path.join(HERE, "..", "onemed" if os.path.isdir(os.path.join(HERE, "..", "onemed")) else "onemedium", "a_%d.json" % R)))["balance"]["share"]; x0 = .025 / 59; r = []
        for d in (-1e-4, 0., 1e-4): w, l = weight(R, sh, stand=x0 + d); q = w.electron(); r.append([x0 + d, q["weight"], q["speed between the four"][0]]); print(r[-1], round(time.time() - t0), flush=True)
        w, l = weight(R, sh, stand=x0, hops=1e-3); q = w.electron(); v = 1 + 1e-3; r.append(["hops 0.1 per cent higher", q["weight"], q["speed between the four"][0]])
        out.update({"change, weight, speed over v": r, "speed for each unit of share of the standing cost": (r[2][2] - r[0][2]) / 2e-4 / r[1][2], "speed for each unit of share of the hops": (r[3][2] / r[1][2] - 1) / 1e-3, "weight for each unit of share of the standing cost": (r[2][1] - r[0][1]) / 2e-4, "weight for each unit of share of the hops": (r[3][1] - r[1][1]) / 1e-3})
    elif what == "hops":                                                                          # the same with all hops alone, by the same small step; weight and top speed in the medium's own v
        R = 5; h = float(arg[0]); sh = json.load(open(os.path.join(HERE, "..", "onemed" if os.path.isdir(os.path.join(HERE, "..", "onemed")) else "onemedium", "a_%d.json" % R)))["balance"]["share"]
        w, l = weight(R, sh, stand=.025 / 59, hops=h); q = w.electron(); out.update({"hops": h, "weight in v/R": q["weight"] / (1 + h), "speed over the old v": q["speed between the four"][0]})
    out["seconds"] = round(time.time() - t0); json.dump(out, open(os.path.join(HERE, name + ".json"), "w"), indent=1); print(json.dumps(out))
