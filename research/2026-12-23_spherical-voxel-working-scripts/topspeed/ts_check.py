"""Checks of what is new in ts_common.py, each against a second way of working it out.

Usage: ts_check.py
  1 what one more electron changes in the sea's answers, against determinants of all filled levels (box of 16 voxels, walls alike and by area),
    for times up to 0.6; later ones are lost in the rounding of the determinants and weigh less than 1 in 1,000
  2 the same for the ends' own halves on a voxel, against a sum over all levels before and after
  3 the box: 54 against 128 voxels
  4 star's means and slopes, against differences of its level, and its level against fp_full.star
The electron's whole level is checked elsewhere: ts_foams.py takes it from differences of the whole sum, and `ts_foams.py kelvin` gives the same price.
"""
import numpy as np

from ts_common import KINDS, SIGMA, TAUS, Sea, WithOneMore, balance, foam, save, star
from fp_full import star as old_star

EARLY = TAUS[TAUS <= .6]


def determinants(sea, E, change):
    """log <e| exp(-(H' - E) tau) |e> - log <0| exp(-(H' - E0) tau) |0>, e with one more electron at rest, from all filled levels."""
    n, ones, still = sea.n, np.ones(sea.nw), np.ones(sea.nw)
    wide = lambda q: np.block([[np.zeros_like(q), q], [q.conj().T, np.zeros_like(q)]])
    q = sea.table(E, ones, still)
    even = np.kron(np.full((n, 1), n ** -.5), np.eye(2))
    bare = (even.T @ q @ even)[0, 0].real
    s, phi = np.linalg.eigh(wide(q))
    # the even waves by hand: filled and empty for a sea whose even level lies at bare, up or down
    e_up, e_dn = np.vstack([even, even]) / np.sqrt(2), np.vstack([even, -even]) / np.sqrt(2)
    rest = phi - e_up @ (e_up.T @ phi) - e_dn @ (e_dn.T @ phi)
    pick = [i for i in range(len(s)) if np.linalg.norm(rest[:, i]) > .5 and s[i] < 0]
    filled = np.hstack([e_dn, rest[:, pick]])
    filled = np.linalg.qr(filled)[0]
    assert filled.shape[1] == 2 * n, filled.shape
    u = ones.copy()
    for w, x in change.items():
        u[w] = x
    s1, v1 = np.linalg.eigh(wide(sea.table(E, u, still)))
    out = []
    for tau in EARLY:
        m = lambda f: np.linalg.slogdet((f.conj().T @ v1 * np.exp(-tau * (s1 - s1[0]))) @ (v1.conj().T @ f))[1] - f.shape[1] * tau * s1[0]
        out.append(m(np.hstack([filled, e_up[:, :1]])) - m(filled) + tau * bare)
    return np.array(out)


def halves(sea, E):
    """What one more electron changes in the ends' own turning on a voxel: all moves with it less all without it, z part and x part apart."""
    n = sea.n
    q = sea.table(E, np.ones(sea.nw), np.ones(sea.nw))
    W, s, Vh = np.linalg.svd(q)
    V = Vh.conj().T
    up = np.kron(np.full(n, n ** -.5), [1, 0]).astype(complex)
    i = np.argsort(np.linalg.norm(np.einsum("ab,b->a", W.conj().T, np.kron(np.full(n, n ** -.5), [1, 0]).astype(complex))[None], axis=0))[::-1]
    # turn the two even levels so that one is up
    pair = [k for k in range(2 * n) if np.linalg.norm(np.kron(np.full((n, 1), n ** -.5), np.eye(2)).T @ W[:, k]) > .99]
    assert len(pair) == 2, (pair, i[:3])
    keep = [k for k in range(2 * n) if k not in pair]
    dn = np.kron(np.full(n, n ** -.5), [0, 1]).astype(complex)
    side = 1. if s[pair[0]] * (up.conj() @ q @ up).real > 0 else -1.
    W, V, s = np.column_stack([up, dn, W[:, keep]]), np.column_stack([up, dn, V[:, keep]]) * 1., np.r_[[side * s[pair[0]]] * 2, s[keep]]
    empty, filled = np.vstack([W, V]) / np.sqrt(2), np.vstack([W, -V]) / np.sqrt(2)
    out = np.zeros(len(TAUS))
    for S in SIGMA:
        for v in range(n):
            P = np.zeros((n, n))
            P[v, v] = 1
            M = np.kron(np.eye(2), np.kron(P, S / 2))
            m = np.abs(empty.conj().T @ M @ filled) ** 2                                  # pair: empty i, hole j
            go = np.abs(empty.conj().T @ M @ empty[:, 0]) ** 2                            # the electron moves on
            for k, tau in enumerate(TAUS):
                d = np.exp(-tau * s)
                before = d @ m @ d
                after = d[1:] @ m[1:] @ d + (go[1:] * np.exp(-tau * (s[1:] - s[0]))).sum()
                out[k] += after - before
    return out / 3 / n


if __name__ == "__main__":
    out = {}
    for by_area in (False, True):
        name = "area" if by_area else "alike"
        sea = Sea(foam("kelvin", 2), by_area)
        E = sea.open_price + .2
        ans = WithOneMore(sea, E)
        worst = 0.
        for c, (w, _) in ans.walls.items():
            worst = max(worst, abs(determinants(sea, E, {w: -1.}) - ans.over1[c](EARLY)).max(), abs(determinants(sea, E, {w: 0.}) - ans.shut1[c](EARLY)).max())
        for k, (a, b, _) in list(ans.pairs.items())[:3]:
            worst = max(worst, abs(determinants(sea, E, {a: 0., b: 0.}) - ans.both1[k](EARLY)).max())
        size = max(abs(ans.over1[c](EARLY)).max() for c in ans.walls)
        turn = abs(halves(sea, E) - ans.halves1(TAUS)).max()
        out[name] = dict(determinants=worst, largest=size, halves=turn, halves_size=float(abs(ans.halves1(TAUS)).max()))
        print("walls %s: against all determinants %.1e (the largest is %.3f); ends' halves %.1e (%.4f)" % (name, worst, size, turn, out[name]["halves_size"]), flush=True)
    for m in (3, 4):
        sea = Sea(foam("kelvin", m), False)
        r = balance(WithOneMore(sea, 14.2), KINDS, sea.hop)
        out["box_%d" % sea.n] = r
        print("%d voxels: electron's level %.4f = bare %.3f, steps lost %.4f, own half %.4f, walls shut %.4f, sharing %.4f; rings %.4f" % (
            sea.n, r["electron"], r["electron_bare"], r["electron_steps_lost"], r["electron_own_half"], r["electron_walls_shut"], r["electron_shares"], r["rings"]), flush=True)
    A, over, shut, ends = 2.3, (15., 20.), (11., 14.), (.2, 17.)
    a = star((6, 8), over, shut, A)
    old = old_star((6, 8), over, shut, A)
    h = 1e-3
    d = lambda i: (star((6, 8), tuple(np.add(over, h * np.eye(2)[i])), shut, A)["level"] - star((6, 8), tuple(np.subtract(over, h * np.eye(2)[i])), shut, A)["level"]) / 2 / h
    ds = lambda i: (star((6, 8), over, tuple(np.add(shut, h * np.eye(2)[i])), A)["level"] - star((6, 8), over, tuple(np.subtract(shut, h * np.eye(2)[i])), A)["level"]) / 2 / h
    dA = (star((6, 8), over, shut, A + h)["level"] - star((6, 8), over, shut, A - h)["level"]) / 2 / h
    b = star((14,), (17.,), (13.,), A, ends)
    dg = [(star((14,), (17.,), (13.,), A, tuple(np.add(ends, h * np.eye(2)[i])))["level"] - star((14,), (17.,), (13.,), A, tuple(np.subtract(ends, h * np.eye(2)[i])))["level"]) / 2 / h for i in range(2)]
    out["star"] = dict(level=a["level"], old=old[0], over=[a["over"], [d(0), d(1)]], shut=[a["shut"], [ds(0), ds(1)]], by_hop=[a["S2"] + .75 * sum(a["lit"]), dA], g2=[b["d_g2"], dg[0]], rate=[b["d_rate"], dg[1]])
    print("star: level %.6f, before %.6f; turned over %s %s; shut %s %s; by the hop %.5f %.5f; by the ends' halves %.5f %.5f and their rate %.5f %.5f" % (
        a["level"], old[0], np.round(a["over"], 5), np.round([d(0), d(1)], 5), np.round(a["shut"], 5), np.round([ds(0), ds(1)], 5), *out["star"]["by_hop"], *out["star"]["g2"], *out["star"]["rate"]))
    save("check.json", out)
