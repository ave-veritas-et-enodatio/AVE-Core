"""Test 13, lines Q2760, Q2762 to Q2765, Q2768 to Q2770: every way for new voxels to come in, fitted to DESI's 13 distances,
the early sky's three numbers and one supernova set at a time. Writes out/fits.json and says what it found.

A gain is how much chi squared falls below that of a steady level on the same data. Matter, the pace of growth and ordinary
matter are fitted along every time."""
import json
import math
import os
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dr_sky import FILES, NEW, OLD, Sky, digest, matter, shape      # noqa: E402
import numpy as np                                                   # noqa: E402
from scipy.optimize import brentq                                    # noqa: E402

HALF = 0.5                                                           # redshift 0.5, the span all lines are written for
DATES = [0.02, 0.04, 0.05, 0.06, 0.07, 0.08, 0.1, 0.12, 0.14, 0.17, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6, 0.7, 0.8, 1.0, 1.3, 1.7, 2.3]


def err(f, i):
    return math.sqrt(f["cov"][3 + i, 3 + i])


def one_dial(s, base, make, start, low=None, high=None, tries=()):
    """best dial, its error where chi squared has risen by 1, and by 4, on both sides"""
    def chi(x, p0=base["p"]):
        return s.best(make, (x,), fixed=True, p0=p0)["chi2"]

    best = None
    for x0 in (start,) + tuple(tries):
        f = s.best(make, (x0,), p0=base["p"], low=None if low is None else [low], high=None if high is None else [high])
        if best is None or f["chi2"] < best["chi2"]:
            best = f
    x, c = best["dials"][0], best["chi2"]
    if low is not None and base["chi2"] <= c + 1e-6:                 # nought is the best place on the side that means something
        x, c, best = low, base["chi2"], dict(best, chi2=base["chi2"], p=base["p"], dials=(low,))
    out = {"gain": base["chi2"] - c, "dial": x, "p": list(best["p"]), "half": float(shape(make, (x,), best["p"], HALF)[0])}
    step = max(0.02, err(best, 0) if np.isfinite(err(best, 0)) and err(best, 0) < 5 else 0.05)
    for name, rise in (("one", 1.0), ("two", 4.0)):
        up = x + step
        while chi(up, best["p"]) - c < rise and up - x < 60 * step:
            up += step
        out[name + "_up"] = brentq(lambda y: chi(y, best["p"]) - c - rise, max(x, up - step), up, xtol=1e-4) if chi(up, best["p"]) - c >= rise else None
        dn = x - step
        if low is not None and dn <= low:
            dn = low
        while chi(dn, best["p"]) - c < rise and x - dn < 60 * step and (low is None or dn > low):
            dn = dn - step if low is None else max(low, dn - step)
        out[name + "_down"] = brentq(lambda y: chi(y, best["p"]) - c - rise, dn, min(x, dn + step), xtol=1e-4) if chi(dn, best["p"]) - c >= rise else None
    return out


def job(what):
    name, early = what
    t = time.time()
    s = Sky(name, early)
    steady = s.best("steady")
    base = {"chi2": steady["chi2"], "p": steady["p"]}
    r = {"set": name, "early": early, "count": s.count, "steady": steady["chi2"], "h": float(steady["p"][0]), "matter": float(matter(steady["p"]))}

    # one number, and the yardstick of two
    f = s.best("w", (-1.0,), p0=base["p"])
    r["w"] = {"gain": base["chi2"] - f["chi2"], "w": f["dials"][0], "err": err(f, 0)}
    f = s.best("two", (-0.9, -0.3), p0=base["p"])
    z = np.linspace(0, 2.33, 2331)
    u = shape("two", f["dials"], f["p"], z)
    w0, wa = f["dials"]
    k = int(np.argmax(u))
    r["two"] = {"gain": base["chi2"] - f["chi2"], "w0": w0, "wa": wa, "err0": err(f, 0), "erra": err(f, 1), "corr": f["cov"][3, 4] / err(f, 0) / err(f, 1),
                "h": float(f["p"][0]), "matter": float(matter(f["p"])), "peak_z": float(z[k]), "peak": float(u[k]), "half": float(np.interp(0.5, z, u)),
                "at1": float(np.interp(1, z, u)), "at15": float(np.interp(1.5, z, u)), "at2": float(np.interp(2, z, u)),
                "cost_now": -w0, "cost_1": -(w0 + wa / 2), "alike_z": (-1 - w0) / (wa + 1 + w0) if wa + 1 + w0 != 0 else None, "p": list(f["p"])}

    # how well the level at redshift 1.5 is known: it takes the place of the second number
    big, part = math.log(2.5), 0.6

    def second(w0, q):
        return (q - 3 * (1 + w0) * big) / (3 * (big - part))

    def swap(d, a):
        w0, wa = d[0], second(*d)
        return a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a))

    g = s.best(swap, (w0, math.log(r["two"]["at15"])), p0=f["p"])
    r["two"]["at15_err"] = err(g, 1)

    if early:
        r["fed"] = one_dial(s, base, "fed", 0.0)
    if early and name not in OLD:
        r["late"] = one_dial(s, base, "late", 0.0)
        r["inner"] = one_dial(s, base, "inner", 0.0)
        for make in ("late", "inner"):                               # a lateness that makes 10 per cent since redshift 0.5
            def lack(x, make=make):
                q = s.best(make, (x,), fixed=True, p0=base["p"])
                return shape(make, (x,), q["p"], HALF)[0] - 1.1
            x = brentq(lack, 0.05, 1.2, xtol=1e-5)
            r[make]["ten"] = {"dial": x, "worse": s.best(make, (x,), fixed=True, p0=base["p"])["chi2"] - base["chi2"]}
        r["leak"] = one_dial(s, base, "leak", 0.3, low=0.0, high=30.0)
        r["swing"] = one_dial(s, base, "swing", 0.8, low=0.0, high=30.0, tries=(3.0,))
        r["young"] = dated(s, base)
        # no level at all: in a flat space, and in one that may be curved
        r["none"] = {"flat": s.best("none", p0=[0.6, 0.142, 0.02223])["chi2"] - base["chi2"], "curved": s.best("empty", p0=[0.68, 0.142, 0.02223])["chi2"] - base["chi2"]}
    if name:                                                         # the near supernovae with a brightness of their own, and without them
        n = Sky(name, early, near=0.1)
        a, b = n.best("steady", p0=base["p"]), n.best("two", (w0, wa), p0=f["p"])
        o, e = n.offsets(a["p"], "steady", ())
        o2, e2 = n.offsets(b["p"], "two", b["dials"])
        y = dated(n, {"chi2": a["chi2"], "p": a["p"]}) if early and name in NEW else {"gain": None, "zs": None, "ratio": None}
        r["near"] = {"young": {k: y[k] for k in ("gain", "zs", "ratio")}, "how_many": int(np.sum(n.z < 0.1)), "of": len(n.z), "gain": a["chi2"] - b["chi2"], "offset": float(o[1]), "offset_err": float(e[1]),
                     "offset_two": float(o2[1]), "worth": base["chi2"] - a["chi2"], "w0": b["dials"][0], "wa": b["dials"][1], "err0": err(b, 0), "erra": err(b, 1)}
        n = Sky(name, early, floor=0.1)
        a, b = n.best("steady", p0=base["p"]), n.best("two", (w0, wa), p0=f["p"])
        r["cut"] = {"gain": a["chi2"] - b["chi2"]}
    r["seconds"] = time.time() - t
    return r


def since(zs):
    """'young unlike old' for one given date; the dial left is what a new voxel costs since then over what one cost before"""
    s = 1 / (1 + zs)

    def f(d, a):
        c0 = 1 / (d[0] + (1 - d[0]) * s ** 3)
        return np.where(a < s, c0, c0 * (d[0] + (1 - d[0]) * (s / a) ** 3))
    return f


def dated(s, base):
    """the date is hunted from place to place, then both dials together"""
    by = []
    for zs in DATES:
        q = s.best(since(zs), (0.9,), p0=base["p"])
        by.append((zs, base["chi2"] - q["chi2"], q["dials"][0], err(q, 0), q["p"]))
    top = max(by, key=lambda q: q[1])
    q = s.best("young", (top[0], top[2]), p0=top[4], low=[0.02, -5.0], high=[2.32, 5.0])
    zs, ratio, p, gain = (q["dials"][0], q["dials"][1], q["p"], base["chi2"] - q["chi2"])
    if gain < top[1]:
        zs, ratio, p, gain = top[0], top[2], top[4], top[1]
    return {"gain": gain, "zs": float(zs), "ratio": float(ratio), "half": float(shape("young", (zs, ratio), p, HALF)[0]), "p": [float(v) for v in p],
            "by_date": [[float(v) for v in q[:4]] for q in by]}


def main():
    jobs = [(n, True) for n in [None] + NEW + OLD] + [(n, False) for n in [None] + NEW + OLD]
    with Pool(4) as pool:
        got = pool.map(job, jobs, chunksize=1)
    out = {"digests": {k: digest(k) for k in FILES}, "fits": got}
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    with open(os.path.join(HERE, "out", "fits.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    for r in got:
        t = r["two"]
        print(f"\n== {r['set'] or 'no supernovae'}, {'with' if r['early'] else 'WITHOUT'} the early sky: {r['count']} numbers, steady {r['steady']:.2f}, h {r['h']:.4f}, matter {r['matter']:.4f}  ({r['seconds']:.0f} s)")
        print(f"   one number  w {r['w']['w']:.3f} +- {r['w']['err']:.3f}  gain {r['w']['gain']:.2f}")
        print(f"   two numbers w0 {t['w0']:.3f} +- {t['err0']:.3f}  wa {t['wa']:.2f} +- {t['erra']:.2f}  gain {t['gain']:.2f}; peak {100 * (t['peak'] - 1):.1f} % at z {t['peak_z']:.2f}, z 0.5 {t['half']:.3f}, "
              f"z 1 {t['at1']:.3f}, z 1.5 {t['at15']:.3f} (+- {100 * t['at15_err']:.0f} %), z 2 {t['at2']:.3f}; new over old now {t['cost_now']:.3f}, z 1 {t['cost_1']:.3f}")
        if r["early"]:
            for m in ("late", "inner", "leak", "swing", "fed"):
                if m not in r:
                    continue
                q = r[m]
                say = lambda x: "none" if x is None else f"{x:.4f}"  # noqa: E731
                print(f"   {m:6s} dial {q['dial']:.4f}  1 sigma [{say(q['one_down'])}, {say(q['one_up'])}]  2 sigma [{say(q['two_down'])}, {say(q['two_up'])}]  gain {q['gain']:.2f}  z 0.5 {q['half']:.4f}"
                      + (f"  ten per cent: dial {q['ten']['dial']:.3f}, worse by {q['ten']['worse']:.1f}" if "ten" in q else ""))
        if "young" in r:
            q = r["young"]
            print(f"   young  since z {q['zs']:.3f}, ratio {q['ratio']:.3f}, gain {q['gain']:.2f}, z 0.5 {q['half']:.4f}; gain (ratio) by date " + " ".join(f"{v[0]:.2f}:{v[1]:.1f}({v[2]:.2f})" for v in q["by_date"]))
            print(f"   no level: flat {r['none']['flat']:.0f} worse, curved {r['none']['curved']:.0f} worse")
        if r["set"]:
            q = r["near"]
            print(f"   {q['how_many']} of {q['of']} nearer than z 0.1 with a brightness of their own: gain {q['gain']:.2f} (left out {r['cut']['gain']:.2f}), offset {q['offset']:.4f} +- {q['offset_err']:.4f} mag with a steady level, {q['offset_two']:.4f} with two numbers; worth {q['worth']:.2f}" + (f"; young unlike old then gains {q['young']['gain']:.2f} (since z {q['young']['zs']:.2f}, ratio {q['young']['ratio']:.2f})" if q["young"]["gain"] is not None else ""))


if __name__ == "__main__":
    main()
