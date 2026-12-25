"""Q2002 to Q2004. The five bubbles of one swap, worked whole: a and b at the ends, x1 x2 x3 round
the seam. Nine old contacts and the new one, a-b, six free rings, whole lines on all of them.

way 1   whole numbers on all six rings, at strengths 1 and 0.5
way 2   the five old rings by their own phases, the new contact by whole lines, at any strength

usage: ho_five.py way strength shape     (writes ho_five_<way>_<strength>_<shape>.json)
"""
import json
import sys
import time

import numpy as np
import scipy.sparse.linalg as spla

import ho_common as h

# contacts: a>x1 a>x2 a>x3  b>x1 b>x2 b>x3  x1>x2 x2>x3 x3>x1  a>b
A1, A2, A3 = [1, -1, 0, 0, 0, 0, 1, 0, 0], [0, 1, -1, 0, 0, 0, 0, 1, 0], [-1, 0, 1, 0, 0, 0, 0, 0, 1]
B1, B2 = [0, 0, 0, 1, -1, 0, 1, 0, 0], [0, 0, 0, 0, 1, -1, 0, 1, 0]
L = np.array([A1, A2, A3, B1, B2], float)                          # the five old rings, free
OLD = np.array([[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1],
                [1, 1, 1, -1, -1]])                                # A1 A2 A3 B1 B2 B3 in terms of these
SEAM = np.array([1, 1, 1, 0, 0])                                   # the ring x1 x2 x3 of the shut side
NEW = np.array([[0, 0, 0, 0, 0], [1, 0, 0, -1, 0], [1, 1, 0, -1, -1]])   # a b xi, less a b x1
W0 = np.array([-1, 0, 0, 1, 0, 0, 0, 0, 0], float)                 # back from b to a by way of x1


def pieces(shape):
    """gap/area of the nine old contacts, seam/area of the six old rings, and for the new wall
    gap/TRI, and seam per side over area for its three rings."""
    if shape == "regular":
        r = 0.65
        ax, xx, ab = np.sqrt(2) * r, np.sqrt(3) * r, 2 * r
        ro = 0.5 * xx * np.sqrt(ax**2 - xx**2 / 4)
        return (np.array([ax] * 6 + [xx] * 3) / 0.4, np.full(6, 0.5 / ro), ab / h.TRI,
                np.full(3, 1 / (0.5 * ab * r)), 1 / (3 * h.TRI * r * r))
    ev = json.loads((h.HERE / "ho_changes.json").read_text())["events"][int(shape)]
    pts, side = h.fn.throw(200, ev["seed"])
    to = pts + 0.12 * np.random.default_rng(100 + ev["seed"]).normal(size=pts.shape)
    net = h.foam(pts + (ev["x"] + ev["opened"] * 1e-7) * (to - pts), side)
    tag = {b[0]: b for b in map(tuple, ev["five"])}
    a, b = ev["ends"]
    x = ev["round"]

    def find(lst, *who):
        nm = h.name(np.array([w for w in who]), np.array([tag[w][1:] for w in who]))
        return lst.index(nm)

    c = [find(net["contacts"], *p) for p in ((a, x[0]), (a, x[1]), (a, x[2]), (b, x[0]), (b, x[1]),
                                             (b, x[2]), (x[0], x[1]), (x[1], x[2]), (x[2], x[0]))]
    r = [find(net["rings"], *p) for p in ((a, x[0], x[1]), (a, x[1], x[2]), (a, x[2], x[0]),
                                          (b, x[0], x[1]), (b, x[1], x[2]), (b, x[2], x[0]))]
    return ((net["len"] / net["dual_area"])[c], (net["dual_len"] / net["area"])[r], ev["gap"] / h.TRI,
            np.array(ev["sides"]) / np.array(ev["ring_areas"]), 1 / (3 * h.TRI * 0.42))


def stir(v):
    """A start with a little of everything in it, so that no level is missed for its evenness."""
    r = np.random.default_rng(7).normal(size=v.size)
    return v / np.linalg.norm(v) + 0.1 * r / np.linalg.norm(r)


def strengths(shape, g, s):
    """Costs with a wall of side s (s > 0), or with a seam of length -s (s < 0)."""
    c, r, gn, kn, ks = pieces(shape)
    ec = 0.5 * g * c
    k = r / g
    if s > 0:
        return ec, k, 0.5 * g * gn / s**2, kn * s / g, 0.0
    return ec, k, np.inf, np.zeros(3), -s * ks / g


# ---------------------------------------------------------------- way 1

def way1(shape, g, s, M, q=0, v0=None):
    ec, k, en, kn, kx = strengths(shape, g, s)
    six = s > 0
    dims = 6 if six else 5
    ax = np.arange(-M, M + 1)
    M6 = max(1, min(M, int(np.sqrt(800 * g / h.G / en)))) if six else M   # dearer lines are never there
    axes = [ax] * 5 + [np.arange(-M6, M6 + 1)] * (dims - 5)
    grid = np.meshgrid(*axes, indexing="ij", sparse=True)
    E = np.zeros([len(a) for a in axes])
    back = -q * W0                                                 # q lines from a to b by x1
    for c in range(9):
        n = sum(L[j, c] * grid[j] for j in range(5)) + back[c] + (W0[c] * grid[5] if six else 0)
        E = E + ec[c] * n**2
    if six:
        E = E + en * grid[5]**2
    hops = [(tuple(v), kk) for v, kk in zip(OLD, k)] + ([(tuple(SEAM), kx)] if kx else [])
    if six:
        hops = [(v + (0,), kk) for v, kk in hops] + [(tuple(v) + (1,), kk) for v, kk in zip(NEW, kn)]
    E = E + sum(kk for _, kk in hops)
    ways = []
    for v, kk in hops:
        to = tuple(slice(max(x, 0), None if x >= 0 else x) for x in v)
        fr = tuple(slice(max(-x, 0), None if x <= 0 else -x) for x in v)
        ways.append((to, fr, 0.5 * kk))

    def act(psi):
        psi = psi.reshape(E.shape)
        out = E * psi
        for to, fr, kk in ways:
            out[to] -= kk * psi[fr]
            out[fr] -= kk * psi[to]
        return out.ravel()

    if v0 is None:
        v0 = np.exp(-0.5 * E * 0.8 / max(k)).ravel()
    e, v = spla.eigsh(spla.LinearOperator((E.size,) * 2, matvec=act, dtype=float), k=2, which="SA",
                      v0=stir(v0), ncv=30, tol=1e-7)
    p = v[:, np.argmin(e)].reshape(E.shape)
    cos = [(p[to] * p[fr]).sum() for to, fr, kk in ways]
    line = 1 - (p[..., M6] ** 2).sum() if six else 0.0
    edge = max((p.take(i, a) ** 2).sum() for a in range(dims) for i in (0, -1))
    return dict(s=s, e0=e.min(), gap=abs(e[1] - e[0]), old=np.array(cos[:6]),
                new=np.array(cos[6:]), line=line, edge=edge, state=p.ravel())


# ---------------------------------------------------------------- way 2

def way2(shape, g, s, nb=5, q=0):
    ec, k, en, kn, kx = strengths(shape, g, s)
    six = s > 0
    Gm = 2 * L @ np.diag(ec) @ L.T
    q5 = -2 * np.linalg.solve(Gm, L @ (ec * W0))
    w = W0 + L.T @ q5
    ret = (ec * w * w).sum()
    u = NEW - q5
    B = (OLD.T * k) @ OLD + kx * np.outer(SEAM, SEAM)
    if six:                                                        # the grip of the new wall, once in step
        m = (kn[:, None] * u).sum(0) / kn.sum()
        lock = 1 / (1 + 30 * en / kn.sum())
        B = B + lock * ((u - m).T * kn) @ (u - m)
    ev, R = np.linalg.eigh(Gm)
    Gh = (R * np.sqrt(ev)) @ R.T
    om2, U = np.linalg.eigh(Gh @ B @ Gh)
    om = np.sqrt(om2)
    T5 = Gh @ U / np.sqrt(om)                                      # phases = T5 y
    j = np.arange(nb)
    X = np.zeros((nb, nb))
    X[j[1:], j[:-1]] = X[j[:-1], j[1:]] = np.sqrt(j[1:] / 2)
    y, F = np.linalg.eigh(X)                                       # points, and basis to points
    hosc = [F.T @ np.diag(o * (j + 0.5)) @ F for o in om]
    ygr = np.meshgrid(*[y] * 5, indexing="ij", sparse=True)

    def angle(v):
        c = np.asarray(v) @ T5
        return sum(c[a] * ygr[a] for a in range(5))

    V = sum(kk * (1 - np.cos(angle(v))) for v, kk in zip(OLD, k)) - sum(0.5 * om[a] * ygr[a] ** 2 for a in range(5))
    if kx:
        V = V + kx * (1 - np.cos(angle(SEAM)))
    if six:
        n2 = 0.5 * np.sqrt(kn.sum() / (2 * (en + ret)))
        N = max(1, min(int(5.5 * np.sqrt(n2)) + 3, int(np.sqrt(800 * g / h.G / en))))   # dearer lines are never there
        n = np.arange(-N, N + 1 + q)
        step = -0.5 * sum(kk * np.exp(1j * angle(v)) for v, kk in zip(u, kn))
        diag = en * n**2 + ret * (n - q) ** 2 + kn.sum()
    else:
        n, diag, step = np.array([0]), np.array([ret * q * q]), None
    shape_ = (len(n),) + (nb,) * 5
    D = diag.reshape(-1, 1, 1, 1, 1, 1) + V[None]

    def act(psi):
        psi = psi.reshape(shape_)
        out = D * psi
        for a in range(5):
            out += np.moveaxis(np.tensordot(hosc[a], psi, (1, a + 1)), 0, a + 1)
        if step is not None:
            out[1:] += step * psi[:-1]
            out[:-1] += step.conj() * psi[1:]
        return out.ravel()

    size = int(np.prod(shape_))
    lamb = np.sqrt(kn.sum() / (2 * (en + ret))) if six else 1.0
    g0 = np.exp(-0.5 * n**2 / max(lamb, 0.05))
    f0 = F[0]
    v0 = np.einsum("i,j,k,l,m,n->ijklmn", g0, f0, f0, f0, f0, f0).ravel().astype(complex)
    e, v = spla.eigsh(spla.LinearOperator((size, size), matvec=act, dtype=complex), k=2, which="SA",
                      v0=stir(v0).astype(complex), ncv=30, tol=1e-7)
    p = v[:, np.argmin(e)].reshape(shape_)
    rho = (abs(p) ** 2).sum(0)
    old = np.array([(rho * np.cos(angle(vv))).sum() for vv in OLD])
    new = np.array([2 * np.real((p[1:].conj() * np.exp(1j * angle(vv)) * p[:-1]).sum()) / 2 for vv in u]) if six else np.array([])
    line = 1 - (abs(p[n == 0]) ** 2).sum()
    return dict(s=s, e0=e.min(), gap=abs(e[1] - e[0]), old=old, new=new, line=line,
                mean=float((abs(p) ** 2).reshape(len(n), -1).sum(1) @ n),
                edge=max((abs(p[0]) ** 2).sum(), (abs(p[-1]) ** 2).sum()) if six else 0.0)


if __name__ == "__main__":
    way, g, shape = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    if g < 0.1:
        g = h.G
    t0 = time.time()
    _, _, gn, kn, _ = pieces(shape)
    al, be = 0.5 * g * gn, kn.sum() / g
    Es, ss = (al * be**2) ** (1 / 3), (al / be) ** (1 / 3)
    sides = [-0.3, -0.1, -0.001] + list(np.array([0.05, 0.3, 0.6, 0.8, 0.92, 1.1, 1.4, 2, 3, 6]) * ss)
    sides = [s for s in sides if s <= 1.05]
    out = dict(way=way, g=g, shape=shape, E=Es, s=ss, rows=[], charged=[])
    print(f"way {way}, strength {g:.4f}, shape {shape}: E* {Es:.3f}, s* {ss:.4f}")
    base = None
    for q in (0, 1):
        v0 = None
        for s in sides:
            if way == 1:
                M = 4 if g > 0.8 else 5
                r = way1(shape, g, s, M, q)
                r.pop("state")
            else:
                r = way2(shape, g, s, q=q)
            if s == -0.001 and q == 0:
                base = r["e0"]
            r["one"] = h.lowest(al / s**2, be * s) if s > 0 else 0.0
            out["charged" if q else "rows"].append(r)
            print(f"  q {q} s {s:7.4f}  rise {r['e0'] - (base if base is not None else np.nan):8.4f}  "
                  f"one contact {r['one']:7.4f}  gap {r['gap']:.4f}  old {np.round(r['old'], 4)}  "
                  f"line {r['line']:.2e}  edge {r['edge']:.0e}  {time.time() - t0:.0f} s", flush=True)
    h.save(f"ho_five_{way}_{sys.argv[2]}_{shape}.json", out)
