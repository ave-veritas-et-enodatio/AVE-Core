"""A half turn, or a whole one, that is spread over a width: where is the trapped level, and who carries the charge? Line Q2256.

In one direction a tie whose angle climbs evenly by phi over a width w is, for an electron, a square well as deep as half that climb: the level follows from
matching the wave at the two edges. Units: the trap's depth, the tie. Turned one way round the level is that of an electron's
charge, the other way round of a positron's.
sea        the second way, and the charge: all filled levels on plane waves in a box with a twist and, far away, its reverse. What the filled levels hold
           near the twist, more than elsewhere.
Writes out/spread.json."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "2")
import numpy as np                                                                                            # noqa: E402
from scipy.linalg import eigh, expm                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
X, Y, Z = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)


def miss(E, phi, w):
    """How far the wave that dies out on the left is from one that dies out on the right. H = Z p + X cos + Y sin"""
    tie = lambda a: np.cos(a) * X + np.sin(a) * Y
    step = lambda a: 1j * Z @ (E * np.eye(2) - tie(a))
    # inside: turn with the angle, so that the table is the same all along
    inside = expm((step(0) + 1j * phi / w * Z / 2) * w)
    back = expm(-1j * phi / 2 * Z)                                            # and turned back at the far edge; checked against `slow`
    e, V = np.linalg.eig(step(0))
    left = V[:, int(np.argmax(e.real))]
    e, V = np.linalg.eig(step(phi))
    right = V[:, int(np.argmin(e.real))]
    v = back @ inside @ left
    return np.linalg.det(np.stack([v / np.linalg.norm(v), right], axis=1))


def slow(E, phi, w, n=4000):
    """The same, carried through in small steps"""
    e, V = np.linalg.eig(1j * Z @ (E * np.eye(2) - X))
    v = V[:, int(np.argmax(e.real))]
    for i in range(n):
        a = phi * (i + 0.5) / n
        v = expm(1j * Z @ (E * np.eye(2) - np.cos(a) * X - np.sin(a) * Y) * w / n) @ v
        v /= np.linalg.norm(v)
    a = phi
    e, V = np.linalg.eig(1j * Z @ (E * np.eye(2) - np.cos(a) * X - np.sin(a) * Y))
    return np.linalg.det(np.stack([v, V[:, int(np.argmin(e.real))]], axis=1))


def levels(phi, w):
    grid = np.linspace(-1 + 1e-9, 1 - 1e-9, 4001)
    m = np.array([abs(miss(E, phi, w)) for E in grid])
    out = []
    for i in range(1, len(grid) - 1):
        if m[i] < m[i - 1] and m[i] <= m[i + 1] and m[i] < 0.02:
            lo, hi = grid[i - 1], grid[i + 1]
            for _ in range(60):
                a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
                lo, hi = (lo, b) if abs(miss(a, phi, w)) < abs(miss(b, phi, w)) else (a, hi)
            if abs(miss((lo + hi) / 2, phi, w)) < 1e-6:
                out.append(float((lo + hi) / 2))
    return out


def sea(phi, w, box=80.0, count=400):
    """Charge that all levels under nought, filled, hold in the half box round the twist, and the levels between the edges"""
    n = np.arange(-count, count + 1)
    z = np.arange(8 * count) * box / (8 * count)
    up = lambda c: np.clip((z - c) / w + 0.5, 0, 1)
    ang = phi * (up(box / 4) - up(3 * box / 4))
    d = (n[:, None] - n[None, :]) % len(z)
    F = lambda f: (np.fft.fft(f) / len(z))[d]
    e, V = eigh(np.kron(np.diag(2 * np.pi * n / box), Z) + np.kron(F(np.cos(ang)), X) + np.kron(F(np.sin(ang)), Y))
    zs = np.linspace(0, box / 2, 801)
    wave = np.exp(2j * np.pi * np.outer(zs, n) / box) / np.sqrt(box)
    U = V[:, e < 0].reshape(len(n), 2, -1)
    rho = sum((abs(wave @ U[:, s, :])**2).sum(axis=1) for s in (0, 1))
    all_ = len(n) / box * 1.0
    inner = [float(x) for x in e if abs(x) < 1 - 1e-6]
    return float(np.trapezoid(rho - all_, zs)), inner


def main():
    res = dict(half=[], whole=[], check=[], sea=[])
    for w in (0.01, 1, 2, 3, 5, 10, 20):
        res["half"].append([w, levels(np.pi, w), levels(-np.pi, w)])
        res["whole"].append([w, levels(2 * np.pi, w), levels(-2 * np.pi, w)])
        print("width %5.2f  half turn %s   other way round %s   whole turn %s   other way round %s" % (
            w, *[[round(x, 4) for x in v] for v in (*res["half"][-1][1:], *res["whole"][-1][1:])]), flush=True)
    for w, phi in ((3, np.pi), (10, -np.pi), (2, 2 * np.pi), (5, -2 * np.pi)):
        for E in levels(phi, w):
            res["check"].append([w, phi / np.pi, E, float(abs(slow(E, phi, w)))])
    print("carried through in small steps, miss at the same levels:", res["check"])
    lo, hi = 1.0, 5.0
    way = 2 * np.pi * np.sign(levels(2 * np.pi, 5.0)[0])                      # the way round whose levels stand over nought when the twist is wide
    which = lambda w: min(levels(way, w))
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if which(m) > 0 else (m, hi)
    res["whole_turn_passes_nought_at"] = (lo + hi) / 2
    for w in (3.0, 6.0, 10.0, 15.0):
        res["sea"].append([w, *sea(2 * np.pi, w)])
        print("sea: whole turn over %.0f depths: charge held near it %.4f, levels between the edges %s" % (w, res["sea"][-1][1], [round(x, 3) for x in res["sea"][-1][2]]), flush=True)
    print("whole turn passes nought at", res["whole_turn_passes_nought_at"])
    json.dump(res, open(os.path.join(HERE, "out", "spread.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
