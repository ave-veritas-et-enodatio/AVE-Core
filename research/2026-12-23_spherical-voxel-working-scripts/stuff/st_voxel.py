"""Q855 and Q856. What the coat's self-push says about one voxel, and how far the coat's level lies under the trembling there.

The coat has four real numbers. On every voxel of the four-port net sits something with four numbers that a neighbor can push, n = (n1..n4), and neighbors pull alike: -J n_i.n_j on every contact. hbar = 1.
One voxel's answer to a steady push h: energy -chi h^2/2 + u h^4. Averages over neighbors join this into a wave. At the brink z J chi = 1, and in the standard form V = (lambda/4) phi^4 the self-push is
    lambda = 4 u c Omega / K^2,   K = chi d^2/6,   c = speed of the wave,   Omega = room per voxel, 8/(3 sqrt 3) d^3.
Contact length d = 1."""
import json, math, os
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
OMEGA, HC, V, KEV = 8 / (3 * math.sqrt(3)), 1.973269804e-16, 246.21964, 1e6
PORTS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)
PRIM = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) * 2 / math.sqrt(3)


def answer(levels, step):
    """chi, u and the wave's stiffness in time for a voxel with these level heights (above the lowest) and these matrix elements of n4 between a level and the next. Fourth-order sums."""
    a, b = step[0] ** 2, step[1] ** 2 if len(step) > 1 else 0.
    first, second = levels[1], levels[2] if len(levels) > 2 else 1.
    chi = 2 * a / first
    u = a / first * a / first ** 2 - a * b / (first ** 2 * second)
    return chi, u, 2 * a / first ** 3


def by_push(levels, step, h=1e-2):
    """The same two numbers from the lowest level itself, worked with a push that is really there, extrapolated to none."""
    def low(x):
        H = np.diag(np.array(levels, float)); i = np.arange(len(step)); H[i, i + 1] = H[i + 1, i] = -x * np.array(step)
        return np.linalg.eigvalsh(H)[0]
    x = h * levels[1] * np.array([1., 2., 3.])
    c = np.linalg.solve(np.stack([x ** 2, x ** 4, x ** 6], 1), np.array([low(q) for q in x]))
    return -2 * c[0], c[1]


def push(chi, u, time):
    K = chi / 6; c = math.sqrt(K / time)
    return 4 * u * c * OMEGA / K ** 2


def store(quartic, n=80):
    """A coil and a capacitor for each of the four numbers, rate 1, with a quartic part (quartic/4)(x.x)^2. Levels with l units of turn come from the radial oscillator in four dimensions; the push joins l with l+1."""
    lam, states = [], []
    for l in range(3):                                                                 # basis: radial states of the plain oscillator with l; r^2 is tridiagonal in it
        m = np.arange(n); al = l + 1.
        r2 = np.diag(2 * m + al + 1.) - np.diag(np.sqrt((m[1:]) * (m[1:] + al)), 1) - np.diag(np.sqrt((m[1:]) * (m[1:] + al)), -1)
        H = np.diag(2 * m + l + 2.) + quartic / 4 * (r2 @ r2)
        w, U = np.linalg.eigh(H); lam.append(w); states.append((al, U))
    def between(l):                                                                     # <l, i| r |l+1, j> : r takes |m, l+1> to |m, l> and |m+1, l>
        a, U = states[l]; _, W = states[l + 1]; m = np.arange(n)
        R = np.diag(np.sqrt(m + a + 1.)); R[m[1:], m[1:] - 1] = -np.sqrt(m[1:])
        return U.T @ R @ W
    ang = [.5, .5]                                                                      # the angle part of n4 between l and l+1
    R0, R1 = between(0) * ang[0], between(1) * ang[1]
    e0 = lam[0][0]; g1 = lam[1] - e0; g2 = lam[2] - e0; g0 = lam[0] - e0
    chi = 2 * (R0[0] ** 2 / g1).sum(); time = 2 * (R0[0] ** 2 / g1 ** 3).sum()
    way = R0[0] / g1                                                                    # out to l=1; from there to l=2 or back to other states with l=0, and home
    fourth = -((way @ R1) ** 2 / g2).sum() - (((way @ R0.T)[1:]) ** 2 / g0[1:]).sum() + chi / 2 * (R0[0] ** 2 / g1 ** 2).sum()
    return {"self-push": push(chi, fourth, time), "first unit costs": float(g1[0]), "second unit over the first, less 1": float((g2[0] - g1[0]) / g1[0] - 1)}


def store_with_field(quartic):
    """The other way round, for a small quartic part: no averages, just the plain wave. lambda = quartic Omega / c^3 with c = 1/sqrt 6 at the brink."""
    return quartic * OMEGA * 6 ** 1.5


def zone(n):
    q = (np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing="ij"), -1).reshape(-1, 3) + .5) / n * 2 * math.pi
    return np.abs(np.exp(1j * (q @ np.linalg.inv(PRIM).T) @ PORTS.T).sum(1))


def trembling(n):
    """A plain wave with four numbers at its brink on the four-port net. Mean square of one number at one voxel, in (hbar c/d)^2, and the answer of one voxel to a steady push, for the cost of blotting the level out there."""
    g = zone(n); slow, fast = np.sqrt(1.5 * (4 - g)), np.sqrt(1.5 * (4 + g))               # rates in c/d
    return float((1 / (2 * slow) + 1 / (2 * fast)).mean() / 2 / OMEGA), float((1 / slow ** 2 + 1 / fast ** 2).mean() / 2)


if __name__ == "__main__":
    out = {}
    turn, one = ([0, 3, 8, 15, 24, 35], [.5] * 5), ([0, 3], [.5])
    for name, (lv, st) in {"a turn in four directions": turn, "one unit and no second": one}.items():
        chi, u, time = answer(lv, st); chi2, u2 = by_push(lv, st)
        out[name] = {"self-push": push(chi, u, time), "the same from the lowest level under a push": push(chi2, u2, time), "second unit over the first, less 1": (lv[2] - lv[1]) / lv[1] - 1 if len(lv) > 2 else "boundless"}
    out["a store with a quartic part"] = {q: store(q) for q in (1e-4, 1e-3, 1e-2, .1, 1., 10., 100., 1000.)}
    out["the same from the plain wave"] = {q: store_with_field(q) for q in (1e-4, 1e-3, 1e-2)}
    slope = store(1e-3)["second unit over the first, less 1"] / store_with_field(1e-3)
    grown = json.load(open(os.path.join(OUT, "growth.json")))
    out["the vacuum's coat: second unit over the first, less 1"] = {w: {k: slope * v for k, v in grown[w]["self-push there"].items()} for w in ("5e-28 m", "3.5e-29 m", "Planck length")}
    mean, green = {}, {}
    for n in (24, 48, 96):
        mean[n], green[n] = trembling(n)
    far = lambda q, p: q[96] + (q[96] - q[48]) / (2 ** p - 1)                              # the sums miss the longest waves; what is missing falls as 1/n^2 and 1/n
    x2, g0 = far(mean, 2), far(green, 1)
    out["trembling of one number at one voxel, mean square in (hbar c/d)^2"] = {**mean, "endless net": x2}
    out["answer at one voxel to a steady push there"] = {**green, "endless net": g0}
    for d in (5e-28, 3.5e-29, 1.616255e-35):
        rms = math.sqrt(x2) * HC / d
        out["at %g m" % d] = {"trembling, GeV": rms, "level over trembling": V / rms, "in dB": 20 * math.log10(V / rms), "width of the average at which they are equal, m": HC / (4 * math.pi * V), "in voxels": HC / (4 * math.pi * V) / d,
                              "to blot out the level at one voxel, eV": V * V * (d / HC) * OMEGA / (2 * g0) * 1e9, "restoring force of the even sway over a voxel's own": -(125.13 / math.sqrt(2) / (math.sqrt(6) * HC / d)) ** 2}
    out["to blot out a ball: radius whose cost is the electron's rest energy, m"] = 510.99895e-6 / (2 * math.pi * V * V) * HC
    json.dump(out, open(os.path.join(OUT, "voxel.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
