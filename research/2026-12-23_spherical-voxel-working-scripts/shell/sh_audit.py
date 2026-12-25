"""Added 2026-12-25 after an independent check of the closed-shield step. My own second look at the faults that can be settled in a few lines.
Lengths in depths of the wall unless said otherwise. Nothing here is a new fixed line."""
import math

import numpy as np
from scipy.optimize import brentq

from sh_lib import BIAS, ELECTRON, HBARC, VOXEL, save

out = {}
db = lambda x: 20 * x / math.log(10)

# 1. The measured bias as what joins the halves. The two waves overlap all through the wall, so the rate is bias * (1 + x) e^-x and not bias * e^-x.
share = ELECTRON / BIAS
z = np.linspace(-60, 100, 1600001)


def overlap(x):
    """The two faces' waves in full: each fades by e per depth to both sides. An even 'bias' everywhere joins them by the integral of the product."""
    return float(np.trapezoid(np.exp(-np.abs(z)) * np.exp(-np.abs(z - x)), z))


root = brentq(lambda x: overlap(x) - share, 5, 30)
out["the measured bias joins the halves: depths by (1+x)e^-x, dB of e^-x; the overlap integral over (1+x)e^-x at 3 and 12 depths"] = [
    root, db(root), overlap(3.0) / (4 * math.exp(-3)), overlap(12.0) / (13 * math.exp(-12))]

# 2. A face's hand and the true left and right. Face with normal n: held waves obey i beta (alpha.n) = +1 or -1.
SX, SY, SZ, ONE = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1.0 + 0j, -1]), np.eye(2)
SIG = [SX, SY, SZ]
alpha = [np.kron(SX, s) for s in SIG]
spin = [np.kron(ONE, s) for s in SIG]
beta, left_right = np.kron(SZ, ONE), np.kron(SX, ONE)
magnet = [beta @ s for s in spin]
rng = np.random.default_rng(3)
worst = {"true left minus right": 0.0, "net spin across the way, in the face": 0.0, "magnet across the way less 1": 0.0}
for _ in range(200):
    n = rng.normal(size=3); n /= np.linalg.norm(n)
    k = np.cross(n, rng.normal(size=3)); k /= np.linalg.norm(k)
    side = np.cross(n, k)
    hand = 1j * beta @ sum(a * c for a, c in zip(alpha, n))
    for sign in (1, -1):
        held = np.linalg.eigh(sign * hand)[1][:, 2:]                       # the two states this face can hold
        run = held.conj().T @ sum(a * c for a, c in zip(alpha, k)) @ held
        wave = held @ np.linalg.eigh(run)[1][:, 1]                         # the one that runs along k
        mean = lambda op: float((wave.conj() @ op @ wave).real)
        worst["true left minus right"] = max(worst["true left minus right"], abs(mean(left_right)))
        worst["net spin across the way, in the face"] = max(worst["net spin across the way, in the face"], abs(mean(sum(a * c for a, c in zip(spin, side)))))
        worst["magnet across the way less 1"] = max(worst["magnet across the way less 1"], abs(abs(mean(sum(a * c for a, c in zip(magnet, side)))) - 1))
out["waves held on a face, 200 faces and ways drawn at random, both hands, largest value"] = worst

# 3. One flat wall without an end, N whole-turn lines that end at one point beside it. Half of each line's flux goes through the wall.
#    A wave at nought goes as r^m e^-phi, phi' = flux(r)/r, and can be held only if it falls faster than 1/r: m - N/2 < -1.
out["flat wall without an end: waves held at nought for 0 to 5 lines"] = [sum(1 for m in range(20) if m - N / 2 < -1) for N in range(6)]

# 4. What the line's own field holds outside a round shield of radius a: pi / (2 e^2) with e^2 = 4 pi / 137, that is 137 / 8 rounds.
alpha_em = 1 / 137.035999
a = VOXEL / 2
own = 1 / (8 * alpha_em)
seas = 2 * 0.2651
out["the line's own field: rounds; electron weights for a voxel 3.5e-29 m across; the two seas, the same way"] = [own, own * HBARC / a / ELECTRON, seas * HBARC / a / ELECTRON]
out["the line's own field spread over the electron's own length, in electron weights"] = own

# 5. The pair on a flat wall twice as strong as the bias outside, without the net's stiffness. u' = -(M+E) w, w' = (E-M) u.
def flat(E, L, strength=2.0):
    kap = math.sqrt(strength ** 2 - E * E)
    edge = math.sqrt((1 - E) / (1 + E))
    grow, turn = math.cosh(kap * L), math.sinh(kap * L) / kap
    u, w = 1.0, -edge
    M = -strength
    return (grow * w + turn * (E - M) * u) - edge * (grow * u - turn * (M + E) * w)


out["pair on a flat wall twice as strong as outside: depths, rate over the bias outside"] = [[2 * L, brentq(lambda E: flat(E, L), 1e-7, 0.9)] for L in (1.0, 2.0, 4.0)]
save("audit", out)
