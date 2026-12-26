"""A chain of half turns, one at each voxel's wall: does the trapped wave run, how fast, and what does a part sent back at every wall do? Lines Q2247, Q2248.

A wave of four parts, two ways of running times electron and hole. Between walls the coat has one strength and changes sign from cell to cell. At each wall
a contact may send a part r back. The wave is carried through two cells as a four-by-four table, and runs where that table turns it without swelling it.
Lengths in the trap's depth, levels in the coat's Delta, the top speed is one.
speeds      the slope of the level at rest, r nought.
least       the least level that runs, for a part sent back at every wall alike, or with a sign that changes from wall to wall.
on a net    the second way: electrons on a chain of places (tj_contact.py's hops), coats of 800 or 802 places in turn, a small bump at each wall. With the
            waves used here a bump sends back in step at every wall for 800 places and in turn for 802. A bump also shifts the electrons' level, and
            that shift is taken out, or else the level would not stand in the gap.
Writes out/chain.json."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "2")
import numpy as np                                                                                            # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
from scipy.linalg import expm                                                                                 # noqa: E402
from scipy.sparse.linalg import eigsh                                                                         # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
I, X, Y, Z = np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)
RUN, COAT, BACK = np.kron(Z, Z), np.kron(I, X), np.kron(X, Z)                 # (right, left) times (electron, hole)


def cell(E, x, r=0.0, turn=1):
    """Two walls and the two lengths between them; turn = -1: the part sent back has the other sign at every second wall"""
    part = lambda s: expm(1j * RUN @ (E * np.eye(4) - s * COAT) * x)
    g = np.arctanh(r)
    wall = lambda s: np.cosh(g) * np.eye(4) + s * np.sinh(g) * (-1j * RUN @ BACK)
    return wall(turn) @ part(-1) @ wall(1) @ part(1)


def runs(E, x, r, turn):
    w = np.linalg.eigvals(cell(E, x, r, turn))
    return np.min(abs(abs(w) - 1)) < 1e-9


def least(x, r, turn, top):
    """The lowest level at which some wave runs"""
    if runs(1e-7 * top, x, r, turn):
        return 0.0
    lo, hi = 0.0, None
    for E in np.linspace(0, top, 400)[1:]:
        if runs(E, x, r, turn):
            hi = E
            break
        lo = E
    if hi is None:
        return None
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if runs(m, x, r, turn) else (m, hi)
    return hi


def speed(x):
    """The slope of the level at rest. With r = 0 the two ways of running are apart, and two-by-two tables do. Two small levels, to cancel the next order.
    The cosine of the wave's turn over two cells is 1 minus something small; that something is kept by itself, so that no digits are lost."""
    def slope(E):
        q = np.sqrt(1 - E**2)
        c, s = np.cosh(q * x), np.sinh(q * x) / q
        A = lambda sg: c * np.eye(2) + s * np.array([[1j * E, -1j * sg], [1j * sg, -1j * E]])
        half = (A(-1) @ A(1)).trace().real / 2                                # cos 2kx = c^2 + s^2 (-E^2 - 1) = 1 - 2 E^2 s^2, since c^2 = 1 + q^2 s^2
        small = 2 * E**2 * s**2
        assert abs(half - (1 - small)) < 1e-9 * c**2
        return E / (np.arcsin(np.sqrt(small / 2)) / x)

    a, b = slope(1e-3 / np.sinh(x)), slope(2e-3 / np.sinh(x))
    return (4 * a - b) / 3


def on_a_net(cells, coat, bump, level, kf=np.pi / 4, waves=9):
    """Least level over all waves for `cells` places a coat, two coats in turn, a bump at each wall and all places shifted by `level`"""
    n, mu = 2 * cells, -2 * np.cos(kf)
    s = np.where(np.arange(n) < cells, 1.0, -1.0)
    site = (level - mu) * np.ones(n)
    site[[0, cells]] += bump
    D = sp.diags(coat * s)

    def lowest(k):
        h = sp.diags([-np.ones(n - 1), site, -np.ones(n - 1)], [-1, 0, 1], format="lil", dtype=complex)
        h[0, n - 1], h[n - 1, 0] = -np.exp(-1j * k), -np.exp(1j * k)
        H = sp.bmat([[h, D], [D, -h]], format="csc")
        return float(np.min(abs(eigsh(H, k=2, sigma=1e-9 * coat, which="LM", return_eigenvectors=False))))

    ks = np.linspace(0, np.pi, waves)
    v = [lowest(k) for k in ks]
    i = int(np.argmin(v))
    lo, hi = ks[max(i - 1, 0)], ks[min(i + 1, waves - 1)]
    for _ in range(16):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if lowest(a) < lowest(b) else (a, hi)
    return float(min(min(v), lowest((lo + hi) / 2)))


def middle(cells, coat, bump):
    """A bump also shifts the electrons' own level, which has to stand in the middle of the gap that the bumps open. The best of eleven shifts"""
    mean = bump / cells
    tries = [(on_a_net(cells, coat, bump, -f * mean), f) for f in np.linspace(0.0, 2.0, 11)]
    return max(tries)


def main():
    res = dict(speeds=[], least=[], net=[])
    for x in (0.1, 0.3, 1, 2, 3, 6, 12):
        v = speed(x)
        want = x / np.sinh(x)
        res["speeds"].append([x, float(v), float(want), float(v / want - 1)])
        print("x %5.1f   speed %.9f   x/sinh x %.9f   off by %.1e" % tuple(res["speeds"][-1]), flush=True)
    for x in (0.1, 0.5, 1, 2, 4):
        for r in (0.001, 0.01):
            for turn in (1, -1):
                want = r / np.tanh(x)
                got = least(x, r, turn, 1.6 * want)
                res["least"].append([x, r, turn, got, want])
                print("x %.1f  r %.3f  %s   least level %s   r coth x %.6f" % (x, r, "alike  " if turn > 0 else "in turn", got, want), flush=True)
    v = 2 * np.sin(np.pi / 4)
    for x in (0.5, 1.0, 2.0):
        for cells in (800, 802):
            coat, bump = x * v / cells, 0.15
            r = bump / v / np.hypot(1, bump / v)
            got, shift = middle(cells, coat, bump)
            clean = on_a_net(cells, coat, 0.0, 0.0) / coat
            unshifted = on_a_net(cells, coat, bump, 0.0) / coat
            res["net"].append([x, cells, float(r), got / coat, float(r / np.tanh(x)), shift, unshifted, clean])
            print("net: x %.1f, %d places, r %.4f: least level %.4f of the coat, r coth x %.4f (shift %.1f of the mean bump; not shifted %.4f; without a bump %.4f)"
                  % tuple(res["net"][-1]), flush=True)
    json.dump(res, open(os.path.join(HERE, "out", "chain.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
