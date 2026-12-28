"""Q2637 to Q2639: closed nets of 64 voxels whose ties count only differences of pace. An even offset, an even load, and what takes the even load off.
In section 9WA's net a voxel's pace is its voltage and its energy is the current that is fed in: current_i = sum over ports of tie * (pace_i - pace_j)."""
import itertools

from se_lib import *

say = Say("se_net.txt")


def diamond(m=2):
    """8 m^3 voxels with four ports each, closed on themselves"""
    pts = [np.array(c) * 4 + np.array(b) + np.array(o) for c in itertools.product(range(m), repeat=3) for b in ((0, 0, 0), (0, 2, 2), (2, 0, 2), (2, 2, 0)) for o in ((0, 0, 0), (1, 1, 1))]
    at = {tuple(p % (4 * m)): i for i, p in enumerate(pts)}
    n = len(pts)
    T = np.zeros((n, n))
    for i, p in enumerate(pts):
        if sum(p) % 4 == 0:                                                   # one half of the voxels; the other half sits at (1, 1, 1) from it
            for d in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
                j = at[tuple((p + d) % (4 * m))]
                T[i, j] += 1
                T[j, i] += 1
    return T


def foam(seed):
    X, L = hd.dart(64, 0.75, seed)
    F = hd.Foam(X, np.zeros(64), L)
    T = np.zeros((64, 64))
    np.add.at(T, (F.i, F.j), F.A / F.l)
    np.add.at(T, (F.j, F.i), F.A / F.l)
    return T


r = np.random.default_rng(5)
for name, T in (("four ports each, 64 voxels", diamond()), ("a foam without order, 64 voxels", foam(3)), ("another", foam(4))):
    n = len(T)
    K = np.diag(T.sum(1)) - T
    assert np.linalg.eigvalsh(K)[1] > 1e-3                                    # in one piece
    pace = 1 + 1e-3 * r.standard_normal(n)
    e0, more = 1.0, r.standard_normal(n) * 1e-3                               # an even load, and a small one that differs from voxel to voxel
    say("\n%s (ports %.1f on the mean)" % (name, (T > 0).sum(1).mean()))
    say("  even offset of 1 on all paces: the currents change by %.1e of the largest" % (abs(K @ (pace + 1) - K @ pace).max() / abs(K @ pace).max()))
    y = np.linalg.lstsq(K, np.full(n, e0), rcond=1e-12)[0]
    say("  even load: the best standing answer misses it by %.12f of the load; all currents of any answer add up to %.1e, the load adds up to %g" % (np.linalg.norm(K @ y - e0) / np.linalg.norm(np.full(n, e0)), (K @ pace).sum(), n * e0))
    y = np.linalg.lstsq(K, more - more.mean(), rcond=1e-12)[0]
    say("  a load with its mean taken off: missed by %.1e" % (np.linalg.norm(K @ y - more + more.mean()) / np.linalg.norm(more - more.mean())))
    W = np.block([[K, np.ones((n, 1))], [np.ones((1, n)), np.zeros((1, 1))]])  # one more line: the paces add up to a given amount, so the number of voxel-beats is given
    for level in (0.0, 1.0, 1e6):
        z = np.linalg.solve(W, np.append(level + more, 0.0))
        say("  voxel-beats given, even level %.0e: price of a voxel-beat %.9f, the paces miss those of level 0 by %.1e" % (level, z[n], abs(z[:n] - y + y.mean()).max() / abs(y).max()))
    # each voxel gives back a fixed part (a part that does not go with the pace): the same thing, but the part has to be told
    for off in (0.0, 1e-3):
        load = e0 + more - e0 * (1 + off)
        y2 = np.linalg.lstsq(K, load - 0, rcond=1e-12)[0]
        say("  each voxel gives back %.3f of the even load, set by hand: missed by %.2e of the load" % (1 + off, np.linalg.norm(K @ y2 - load) / np.linalg.norm(np.full(n, e0))))

say("\nQ2638 at rest (p = 0), nothing taken off: what gravity's law reads there. Standing pull goes with level + 3 p, growth with the level")
v3 = S ** 3
for law in laws():
    bare = getattr(law, "bare", lambda v: law.e(v, 0.0))
    e1 = float(bare(1.0))
    p = lambda v: -d(bare, v, 1e-4 * v)
    # where along the size would the standing pull be nought? e/v + 3 p = 0
    vs = np.geomspace(0.2, 20, 400001)
    e = bare(vs)
    pp = -np.gradient(e, vs)
    sp = e / vs + 3 * pp
    i = np.nonzero(np.sign(sp[1:]) != np.sign(sp[:-1]))[0]
    say("  %-46s at p = 0 (v = 1) holds %.3f N, %.2e J/m^3; the pull at v = 1 is %+.1e N%s; standing pull nought at v = %s; e = 0 at %s" % (law.name, e1, e1 * N / v3, float(p(1.0)), " (sticking part left out, so p is not nought)" if hasattr(law, "bare") else "", ", ".join("%.3f" % vs[j] for j in i) or "none", "none" if e.min() > 0 else "%.3f" % vs[e.argmin()]))

say("\nQ2639 read from the price in force, (e - mu)/v with mu = e + p v worked by itself: what is left is -p, for every law and size")
worst = 0
rows = []
for law in laws():
    for v in (0.5, 0.8, 1.0, 1.3, 2.0):
        e = lambda x: law.e(x, 0.0)
        n = 1e3
        mu = d(lambda q: q * e(n * v / q), n, 1e-3 * n)                       # the slope by number in a held room
        p = -d(e, v, 1e-3 * v)
        left = (e(v) - mu) / v
        worst = max(worst, abs(left + p) / (abs(e(v)) / v + 1))
        if v == 1.0:
            rows.append(left)
say("  largest misfit of what is left against -p: %.1e of the level; at the resting size what is left is at most %.1e N" % (worst, max(abs(x) for x in rows)))
say("  a pull as big as the measured level needs a size of (1 + level v/K): one part in %.1e for a film of 1 N, one in %.1e for a favorite size of 10 N" % (0.667 * N / (LEVEL * v3), 10.44 * N / (LEVEL * v3)))
say.keep()
