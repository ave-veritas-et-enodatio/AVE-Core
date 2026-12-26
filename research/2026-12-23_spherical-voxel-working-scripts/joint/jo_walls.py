"""Q2065 to Q2067: how the leans are turned at every wall, for walking, a change of wires and a cut.

For each wall the table of two rows: a number (no turn), a part along the wall's own line (half a turn about it), a rest in the wall."""
import sys

import numpy as np

import jo_common as jo

te = jo.te


def tables(foam):
    pl = jo.Places(foam)
    z, w = pl.z, jo.other(pl.z)
    nw = foam.nw
    n = foam.way / np.linalg.norm(foam.way, axis=1)[:, None]
    # keep the steps that go the way the wall counts
    v0 = foam.ends[pl.ww, 0]
    ahead = np.sign((pl.wd * foam.way[pl.ww]).sum(1)) > 0
    assert (pl.voxel[pl.wf][ahead] == v0[ahead]).all() and ahead.sum() * 2 == len(ahead)
    f, t, e = pl.wf[ahead], pl.wt[ahead], pl.ww[ahead]
    M = {}
    for name, a, b in (("walk", z[t], z[f]), ("change", w[t], z[f])):
        m = np.zeros((nw, 2, 2), complex)
        np.add.at(m, e, jo.outer(a, b) * jo.phase(jo.over(a, b))[:, None, None])
        M[name] = m
    one, two = pl.cuts()
    go = (pl.cd * foam.way[pl.cw]).sum(1) > 0
    a, h = pl.cut[go, 0], pl.cut[go, 3]
    m = np.zeros((nw, 2, 2), complex)
    np.add.at(m, pl.cw[go], z[a][:, :, None] * z[h][:, None, :] * ((one + two)[go] / 2)[:, None, None])
    M["cut"] = m @ jo.FLIP.T                                # with the minus end's lean read the other way round
    sides = np.bincount(e, minlength=nw)
    return pl, n, M, sides, e


def parts(m, n):
    c0 = np.einsum("eii->e", m) / 2
    c = np.einsum("eij,aji->ea", m, jo.PAULI) / 2
    cn = (c * n).sum(1)
    return c0, cn, c - cn[:, None] * n, c


def middle(x, q=(10, 50, 90)):
    return [float(v) for v in np.percentile(x, q)]


def work(name, foam):
    pl, n, M, sides, e = tables(foam)
    r = {"walls": int(foam.nw)}
    # walking
    c0, cn, rest, c = parts(M["walk"], n)
    r["walk: part about the wall's own line, at most"] = np.abs(cn).max()
    r["walk: rest over the part without a turn, at most"] = np.linalg.norm(rest, axis=1).max() if name.startswith("Kelvin") else None
    angle = 2 * np.degrees(np.arctan2(np.linalg.norm(rest.imag, axis=1), c0.real))
    r["walk: turn alike in both wires, degrees, at 10, 50, 90 walls in 100"] = middle(angle)
    u, _, v = np.linalg.svd(M["walk"])
    U = u @ v
    tr = np.abs(np.einsum("eii->e", U)) / 2
    r["walk: turn in wire 1 alone (nearest pure turn)"] = middle(2 * np.degrees(np.arccos(np.clip(tr, 0, 1))))
    r["walk: part unlike in the two wires over the part without a turn"] = middle(np.linalg.norm(rest.real, axis=1) / c0.real)
    # change of wires
    c0, cn, rest, c = parts(M["change"], n)
    r["change: half turn about the wall's line against half the number of corners, worst miss"] = np.abs(cn - sides / 2).max()
    r["change: part without a turn over the half turn"] = middle(c0.real / cn.real)
    r["change: largest of that"] = (c0.real / cn.real).max()
    r["change: rest over the half turn"] = middle(np.linalg.norm(rest, axis=1) / cn.real)
    # cut
    c0, cn, rest, c = parts(M["cut"], n)
    r["cut: part without a turn over the half turn"] = middle(-c0.real / cn.real)
    r["cut: walls in 100 where the half turn is larger"] = 100 * np.mean(np.abs(c.real) @ np.zeros(3) + np.linalg.norm(c.real, axis=1) > np.abs(c0))
    r["cut: walls in 100 where the part along the wall's line alone is larger"] = 100 * np.mean(cn.real > np.abs(c0))
    line = np.degrees(np.arccos(np.clip(cn.real / np.linalg.norm(c.real, axis=1), -1, 1)))
    r["cut: its line off the wall's, degrees"] = middle(line)
    r["cut: rest over the half turn"] = middle(np.sqrt(np.linalg.norm(rest, axis=1) ** 2 + cn.imag ** 2 + c0.imag ** 2) / cn.real)
    r["cut: strength squared, half turn and without a turn, a voxel"] = [2 * (np.linalg.norm(c.real, axis=1) ** 2).sum() / foam.n, 2 * (np.abs(c0) ** 2).sum() / foam.n]
    if name.startswith("Kelvin"):
        for s in (4, 6):
            k = sides == s
            for kind in ("change", "cut"):
                c0, cn, rest, c = parts(M[kind], n)
                q = np.abs(c0.real / cn.real)[k]
                r["%s, %d sides: part without a turn over the half turn, least and most" % (kind, s)] = [q.min(), q.max()]
                r["%s, %d sides: rest, at most" % (kind, s)] = np.linalg.norm(rest[k], axis=1).max()
    # the foam's own field against one alike in all directions: shares of a whole turn through a corner's four seams
    if foam.nc <= 1500:
        own, sign = te.shares(foam)
        own = own * sign / te.TURN                          # out of the corner counts plus
        ar = foam.around
        un = ar / np.linalg.norm(ar, axis=2)[:, :, None]
        even = np.empty((foam.nc, 4))
        for k, (i, j, l) in enumerate(te.TRIPLES):
            m = ({0, 1, 2, 3} - {i, j, l}).pop()
            side = np.sign(np.einsum("ci,ci->c", ar[:, i] - ar[:, m], np.cross(ar[:, j] - ar[:, m], ar[:, l] - ar[:, m])))
            a, b, d = un[:, i], un[:, j], un[:, l]
            num = np.einsum("ci,ci->c", a, np.cross(b, d)) * side
            den = 1 + (a * b).sum(1) + (b * d).sum(1) + (d * a).sum(1)
            even[:, k] = 2 * np.arctan2(num, den) / (4 * np.pi)     # less than nothing if the corner lies outside its four voxels
        among = (even > 0).all(1)                           # the corner lies among its four voxels
        r["corners in 100 that lie among their four voxels"] = 100 * among.mean()
        r["shares alike in all directions add up to one there, worst miss"] = np.abs(even[among].sum(1) - 1).max()
        r["own field against even field there, a seam's share of a whole turn, off by"] = middle(np.abs(own - even)[among].ravel())
    return r


if __name__ == "__main__":
    which = sys.argv[1]
    if which == "ordered":
        out = {"Kelvin": work("Kelvin", te.Foam(*te.kelvin(4))), "Weaire and Phelan": work("WP", te.Foam(*te.weaire_phelan(3)))}
    else:
        out = {"without order %d" % s: work("no order", te.Foam(*te.evened(200, s))) for s in range(int(sys.argv[2]), int(sys.argv[3]))}
    jo.save("walls_%s.json" % "_".join(sys.argv[1:]), out)
    for k, v in out.items():
        print(k)
        for a, b in v.items():
            print("   ", a, "|", b)
