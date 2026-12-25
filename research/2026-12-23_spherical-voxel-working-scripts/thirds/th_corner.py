"""Charges at the corners of a patch on one layer of the four-port net, cut square to a port.
Gaps sit at i a1 + j a2, voxels at a third and two thirds of the way along a1 + a2 from each gap. Every voxel brings one fixed unit +1 and one movable unit -1. Outside the patch the movable unit is on its voxel; inside it has passed through the boundary and each gap holds two.
Levels are in units of the level that puts a unit on one side or the other. Static sums and levels of fixed matrices; nothing is stepped in time.
Usage: th_corner.py points | slanted | square | media <hops up to, in hundredths> | shared <hops up to, in hundredths>        Each writes <arguments>.json here."""
import json, math, multiprocessing, os, sys
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.special import ellipj, ellipk

HERE = os.path.dirname(os.path.abspath(__file__)); S3 = math.sqrt(3); BASIS = np.array([[1, 0], [.5, S3 / 2]]); W3 = np.exp(2j * math.pi / 3); KINDS = ("a turn of a third only", "the net's half turn as well", "one direction stronger")


def shapes(n):
    """Patches as unions of convex pieces, every edge at least n steps long. A piece bounds i, j and i + j from below and above. With each shape: its corners in order, as (i, j) and the edge's turn there in sixths of a turn."""
    F = 10 ** 6; piece = lambda i0=-F, i1=F, j0=-F, j1=F, k0=-F, k1=F: (i0, i1, j0, j1, k0, k1)
    return {"triangle": ([piece(i0=0, j0=0, k1=n)], [(0, 0, 2), (n, 0, 2), (0, n, 2)]),
            "rhombus": ([piece(0, n, 0, n)], [(0, 0, 2), (n, 0, 1), (n, n, 2), (0, n, 1)]),
            "trapezoid": ([piece(i0=0, j0=0, j1=n, k1=2 * n)], [(0, 0, 2), (2 * n, 0, 2), (n, n, 1), (0, n, 1)]),
            "hexagon": ([piece(0, 2 * n, 0, 2 * n, n, 3 * n)], [(n, 0, 1), (2 * n, 0, 1), (2 * n, n, 1), (n, 2 * n, 1), (0, 2 * n, 1), (0, n, 1)]),
            "bite of a sixth": ([piece(0, 2 * n, 0, n), piece(i0=0, j0=0, k1=2 * n)], [(0, 0, 2), (2 * n, 0, 1), (2 * n, n, 2), (n, n, -1), (0, 2 * n, 2)]),
            "bite of a third": ([piece(0, 2 * n, 0, n), piece(0, n, 0, 2 * n)], [(0, 0, 2), (2 * n, 0, 1), (2 * n, n, 2), (n, n, -2), (n, 2 * n, 2), (0, 2 * n, 1)])}


def inside(pieces, u, v, reach):
    """Whether a place with coordinates u, v lies in the patch when its edges are moved out by reach rows."""
    r = reach + 1e-9; out = np.zeros(np.shape(u), bool)
    for i0, i1, j0, j1, k0, k1 in pieces: out |= (u >= i0 - r) & (u <= i1 + r) & (v >= j0 - r) & (v <= j1 + r) & (u + v >= k0 - r) & (u + v <= k1 + r)
    return out


def soft_step(x, soft): return .5 * np.vectorize(math.erfc)(-x / soft / math.sqrt(2))


def weights(place, corner, turn, n, soft, reach=None):
    """A soft weight for each corner of a closed edge, whose corners are given in order. It is one near the corner and falls to nought along each of the two edges that meet there, half of the shortest edge away (two fifths where the edge turns by less than a third), square to the edge.
    A cut that is not square to an edge would count the edge's own double row of plus and minus. Away from both edges it falls to nought a little farther out, and outside the patch, where the medium is even, it does so at the given reach, before the box ends."""
    out = []; m = len(corner)
    for a in range(m):
        d = place - corner[a]; cut = n * (.5 if turn[a] == 2 else .4); f = soft_step(cut + 4.5 * soft - np.linalg.norm(d, axis=1), soft)
        along = [(corner[b] - corner[a]) / np.linalg.norm(corner[b] - corner[a]) for b in ((a + 1) % m, a - 1)]
        for t in along: f = f * soft_step(cut - d @ t, soft)
        if reach and turn[a] > 0:                                                                # square to the two edges and straight out from the corner
            for out_of in ([along[0][1], -along[0][0]], [-along[1][1], along[1][0]], -sum(along) / np.linalg.norm(sum(along))): f = f * soft_step(reach - d @ np.array(out_of), .8)
        out.append(f)
    return np.array(out).T


def off(charge, turn):
    """The distance of a corner's charge from two thirds a sixth of a turn, up to whole units."""
    x = charge - 2 * turn / 3; return float(abs(x - round(x)))


def points(n=40, soft=2.):
    """Point charges only."""
    out = {}; I, J = (a.ravel() for a in np.meshgrid(np.arange(-3, 2 * n + 4), np.arange(-3, 2 * n + 4), indexing="ij"))
    for name, (pieces, corners) in shapes(n).items():
        q, x = [-2. * inside(pieces, I, J, 0)], [np.c_[I, J]]
        for f in (1 / 3, 2 / 3): q.append(1. * inside(pieces, I + f, J + f, 1 / 3)); x.append(np.c_[I + f, J + f])
        q = np.concatenate(q); turn = [k[2] for k in corners]; Q = q @ weights(np.concatenate(x) @ BASIS, np.array([k[:2] for k in corners], float) @ BASIS, turn, n, soft)
        out[name] = {"turns in sixths": turn, "charges": Q.tolist(), "their sum": float(Q.sum()), "total": float(q.sum()), "farthest from the rule": max(off(a, t) for a, t in zip(Q, turn))}
    return out


def slanted(n=400, soft=2.):
    """Half of the triangle, cut along its middle line: two edges run along rows of gaps and one along the other main direction, through gaps and voxels in turn. The row on the cut is left out or taken in."""
    out = {}; I, J = (a.ravel() for a in np.meshgrid(np.arange(-3, n + 4), np.arange(-3, n + 4), indexing="ij")); corner = np.array([[0, 0], [n, 0], [n / 2, n / 2]]) @ BASIS
    for name, low in (("row on the cut left out", 1e-6), ("row on the cut taken in", -1e-6)):
        q, x = [], []
        for f, reach, c in ((0, 0, -2.), (1 / 3, 1 / 3, 1.), (2 / 3, 1 / 3, 1.)): u, v = I + f, J + f; r = reach + 1e-9; q.append(c * ((v >= -r) & (u + v <= n + r) & (u - v > low))); x.append(np.c_[u, v])
        q = np.concatenate(q); out[name] = {"angles": [30, 60, 90], "charges": (q @ weights(np.concatenate(x) @ BASIS, corner, [1, 1, 1], n / 2, soft)).tolist(), "total": float(q.sum())}
    return out


def square(n=40):
    """The same on a square layer, and on a line. Voxels at whole places, gaps half a step off."""
    out = {}; g = np.arange(n + 1); X, Y = (a.ravel() for a in np.meshgrid(g, g, indexing="ij")); GX, GY = (a.ravel() + .5 for a in np.meshgrid(g[:-1], g[:-1], indexing="ij")); c = np.array([[0, 0], [n, 0], [n, n], [0, n]], float); edge = lambda x: 1. * ((x == 0) | (x == n)); place = np.concatenate([np.c_[X, Y], np.c_[GX, GY]])
    along = lambda q: float(q @ ((soft_step(place[:, 0] - n / 4, 2.) - soft_step(place[:, 0] - 3 * n / 4, 2.)) * soft_step(n / 2 - place[:, 1], 2.)) / (n / 2))
    for name, voxels, gaps in (("one unit to a voxel, every voxel of the patch's edge emptied", 1. + 0 * X, 1.), ("one unit to a voxel, two of the four edges emptied", 1. * ((X < n) & (Y < n)), 1.), ("two units to a voxel, one of them passed at the edge", 2 - edge(X) - edge(Y) + edge(X) * edge(Y), 2.)):
        q = np.r_[voxels, -gaps * np.ones(len(GX))]; out[name] = {"charge for a step along the lower edge": along(q), "total": float(q.sum())}
        if gaps == 2: out[name]["corner charges"] = (q @ weights(place, c, [1] * 4, n, 2.)).tolist()
    x = np.r_[np.arange(n + 1.), np.arange(n) + .5]; q = np.r_[np.ones(n + 1), -np.ones(n)]; out["a piece of a line"] = {"end charges": [float(q @ soft_step(n / 2 - x, 2.)), float(q @ soft_step(x - n / 2, 2.))], "total": float(q.sum())}
    return out


def draw(seed, size, kind="a turn of a third only"):
    """Hops drawn at random. They are alike under a turn of a third about a gap; each of a gap's two places has a turning number of its own.
    Kinds: "the net's half turn as well" makes the two voxels of a cell alike under a half turn about a gap, as they are on the four-port net; "one direction stronger" makes the first of the three directions half as strong again."""
    r = np.random.default_rng(seed); z = lambda *s: size * np.sqrt(r.random(s)) * np.exp(2j * math.pi * r.random(s)); l = r.integers(-1, 2, 2); h = {"turning numbers": l, "gap to A": z(2), "gap to B": z(2), "A to B": z(1)[0], "gap to gap": z(2, 2), "strain": 1.5 if kind == KINDS[2] else 1.}
    if kind == KINDS[1]: p = r.choice([-1, 1], 2); m = h["gap to gap"]; h.update({"gap to B": p * h["gap to A"] * W3 ** l, "A to B": h["A to B"].real, "gap to gap": np.array([[m[0, 0].real, p[0] * p[1] * np.conj(m[1, 0])], [m[1, 0], m[1, 1].real]])})
    return h


# the three directions of each kind of hop, in steps (i, j) of the second place's cell from the first's; each list is turned by a third from one entry to the next
TO_A, TO_B, A_TO_B, TO_GAP = [(0, 0), (-1, 0), (0, -1)], [(-1, 0), (-1, -1), (0, -1)], [(0, 0), (-1, 0), (0, -1)], [(1, 0), (-1, 1), (0, -1)]


def hops(h):
    """(second place, first place, step, strength): places 0 and 1 are the gap's, 2 is voxel A, 3 is voxel B."""
    out = []; l = h["turning numbers"]
    for n in range(3):
        s = h["strain"] if n == 0 else 1.
        for a in (0, 1):
            out.append((2, a, TO_A[n], s * h["gap to A"][a] * W3 ** (-l[a] * n))); out.append((3, a, TO_B[n], s * h["gap to B"][a] * W3 ** (-l[a] * n)))
            for b in (0, 1): out.append((b, a, TO_GAP[n], s * h["gap to gap"][b, a] * W3 ** ((l[b] - l[a]) * n)))
        out.append((3, 2, A_TO_B[n], s * h["A to B"]))
    return out


def bands(h, side, part=1., k=24):
    """The highest full and the lowest empty level of the medium with all units on one side: side 1 for the voxels, -1 for the gaps. Part turns all hops down together."""
    q = np.arange(k) / k; A, B = np.meshgrid(q, q, indexing="ij"); H = np.zeros((k, k, 4, 4), complex); H[..., range(4), range(4)] = [side, side, -side, -side]
    for to, fro, (i, j), t in hops(h): z = part * t * np.exp(-2j * math.pi * (A * i + B * j)); H[..., to, fro] += z; H[..., fro, to] += z.conj()
    e = np.linalg.eigvalsh(H); return float(e[..., 1].max()), float(e[..., 2].min())


def own_gap(h, part=1.):
    """The step from the highest full to the lowest empty level that the two states of the medium have in common, and its middle."""
    e = [bands(h, side, part) for side in (1, -1)]; low, high = max(x[0] for x in e), min(x[1] for x in e); return high - low, (high + low) / 2


def pick(seed, size, kind=KINDS[0]):
    """A draw that is an insulator with its units on either side; how many were passed over."""
    tries = 0
    while True:
        h = draw(1000 * seed + tries, size, kind)
        if own_gap(h)[0] > .5: return h, tries
        tries += 1


def patch(h, name, n, margin, tips=None):
    """The matrix of a medium with one patch in a box that closes on itself, counted from the middle of the medium's own gap. Also the fixed charges, the places, the corners, the turns and the box's sides."""
    pieces, corners = shapes(n)[name]; far = np.array(corners)[:, :2].max(0); A, B = (int(x) + 1 + 2 * margin for x in far); I, J = (a.ravel() for a in np.meshgrid(np.arange(A) - margin, np.arange(B) - margin, indexing="ij")); N = A * B; at = lambda i, j: ((i + margin) % A) * B + (j + margin) % B
    level = np.concatenate([np.where(inside(pieces, I, J, 0), -1., 1.)] * 2 + [np.where(inside(pieces, I + f, J + f, 1 / 3), 1., -1.) for f in (1 / 3, 2 / 3)]); place = np.concatenate([np.c_[I + f, J + f] for f in (0, 0, 1 / 3, 2 / 3)]) @ BASIS; c = np.array([k[:2] for k in corners], float) @ BASIS; tip = []
    if tips is not None:                                                                         # one voxel at each corner drawn down to a level inside the gap
        for x in c: t = x + (x - c.mean(0)) / np.linalg.norm(x - c.mean(0)) / S3; tip.append(2 * N + int(np.argmin(np.where(level[2 * N:] > 0, ((place[2 * N:] - t) ** 2).sum(1), 1e9)))); level[tip[-1]] = tips
    row, col, val = [np.arange(4 * N)], [np.arange(4 * N)], [(level - own_gap(h)[1]).astype(complex)]; a = np.arange(N)
    for q, p, (i, j), t in hops(h):
        b = at(I + i, J + j); row += [q * N + b, p * N + a]; col += [p * N + a, q * N + b]; val += [np.full(N, t), np.full(N, np.conj(t))]
    H = sp.csr_matrix((np.concatenate(val), (np.concatenate(row), np.concatenate(col))), (4 * N, 4 * N)); assert abs(H - H.conj().T).max() < 1e-12
    return H, np.r_[np.zeros(2 * N), np.ones(2 * N)], place, c, [k[2] for k in corners], (A, B), tip


def near_nought(H):
    """The least step from a full to an empty level (at least so much, where the levels nearest to nought all lie on one side), and how far nought is from the nearest level."""
    low = eigsh(H, 40, sigma=1e-4, return_eigenvectors=False); a, b = -low[low < 0], low[low > 0]; far = float(abs(low).max()); return float((a.min() if len(a) else far) + (b.min() if len(b) else far)), float(abs(low).min())


def sea(H, box, points=8):
    """How full each place is when every level below nought is: half of one minus the sign of the matrix. The sign is drawn as a sum of a few inverses at imaginary levels (points of Hale, Higham and Trefethen). Each inverse is worked row by row, with the medium running on for ever beyond the box's first and last row."""
    gap, edge = near_nought(H); top = 1.05 * float(abs(eigsh(H, 1, which="LM", return_eigenvectors=False, tol=1e-3)).max())
    if gap < .05: return None, gap                                                               # the edge conducts, and what a corner holds is no longer its own
    low = .95 * edge; m = 1 - (low / top) ** 2; K = ellipk(m); sn, cn, dn, _ = ellipj((np.arange(points) + .5) * K / points, m); ys = low * sn / cn; shares = 2 * K * low / (math.pi * points) * dn / cn ** 2
    A, B = box; N = A * B; at = [np.concatenate([k * N + i * B + np.arange(B) for k in range(4)]) for i in range(A)]; own = [H[r][:, r].toarray() for r in at]; up = H[at[1]][:, at[0]]; down = H[at[0]][:, at[1]]; sign = np.zeros(4 * N)
    before = lambda g: up @ (down.T @ g.T).T                                                     # what the rows before hand on to the next one, g being their inverse on the last of them
    after = lambda g: down @ (up.T @ g.T).T                                                      # the same from the other end

    def endless(a, b, e):
        """The inverse on the last row of a medium that runs on for ever, by doubling. Hops a lead away from that row, hops b towards it."""
        es = e
        while abs(a).max() > 1e-14: ga, gb = np.linalg.solve(e, a), np.linalg.solve(e, b); es = es - a @ gb; e = e - a @ gb - b @ ga; a, b = -a @ ga, -b @ gb
        return np.linalg.inv(es)

    for y, w in zip(ys, shares):
        z = 1j * y * np.eye(4 * B); g = endless(up.toarray(), down.toarray(), own[0] - z); left = []
        for i in range(A): g = np.linalg.inv(own[i] - z - before(g)); left.append(g)
        G = np.linalg.inv(own[-1] - z - before(left[-2]) - after(endless(down.toarray(), up.toarray(), own[0] - z))); sign[at[-1]] += w * np.diagonal(G).real
        for i in range(A - 2, -1, -1): G = left[i] + left[i] @ after(G) @ left[i]; sign[at[i]] += w * np.diagonal(G).real
    return .5 * (1 - sign), gap


def one(job):
    """One shape in one medium."""
    seed, hundredths, kind, name = job; h, tries = pick(seed, hundredths / 100, kind); n = 16 if "bite" in name else 12; H, fixed, place, c, turn, box, _ = patch(h, name, n, 15); full, gap = sea(H, box); own = own_gap(h)[0]
    r = {"draw": seed, "kind": kind, "shape": name, "draws passed over for want of a gap": tries, "turning numbers of the two gap places": h["turning numbers"].tolist(), "the medium's own gap": own, "least gap while the hops are turned up from nought": min(own_gap(h, p)[0] for p in np.linspace(.05, 1, 20)), "least cost of any change with the patch": gap, "turns in sixths": turn}
    if full is not None: q = fixed - full; Q = q @ weights(place, c, turn, n, .8, 9); r.update({"charges": Q.tolist(), "total": float(q.sum()), "off the rule": [off(a, t) for a, t in zip(Q, turn)]})
    print(r["draw"], kind, name, np.round(r.get("charges", [np.nan]), 5), "gap", round(own, 3), round(gap, 3), flush=True); return r


def media(hundredths=30, draws=5):
    """Every shape in five media drawn at random, with hops up to so many hundredths; then the shapes with corners of a sixth of a turn where the net's half turn holds as well; then the triangle with one direction stronger."""
    jobs = [(d, hundredths, KINDS[k], name) for k, names in ((0, list(shapes(9))), (1, ["rhombus", "hexagon", "bite of a sixth"]), (2, ["triangle"])) for name in names[::-1] for d in range(1, draws + 1)]
    with multiprocessing.Pool(4) as p: return {"hops up to": hundredths / 100, "each": p.map(one, jobs, 1)}


def shared(hundredths=30, draws=5, n=7):
    """A small triangle with a level drawn into the gap at each corner, and one electron in the lowest of the three. The level is set so that the three lie near the middle of the medium's own gap."""
    out = []
    for seed in range(1, draws + 1):
        h, _ = pick(seed, hundredths / 100); own = own_gap(h)[0]; lo, hi = -3., .8
        for _ in range(14):
            mid = (lo + hi) / 2; H, fixed, place, c, turn, _, tip = patch(h, "triangle", n, 4, mid); e, u = np.linalg.eigh(H.toarray()); k = np.argsort(-(abs(u[tip]) ** 2).sum(0) * (abs(e) < own / 2))[:3]; at = float(e[k].mean()) if (abs(u[tip][:, k]) ** 2).sum() > .6 else float(own / 2 if mid > -.5 else -own / 2)
            lo, hi = (lo, mid) if at > .06 else (mid, hi)
        k = np.sort(k); w = np.eye(3)[np.argmin(np.linalg.norm(place[None] - c[:, None], axis=2), axis=0)]; low = k[0]; pull = lambda b, f, a: abs(np.vdot(u[:, b], w[:, a] * u[:, f])) ** 2      # each place goes to the corner it is nearest to
        slow = lambda full, free: [float(sum(pull(b, f, a) for f in full for b in free if e[b] - e[f] < own / 2)) for a in range(3)]
        out.append({"draw": seed, "the medium's own gap": own, "level put on the three voxels": mid, "levels of the three corners": e[k].tolist(), "top of the full sea": float(e[low - 1]), "next empty level": float(e[k[2] + 1]), "the one electron's share at each corner": ((abs(u[:, low]) ** 2) @ w).tolist(), "squared spread from changes that cost less than half the gap, with the one electron": slow(range(low + 1), range(low + 1, len(e))), "the same with the three levels empty": slow(range(low), range(low, len(e)))}); print(out[-1], flush=True)
    return {"hops up to": hundredths / 100, "each": out}


if __name__ == "__main__":
    a = sys.argv[1:]; r = globals()[a[0]](*[int(x) if x.isdigit() else x for x in a[1:]]); json.dump(r, open(os.path.join(HERE, "_".join(a).replace(" ", "-") + ".json"), "w"), indent=1); print("_".join(a), json.dumps(r)[:3000])
