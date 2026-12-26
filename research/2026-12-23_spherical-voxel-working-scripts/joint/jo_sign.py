"""Added after the lines were fixed: what sets the sign with which minus ends change wires?

If foursomes fill the vacuum, an end changes wires by closing with one end of a foursome and leaving the other. A foursome is a minus
end in wire 1 at a place x beside a plus end in wire 2 at a place y, with some strength F(x,y); its film image is the opposite foursome.
Three checks: the table with foursomes against all states of a few ends counted one by one; the change of wires it gives to plus and to
minus ends, step by step; and the prices at which a level comes down to nought, with the index beside them.
Usage: jo_sign.py count | steps | levels <part> <parts> | slide | lopsided <strength>"""
import sys
from itertools import combinations

import numpy as np

import jo_common as jo
from jo_light import balances

te = jo.te


def ladder(m):
    """Operators that take one thing away, for m kinds of which each excludes its like."""
    out = []
    for i in range(m):
        a = np.array([[1.]])
        for j in range(m):
            a = np.kron(a, np.diag([1., -1.]) if j < i else np.array([[0, 1.], [0, 0]]) if j == i else np.eye(2))
        out.append(a)
    return out


def count():
    """Two places, eight kinds: every state of the vacuum with ends in it, against the levels of the one table."""
    out = {}
    rng = np.random.default_rng(3)
    n = 2
    low = ladder(4 * n)
    a1, a2, b1, b2 = (low[i * n:(i + 1) * n] for i in range(4))
    worst, twos = 0., 0.
    for trial in range(20):
        g = lambda: rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        E = rng.uniform(1, 5)
        cut = g(); cut = cut - cut.T
        F = g()
        tie = g(); tie = tie - tie.T
        s = rng.choice([-1, 1])
        H = sum(E * (o.T @ o) for o in low).astype(complex)
        def add(x):
            nonlocal H
            H = H + x + x.conj().T
        for x in range(n):
            for y in range(n):
                add(cut[x, y] * a1[x].T @ b1[y].T)
                add(cut[x, y].conj() * a2[x].T @ b2[y].T)
                add(F[x, y] * b1[x].T @ a2[y].T)
                add(F[x, y].conj() * a1[y].T @ b2[x].T)             # the film image
                add(tie[x, y] * a2[x].T @ a1[y])
                add(s * tie[x, y] * b2[x].T @ b1[y])
        I, O = np.eye(n), np.zeros((n, n))
        Q = np.block([[cut, F.conj().T], [-F.T, cut.conj()]])
        up = np.block([[E * I, tie.conj().T], [tie, E * I]])
        down = np.block([[-E * I, -s * tie.T], [-s * tie.conj(), -E * I]])
        e = np.linalg.eigvalsh(np.block([[up, Q], [Q.conj().T, down]]))
        many = np.sort([sum(e[list(c)]) for k in range(4 * n + 1) for c in combinations(range(4 * n), k)]) + 2 * n * E
        full = np.linalg.eigvalsh(H)
        worst = max(worst, np.abs(many - full).max())
        odd = np.diag(np.prod([np.diag(np.eye(2 ** (4 * n)) - 2 * o.T @ o) for o in low], axis=0)) < 0
        f = np.linalg.eigvalsh(H[np.ix_(np.diag(odd), np.diag(odd))]) if odd.ndim == 2 else None
        if f is not None:
            twos = max(twos, np.abs(f[::2] - f[1::2]).max())
    out["all 256 states of two places against the table, worst miss, 20 random cases"] = worst
    out["states with an odd number of ends stand in twos, worst miss"] = twos
    return out


def foursomes(pl, plain=0., step=0., seam=0., odd=0.):
    """Entries for foursomes, minus end in wire 1 at x and plus end in wire 2 at y.

    plain: both at one place. step: on the two sides of a wall at one corner, strength <x|y>. seam: in one voxel at the two ends of a seam.
    odd: a wall and a seam apart (the two places of a cut), strength <x| sigma.n |y> with n straight across the wall."""
    n = pl.n
    i = np.arange(n)
    X, Y, F, D = [i], [i], [np.full(n, plain, complex)], [np.zeros((n, 3))]
    if step:
        X.append(pl.wf); Y.append(pl.wt); D.append(pl.wd)           # from the voxel of x to that of y
        F.append(step * jo.over(pl.z[pl.wf], pl.z[pl.wt]))
    if seam:
        X.append(pl.sf); Y.append(pl.st); D.append(np.zeros((len(pl.sf), 3)))
        F.append(seam * jo.over(pl.z[pl.sf], pl.z[pl.st]))
    if odd:
        x, y, d = pl.cut[:, 3], pl.cut[:, 0], pl.cd
        way = d / np.linalg.norm(d, axis=1)[:, None]
        X.append(x); Y.append(y); D.append(d)
        F.append(odd * np.einsum("ei,eij,ej->e", pl.z[x].conj(), np.einsum("ea,aij->eij", way, jo.PAULI), pl.z[y]))
    X, Y, F, D = map(np.concatenate, (X, Y, F, D))
    R, C, V, W = [], [], [], []
    for r, c, v, w in ((n + Y, 2 * n + X, -F, D), (Y, 3 * n + X, F.conj(), D)):
        R += [r, c]
        C += [c, r]
        V += [v, v.conj()]
        W += [w, -w]
    return map(np.concatenate, (R, C, V, W))


def with_foursomes(pl, price, four, **kw):
    t = pl.table(price, **kw)
    R, C, V, D = foursomes(pl, **four)
    return jo.Table(np.r_[t.R, R], np.r_[t.C, C], np.r_[t.V, V], np.r_[t.D, D], t.n)


KINDS = {"plain, both ends at one place": {"plain": 1.}, "plain, a wall apart": {"step": 1.}, "plain, a seam apart": {"seam": 1.}, "odd, a wall and a seam apart": {"odd": 1.}}


def steps():
    """The change of wires that foursomes give at second order: plus ends against minus ends, step by step."""
    out = {}
    for name, foam in (("Kelvin", te.Foam(*te.kelvin(2))), ("without order 0", te.Foam(*te.evened(30, 0))), ("without order 1", te.Foam(*te.evened(30, 1)))):
        pl = jo.Places(foam)
        n = pl.n
        k = np.array([.13, -.21, .34])
        for kind, four in KINDS.items():
            t = with_foursomes(pl, 0., four, walk=(0, 0), tie=(0, 0))
            Q = t.at(k)[:2 * n, 2 * n:]
            plus = (-Q @ Q.conj().T / 2)[n:, :n]                    # per unit of price: plus ends, wire 1 at f to wire 2 at t
            Q = t.at(-k)[:2 * n, 2 * n:]
            minus = -(Q.conj().T @ Q / 2)[:n, n:].T                 # the same for minus ends, read off the holes, which run the other way
            out[name + "; " + kind] = {"largest": np.abs(plus).max(), "like signs, worst miss": np.abs(minus - plus).max(), "opposite signs, worst miss": np.abs(minus + plus).max()}
    return out


def inside_out(H, x, z):
    """All mirrors through the middle of the voxel that leave H as it is. A turn of phase between the wires may go with them."""
    m = len(x)
    to = np.array([np.argmin(np.linalg.norm(x + q, axis=1)) for q in x])
    g = jo.over(jo.other(z), z[to])

    def one(g, turn):                                               # wire 1 to wire 2 and back
        A = np.zeros((2 * m, 2 * m), complex)
        A[m + to, range(m)] = g * turn
        A[to, m + np.arange(m)] = -g.conj() * turn.conj()
        return A

    turns = np.exp(1j * np.pi * np.arange(8) / 4)
    found = []
    for u in turns:
        for w in turns:                                             # a hole goes the other way round
            P = np.block([[one(g, u), np.zeros((2 * m, 2 * m))], [np.zeros((2 * m, 2 * m)), one(g.conj(), w)]])
            if np.abs(P @ H - H @ P).max() < 1e-9:
                found.append(P)
    return found


def levels(part, parts):
    out = {}
    foam = te.Foam(*te.kelvin(3))
    pl = jo.Places(foam)
    _, name = jo.one_voxel(foam, pl)
    first = np.array([np.nonzero(name == a)[0][0] for a in range(24)])
    x, z = pl.x[first], pl.z[first]
    b = 2 * np.pi * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float) / (foam.side / 3)
    g = (np.arange(8) + .5) / 8 - .5
    ks = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ b
    vol = np.linalg.det(b)
    cases = {"no foursomes, ends change wires with opposite signs": ({"plain": 0.}, dict(minus=-1), -1),
             "no foursomes, like signs": ({"plain": 0.}, dict(minus=1), 1),
             "no foursomes, like signs, a quarter turn of phase on every change of wires": ({"plain": 0.}, dict(minus=1, tie=(1j, 1j)), None),
             "plain, both ends at one place, strength 1 with an eighth of a turn of phase": ({"plain": np.exp(.25j * np.pi)}, dict(tie=(0, 0)), None),
             "odd, a wall and a seam apart, strength 1 with an eighth of a turn of phase": ({"odd": np.exp(.25j * np.pi)}, dict(tie=(0, 0)), None)}
    for kind, four in KINDS.items():
        for s in (.5, 1., 2., 4.):
            cases["%s, strength %.1f" % (kind, s)] = ({q: s * v for q, v in four.items()}, dict(tie=(0, 0)), -1 if "odd" in kind else 1)
    for tag, (four, kw, sign) in list(cases.items())[part::parts]:
        one = lambda price: jo.fold(with_foursomes(pl, price, four, **kw), name, 24, foam.n)
        t0 = one(0.)
        if sign:
            S = jo.swap_all(24, sign)
            H = t0.at([.3, .1, -.2])
            assert np.abs(S @ H @ S + H).max() < 1e-12
        row = {}
        bal = [q for q in balances(t0) if q[0] > 1e-6]
        row["balances from the top"] = bal[:3]
        row["least level at rest, prices 0 to 30"] = min(np.abs(np.linalg.eigvalsh(t0.at() + p * np.diag(np.r_[np.ones(48), -np.ones(48)]))).min() for p in np.arange(0, 30.01, .5))
        H = one(12.).at()
        P = inside_out(H, x, z)
        e, v = np.linalg.eigh(H)
        pair = []
        for M in P:
            hi, lo = v[:, 48:50], v[:, 46:48]
            p = [np.linalg.eigvals(q.conj().T @ M @ q) for q in (hi, lo)]
            assert np.ptp(p[0].real) + np.ptp(p[1].real) + np.ptp(p[0].imag) + np.ptp(p[1].imag) < 1e-6
            pair.append(complex(p[0][0] / p[1][0]))
        row["lowest end and lowest opposite end together, turned inside out, at a price of 12"] = [[round(q.real, 6), round(q.imag, 6)] for q in pair]
        if not sign:
            out[tag] = row
            continue
        sd = jo.Sides(24, sign)
        top = bal[0][0] if bal else 4.
        row["index half a hop under and over the first balance, or over and under 4"] = [round(jo.index(one(p), sd, ks, vol), 4) for p in (top - .5, top + .5)]
        out[tag] = row
    return out


def slide():
    """The vacuum's energy as the phase of the change of wires is turned from like signs (nought) to opposite signs (a quarter turn)."""
    out = {}
    foam = te.Foam(*te.kelvin(3))
    pl = jo.Places(foam)
    _, name = jo.one_voxel(foam, pl)
    b = 2 * np.pi * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float) / (foam.side / 3)
    g = (np.arange(6) + .5) / 6 - .5
    ks = (np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ b)[:108]
    for price in (6.4745746, 10., 20.):
        E = []
        for w in np.arange(9) / 8:
            t = jo.fold(pl.table(price, minus=1, tie=(np.exp(.5j * np.pi * w),) * 2), name, 24, foam.n)
            E.append(np.mean([np.minimum(np.linalg.eigvalsh(t.at(k)), 0).sum() for k in ks]))
        out["price %.2f: energy a voxel above like signs, eighths of the way to opposite signs" % price] = np.array(E) - E[0]
        t = jo.fold(pl.table(price, tie=(0, 0)), name, 24, foam.n)
        none = np.mean([np.minimum(np.linalg.eigvalsh(t.at(k)), 0).sum() for k in ks])
        out["price %.2f: what changing wires wins, hops a voxel: like signs, opposite signs" % price] = [none - E[0], none - E[-1]]
    return out


def lopsided(strength):
    """How many light electrons, counted with a sign, odd foursomes leave by price, with no other change of wires."""
    strength = float(strength)
    foam = te.Foam(*te.kelvin(3))
    pl = jo.Places(foam)
    _, name = jo.one_voxel(foam, pl)
    b = 2 * np.pi * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float) / (foam.side / 3)
    g = (np.arange(12) + .5) / 12 - .5
    ks = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ b
    sd = jo.Sides(24, -1)
    out = {}
    for price in (.5, 1., 1.55, 2., 2.5, 3., 4., 6.):
        t = jo.fold(with_foursomes(pl, price, {"odd": strength}, tie=(0, 0)), name, 24, foam.n)
        out["odd foursomes of strength %.1f, price %.2f" % (strength, price)] = {"index": round(jo.index(t, sd, ks, np.linalg.det(b)), 3), "least level over 865 waves": min(np.abs(np.linalg.eigvalsh(t.at(k))).min() for k in ks[:865])}
    return out


if __name__ == "__main__":
    out = {"count": count, "steps": steps, "levels": levels, "slide": slide, "lopsided": lopsided}[sys.argv[1]](*map(int, sys.argv[2:]))
    jo.save("sign_%s.json" % "_".join(sys.argv[1:]), out)
    for q, v in out.items():
        print(q, "|", v)
