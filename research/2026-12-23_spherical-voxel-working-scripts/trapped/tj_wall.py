"""A flat wall in space at which a coat, or the tie of two true halves, changes sign: does the trapped wave run, and which hand has it? Lines Q2245, Q2246.

ordinary   electrons on a square net under a coat of pairs that turns by half a turn at a wall, no weak link. For each direction in which an electron meets
           the wall, the level of what is trapped. (The code of tj_contact.py, the motion along the wall put into the electrons' own level.)
true       two true halves with a tie that turns by an angle at the wall. On each side the waves that die out away from the wall; a trapped level is where
           the two sets have one in common.
hands      the same with ties whose way through the wall is drawn at random, on 400 plane waves. How much of the trapped wave is left, how much right.
second     the levels of `true` once more on plane waves.
Writes out/wall.json."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "2")
import numpy as np                                                                                            # noqa: E402
from scipy.linalg import eigh                                                                                 # noqa: E402
from scipy.optimize import brentq                                                                             # noqa: E402
import tj_contact as tc                                                                                       # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
I, X, Y, Z = np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)
MOVE = [np.kron(Z, s) for s in (X, Y, Z)]                                     # motion: the one hand along its spin, the other against it
TIE, TIE5, HAND = np.kron(X, I), np.kron(Y, I), np.kron(Z, I)


def ordinary(coat=0.005, mu=-2.8):
    """For each angle off the wall's normal: the electron's wave number along the wall, and the trapped level over the coat"""
    out = []
    for deg in range(0, 71, 10):
        c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
        kf = brentq(lambda k: -2 * np.cos(k * c) - 2 * np.cos(k * s) - mu, 1e-3, 3)
        ky, kx = kf * s, kf * c
        side = int(9 * 2 * np.sin(kx) / coat)
        e, _ = tc.near(tc.table(side, 1.0, np.pi, coat=coat, mu=mu + 2 * np.cos(ky)), 2)
        out.append([deg, float(ky), float(abs(e).max() / coat)])
    return out


def dying(E, kx, ky, angle, sign, tie=1.0):
    """The two waves at energy E that die out on the side `sign` of the wall"""
    M = tie * (np.cos(angle) * TIE + np.sin(angle) * TIE5)
    step = 1j * MOVE[2] @ (E * np.eye(4) - kx * MOVE[0] - ky * MOVE[1] - M)   # d psi/dz = step psi
    w, V = np.linalg.eig(step)
    pick = np.argsort(sign * w.real)[:2]
    return V[:, pick]


def true_level(kx, ky, phi):
    """The positive level of what is trapped where the tie turns by phi, in units of the tie, by looking for a wave that dies out on both sides"""
    top = np.sqrt(1 + kx**2 + ky**2)

    def miss(E):
        Q1, _ = np.linalg.qr(dying(E, kx, ky, -phi / 2, -1))
        Q2, _ = np.linalg.qr(dying(E, kx, ky, phi / 2, 1))
        return np.linalg.svd(np.hstack([Q1, Q2]), compute_uv=False)[-1]

    grid = np.linspace(1e-9, top * (1 - 1e-9), 1501)
    m = np.array([miss(E) for E in grid])
    i = int(np.argmin(m))
    lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    for _ in range(80):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if miss(a) < miss(b) else (a, hi)
    return (lo + hi) / 2, miss((lo + hi) / 2)


def waves(tie_of_z, kx, ky, box, count, tie5_of_z=None):
    """H on plane waves in depth, in a box that closes on itself, with a tie given on a fine grid"""
    n = np.arange(-count, count + 1)
    z = np.arange(8 * count) * box / (8 * count)
    F = lambda f: np.fft.fft(f(z)) / len(z)
    diff = (n[:, None] - n[None, :]) % len(z)
    H = np.kron(np.diag(2 * np.pi * n / box), MOVE[2]) + np.kron(np.eye(len(n)), kx * MOVE[0] + ky * MOVE[1]) + np.kron(F(tie_of_z)[diff], TIE)
    if tie5_of_z is not None:
        H = H + np.kron(F(tie5_of_z)[diff], TIE5)
    return H, n


def second(kx, ky, phi, box=40.0, count=160, soft=0.5):
    """The level at two walls a half box apart, on plane waves. What both sides have alike stays, what is unlike turns over in a soft step"""
    step = lambda z: np.tanh((z - box / 4) / soft) - np.tanh((z - 3 * box / 4) / soft) - 1
    H, _ = waves(lambda z: np.cos(phi / 2) * np.ones(len(z)), kx, ky, box, count, lambda z: np.sin(phi / 2) * step(z))
    e = np.linalg.eigvalsh(H)
    return float(np.min(e[e > 0]))


def hands(draws=20, box=60.0, count=200):
    """Walls whose way from minus to plus is drawn at random. The share of the right hand in what is trapped at one wall, over a few wave numbers"""
    rng, worst, rows = np.random.default_rng(2246), 0.0, []
    for _ in range(draws):
        w1, w2 = rng.uniform(0.5, 3, 2)
        bumps = [(rng.uniform(-1.5, 1.5), rng.uniform(0.5, 2.5), rng.uniform(-4, 4)) for _ in range(4)]
        f = lambda z: (np.tanh((z - box / 4) / w1) - np.tanh((z - 3 * box / 4) / w2) - 1 + sum(a * np.exp(-((z - box / 4 - c) / b)**2) for a, b, c in bumps))
        k = rng.uniform(0.02, 0.2, 2)
        H, n = waves(f, *k, box, count)
        e, V = eigh(H)
        near = np.argsort(abs(e))[:4]
        U = V[:, near]
        z = np.linspace(0, box, 1200, endpoint=False)
        wave = np.exp(2j * np.pi * np.outer(z, n) / box) / np.sqrt(len(z))
        full = np.einsum("zn,nsj->zsj", wave, U.reshape(len(n), 4, -1))
        first = z < box / 2
        P = np.einsum("zsi,zsj->ij", full[first].conj(), full[first])
        for sgn in (1, -1):                                                   # the two directions of running, one at a time
            pair = [j for j in range(4) if np.sign(e[near[j]]) == sgn]
            p, W = np.linalg.eigh(P[np.ix_(pair, pair)])
            v = U[:, pair] @ W[:, -1]
            hand = np.einsum("ns,st,nt->", v.reshape(-1, 4).conj(), HAND, v.reshape(-1, 4)).real
            rows.append([float(p[-1]), float(abs(e[near[pair[0]]]) / np.hypot(*k)), float(hand)])
            worst = max(worst, abs(hand))
    return dict(walls=draws, worst_hand=float(worst), least_share_at_that_wall=min(r[0] for r in rows), speed_worst=max(abs(r[1] - 1) for r in rows))


def main():
    res = dict(ordinary=ordinary())
    print("ordinary electrons: angle, level over coat", [(a, round(c, 4)) for a, _, c in res["ordinary"]], flush=True)
    rows = []
    for phi in (1.0, 0.98, 0.9, 0.7, 0.4):
        for k in (0.0, 0.05, 0.3):
            E, m = true_level(k * 0.6, k * 0.8, np.pi * phi)
            want = np.hypot(k, np.cos(np.pi * phi / 2))
            rows.append(dict(half_turns=phi, k=k, level=float(E), root_of_squares=float(want), off=float(E - want), miss=float(m)))
            print("tie turns by %.2f of a half, k %.2f: level %.6f, root of squares %.6f, miss %.1e" % (phi, k, E, want, m), flush=True)
    res["true"], res["true_worst"] = rows, max(abs(r["off"]) for r in rows)
    res["speed_along_the_wall"] = [r["level"] / r["k"] for r in rows if r["half_turns"] == 1.0 and r["k"] > 0]
    res["second"] = [[p, k, second(k * 0.6, k * 0.8, np.pi * p), float(np.hypot(k, np.cos(np.pi * p / 2)))] for p, k in ((1.0, 0.3), (0.9, 0.05), (0.7, 0.3))]
    print("second way:", [[round(x, 4) for x in r] for r in res["second"]], flush=True)
    res["hands"] = hands()
    print("hands:", res["hands"])
    json.dump(res, open(os.path.join(HERE, "out", "wall.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
