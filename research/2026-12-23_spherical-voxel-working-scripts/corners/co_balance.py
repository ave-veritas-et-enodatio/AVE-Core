"""Which vacuum lies lower: the one full of footprints along its seams, or the one where rings of seams keep no sign? (Q1875 to Q1877)

Usage: co_balance.py sea <foam>     the sea of ends for all prices needed: ring signs all even, thrown at random, seams one by one
       co_balance.py sums           both vacua for every inertia and number of kinds, from the stored seas
       co_balance.py whole          added after the lines: what changes if every kind has its charge too (from co_electron.py whole)
       co_balance.py rims           added after the lines: how small may the thing be that turns at a corner?
Energies in pairs (3/4 of h-bar c over a seam) for each corner. Steps are at light's cap for Kelvin's net of corners, 3/4 of a pair, so an electron
at rest weighs nothing at a price of 3. A corner with turning J costs F(J) = root(m^2 + 4 J (J + 1)) - m in h-bar c over a seam: a ring half a seam
in radius, m its inertia. J is whole at every corner, since lit seams and ends there are even in number.

Full vacuum: every seam lit and dark at once, the ends in the free sea for a price E. Its energy is a true upper limit: F is averaged exactly, over
seams lit half of the time and the ends that the sea has there. The bare price E0 is the one for which E is the best choice, so the electron is light.
The other vacuum at the same bare price, in three ways:
  signs       ring signs thrown at random, seams lit half of the time, the best sea for that
  signs, dark the same, but no seam costs anything for being lit: more than it can ever win, since ends need lit seams
  seams       the other way round, from an empty vacuum: every seam in the same state with 0, 1, 2, ... pairs on it, all halves at a corner at random;
              then what ends of one kind lose since they get into each other's way on neighboring seams (random signs less seams one by one)
"""
import sys

import numpy as np

from co_common import FOAMS, KINDS, load, net, save
from fp_common import Sea

PAIR = .75                                              # a pair, in h-bar c over a seam
STEP = .75                                              # steps at light's cap (co_electron.py cap)
PRICES = (2.6, 2.8, 3., 3.2)


# ---------------------------------------------------------------- the sea

def sea_of(which, draws=5):
    x = net(which, 54)
    sea = Sea(x, False, ratio=STEP)
    sea.phase = sea.phase[:2]
    rng = np.random.default_rng(3)
    even = np.ones(x.nw)
    signs = [rng.choice((-1., 1.), x.nw) for _ in range(draws)]
    level = lambda E, u: sea.level(E, u) / x.n
    out = dict(corners=x.n, seams=x.nw, walls=x.ns, prices=PRICES, even=[level(E, even) for E in PRICES])
    chance = np.array([[level(E, u) for u in signs] for E in PRICES])
    out["random"], out["random_spread"] = chance.mean(1).tolist(), chance.std(1).tolist()
    E = 4 * STEP
    turned, shut = [], []
    for e in rng.choice(x.nw, 8, replace=False):
        for x_e, to in ((-1., turned), (0., shut)):
            u = even.copy()
            u[e] = x_e
            to.append((level(E, u) - level(E, even)) * x.n)
    out["seam_turned"], out["seam_shut"] = turned, shut
    save(f"sea_{which}.json", out)
    print(f"  {which:7s} level of one kind at price {E}: signs even {out['even'][2]:.4f}, at random {out['random'][2]:.4f} (+- {out['random_spread'][2]:.4f}), seams one by one {one_by_one(E):.4f};"
          f" one seam turned over costs {min(turned):.3f} to {max(turned):.3f}, one shut {min(shut):.3f} to {max(shut):.3f}", flush=True)


def one_by_one(E):
    """Two seams a corner, each with its two corners for itself."""
    return -8 * (np.sqrt(E * E + 1) - E)


class Level:
    """Level of one kind and its number of ends at a corner, for any price near those stored (a parabola in the price through them)."""

    def __init__(self, prices, levels):
        self.p = np.polyfit(prices, levels, len(prices) - 1)

    def __call__(self, E):
        return float(np.polyval(self.p, E)), float(np.polyval(np.polyder(self.p), E))


# ---------------------------------------------------------------- a corner

RIM = .5                                                # radius of the ring that turns at a corner, in seams


def F(J, m):
    return (np.sqrt(m * m + J * (J + 1) / RIM ** 2) - m) / PAIR


def spins(x):
    """From the distribution of the part M along an axis (index 0 is the lowest) to that of J, for halves without a preferred direction."""
    K = (len(x) - 1) // 2
    at = lambda t: x[t + K] if t <= K else 0.
    return np.arange(K + 1) / 2, np.array([(t + 1) * (at(t) - at(t + 2)) for t in range(K + 1)])


def crowd(ends, N, m, seams=4):
    """Mean F of a corner with `ends` ends, spread over the 4 N places that the kinds have there, and seams lit half of the time.
    With seams, J is whole and odd numbers of halves do not come (the two sorts weigh the same)."""
    p = ends / (4 * N)
    up = np.array([1.])
    for _ in range(2 * N):
        up = np.convolve(up, [1 - p, p])
    x = np.convolve(up, up[::-1])
    for _ in range(seams):
        x = np.convolve(x, [.25, .5, .25])
    J, w = spins(x)
    if seams:
        whole = J % 1 == 0
        assert abs(w[whole].sum() - .5) < 1e-9
        J, w = J[whole], 2 * w[whole]
    return float(w @ F(J, m))


def halves(K, m):
    """Mean F of K halves at random."""
    x = np.array([1.])
    for _ in range(K):
        x = np.convolve(x, [.5, 0, .5])
    J, w = spins(x) if K else (np.zeros(1), np.ones(1))
    return float(w @ F(J, m))


# ---------------------------------------------------------------- the two vacua

def full(even, N, m, E=4 * STEP, places=1):
    """places: how many there are at a corner for one half of a kind (4 if its charge may be in any of four voxels)."""
    level, each = even(E)
    n, h, M = N * each, 1e-3, N * places
    cost = crowd(n, M, m)
    more = (crowd(n + h, M, m) - crowd(n - h, M, m)) / (2 * h)          # what one end more costs
    lit = (crowd(n, M, m, 4) - crowd(n, M, m, 0)) / 2                   # what a seam half more costs
    E0 = E - more
    return dict(energy=N * level + (E0 - E) * n + cost, bare_price=E0, ends=n, turning=cost, an_end_more=more, a_half_more=lit)


def by_signs(rand, N, m, E0, seams=4, prices=(2.6, 3.2), places=1):
    def energy(E):
        level, each = rand(E)
        return N * level + (E0 - E) * N * each + crowd(N * each, N * places, m, seams)
    grid = np.linspace(*prices, 25)
    return min(energy(E) for E in grid)


def by_seams(N, m, E0, most=10):
    """All seams in one state phi over their number of pairs, found by turns: the best phi among three such neighbors at each end."""
    k = np.arange(most + 1)
    h = k + k % 2                                       # halves at each end: the ends and, if odd, the footprint
    make = -np.sqrt(np.arange(1, most + 1) * np.maximum(4 * N - np.arange(most), 0))
    T = np.diag(make, 1) + np.diag(make, -1)
    G = np.array([halves(K, m) for K in range(4 * h.max() + 1)])
    phi = np.exp(-k / 1.)
    phi /= np.linalg.norm(phi)
    last = np.inf
    for _ in range(400):
        q = np.bincount(h, phi ** 2, minlength=h.max() + 1)
        rest = np.convolve(np.convolve(q, q), q)
        corner = np.array([rest @ G[a:a + len(rest)] for a in h])
        phi = phi + np.abs(np.linalg.eigh(np.diag(2 * k * E0 + 2 * corner) + T)[1][:, 0])
        phi /= np.linalg.norm(phi)
        q = np.bincount(h, phi ** 2, minlength=h.max() + 1)
        now = 2 * phi @ (np.diag(2. * k * E0) + T) @ phi + np.convolve(np.convolve(q, q), np.convolve(q, q)) @ G
        if abs(now - last) < 1e-10:
            break
        last = now
    return dict(energy=float(now), pairs=float(phi ** 2 @ k), lit=float((phi ** 2)[1::2].sum()))


def both(sea, N, m):
    even, rand = Level(sea["prices"], sea["even"]), Level(sea["prices"], sea["random"])
    f = full(even, N, m)
    E0 = f["bare_price"]
    s = by_seams(N, m, E0)
    way = N * (rand(4 * STEP)[0] - one_by_one(4 * STEP))
    out = dict(kinds=N, m=m, **{f"full_{k}": v for k, v in f.items()}, signs=by_signs(rand, N, m, E0), signs_dark=by_signs(rand, N, m, E0, 0),
               seams_bare=s["energy"], seams=s["energy"] + way, pairs_on_a_seam=s["pairs"], lit=s["lit"])
    out["lead"] = {k: out[k] - f["energy"] for k in ("signs", "signs_dark", "seams_bare", "seams")}
    return out


def level_at(sea, m, how):
    """Number of kinds at which the two are level."""
    N = np.arange(2, 25)
    y = np.array([both(sea, int(n), m)["lead"][how] for n in N])
    up = np.flatnonzero((y[:-1] < 0) & (y[1:] >= 0))
    return float(N[up[-1]] - y[up[-1]] / (y[up[-1] + 1] - y[up[-1]])) if len(up) else float("nan")


def sums():
    out = {}
    for which in FOAMS:
        sea = load(f"sea_{which}.json")
        rows = [both(sea, KINDS, m) for m in ((0, 1, 2, 4, 8) if which == "kelvin" else (0, 4))]
        out[which] = dict(rows=rows)
        for r in rows:
            print(f"  {which:7s} m {r['m']}: a corner costs {r['full_turning']:.2f} for turning, an end more {r['full_an_end_more']:.3f}, a seam half more {r['full_a_half_more']:.3f}; bare price {r['full_bare_price']:.3f}, {r['full_ends']:.1f} ends;"
                  f" full {r['full_energy']:.2f}; the other lies higher by", {k: round(v, 2) for k, v in r["lead"].items()}, f"(seams: {r['pairs_on_a_seam']:.2f} pairs each, lit {r['lit']:.2f} of the time)")
    sea = load("sea_kelvin.json")
    out["level_at"] = {str(m): {how: level_at(sea, m, how) for how in ("signs", "signs_dark", "seams")} for m in (0, 1, 2, 4, 8)}
    print("  level at so many kinds:", {m: {k: round(v, 1) for k, v in x.items()} for m, x in out["level_at"].items()})
    save("balance.json", out)


def rims():
    """The same two vacua on Kelvin's foam if what turns at a corner is a smaller ring, which costs more to turn."""
    global RIM
    sea, out = load("sea_kelvin.json"), []
    K = float(np.mean(sea["seam_turned"])) * KINDS / 6  # turning a seam over turns its three rings, 2 K each
    for RIM in (.5, .4, .33, .3, .25, .2):
        for m in (0, 4):
            r = both(sea, KINDS, m)
            out.append(dict(rim=RIM, m=m, turning=r["full_turning"], bare_price=r["full_bare_price"], firmness=r["full_a_half_more"] / .75 / K, lead={k: float(v) for k, v in r["lead"].items()}))
            print(f"  ring of {RIM:.2f} seams, m {m}: a corner costs {r['full_turning']:.1f} for turning, firmness A/K {out[-1]['firmness']:.2f}; the other vacuum lies higher by", {k: round(v, 2) for k, v in out[-1]["lead"].items()})
    save("balance_rims.json", out)


def whole():
    """Kelvin's foam, 16 voxels. A place is a corner of a voxel: the charge in the voxel, the half at the corner. A round trip of the half stays on
    one voxel's skin or goes over to the next with the charge; its seams' signs count as before."""
    import co_electron as ce
    x = net("kelvin", 16)
    sv = ce.seam_voxels(x)
    place = {(int(v), c): i for i, (c, v) in enumerate((c, v) for c in range(x.n) for v in x.foam.voxels[c])}
    i, j, e, stays = np.array([(place[o, a], place[v, b], e, o == v) for e, (a, b) in enumerate(x.ends) for o in sv[e] for v in sv[e]]).T
    a, b = np.array([(place[int(u), c], place[int(v), c]) for c in range(x.n) for u in x.foam.voxels[c] for v in x.foam.voxels[c] if u != v]).T
    n = len(place)
    turn = np.tensordot(x.way / np.linalg.norm(x.way, axis=1)[:, None], ce.SIGMA, 1)
    W = np.zeros((n, n))
    np.add.at(W, (b, a), 1.)
    ph = np.exp(-1j * x.way @ (np.full(3, .25) * 2 * np.pi / x.side))

    def level(E, w, pair, along, u):
        step, pairs = np.zeros((n, n), complex), np.zeros((n, n, 2, 2), complex)
        np.add.at(step, (j, i), (u * ph)[e] * (along / 3 + (1 - along) * stays))
        np.add.at(pairs, (j, i), ((u * ph)[e] * stays)[:, None, None] * turn[e])
        p = pair * pairs.transpose(0, 2, 1, 3).reshape(2 * n, 2 * n)
        q = E * np.eye(2 * n) - np.kron(STEP * pair * (step + step.conj().T) + w * W, np.eye(2)) + p - p.conj().T
        return (2 * n * E - np.linalg.svd(q, compute_uv=False).sum()) / x.n

    rng, out = np.random.default_rng(3), []
    signs = [rng.choice((-1., 1.), x.nw) for _ in range(3)]
    even = np.ones(x.nw)
    rows = load("whole.json")["rows"]
    for row in rows[:4] + [r for r in rows if r["along"] and not r["apart"] and not r["wall_step"]]:
        E, w, pair, along = (row[k] for k in ("price", "wall_step", "pair", "along"))
        prices = E + np.array([-.3, -.1, .1, .3])
        a_ = Level(prices, [level(p, w, pair, along, even) for p in prices])
        r_ = Level(prices, [np.mean([level(p, w, pair, along, u) for u in signs]) for p in prices])
        lead = {}
        for m in (0, 8):
            f = full(a_, KINDS, m, E, 4)
            lead[str(m)] = {k: by_signs(r_, KINDS, m, f["bare_price"], seams, (E - .3, E + .3), 4) - f["energy"] for k, seams in (("signs", 4), ("signs_dark", 0))}
        out.append(dict(along=along, wall_step=w, pair=pair, price=E, one_kind=r_(E)[0] - a_(E)[0], ends=a_(E)[1], lead=lead))
        print(f"  charge along {along:g}, wall steps {w:.2f}: random signs lie higher by {out[-1]['one_kind']:.3f} for one kind ({a_(E)[1]:.2f} ends at a corner); with {KINDS} kinds the other vacuum lies higher by",
              {m: {k: round(float(v), 1) for k, v in x.items()} for m, x in lead.items()}, flush=True)
    save("balance_whole.json", out)


if __name__ == "__main__":
    {"sums": sums, "whole": whole, "rims": rims}[sys.argv[1]]() if len(sys.argv) < 3 else sea_of(sys.argv[2])
