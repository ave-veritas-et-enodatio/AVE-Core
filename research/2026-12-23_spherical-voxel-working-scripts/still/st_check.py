"""Second ways for the figures of this step.

whole:  the ripples' rates with links and lumps from the whole matrices, by a standard routine for two matrices, against the small ones
        of st_hold.py, and against voxels held fast by a very stiff frame.
second: the offset with links on both nets and heavier voxels, in the second way of the last step: what each ripple at rest does to the
        average bend directly (st_lag.py own ... linked), plus the bend of the share to which the half quanta push a film that has only
        its stiffness. For ripples alike in every repeat, against the first way for the same ripples.
sheet:  the lag on a flat sheet, where it can be worked by hand: half the surface gained if ripples stand still, all of it if they are
        fast; and how much larger than for still shapes it is for a stiff sheet with as many ripples.
sound:  the net's three sounds along thirteen directions and at three wavelengths, for the links and lumps of LINKED in st_lag.py.

Usage: st_check.py whole <grid> | second <grid> | sheet | sound <grid>
Writes check_<arguments>.json in the current folder."""
import itertools, json, math, os, sys

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "tremble")]
from tm_shake import balanced_right, film, places          # noqa: E402
from tm_film import Ripples, carried                       # noqa: E402
from st_hold import SHARE, rates, small, tie, whole        # noqa: E402
from st_lag import LINKED                                  # noqa: E402


def direct(Q, B, T, links, lumps, want):
    """The rates from the whole matrices: stiffness with links on one side, mass with lumps on the other."""
    one = np.identity(len(Q))
    A = Q + sum(K * b @ t @ b.conj().T for K, b, t in zip(links, B, T)); M = one + sum(m * b @ b.conj().T for m, b in zip(lumps, B))
    return np.sqrt(np.clip(la.eigh(A, M, eigvals_only=True, subset_by_index=[0, want - 1]), 0, None))


def full(grid):
    s = balanced_right(grid); out = {"grid": grid, "largest difference of the first 160 rates": {}}
    for n in (0, 9):
        k = places(4)[n][0]; w = carried(s, s.share + SHARE); L, B, T = whole(w, k); Q = (L @ L).toarray(); Q = (Q + Q.conj().T) / 2; few = small(w, k)
        for name, links, lumps in (("links 11.9 on both, lumps 45", (11.9, 11.9), (45, 0)), ("lumps 12", (0, 0), (12, 0)), ("links 1.28 on the voxels", (1.28, 0), (0, 0)), ("links 1e7 on the voxels against held fast", (1e7, 0), (0, 0))):
            a = direct(Q, B, T, links, lumps, 160)
            b = rates(*few, (math.inf, 0) if "1e7" in name else links, lumps, 160)
            out["largest difference of the first 160 rates"]["%s, phase %d" % (name, n)] = float(abs(a / b - 1).max())
    return out


def second(grid):
    K, lump = LINKED; k = np.zeros(3); s = balanced_right(grid); surface = s.f.A.sum() / 2 / s.R ** 2; half, turn = {"first": {}, "second": {}}, {}
    numbers = range(10, 41, 5)
    for sign in (1, -1):
        w = carried(s, s.share + sign * SHARE); turn["first", sign] = w.H0 * w.R; L, B, T = whole(w, k)
        b, push = film(grid, sign * SHARE); v = b.film; turn["second", sign] = b.M @ v.f.mass / v.area / 2 * v.R
        r = Ripples(v, "four"); q = sp.diags(1 / r.root); S = (q @ b.ripple(k, 1., 0., push) @ q).toarray() * v.R ** 4
        _, Bv, Tv = whole(v, k)
        for name, Q, B, T in (("first", (L @ L).toarray(), B, T), ("second", (S + S.conj().T) / 2, Bv, Tv)):
            e = direct(Q.real, [x.real for x in B], [x.real for x in T], (K, K), (lump, 0), 100)
            half[name][sign] = np.array([e[:2 * N].sum() / 4 for N in numbers])      # a sharp count; a repeat holds two voxels
    slope = {name: (h[1] - h[-1]) / 2 / SHARE for name, h in half.items()}
    bend = {name: (turn[name, 1] - turn[name, -1]) / 2 / SHARE for name in half}
    own = json.load(open("lag_own_%d_83_%d_linked.json" % (grid, 120 if grid == 14 else 160)))
    moves = np.concatenate([np.zeros(3), np.cumsum(own["bend"])])                    # the three moves of the whole net do nothing
    one = -slope["first"] / (4 * bend["first"] * surface)
    two = np.array([moves[2 * N - 1] for N in numbers]) - slope["second"] / (4 * bend["second"] * surface)
    return {"grid": grid, "ripples a voxel": list(numbers), "first way": one.tolist(), "second way": two.tolist(), "bend for each share, first and second": [bend["first"], bend["second"]]}


def sheet():
    """A slow electron's wave (wave number k) on a flat sheet with one ripple u = A (e^iqr + its conjugate), for all angles between the
    two. With r the place on the sheet the rate is -i sigma.(r_y d_x - r_x d_y) plus the bend, over the piece of surface. So the
    ripple's first change is -i sigma_z (u_y d_x - u_x d_y) - lap u / 2, and the second is the surface gained g = A^2 q^2 and nothing
    else. The steps through the waves k + q and k - q are summed here as they stand, and compared with what they come to by hand:
    (3 y - y^2) / 4 of the gain, with y = 1 / (1 + rate / (v q))."""
    sx, sy, sz = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)
    def steps(q, rate, k=1e-4, ways=720):
        total = 0.
        for angle in (np.arange(ways) + .5) * 2 * math.pi / ways:
            K = k * np.array([math.cos(angle), math.sin(angle)]); e, x = np.linalg.eigh(sy * K[0] - sx * K[1])
            for Q in (np.array([q, 0.]), np.array([-q, 0.])):
                P = K + Q; f, y = np.linalg.eigh(sy * P[0] - sx * P[1])
                m = abs(y.conj().T @ (1j * (Q[1] * K[0] - Q[0] * K[1]) * sz + q * q / 2 * np.eye(2)) @ x) ** 2       # rows: the wave passed through
                for n, sign in ((1, 1), (0, -1)):
                    total += sign * (m[1, n] / (e[n] - f[1] - rate) + m[0, n] / (e[n] - f[0] + rate))
        return total / ways / 2 / k / q ** 2                               # speed gained over the surface gained, for v = 1 and A = 1
    hand = lambda y: (3 * y - y * y) / 4
    out = {"steps by the sum and by hand": {"rate %g, wave number %g" % (r, q): [float(steps(q, r)), hand(1 / (1 + r / q))] for q, r in ((1, 0), (2, 0), (2, 1), (3, 6), (5, 50))}}
    # a stiff sheet: rate X q^2 with q in 1/R, as many ripples to each piece of surface as on the boundary
    for x in (.00666, .666):
        out["lag over the lag of still shapes, X/v = %g, for 10, 20, 30, 40 ripples a voxel" % x] = []
        for N in (10, 20, 30, 40):
            q = np.sqrt((np.arange(4000) + .5) / 4000 * 4 * math.pi * N / 7.683)
            out["lag over the lag of still shapes, X/v = %g, for 10, 20, 30, 40 ripples a voxel" % x].append(float((1 - hand(1 / (1 + x * q))).mean() / .5))
    return out


def sound(grid):
    K, lump = LINKED; s = balanced_right(grid); out = {"grid": grid, "links": K, "lumps": lump, "speeds over X": {}}
    ways = [np.array(v) for v in itertools.product((-1, 0, 1), repeat=3) if v > (0, 0, 0)]
    slow = {}
    for size in (.05, .1, .4):
        row = [rates(*small(s, size / s.R * d / np.linalg.norm(d), 40), (K, K), (lump, 0), 4) / size for d in ways]
        slow[str(size)] = [float(min(r[0] for r in row)), float(max(r[2] for r in row)), float(min(r[3] for r in row) * size)]
    out["speeds over X"] = {"phase: slowest sound, fastest sound, next rate": slow}; out["by head, root of 4 K over (2.56 + lump)"] = math.sqrt(4 * K / (7.683 / 3 + lump))
    return out


if __name__ == "__main__":
    a = sys.argv[1:]; r = {"whole": full, "second": second, "sheet": sheet, "sound": sound}[a[0]](*[int(x) for x in a[1:]])
    json.dump(r, open("check_" + "_".join(a) + ".json", "w"), indent=1); print(json.dumps(r, indent=1))
