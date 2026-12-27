"""Q2703, Q2704: how the strain's share in the pace goes with the length of the wave, at the strength where the electron's own miss b would be nought. Writes out/log.json.

For long waves the strain's part of b is  -(alpha/pi) [ x b_hop - y b_light - z r^2/4 ] ln(1/ks) + a constant, with b_hop - r^2/4 the electron's own miss and b_light light's.
Where the electron is not faster than light in any part (b >= b_light) nothing is given off and the sums of st_even.py are clean. Three strengths there give the
law in r^2, a straight line, and its value at the strength that sets b to nought."""
import json
import os
import time
from multiprocessing import Pool

import numpy as np

import st_even as st                                                                                          # sets one thread for each worker

PS = [0.006, 0.009, 0.014, 0.02, 0.03, 0.045, 0.07, 0.1, 0.14, 0.2]
HOP = {"001": 1 / 3, "011": 1 / 6, "111": 1 / 9}
AP = 1 / 137.035999 / np.pi


def push(r2):
    return 0.0 if r2 == 0 else float(st.whole(np.zeros(3), np.sqrt(r2), 2, 96, True)[:3].sum())


def bent(a):
    """the same with light's own b made smaller by c, alike in all directions"""
    c, *rest = a
    st.BEND = c
    try:
        return st.job(tuple(rest))
    finally:
        st.BEND = 0.0


if __name__ == "__main__":
    t = time.time()
    R2 = {"001": (0.0, 0.5, 1.0), "011": (0.0, 0.25, 0.5), "111": (0.0, 0.16, 0.32)}
    with Pool(4) as pool:
        need = sorted({q for v in R2.values() for q in v})
        dm = dict(zip(need, pool.map(push, need)))
        jobs = [(float(np.sqrt(q)), tuple(int(c) for c in w), P, dm[q], 2, 80) for w in R2 for q in R2[w] for P in PS]
        got = pool.map(st.job, jobs, chunksize=1)
        BENDS = (0.02, 0.04)
        jb = [(c, 0.0, (0, 0, 1), P, 0.0, 2, 80) for c in BENDS for P in PS]
        gb = pool.map(bent, jb, chunksize=1)
    out = dict(rows=[], tuned=[])
    for w in R2:
        slopes = []
        for q in R2[w]:
            g = [x for x, j in zip(got, jobs) if x["way"] == w and abs(j[0] - np.sqrt(q)) < 1e-12]
            c, off = st.fit([x["p"] for x in g], [x["coulomb"] for x in g])
            c2, _ = st.fit([x["p"] for x in g[2:]], [x["coulomb"] for x in g[2:]])
            per_e, per_e2 = 2 * st.E2 * c[2], 2 * st.E2 * c2[2]
            slopes.append(per_e)
            out["rows"].append(dict(way=w, r2=q, per_e=float(per_e), without_two_longest=float(per_e2), constant=float(-2 * st.E2 * c[1]), over_alpha_pi=float(per_e / AP), bare_b=HOP[w] - q / 4,
                                    two_ways=float(max(abs(x["coulomb"] - x["feynman"]) for x in g))))
            print(f"{w} r^2 {q:.2f}: a wave e times longer changes the strain's b by {per_e:+.6f} ({per_e2:+.6f}), {per_e/AP:+.4f} alpha/pi; bare b {HOP[w]-q/4:.4f}, over it {per_e/AP/(HOP[w]-q/4):+.4f}; two ways {out['rows'][-1]['two_ways']:.0e}")
        q = np.array(R2[w])
        line = np.polyfit(q, slopes, 1)
        bent = np.polyfit(q, slopes, 2)[0]
        at = np.polyval(line, 4 * HOP[w])
        rec = dict(way=w, r2_tuned=4 * HOP[w], slope_r2=float(line[0]), slope_r2_over=float(line[0] * 4 / AP), bend=float(bent), at_tuned=float(at), over_alpha_pi_light=float(at / AP / (HOP[w] / 4)))
        out["tuned"].append(rec)
        print(f"   {w}: for r^2/4 {line[0]*4/AP:+.4f} alpha/pi (bend {bent:.1e}); where the electron's own b is nought {at:+.7f} a factor e = {rec['over_alpha_pi_light']:+.4f} alpha/pi times light's own b")
    # light's own share, by making light's b smaller by c; and all shares for a net that is alike in every direction
    s0 = next(x["per_e"] for x in out["rows"] if x["way"] == "001" and x["r2"] == 0)
    y = []
    for i, c in enumerate(BENDS):
        cc, _ = st.fit(PS, [x["coulomb"] for x in gb[i * len(PS):(i + 1) * len(PS)]])
        y.append(-(2 * st.E2 * cc[2] - s0) / AP / c)
        print(f"light's b less by {c}: per e {2*st.E2*cc[2]:+.6f}, so light's share y = {y[-1]:.4f}")
    a = {w: -next(x["per_e"] for x in out["rows"] if x["way"] == w and x["r2"] == 0) / AP for w in HOP}
    # hop's b and light's b on the even net: sum of fourth powers of the direction over 3 and over 12; 3/5 of that is alike in every direction
    lone, four = np.linalg.lstsq(np.array([[0.05, 1 / 30], [0.05, -1 / 120], [0.05, -1 / 45]]), np.array([a["001"], a["011"], a["111"]]), rcond=None)[0]
    z = float(np.mean([x["slope_r2_over"] for x in out["tuned"]]))
    y0 = float(np.mean(y))
    x0 = (lone + y0) / 4
    out["law"] = dict(x=float(x0), y=y0, z=z, by_bends=y, four_x_less_y=float(lone), the_same_for_the_uneven_part=float(four))
    print(f"alike in every direction: a wave e times longer changes the strain's b by -(alpha/pi) [{x0:.3f} b_hop - {y0:.3f} b_light - {z:.3f} r^2/4]")
    # the weight's own pull p, from the stored sums of section 9HG (r = 1, one electron at rest of weight m, a push off the axis)
    d = json.load(open(os.path.join(st.HERE, "..", "noise", "out", "net_turns.json")))
    pts = sorted((float(k.split()[0][2:]), v["speed squared less one"]) for k, v in d.items() if "way=F" in k and ("ny=8" in k))
    m, v = np.array([q for q in pts if 1e-5 <= q[0] <= 0.02]).T
    X = np.stack([np.ones_like(m), m, m * np.log(m), m ** 2, m ** 2 * np.log(m)], 1)
    c, *_ = np.linalg.lstsq(X / m[:, None] ** 0.5, v / m ** 0.5, rcond=None)
    out["pull"] = dict(at_1=float(c[1]), per_e=float(-c[2]), over_alpha_pi=float(-c[2] / AP), top=float(c[0]), misfit=float(np.abs(X @ c - v).max()))
    print(f"the weight's pull p = 1 is changed by {c[1]:+.5f} {c[2]:+.6f} ln(ms), that is {c[2]/AP:+.3f} alpha/pi for each factor e; top speed squared {c[0]:+.7f}; misfit {out['pull']['misfit']:.0e}")
    json.dump(out, open(os.path.join(st.HERE, "out", "log.json"), "w"), indent=1)
    print(f"{time.time()-t:.0f} s")
