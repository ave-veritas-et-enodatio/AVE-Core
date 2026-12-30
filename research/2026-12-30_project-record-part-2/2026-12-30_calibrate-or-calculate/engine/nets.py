"""The bench: put a net of parts on it, and read what light does there.

A net is parts, links between them (a wall or an edge, each with a capacitor) and loops of links
(a seam or a square, each with a coil). Nothing else. Light is the voltage along the links.
  build:   cubes(), foam() (parts at random places, walls stand square to the line between two middles), kelvin(), boxed() (the same net, more of it in one box)
  read:    wired() (how many waves of light the wiring allows), light() (how fast, alike in all directions?), lag() (how a short wave falls behind),
           uneven() (how differently it falls behind from one direction to the next), push() (how a charge's push falls), noise() (light's own noise for each part), counts() (what the drawing fixes),
           stepped() (rows whose law is taken from a grid of four like directions), crab() (how wide parts may be before the Crab's electrons outrun light)
  check:   shape() (does every wall and seam have the value of its own shape, by another program?)
All lengths in units of one part's width, light's pace and the two strengths 1 unless a setting says otherwise.
"""
import numpy as np
from math import pi, sqrt

class Net:
    """parts: n; links: (i, j, vector); C: capacitor of each link; loops: list of (link, sign, shift); L: coil of each loop; volume"""
    def __init__(s, n, tail, head, vec, C, loops, L, volume, name, shift):
        s.n, s.tail, s.head, s.vec, s.C, s.loops, s.L, s.volume, s.name, s.shift = n, tail, head, vec, C, loops, L, volume, name, shift
    def fingerprint(s):
        """What the drawing fixes: who touches whom and which loops there are. No strengths, no sizes."""
        return hash((s.n, tuple(sorted(zip(s.tail.tolist(), s.head.tolist(), map(tuple, s.shift.tolist())))),
                     tuple(tuple((l, sg, tuple(t)) for l, sg, t in lp) for lp in s.loops)))

def cubes(size=1.0, cap=1.0, coil=1.0, stretch=(1, 1, 1)):
    """Neat rows: each part tied to its six neighbors. cap and coil are the strengths for each meter."""
    a = np.array([size, size, size]) * np.array(stretch, float)
    vec = np.diag(a); tail = head = np.zeros(3, int); shift = np.eye(3, dtype=int)
    vol = a.prod(); C = cap * np.array([vol / a[i]**2 for i in range(3)])
    loops, L = [], []
    e = np.eye(3, dtype=int); z = np.zeros(3, int)
    for i, j in ((0, 1), (1, 2), (2, 0)):
        loops.append([(i, 1, z), (j, 1, e[i]), (i, -1, e[j]), (j, -1, z)])
        k = 3 - i - j; L.append(coil * (a[i] * a[j]) / a[k])
    return Net(1, tail, head, vec, C, loops, np.array(L), vol, 'cubes', shift)

def boxed(net, m, name):
    """the same net drawn as a box of m x m x m of its cells. Nothing about it changes but the drawing"""
    cells = list(np.ndindex(m, m, m)); at = {c: i for i, c in enumerate(cells)}; k = len(net.tail); to = lambda c, s: (at[tuple((np.array(c) + s) % m)], (np.array(c) + s) // m)
    ends = [(i * net.n + net.tail[l], *to(c, net.shift[l]), net.head[l]) for i, c in enumerate(cells) for l in range(k)]; loops = [[(to(c, np.asarray(s))[0] * k + l, sg, to(c, np.asarray(s))[1]) for l, sg, s in lp] for c in cells for lp in net.loops]
    return Net(net.n * m**3, np.array([e[0] for e in ends]), np.array([e[1] * net.n + e[3] for e in ends]), np.tile(net.vec, (m**3, 1)), np.tile(net.C, m**3), loops, np.tile(net.L, m**3), net.volume * m**3, name, np.array([e[2] for e in ends]))
def _from_points(P, box, size, cap, coil, name):
    from scipy.spatial import Delaunay
    n = len(P); shifts = np.array([[i, j, k] for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)])
    allp = np.concatenate([P + s * box for s in shifts]); own = np.tile(np.arange(n), 27); sh = np.repeat(shifts, n, 0)
    D = Delaunay(allp)
    T = D.simplices; X = allp[T]
    A = 2 * (X[:, 1:] - X[:, :1]); b = np.sum(X[:, 1:]**2, 2) - np.sum(X[:, :1]**2, 2)
    good = np.abs(np.linalg.det(A)) > 1e-9; cc = np.full((len(T), 3), np.nan)
    cc[good] = np.linalg.solve(A[good], b[good][..., None])[..., 0]       # corners of the foam: centers of the spheres through four parts
    link = {}
    def canon(ids):
        i0 = min(ids, key=lambda q: (own[q], tuple(sh[q]))); s0 = sh[i0]
        return tuple(sorted((int(own[q]),) + tuple((sh[q] - s0).tolist()) for q in ids)), s0
    keep = np.where(np.any(np.all(sh[T] == 0, 2), 1))[0]
    faces = {}
    for t in keep:
        for drop in range(4):
            ids = [T[t][q] for q in range(4) if q != drop]
            if not any(np.all(sh[q] == 0) for q in ids): continue
            faces.setdefault(frozenset(ids), []).append(t)
    seams = {}
    for f, ts in faces.items():
        ids = list(f); key, s0 = canon(ids)
        if key in seams or np.any(s0 != 0): continue
        if len(ts) < 2:                                                   # the other corner belongs to a shifted copy: find it
            nb = [q for q in D.neighbors[ts[0]] if q >= 0 and set(ids) <= set(T[q])]
            ts = [ts[0]] + nb
        if len(ts) < 2: raise RuntimeError('box too small')
        x = allp[ids]; S = 0.5 * np.cross(x[1] - x[0], x[2] - x[0]); area = np.linalg.norm(S)
        d = cc[ts[1]] - cc[ts[0]]; opp = [q for q in T[ts[0]] if q not in f][0]
        m = S / area; side = np.sign(np.dot(allp[opp] - x[0], m)); length = np.dot(d, m) * (-side)
        seams[key] = (ids, area, length)
    loops, L = [], []; tail, head, vec, shift = [], [], [], []
    def getlink(p, q):
        i, j = own[p], own[q]; s = sh[q] - sh[p]
        k1, k2 = (i, j) + tuple(s), (j, i) + tuple(-s)
        if k1 in link: return link[k1], 1, sh[p]
        if k2 in link: return link[k2], -1, sh[q]
        link[k1] = len(tail); tail.append(i); head.append(j); vec.append(allp[q] - allp[p]); shift.append(s)
        return link[k1], 1, sh[p]
    for key, (ids, area, length) in seams.items():
        lp = []
        for p, q in ((ids[0], ids[1]), (ids[1], ids[2]), (ids[2], ids[0])):
            l, sg, s = getlink(p, q); lp.append((l, sg, s))
        loops.append(lp); L.append((area, length))
    tail, head, vec, shift = np.array(tail), np.array(head), np.array(vec), np.array(shift)
    d = np.linalg.norm(vec, axis=1)
    # wall area from its seams: each seam carries length * (distance from the wall's middle point to the seam) / 2
    A = np.zeros(len(d))
    for lp, (area, length), ids in zip(loops, L, [s[0] for s in seams.values()]):
        x = allp[ids]; a2 = [np.sum((x[1]-x[2])**2), np.sum((x[2]-x[0])**2), np.sum((x[0]-x[1])**2)]
        w = np.array([a2[0]*(a2[1]+a2[2]-a2[0]), a2[1]*(a2[2]+a2[0]-a2[1]), a2[2]*(a2[0]+a2[1]-a2[2])]); c = (w[:, None] * x).sum(0) / w.sum()
        for (l, sg, s), (p, q, r) in zip(lp, ((0, 1, 2), (1, 2, 0), (2, 0, 1))):
            mid = (x[p] + x[q]) / 2; e = (x[q] - x[p]) / np.linalg.norm(x[q] - x[p]); inward = x[r] - mid; inward = inward - np.dot(inward, e) * e
            h = np.dot(c - mid, inward) / np.linalg.norm(inward)
            A[l] += 0.5 * h * length
    vol = box**3; scale = size / (vol / n)**(1/3)                          # one part's width: cube root of its average room
    C = cap * A / d * scale; Lc = np.array([coil * ar / le for ar, le in L]) * scale
    net = Net(n, tail, head, vec * scale, C, loops, Lc, vol * scale**3, name, shift)
    net.coil = coil; net.walls = 2 * len(d) / n; net.seams = 3 * len(loops) / n; net.area = A * scale**2
    return net

def foam(n=48, seed=1, size=1.0, cap=1.0, coil=1.0, even=0):
    """Parts at random places. even: how many times each part is moved to the middle of its room (makes them more alike)."""
    rng = np.random.default_rng(seed); box = n**(1/3); P = rng.random((n, 3)) * box
    for _ in range(even):
        g = rng.random((4000 * n // 10, 3)) * box
        d = g[:, None, :] - P[None]; d -= box * np.round(d / box); k = np.argmin((d**2).sum(2), 1)
        for i in range(n):
            w = d[k == i, i]; P[i] = (P[i] + w.mean(0)) % box
    return _from_points(P, box, size, cap, coil, 'foam')
def kelvin(m=2, size=1.0, cap=1.0, coil=1.0, seed=0):
    """Kelvin's foam: every part alike, 14 walls. A hair of shaking keeps the cutting into tetrahedra unique."""
    g = np.array([[i, j, k] for i in range(m) for j in range(m) for k in range(m)], float); P = np.concatenate([g, g + 0.5])
    P += np.random.default_rng(seed).normal(0, 1e-7, P.shape)
    return _from_points(P % m, float(m), size, cap, coil, "Kelvin's foam")

# ---------------------------------------------------------------- reading
def curl(net, k):
    box = None
    M = np.zeros((len(net.loops), len(net.tail)), complex)
    for r, lp in enumerate(net.loops):
        for l, sg, s in lp: M[r, l] += sg * np.exp(1j * np.dot(k, s))
    return M
def squares(net): return all(len(lp) == 4 for lp in net.loops)                                      # neat rows have squares, a foam has seams where three walls meet
def _cell(net):
    """the box's edges, read off the links alone, so that phases can be given in real lengths: the box in which every link runs from its part's place to the next part's (or its copy's). A box with three square edges"""
    l = np.arange(len(net.tail)); A = np.zeros((len(l), net.n + 3)); np.add.at(A, (l, net.tail), -1); np.add.at(A, (l, net.head), 1); A[:, net.n:] = net.shift
    return np.diag(np.linalg.lstsq(A, net.vec, rcond=None)[0][net.n:]).copy()
def modes(net, k):
    """beats squared at wave vector k (real lengths)"""
    K = curl(net, k * _cell(net)); w = 1 / np.sqrt(net.C)
    A = (w[:, None] * (K.conj().T @ ((1/net.L)[:, None] * K))) * w[None]
    return np.sqrt(np.abs(np.linalg.eigvalsh(A)))
def wired(net, k=(0.3, 0.2, 0.5)):
    """How many waves start from nought, counted on the wiring alone, with no strength and no size in it: the coils that a slow wave drives, less the coils that a steady
    pattern drives. And how many patterns rest although they're no charge. The count is from the thread that reviewed the gas proof (/mnt/project-files/gas-proof/two_waves.md)."""
    wave, steady = (np.linalg.matrix_rank(curl(net, np.array(q, float)), tol=1e-9) for q in (k, (0, 0, 0)))
    return dict(waves=int(wave - steady), rests=int(len(net.tail) - wave - net.n))
def light(net, kk=1e-2, directions=7, seed=3):
    """How fast the two slow waves run at long lengths, how alike in all directions, and how far above them the third starts.
    Voltage patterns that only relabel the parts' phases cost nothing (idle). They are lifted out of the way at ten times
    the pace, and the rest is read from the inverse table, so that slow waves come out sharp."""
    rng = np.random.default_rng(seed); L = _cell(net).max(); q = kk / L; first, third, idle = [], [], 0.0
    room = net.volume / net.n; cap = np.trace(np.einsum('l,li,lj->ij', net.C, net.vec, net.vec)) / net.volume / 3
    for _ in range(directions):
        u = rng.normal(size=3); u /= np.linalg.norm(u); ph = u * q * _cell(net)
        K = curl(net, ph); D = np.zeros((len(net.tail), net.n), complex)
        for l, (i, j, sf) in enumerate(zip(net.tail, net.head, net.shift)): D[l, i] -= 1; D[l, j] += np.exp(1j * np.dot(ph, sf))
        idle = max(idle, np.abs(K @ D).max())
        CD = net.C[:, None] * D; pace2 = 1 / (cap * _coil(net))
        A = K.conj().T @ ((1/net.L)[:, None] * K) + 100 * pace2 / (cap * room) * CD @ CD.conj().T
        w = np.sqrt(net.C); inv = np.linalg.inv(A); inv = (inv + inv.conj().T) / 2
        beats = 1 / np.sqrt(np.sort(np.linalg.eigvalsh(w[:, None] * inv * w[None]))[::-1][:3])
        first.append(beats[:2] / q); third.append(beats[2] / q)
    first = np.array(first)
    return dict(idle=float(idle), third=float(min(third) / first.mean()), pace=float(first.mean()), spread=float((first.max() - first.min()) / first.mean()))
def _coil(net):
    """inductance for each meter, read off the net: an even magnet's field goes through every loop by the loop's own area, the currents settle where they hold least, and the energy says how strong the coils are together"""
    K = curl(net, np.zeros(3)).real; S = areas(net); a = np.linalg.lstsq(K / np.sqrt(net.L)[:, None], -S / np.sqrt(net.L)[:, None], rcond=None)[0]; F = S + K @ a
    return float(3 * net.volume / np.sum(F**2 / net.L[:, None]))
def corners(net):
    """for each loop its corners one after the other, from the places of the parts"""
    x, box = places(net), _cell(net); out = []
    for lp in net.loops:
        c = []
        for l, sg, s in lp:
            p = x[net.tail[l]] + np.asarray(s) * box; c.append(p if sg > 0 else p + net.vec[l])
        out.append(np.array(c))
    return out
def areas(net): return np.array([0.5 * np.cross(q - q.mean(0), np.roll(q, -1, 0) - q.mean(0)).sum(0) for q in corners(net)])
def field_strength(net):
    """capacitance for each meter: a steady field along x, how much charge moves"""
    e = np.einsum('l,li,lj->ij', net.C, net.vec, net.vec) / net.volume
    div = np.zeros((net.n, 3)); q = net.C[:, None] * net.vec
    np.add.at(div, net.tail, q); np.add.at(div, net.head, -q)
    G = np.zeros((net.n, net.n)); np.add.at(G, (net.tail, net.tail), net.C); np.add.at(G, (net.head, net.head), net.C)
    np.add.at(G, (net.tail, net.head), -net.C); np.add.at(G, (net.head, net.tail), -net.C)
    if net.n > 1:
        x = np.linalg.lstsq(G, div, rcond=None)[0]; e = e - div.T @ x / net.volume
    return e
def places(net):
    """where each part's middle lies in the box, read off the links"""
    box = _cell(net); x = np.full((net.n, 3), np.nan); x[0] = 0; todo = [0]; at = [[] for _ in range(net.n)]
    for i, j, v, s in zip(net.tail, net.head, net.vec, net.shift): at[i].append((j, v - s * box)); at[j].append((i, s * box - v))
    while todo:
        i = todo.pop()
        for j, d in at[i]:
            if np.isnan(x[j, 0]): x[j] = x[i] + d; todo.append(j)
    return x
HOME = {'cubes': 0.2527310, "Kelvin's foam": 0.2842979}      # exact values of that voltage, from the thread that reviewed the sphere packing proofs (/mnt/project-files/sphere-packing/scripts/netnumbers.py, counter_case.py)
def push(net, reach=32, near=4, far=10):
    """One charge on one part, and the voltage at every other part from the capacitors alone. The box is laid side by side
    until it is about `reach` parts wide. Returns the power with which the push falls, and its strength over 1/(4 pi eps r^2)."""
    box = _cell(net); N = max(4, int(np.ceil(reach / box.max() / 2)) * 2); k1 = 2 * pi * np.arange(N) / N
    ks = np.stack(np.meshgrid(k1, k1, k1, indexing='ij'), -1).reshape(-1, 3); m = len(net.tail); V = np.zeros((N**3, net.n), complex)
    for a in range(0, N**3, 512):
        k = ks[a:a + 512]; ph = np.exp(1j * k @ net.shift.T); D = np.zeros((len(k), m, net.n), complex); l = np.arange(m)
        np.add.at(D, (slice(None), l, net.tail), -1); np.add.at(D, (slice(None), l, net.head), ph)
        G = np.einsum('kli,l,klj->kij', D.conj(), net.C, D, optimize=True); src = np.zeros(net.n); src[0] = 1
        zero = np.all(k == 0, 1)
        if zero.any(): G[zero] += np.ones((net.n, net.n)); V[a:a + 512][zero] = np.linalg.solve(G[zero][0], src - 1 / net.n)
        V[a:a + 512][~zero] = np.linalg.solve(G[~zero], np.repeat(src[None, :, None], (~zero).sum(), 0))[..., 0]
    v = np.fft.ifftn(V.reshape(N, N, N, net.n), axes=(0, 1, 2)).real; big = N * box
    R = np.stack(np.meshgrid(*[np.arange(N)] * 3, indexing='ij'), -1)[:, :, :, None] * box + places(net); R -= big * np.round(R / big)
    r = np.sqrt((R**2).sum(-1)).ravel(); v = v.ravel(); eps = float(np.trace(field_strength(net))) / 3; room = (net.volume / net.n)**(1/3)
    v = v + 2.837297 / (4 * pi * eps * big.max()) - r**2 / (6 * eps * big.prod())                  # the box's own mirror images and its even background
    ok = (r > near * room * (1 + 1e-9)) & (r < far * room * (1 - 1e-9)); p = np.polyfit(np.log(r[ok]), np.log(v[ok]), 1); home = float(v[int(np.argmin(r))] * eps * room)      # the voltage on the part that holds the charge, a pure number of the net
    return dict(power=float(-p[0]) + 1, strength=float(np.mean(v[ok] * r[ok]) * 4 * pi * eps), places=int(ok.sum()), home=home)
LAG = {'cubes': ((1/12, 1/12), (1/24, 1/24), (1/36, 1/36)), "Kelvin's foam": ((5/384, 5/384), (5/384, 7/384), (19/1152, 19/1152))}      # exact: by hand on cubes, and on Kelvin's foam from the same thread (light_exact.py), worked out again from the corners
def lag(net, h=0.12):
    """How a short wave falls behind: the share of pace squared that it loses, over (k a)^2, a = the edge of the cube that repeats.
    Along an edge, a face's diagonal and a body's diagonal, for both waves. It sees the coils' shares, which the pace doesn't."""
    a = ((1 if squares(net) else 2) * net.volume / net.n)**(1/3); x = np.array([1, 2, 4, 8]) * h**2; r = []      # one part in each cube that repeats, or two as in Kelvin's foam
    for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1)):
        u = np.array(d) / np.linalg.norm(d); w = np.array([np.sort(modes(net, np.sqrt(q) / a * u)**2)[net.n:][:2] / q for q in x])                  # the first n cost nothing
        r.append(tuple(sorted(float(-p[2] / p[3]) for p in (np.polyfit(x, w[:, j], 3) for j in (0, 1)))))
    return r
def uneven(net, h=0.05):
    """How differently short waves fall behind from one direction to the next: the widest gap between two lags, over (k x one part's width)^2, by thirteen directions of the box (edges, faces' and bodies' diagonals) and both waves.
    A field that's held still doesn't notice a lag that's alike in all directions, which only smears its source. This one it shows close by, and it fades as one over distance squared. 1/18 on neat cubes"""
    room = (net.volume / net.n)**(1/3); q = []
    for d in np.ndindex(3, 3, 3):
        d = np.array(d) - 1
        if tuple(d) > (0, 0, 0): w = [np.sort(modes(net, x / room * d / np.linalg.norm(d))**2)[net.n:][:2] / x**2 for x in (h, 2 * h)]; q += list((w[0] - w[1]) / (4 * w[0] - w[1]) / h**2)      # pace squared times (1 - lag x^2), at two wavelengths
    return float(max(q) - min(q))
def shape(net):
    """Every wall and seam worked out again from the places of the parts alone, by another program's cells (scipy's Voronoi).
    Both strengths have to be 1. Returns the worst way in which one differs from what its own shape says, as a share of the usual one, and infinity if one is missing or wired elsewhere."""
    if squares(net):                                                                                 # a link's area over its length, and a square's over its height
        way = np.abs(net.vec).argmax(1); long = np.abs(net.vec).max(1); a = np.array([long[way == i].mean() for i in range(3)]); x = places(net)
        if any(len(q) != 3 * net.n for q in (net.tail, net.loops)) or max(np.abs(np.abs(net.vec) - np.eye(3)[way] * a).max(), np.abs(x[net.tail] + net.vec - x[net.head] - net.shift * _cell(net)).max()) > 1e-6 * a.max(): return float('inf')
        up = np.array([3 - way[lp[0][0]] - way[lp[1][0]] for lp in net.loops]); return float(max(np.abs(net.C * a[way]**2 / a.prod() - 1).max(), np.abs(net.L * a[up]**2 / a.prod() - 1).max()))
    from scipy.spatial import Voronoi, cKDTree
    box = _cell(net); x = places(net); wired = np.abs(x[net.tail] + net.vec - x[net.head] - net.shift * box).max()
    if wired > 1e-6 * box.max(): return float('inf')
    copies = np.array([[i, j, k] for i in (-2, -1, 0, 1, 2) for j in (-2, -1, 0, 1, 2) for k in (-2, -1, 0, 1, 2)]); base = x % box
    P = np.concatenate([base + s * box for s in copies]); P = P[np.all((P > -box) & (P < 2 * box), 1)]; V = Voronoi(P); at, val, seams = [], [], {}
    for (p, q), r in zip(V.ridge_points, V.ridge_vertices):
        if -1 in r: continue
        c = V.vertices[r]; d = P[q] - P[p]; gap = np.linalg.norm(d); o = c.mean(0); turn = np.cross(c - o, np.roll(c, -1, 0) - o).sum(0)
        at.append((P[p] + P[q]) / 2); val.append(abs(turn @ d) / 2 / gap**2)                       # a wall: its area over the gap
        for e in zip(r, r[1:] + r[:1]): seams.setdefault(tuple(sorted(e)), set()).update((p, q))
    def far(where, mine, theirs_at, theirs):
        theirs_at, theirs = np.array(theirs_at), np.array(theirs); dist, i = cKDTree(theirs_at).query(where % box); inside = np.all((theirs_at >= 0) & (theirs_at < box), 1).sum()
        return float('inf') if dist.max() > 1e-6 * box.max() or inside != len(mine) else np.abs(mine - theirs[i]).max() / np.mean(mine)
    walls = far(x[net.tail] + net.vec / 2, net.C, at, val)
    keep = [(list(t), np.linalg.norm(V.vertices[e[0]] - V.vertices[e[1]])) for e, t in seams.items() if len(t) == 3]
    loop = [np.linalg.norm(np.cross(P[t[1]] - P[t[0]], P[t[2]] - P[t[0]])) / 2 for t, _ in keep]    # a seam: the loop round it over its length
    mid = np.array([np.mean([x[net.tail[l]] + s * box + net.vec[l] / 2 for l, _, s in lp], 0) for lp in net.loops])
    return max(walls, far(mid, 1 / net.L, [P[t].mean(0) for t, _ in keep], [l / a for a, (_, l) in zip(loop, keep)]))      # one over the coil, because a seam of next to no length has a coil without end (the one-tile thread's cure)
_stepped = None
def stepped(h=0.12, m=48):
    """Light on neat rows whose law is taken from a grid of four like directions, so that a step of time counts like a step along the rows (version 7). The clock itself doesn't step: if it did, light would run ahead off the axes. Four links at each place, six squares, and a wave is a pattern on which all six add up to nothing
    once its beat is put in as a step that fades. Gives the number of waves, their lag along edge, face and corner (as lag() does), light's noise for each cube, and how far a wave with weight
    that obeys the same rule falls short of light's top speed, over its own squared share of a step. Nothing in the rows makes this rule, it's put in with the law."""
    global _stepped
    if _stepped is None:
        def K(k, w):
            f, b = ([np.exp(s * 1j * p) - 1 for p in (*k, 1j * w)] for s in (1, -1)); F = np.zeros((6, 4), complex); B = F.copy()
            for r, (i, j) in enumerate((i, j) for i in range(4) for j in range(i + 1, 4)): F[r, j], F[r, i], B[r, j], B[r, i] = f[i], -f[j], b[i], -b[j]
            return B.T @ F
        def beat(k):
            lo, hi = 0.0, 6.0
            for _ in range(60):
                mid = (lo + hi) / 2; lo, hi = (mid, hi) if np.trace(K(k, mid)).real > 0 else (lo, mid)
            return (lo + hi) / 2
        x = np.array([1, 2, 4, 8]) * h**2; lags, ways = [], set()
        for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1)):
            u = np.array(d) / np.linalg.norm(d); w = [beat(np.sqrt(q) * u) for q in x]; p = np.polyfit(x, np.array(w)**2 / x, 3); lags.append(float(-p[2] / p[3]))
            s = np.linalg.svd(K(np.sqrt(x[1]) * u, w[1]), compute_uv=False); ways.add(int(np.sum(s < 1e-6 * s[0])) - 1)                                    # one of the patterns that cost nothing only renames the phase
        k = 2 * pi * (np.arange(m) + 0.5) / m; a, b, c = np.meshgrid(k, k, k, indexing='ij'); s = np.sqrt(np.sin(a / 2)**2 + np.sin(b / 2)**2 + np.sin(c / 2)**2)
        heavy = lambda q, M: 2 * np.arcsinh(np.sqrt(M * M / 4 + np.sin(q / 2)**2)); short = [((heavy(1e-3, M)**2 - heavy(0, M)**2) / 1e-6 - 1) / M**2 for M in (0.1, 0.05)]
        _stepped = dict(waves=ways.pop() if len(ways) == 1 else -1, lag=lags, noise=float(np.mean(2 * np.arcsinh(s))), short=[float(q) for q in short])
    return _stepped
def crab(lag, hop='any'):
    """The widest parts, in m, that let the Crab's electrons by (test 11 of the plan, worked out again, and once more by a reader who hadn't seen ours, in the check of version 7). lag: light's short waves fall behind by lag x (k x width)^2 in what beats squared do.
    An electron of 2.3e15 eV that outruns its own hard light sheds it within half a meter, so it may outrun it by no more than its weight allows: energy and push both kept, best share of light 2/3. That electron isn't read: it's worked out from light of
    1.12 +- 0.09e15 eV (arXiv 2111.06545) by the textbook's glow. hop 'textbook': the electron falls behind as the textbook says. 'any': any hop that lags at most twice as far. That factor is a pick of test 11, further behind its own light gets too soft for what's read.
    An electron that lags exactly as light does sheds nothing at any width. 'plain': the electron steps from part to part and nothing else. It lags four times as far as light and never outruns it, and what limits it is its glow"""
    unit = 0.51099895e6*1.973269804e-7/2.3e15**2
    return unit*sqrt({'any': 27/2, 'textbook': 27/4, 'plain': 1/12}[hop]/lag)
def noise(net, m=6):
    """light's own noise for each part, in units of hbar c / width"""
    ks = (np.arange(m) + 0.5) / m * 2 * pi / _cell(net)[:, None]
    tot = 0
    for a in ks[0]:
        for b in ks[1]:
            for c in ks[2]: tot += modes(net, np.array([a, b, c])).sum()
    return tot / m**3 / 2 / net.n * (net.volume / net.n)**(1/3)
def counts(net):
    w = 2 * len(net.tail) / net.n; s = 3 * len(net.loops) / net.n
    seams = len(net.loops) / net.n; corners = seams - (len(net.tail) / net.n) + 1
    return dict(walls=w, seams=seams, corners=corners)
