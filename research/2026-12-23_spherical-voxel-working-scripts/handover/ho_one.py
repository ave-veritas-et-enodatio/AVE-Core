"""Q2001, Q2004 (by the closed form), Q2005, Q2007, Q2008 and the first half of Q2013: one contact
of a foam with all else held still, exactly.

ec n^2 + k (1 - cos theta), with ec = alpha / s^2 and k = beta s for a wall of side s between two
bubbles; for a corner of the foam as the voxel the same swap is a ring of area s^2 with three
contacts whose gaps are s.
"""
import numpy as np

import ho_common as h

alpha = 0.5 * h.G / h.TRI               # a wall with equal sides, gap 1
beta = 3 / 0.5 / h.G                    # three rings of area 0.5
Es, ss = (alpha * beta**2) ** (1 / 3), (alpha / beta) ** (1 / 3)
print(f"alpha {alpha:.4f}  beta {beta:.2f}  E* {Es:.3f}  s* {ss:.4f}")
out = dict(alpha=alpha, beta=beta, E=Es, s=ss)

# ---- Q2001: does it come in phase, and when
print("\nQ2001  side, mean cosine, rms angle (deg), most over least likely phase, rms lines, level")
rows = []
for s in (0.01, 0.02, 0.03, 0.05, 0.07, 0.08, 0.09, 0.1, 0.11, 0.15, 0.2, 0.3, 0.5, 0.6, 0.8, 1.0):
    n, e, v = h.one(alpha / s**2, beta * s, levels=3)
    g = v[:, 0]
    cos = (g[1:] * g[:-1]).sum()
    th = np.linspace(-np.pi, np.pi, 4001)
    p = np.abs(np.exp(1j * np.outer(th, n)) @ g) ** 2 / (2 * np.pi)
    rms = np.sqrt(np.trapezoid(p * th**2, th))
    rows.append((s, cos, np.degrees(rms), p.max() / p.min(), np.sqrt((g**2 * n * n).sum()), e[0], e[1] - e[0]))
    print("  " + "  ".join(f"{x:9.4g}" for x in rows[-1]))
out["q2001"] = rows


def cosine(s):
    g = h.one(alpha / s**2, beta * s, levels=1)[2][:, 0]
    return (g[1:] * g[:-1]).sum()


from scipy.optimize import brentq                                   # noqa: E402
half = brentq(lambda s: cosine(s) - 0.5, 0.02, 0.5)
print(f"mean cosine one half at a side of {half:.4f}, 0.9 at {brentq(lambda s: cosine(s) - .9, .02, .9):.4f}; "
      f"for all shapes at {half / ss:.4f} s*")
import json                                                         # noqa: E402
ev = json.loads((h.HERE / "ho_changes.json").read_text())["events"]
hs = np.array([half / ss * e["s"] for e in ev])
print("on the real changes of Q2000 at", np.quantile(hs, [0.05, 0.5, 0.95]).round(3))
out["half"] = half
out["half_real"] = np.quantile(hs, [0.05, 0.5, 0.95])

# ---- Q2004: a line still on a shutting wall
print("\nQ2004  side, chance of a line on the wall, power from one side to the next")
last = None
for s in (0.005, 0.01, 0.02, 0.03, 0.05, 0.1, 0.2, 0.5, 1.0):
    n, e, v = h.one(alpha / s**2, beta * s, levels=1)
    p = 1 - v[n == 0, 0][0] ** 2 if s > 0.02 else (v[n != 0, 0] ** 2).sum()
    pw = np.log(p / last[1]) / np.log(s / last[0]) if last else np.nan
    print(f"  {s:6.3f}  {p:.3e}  {pw:.3f}")
    out.setdefault("q2004", []).append((s, p))
    last = (s, p)

# ---- Q2005: how slow is slow. First order in the pace, summed over the levels at each size
print("\nQ2005  beat times for the whole opening, energy left behind (beats), pace at the hump (c)")
tau = np.linspace(0, 1, 40001)[1:]
side = tau - np.sin(2 * np.pi * tau) / (2 * np.pi)
pace = 1 - np.cos(2 * np.pi * tau)
keep = 14                                                          # levels taken along
grid = np.concatenate([np.geomspace(2e-3, 0.05, 160)[:-1], np.linspace(0.05, 1, 700)])
W, M = np.zeros((len(grid), keep)), np.zeros((len(grid), keep))
prev = None
for i, s in enumerate(grid):
    n, e, v = h.one(alpha / s**2, beta * s, extra=14, levels=2 * keep + 1)
    even = v[::-1] * 1.0
    par = np.sign((even * v).sum(0))
    v, e = v[:, par > 0][:, :keep + 1], e[par > 0][:keep + 1]
    N = (len(n) - 1) // 2
    dH = -2 * alpha / s**3 * n * n * v[:, 0] + beta * v[:, 0]
    dH[1:] -= beta / 2 * v[:-1, 0]
    dH[:-1] -= beta / 2 * v[1:, 0]
    if prev is not None:                                            # keep each level's sign
        pv, pN = prev
        m = min(N, pN)
        sg = np.sign((pv[pN - m:pN + m + 1] * v[N - m:N + m + 1]).sum(0))
        v = v * np.where(sg == 0, 1, sg)
        dH = dH * (sg[0] if sg[0] else 1)
    prev = (v, N)
    W[i] = e[1:] - e[0]
    M[i] = (v[:, 1:].T @ dH) / (e[1:] - e[0])
from scipy.interpolate import PchipInterpolator                    # noqa: E402
fw = PchipInterpolator(np.log(grid), np.log(W))
fm = PchipInterpolator(grid, M)
ok = side > grid[0]
t, s, p = tau[ok], side[ok], pace[ok]
w, m = np.exp(fw(np.log(s))), fm(s)
dt = t[1] - t[0]
phase = np.cumsum(w, 0) * dt
left = []
for T in (2, 3, 5, 7, 10, 15, 20, 25, 40, 80):
    a = (m * p[:, None] * np.exp(1j * T * phase)).sum(0) * dt
    E = (np.abs(a) ** 2 * w[-1]).sum()
    i = np.argmin(abs(s - 0.9204 * ss))
    left.append((T, E, p[i] / T))
    print(f"  {T:4d}  {E:.3e}  {p[i] / T:.4f}")
n, e, v = h.one(alpha, beta)
sudden = beta - e[0]
print(f"  at once: {sudden:.2f} (a phase open to all values on a full wall), level {e[0]:.3f}")
out["q2005"], out["sudden"] = left, sudden

# ---- Q2007: contacts all alike, so a wall is cut at full size
pn = v[:, 0] ** 2
print(f"\nQ2007  a wall cut at full size: no line in {pn[n == 0][0]:.3f} of cases, "
      f"{(pn * abs(n)).sum():.2f} lines on the average, rms {np.sqrt((pn * n * n).sum()):.2f}")
out["q2007"] = dict(none=pn[n == 0][0], mean=(pn * abs(n)).sum())
for area in (0.2, 0.4, 0.8):
    s = np.sqrt(area / h.TRI)
    n1, _, v1 = h.one(alpha / s**2, beta * s, levels=1)
    p1 = v1[:, 0] ** 2
    print(f"       with a wall of area {area}: none in {p1[n1 == 0][0]:.3f}, {(p1 * abs(n1)).sum():.2f} lines")

# ---- Q2008: the corner as the voxel, so a ring of three contacts with whole lines
print("\nQ2008  side, level on the corners' reading, as a plain spring, its mean cosine | on bubbles")
rows = []
for s in (0.001, 0.003, 0.01, 0.03, 0.1, 0.3, 1.0):
    ec = 3 * 0.5 * h.G * s / 0.45                                  # three contacts of area 0.45
    k = 1 / (h.G * h.TRI * s * s)                                  # one ring round the new wall
    n, e, v = h.one(ec, k, extra=40, levels=1)
    c = (v[1:, 0] * v[:-1, 0]).sum()
    b = h.lowest(alpha / s**2, beta * s)
    rows.append((s, e[0], 0.5 * np.sqrt(2 * ec * k), c, b))
    print("  " + "  ".join(f"{x:9.4g}" for x in rows[-1]))
pw = np.log(rows[0][1] / rows[2][1]) / np.log(rows[0][0] / rows[2][0])
print(f"  power of the side below 0.01: {pw:.4f}")
out["q2008"] = rows

# ---- Q2013, first half: light's own inertia, and the exponent for passing the hump
x = np.linspace(0.02, 12, 6000)
eps, mass = np.zeros_like(x), np.zeros_like(x)
for i, xx in enumerate(x):
    n, e, v = h.one(1 / xx**2, xx, extra=12)
    dH = -2 / xx**3 * n * n * v[:, 0] + v[:, 0]
    dH[1:] -= 0.5 * v[:-1, 0]
    dH[:-1] -= 0.5 * v[1:, 0]
    c = v[:, 1:].T @ dH
    eps[i], mass[i] = e[0], 2 * (c**2 / (e[1:] - e[0]) ** 3).sum()
i = eps.argmax()
print("\nQ2013  exponent for one contact, from the hump down to the level of a wall of side ...")
rows = []
for s in (0.3, 0.4, 0.5, 0.6, 0.8, 1.0):
    lev = np.interp(s / ss, x, eps)
    f = np.sqrt(np.maximum(2 * mass * (eps - lev), 0))
    S = np.trapezoid(f, x)
    rows.append((s, lev * Es, S, np.exp(-S)))
    print(f"  {s:.1f}  level {lev * Es:.2f} beats  S = {S:.3f}  e^-S = {np.exp(-S):.3f}")
print(f"  light's own inertia at the hump: {mass[i]:.3f} hbar^2/(E* s*^2) = {mass[i] / (Es * ss**2):.2f} hbar/(c d)")
out["q2013"] = rows
out["curve"] = dict(x=x[::20], eps=eps[::20], mass=mass[::20])
h.save("ho_one.json", out)
