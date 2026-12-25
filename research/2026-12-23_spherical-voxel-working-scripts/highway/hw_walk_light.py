"""Added after, not among the fixed lines: how light's speed depends on its wave number on the published walk, if light is a loose pair with the beat 2 w(k/2).

w(k) as in hw_clock.py. Unit of length: the contact between neighboring places of the body-centered net, d; unit of time: the tick; the common speed of long waves is d/sqrt3 a tick... in these units 1/sqrt3.
Speed of a wave packet = slope of the beat along k. First order in k is read off along many ways; then the arrival times of a gamma-ray burst are laid against it.
"""
import json, os
import numpy as np
from hw_clock import w
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
rng = np.random.default_rng(7); u = rng.normal(size=(20000, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; u = np.concatenate([u, np.array([[1, 1, 1], [1, -1, 1], [1, 0, 0], [1, 1, 0]]) / np.sqrt([[3], [3], [1], [2]])])
s3 = np.sqrt(3); half = lambda k, h: w(k[:, None] * u / s3, h); beat = lambda k, h: 2 * half(k / 2, h)
def slope(f, k, h, e=1e-3):
    K = np.full(len(u), k); return (f(K + e, h) - f(K - e, h)) / (2 * e) * s3                     # over the speed of long waves
out = {}
for h in (1, -1):
    a = [(slope(beat, k, h) - 1) / k for k in (.05, .1)]; a = 2 * a[0] - a[1]                    # first-order coefficient: speed = 1 + a k d
    b = [(slope(half, k, h) - 1) / k for k in (.05, .1)]; b = 2 * b[0] - b[1]
    out["hand %+d" % h] = {"light, first order, least and most over all ways": [float(a.min()), float(a.max())], "a half, the same": [float(b.min()), float(b.max())], "along (1,1,1)": float(a[-4]), "along a cube axis": float(a[-2]),
                           "by head, h sqrt3 u_x u_y u_z /2 * 2": float(np.abs(a - h * u.prod(1) * a[-4] / (1 / (3 * s3)) / h).max())}
most = max(abs(x) for v in out.values() for x in v["light, first order, least and most over all ways"])
EPl, HBC = 1.220890e19, 1.973269804e-16                                                          # GeV; GeV m
rms = float(np.sqrt(((np.abs(out["hand +1"]["along (1,1,1)"]) * 3 * s3 * u[:20000].prod(1)) ** 2).mean()))
for name, c in (("the worst way", most), ("a middling way", rms)):
    out["spacing allowed by arrival times, m, " + name] = HBC / (10 * EPl) / c                     # |speed change| = E/(10 E_Planck) at the most: c k d <= hbar c k/(10 E_Planck)
out["Planck's length, m"] = HBC / EPl
json.dump(out, open(os.path.join(OUT, "walk_light.json"), "w"), indent=1); print(json.dumps(out, indent=1))
