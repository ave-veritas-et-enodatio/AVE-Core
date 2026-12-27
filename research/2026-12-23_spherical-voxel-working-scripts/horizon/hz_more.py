"""Test 16, ADDED AFTER the first fits were seen (hz_fit.py), to be named so wherever they are quoted:
  1 the most that a flow may pay if it came over the place where space recedes at light's speed: set out at the redshift where that
    place was on our line of sight, and in the kindest case all used up just today; and one that keeps coming, before today and after
  2 flows made out of matter since redshift 0.5, 1 and 2, with a published count of matter today as one more measurement
  3 the drift read as a flow, with DESI's two distances at redshift 0.706 left out, and with an onset spread in time
Writes out/more.json."""
import json
import math
import os
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from scipy.integrate import quad                                     # noqa: E402
from scipy.optimize import brentq                                    # noqa: E402
from hz_payers import D, Edge, Flow, Spread, highest, np             # noqa: E402
from hz_fit import bg                                                # noqa: E402

COUNTS = {"DES six years": (0.333, 0.028), "KiDS-Legacy and DES three years": (0.277, 0.028), "clusters, eROSITA": (0.29, 0.02)}    # lower errors (2601.14559, 2503.19442, 2402.08458)
ONSETS = np.concatenate([np.arange(0.1, 0.4, 0.05), np.arange(0.4, 1.0, 0.04), np.arange(1.0, 2.01, 0.2)])


class Counted(D.Sky):
    """one more measurement: the matter there is today"""
    def __init__(self, sn, flow, count):
        super().__init__(sn, True)
        self.flow, self.count_ = flow, count

    def today(self, p, f):
        om, _, ol = bg(p)
        taken = self.flow.parts(f, 1.0)[2]
        return om - taken * ol / (1 - taken)

    def misses(self, p, make, dials):
        f = dials[0] if make is self.flow else 0.0
        return np.concatenate([super().misses(p, make, dials), [(self.today(p, f) - self.count_[0]) / self.count_[1]]])


def without(sky, z):
    """the same survey with the distances at redshift z left out: the covariance is cut, not its inverse"""
    k = np.abs(sky.bz - z) > 1e-3
    cov = np.linalg.inv(sky.broot.T @ sky.broot)[np.ix_(k, k)]
    sky.bz, sky.bv, sky.bk = sky.bz[k], sky.bv[k], [q for q, y in zip(sky.bk, k) if y]
    sky.broot = np.linalg.cholesky(np.linalg.inv(cov)).T
    return sky, int(np.sum(~k))


def crossing(p):
    om, orad, ol = bg(p)

    def e(z):
        return math.sqrt(om * (1 + z) ** 3 + orad * (1 + z) ** 4 + ol)
    return brentq(lambda z: quad(lambda x: 1 / e(x), 0, z)[0] / (1 + z) * e(z) - 1, 0.5, 5)


def drift(sky, make, st, two):
    best = None
    for zs in ONSETS:
        b = sky.best(make(float(zs)), (0.03,), low=[0.0], high=[0.95])
        if best is None or b["chi2"] < best[0]["chi2"]:
            best = (b, float(zs))
    b, zs = best
    return {"gain": st["chi2"] - b["chi2"], "two gain": st["chi2"] - two["chi2"], "zs": zs, "share": float(b["dials"][0])}


def one(sn):
    sky = D.Sky(sn, True)
    st = sky.best("steady")
    out = {}
    zc = crossing(st["p"])
    out["edge"] = {"redshift": zc}
    for nm, n, born in (("light, from outside", 4, "outside"), ("light, out of matter", 4, "matter"), ("slow, out of matter", 3, "matter")):
        b, up, p = highest(sky, Flow(zc, n, born), st, top=0.6, first=0.005)
        out["edge"][nm] = {"best": float(b["dials"][0]), "gain": st["chi2"] - b["chi2"], "at most": float(up), "p there": [float(x) for x in p]}
    b, up, p = highest(sky, Edge(), st, top=0.5, first=1e-5)
    om, orad, ol = bg(p)
    w = Edge().way(1 / (1 + np.array([0.0, 0.5, 1.0, 2.0, 100.0])), om, orad, ol)
    out["keeps coming"] = {"best": float(b["dials"][0]), "gain": st["chi2"] - b["chi2"], "at most": float(up), "under way over share x level at redshift 0, .5, 1, 2, 100": [float(x) for x in w]}
    out["counted"] = {}
    for nm, n in (("light", 4), ("slow", 3)):
        for zs in (0.5, 1.0, 2.0):
            mk = Flow(zs, n, "matter")
            row = {}
            for c, v in COUNTS.items():
                s2 = Counted(sn, mk, v)
                b, up, p = highest(s2, mk, st, top=0.6)
                row[c] = {"at most": float(up), "best": float(b["dials"][0]), "matter today there": float(s2.today(p, up))}
            b, up, p = highest(sky, mk, st, top=0.6)
            row["no count"] = {"at most": float(up), "best": float(b["dials"][0]), "matter today there": float(Counted(sn, mk, (0, 1)).today(p, up))}
            out["counted"][f"{nm} | {zs}"] = row
    two = sky.best("two", (-0.8, -0.6))
    out["drift"] = {"as before": drift(sky, lambda z: Flow(z), st, two)}
    for over in (0.1, 0.2):
        out["drift"][f"spread {over}"] = drift(sky, lambda z: Spread(z, over), st, two)
    cut, left = without(D.Sky(sn, True), 0.706)
    s0, t0 = cut.best("steady"), cut.best("two", (-0.8, -0.6))
    out["drift"]["without 0.706"] = drift(cut, lambda z: Flow(z), s0, t0) | {"left out": left}
    return str(sn), out


if __name__ == "__main__":
    with Pool(4) as pool:
        res = dict(pool.map(one, [None] + D.NEW, chunksize=1))
    json.dump(res, open(os.path.join(HERE, "out", "more.json"), "w"), indent=1)
    names = list(res)
    print("1 A FLOW THAT CAME OVER THE PLACE WHERE SPACE RECEDES AT LIGHT'S SPEED, most of the bill at two sigma, per cent")
    print("  set out at redshift " + ", ".join(f"{res[k]['edge']['redshift']:.2f}" for k in names) + "   (" + ", ".join(names) + ")")
    for nm in ("light, from outside", "light, out of matter", "slow, out of matter"):
        print(f"  {nm:22s}" + "".join(f"{100 * res[k]['edge'][nm]['at most']:8.2f} (best {100 * res[k]['edge'][nm]['best']:.2f}, gain {res[k]['edge'][nm]['gain']:.2f})" for k in names))
    print(f"  {'keeps coming for ever':22s}" + "".join(f"{100 * res[k]['keeps coming']['at most']:12.5f} (gain {res[k]['keeps coming']['gain']:.2f})" for k in names))
    print("    under way, over share x level, at redshift 0, .5, 1, 2, 100: " + ", ".join(f"{x:.4g}" for x in res["None"]["keeps coming"]["under way over share x level at redshift 0, .5, 1, 2, 100"]))
    print("\n2 FLOWS MADE OUT OF MATTER, most of the bill at two sigma, per cent (matter left today in brackets)")
    for key in res["None"]["counted"]:
        for c in ["no count"] + list(COUNTS):
            print(f"  {key:12s} {c:34s}" + "".join(f"{100 * res[k]['counted'][key][c]['at most']:8.1f} ({res[k]['counted'][key][c]['matter today there']:.3f})" for k in names))
    print("\n3 THE DRIFT READ AS A FLOW LIKE LIGHT FROM OUTSIDE")
    for key in res["None"]["drift"]:
        for k in names:
            d = res[k]["drift"][key]
            print(f"  {key:16s} {k:12s} gain {d['gain']:6.2f} (two numbers {d['two gain']:5.2f}), set in at {d['zs']:.2f}, pays {100 * d['share']:.1f} per cent")
