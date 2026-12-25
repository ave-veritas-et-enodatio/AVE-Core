"""Added after the fixed lines: could a shorter row of stronger, one-way steps do what the trial's 28 weak ones do, and push the voxels less?

With b = 0 a step passes a wave on in one direction only. Then two things leak. The light wave itself goes on by miss / a a place, miss being what noise adds
to its tie. And where noise turns it into another wave of the net, that one goes on by e^-l a place, 2 cosh l = (K^2 + T^2 + a^2) / (a T), which is slow for
waves whose tie is near a. So the step must be well over the miss and well under the start. This script looks for the best one.

For each strength r of the tie by area and each step a = c r: isolation per place with noise, from rows of 6 and 12 places on six nets of 125 bubbles as they
fell; the places needed for 110.6 dB, half of them with the noise of the left half and half with light's; the spring of so many places' sea on one bubble of
the foam in good order, for 24 kinds, against 508 (section 9WC).
Writes out/short.json."""
import json
import os
import time
from multiprocessing import Pool

import st_lib as st
import numpy as np

import st_sea as ss
cl, wh = st.cl, ss.wh
RS, CS = (0.15, 0.3, 0.5, st.R_AREA, 1.2), (0.3, 0.5, 0.75, 1.0, 1.5, 2.0)
HOLD, NEED = 12 * 41.8 + 4 * 1.5, 110.6


def quiet(a):
    seed, r = a
    net = cl.make(125, seed, "foam")
    modes = st.light_modes(net)
    out = {}
    for name, al in (("light", st.LIGHT), ("left half", st.LEFT)):
        parts = st.kernel(net, "area", r, th=st.jitter(modes, al, np.random.default_rng(143300 + seed)))
        out[name] = [[float(st.dB(st.leak(net, "area", r, st.Row(N, c * r, 0.0), parts=parts) / (c * r))) for N in (6, 12)] for c in CS]
    return out


def place(a):
    """the sea of one place of a long row with b = 0, whole box"""
    r, c, h = a
    raw = wh.good_order(3)[2]
    d = np.zeros((raw["n"], 3))
    d[0, 0] = h
    K, T = st.kernel(cl.make(raw["n"], 0, "foam", net=wh.moved(raw, d)), "area", r)
    s = c * r
    q = (np.arange(24) + 0.5) * np.pi / 24
    return -float(np.mean([np.sqrt(np.linalg.svd(K + 1j * (T - s * np.cos(x) * np.eye(len(K))), compute_uv=False) ** 2 + (s * np.sin(x)) ** 2).sum() for x in q]))


if __name__ == "__main__":
    t = time.time()
    out = dict(hold=HOLD, need=NEED, rows=[])
    with Pool(4) as p:
        q = p.map(quiet, [(s, r) for r in RS for s in range(6)], chunksize=1)
        jobs = [(r, c, h) for r in RS for c in CS for h in (0.0, 0.02, -0.02)]
        e = dict(zip(jobs, p.map(place, jobs, chunksize=2)))
    for i, r in enumerate(RS):
        g = q[6 * i:6 * i + 6]
        for j, c in enumerate(CS):
            k = (e[(r, c, 0.02)] + e[(r, c, -0.02)] - 2 * e[(r, c, 0.0)]) / 0.02 ** 2
            x = {name: np.array([z[name][j] for z in g]) for name in ("light", "left half")}
            per = {name: float((v[:, 1] - v[:, 0]).mean() / 6) for name, v in x.items()}
            first = {name: float(v[:, 0].mean() - 6 * per[name]) for name, v in x.items()}
            n = 2 * (NEED - np.mean(list(first.values()))) / (per["light"] + per["left half"])
            rec = dict(r=r, step=c * r, dB_a_place=per, dB_at_12={name: [float(v[:, 1].mean()), float(v[:, 1].min())] for name, v in x.items()}, places=float(n), spring_a_place=k, all_kinds=float(24 * k * n))
            out["rows"].append(rec)
            print(f"tie {r:.2f}, step {c*r:.2f}: {per['light']:5.1f} dB a place with light's noise, {per['left half']:5.1f} with the left half's; at 12 places {rec['dB_at_12']['light'][0]:.0f} and"
                  f" {rec['dB_at_12']['left half'][0]:.0f} (least {rec['dB_at_12']['left half'][1]:.0f}); {n:5.1f} places needed, each {k:.2f}, 24 kinds {24*k*n:.0f} against {HOLD:.0f}", flush=True)
    json.dump(out, open(os.path.join(st.OUT, "short.json"), "w"), indent=1)
    print(f"{time.time()-t:.0f} s")
