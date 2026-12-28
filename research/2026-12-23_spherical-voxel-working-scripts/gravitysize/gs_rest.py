"""Q2655 and Q2656. The static law that follows from one share kappa, and how much the room of a settled voxel matters.

Part 1. What the voxels and a mass at rest hold together is sum over voxels of pace x (what it holds), with -kappa R s^2 beats of it from bending. On a
space whose rulers are all alike in every direction, h = f^4, the sum is  integral of N (8 A f lap f + rho), A = kappa hbar c / s^2, rho the rest energy in a
coordinate volume. It has to stand still against every change of N and of f:
    8 A f lap f + rho = 0        8 A (lap (N f) + N lap f) = 0
Solved here on a radial grid round an even ball and set beside pace 1 - u and rulers 1 + u, u = m/r, m = M c^2/(16 pi A). For a strong load the two masses,
one from the pace and one from the rulers, part at second order, as they must: nothing holds such a ball up, so it is not a mass at rest.
Part 2. For each wall law of section 9LB: law and noise together at a room v, their slope at the settled room, and what a side 2.5 per cent shorter for
each x = 1 would do to kappa, for a number that is given and for voxels that come and go at a price."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "settling"))
import gs_lib as gs
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
import se_lib as se

say = gs.Say("rest.txt")


def ball(load, n=4000, far=400.0):
    """an even ball of radius 1 that holds rest energy; load = m/1. Units A = 1/(16 pi), so that m = M"""
    r = np.r_[np.linspace(0, 2, n // 2, endpoint=False), np.geomspace(2, far, n // 2)]
    m = (r[1:] + r[:-1]) / 2                                                  # shells; values live on their middles
    d = np.diff(m)
    face = 4 * np.pi * r[1:-1] ** 2 / d
    k = len(m)
    vol = 4 * np.pi / 3 * np.diff(r ** 3)
    L = sp.diags([np.r_[face, 0] * -1 - np.r_[0, face], face, face], [0, 1, -1], format="lil")
    # far off a value goes as 1 + q/r: the last shell gives q/(4 pi) back through its outer face
    edge = 4 * np.pi * r[-1]                                                  # flux out for f - 1 at the edge as q/r
    L[k - 1, k - 1] -= edge
    b = np.zeros(k)
    b[-1] = edge                                                              # the 1 of far away
    L = L.tocsc()
    inside = np.clip((1 - r[:-1] ** 3) / np.diff(r ** 3), 0, 1)
    rho = load * vol * inside / (4 * np.pi / 3)                               # rest energy in each shell, sums to load
    A = 1 / (16 * np.pi)
    f = np.ones(k)
    for _ in range(200):                                                      # 8 A f (L f + b) + rho = 0
        g = spl.spsolve(L, -b - rho / (8 * A * f))
        if abs(g - f).max() < 1e-13:
            break
        f = g
    # with X = N f:  L X + b = -(X/f)(L f + b) = X rho/(8 A f^2)
    X = spl.spsolve(L - sp.diags(rho / (8 * A * f * f)), -b)
    return m, X / f, f * f


say("PART 1. Pace and rulers round an even ball of radius 1 from the balance alone")
for load in (1e-6, 1e-3, 1e-1):
    r, N, ruler = ball(load)
    mm = None
    for at in (1.5, 5.0, 50.0):
        i = np.argmin(abs(r - at))
        # the mass seen from far away, from the ruler's own law f = 1 + m/2r
        m = 2 * r[i] * (np.sqrt(ruler[i]) - 1)
        say(f"  load {load:g}, r = {r[i]:.3f}: (1 - pace) r = {(1 - N[i]) * r[i]:.6e}, (rulers - 1) r = {(ruler[i] - 1) * r[i]:.6e}, mass from the rulers {m:.6e}, pace over (1 - m/2r)/(1 + m/2r) = {N[i] / ((1 - m / 2 / r[i]) / (1 + m / 2 / r[i])):.8f}")
say("  so both shift by m/r with m = M c^2 s^2/(16 pi kappa hbar c), which is G M/c^2 if s = sqrt(16 pi kappa) Planck lengths")
for k in (1.0, 1.7047):
    s = gs.planck(k) * gs.LP
    say(f"  kappa = {k}: s = {gs.planck(k):.3f} Planck lengths; back: c^4 s^2/(16 pi kappa hbar c) = {gs.C ** 4 * s ** 2 / (16 * np.pi * k * gs.HBAR * gs.C):.6e}, G = {gs.G:.6e}")

say("PART 2. How much the room matters once a voxel's size is settled")
x = 0.01
worst = 0
for law in se.laws():
    b = None
    e = lambda v: law.e(v, b) * se.NW                                          # beats, noise included, price of section 9LB
    p0, k0 = se.d(e, 1.0), se.dd(e, 1.0)
    dv = (1 - 0.025 * x) ** 3 - 1
    given = (e(1 + dv) - e(1.0)) / x                                          # what it adds to -kappa at x
    # voxels that come and go: cost for each room with a price m that makes the settled room v = 1 the best one: d/dv ((e - m)/v) = 0 -> m = e(1) - e'(1)
    m = e(1.0) - p0
    free = ((e(1 + dv) - m) / (1 + dv) - (e(1.0) - m)) / x
    worst = max(worst, abs(given), abs(free))
    say(f"  {law.name:44s} slope at the settled room {p0:+.1e}, second slope {k0:9.2f} beats; a side 2.5 per cent shorter for each x: kappa shifts by {-given:+.4f} (number given), {-free:+.4f} (at a price), at x = {x}")
say(f"  at x = {x} at most {worst:.4f}, and it falls with x. With the noise alone, as in section 9UD, it was {0.075 * se.NW / 3:.3f} for each x at Kelvin's noise, at any x")
say.keep()
