"""The main numbers a second way.

1. The now through a falling shell as the one with the most room, not from the sliding law.
2. The time the drain needs, from the pace inside instead of from light rays.
3. Far from slow matter the whole drift is three sums over its momentum (*added after the lines were fixed*).
4. A voxel's last beat by a sum of another shape. The room taken in, against the published figure.
Usage: python hd_second.py   (a few seconds)
"""
import numpy as np
from mpmath import mp, mpf, quad as mquad, sqrt as msqrt
from scipy.integrate import quad
from scipy.optimize import brentq

from hd_common import FULL, SPACING, SUNS, c, length, load, math, save
from hd_shell import CH, QUAD, Shell, way_out

out = {}

# ------------------------------------------------ 1. most room
s = Shell("from rest far away", 1.0)
rows = []
for R0 in (6.0, 3.0, 2.0, 1.6):
    T0 = s.T(R0)

    def strength(R):
        """Let the now cross the shell at R and still reach far time T0. That fixes the strength outside."""
        f = lambda C: s.ray(R) + way_out(R, C, C * C - CH) - T0
        return brentq(f, math.sqrt(CH) * 1.0005, 1.6 * s.C(R0), xtol=1e-14)

    def room(R):
        C = strength(R)
        W = lambda r: math.sqrt(1 - 2 / r + C * C / r**4)
        L = 12.0
        near = quad(lambda r: r * r / W(r), R, L, **QUAD)[0]
        w1, w0 = (lambda z: math.sqrt(1 - 2 * z + C * C * z**4)), (lambda z: math.sqrt(1 - 2 * z))
        far = -C * C * quad(lambda z: 1 / (w1(z) * w0(z) * (w1(z) + w0(z))), 0, 1 / L, **QUAD)[0]   # what the strength changes there
        return 4 * math.pi * (R**3 / 3 + near + far)
    w = 0.004 * (R0 - s.stop())
    # flat at the top: fit a parabola through five places
    xs = R0 + w * np.linspace(-1, 1, 7)
    ys = np.array([room(x) for x in xs])
    fit = np.polyfit(xs - R0, ys - ys[3], 4)
    d = np.polyder(fit)
    top = brentq(lambda x: np.polyval(d, x), -w, w)
    rows.append([R0, R0 + top, strength(R0 + top), s.C(R0 + top), 2 * fit[2]])
    print("most room for the far time of R = %.2f: at R = %.6f (off %.1e), strength %.6f; by the sliding law %.6f there; the room bends down there (%.1f), so it is a most" % (R0, R0 + top, top, rows[-1][2], s.C(R0), 2 * fit[2]))
out["most room"] = rows

# ------------------------------------------------ 2. time from the pace
far = load("shell.json")["far"]
R1 = far["R_one_percent"]
t = quad(lambda R: 1 / (s.v(R) * s.pace(R)), R1, 2.0, epsabs=1e-9, epsrel=1e-9, limit=200)[0]
print("within 1 per cent after %.6f m/c by the pace, %.6f by light rays" % (t, far["one_percent"]))
out["time"] = [t, far["one_percent"]]

# ------------------------------------------------ 3. three sums
rng = np.random.default_rng(11)
y = rng.normal(size=(1000, 3))
p = rng.normal(size=(1000, 3)) * 1e-4 - 3e-5 * y + 4e-5 * np.cross(np.array([0.3, -0.5, 0.8]), y) + np.array([1e-5, 0, 2e-5])
P = p.sum(0)
Mom = y.T @ p                                                          # sum of y_i p_j
J = np.cross(y, p).sum(0)
D = np.trace(Mom)
Q = (Mom + Mom.T) / 2 - np.eye(3) * D / 3                              # what is left: the change of shape


def drift(x):
    d = x - y
    r = np.linalg.norm(d, axis=1)
    return (3.5 * p / r[:, None] + 0.5 * d * (d * p).sum(1)[:, None] / r[:, None] ** 3).sum(0)


res = []
for R in (30.0, 100.0, 300.0):
    dirs = rng.normal(size=(40, 3))
    dirs /= np.linalg.norm(dirs, axis=1)[:, None]
    miss = size = 0.0
    parts = np.zeros(3)
    for n in dirs:
        carry = (3.5 * P + 0.5 * n * (n @ P)) / R
        whirl = 2 * np.cross(J, n) / R**2
        drain = D * n / R**2
        shape = (3 * (Q @ n) + 1.5 * n * (n @ Q @ n)) / R**2
        V = drift(R * n)
        miss = max(miss, np.linalg.norm(V - carry - whirl - drain - shape))
        size = max(size, np.linalg.norm(whirl + drain + shape))
        parts = np.maximum(parts, [np.linalg.norm(whirl), np.linalg.norm(drain), np.linalg.norm(shape)])
    res.append([R, miss / size, *parts / size])
    print("a cloud of 1,000 slow masses, at %g: straight, turning, inward and shape-changing momentum give the drift to %.1e of the last three (their shares %.2f, %.2f, %.2f)" % (R, miss / size, *(parts / size)))
print("  inward momentum D = %.4e, strength of the drain -D" % D)
out["three sums"] = res

# ------------------------------------------------ 4. last beat, room
mp.dps = 50
last = load("shell.json")["own"]["rows"]
chk = []
for name, suns in SUNS.items():
    L = mpf(length(suns))
    x = mpf(SPACING) / L * mpf(FULL) / mpf("2.25")
    # T = int r^4 dr/(C (r - 3/2) sqrt(kap)): split off the pole at 3/2
    C = msqrt(mpf(27)) / 4
    g = lambda r: r**4 / msqrt(r * r + r + mpf("0.75"))
    a = mpf("1.5")
    T = (g(a) * mp.log(mpf("0.5") / x) + mquad(lambda r: (g(r) - g(a)) / (r - a) if r != a else mp.diff(g, a), [a, 2])) / C
    chk.append([name, float(T * L / c), last[name]["last_beat_s"]])
    print("%-20s last beat after %.6g s and %.6g s" % tuple(chk[-1]))
out["last beat"] = chk
print("room taken in each m/c: %.6f m^3, published 3 sqrt3 pi = %.6f" % (4 * math.pi * FULL, 3 * math.sqrt(3) * math.pi))
out["room"] = [4 * math.pi * FULL, 3 * math.sqrt(3) * math.pi]
save("second.json", out)
