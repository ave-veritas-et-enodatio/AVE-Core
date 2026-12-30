"""The bench: put a net of parts on it, and read what light does there.

A net is parts, links between them (a wall or an edge, each with a capacitor) and loops of links
(a seam or a square, each with a coil). Nothing else. Light is the voltage along the links.
  build:   cubes(), foam() (parts at random places, walls stand square to the line between two middles), kelvin()
  read:    light() (how many waves, how fast, alike in all directions?), push() (how a charge's push falls),
           noise() (light's own noise for each part), counts() (what the drawing fixes)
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
def _cell(net):
    """the box's edge vectors, so that phases can be given in real lengths"""
    if net.name == 'cubes': return np.diag(net.vec)
    return np.full(3, net.volume**(1/3))
def modes(net, k):
    """beats squared at wave vector k (real lengths)"""
    K = curl(net, k * _cell(net)); w = 1 / np.sqrt(net.C)
    A = (w[:, None] * (K.conj().T @ ((1/net.L)[:, None] * K))) * w[None]
    return np.sqrt(np.abs(np.linalg.eigvalsh(A)))
def light(net, kk=1e-2, directions=7, seed=3):
    """How many waves run at long lengths, how fast, and how alike in all directions.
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
    return dict(idle=float(idle), waves=int(2 + (min(third) < 5 * first.mean())), pace=float(first.mean()), spread=float((first.max() - first.min()) / first.mean()))
def _coil(net):
    """inductance for each meter: a steady magnet along x, how much energy it holds"""
    if net.name == 'cubes': return float(net.L[0] * net.vec[2, 2] / (net.vec[0, 0] * net.vec[1, 1]))
    return net.coil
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
HOME = {'cubes': 0.2527310, 'kelvin': 0.2842979}      # exact values of that voltage, from the thread that reviewed the sphere packing proofs (/mnt/project-files/sphere-packing/scripts/netnumbers.py, counter_case.py)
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
    ok = (r > near * room) & (r < far * room); p = np.polyfit(np.log(r[ok]), np.log(v[ok]), 1); home = float(v[int(np.argmin(r))] * eps * room)      # the voltage on the part that holds the charge, a pure number of the net
    return dict(power=float(-p[0]) + 1, strength=float(np.mean(v[ok] * r[ok]) * 4 * pi * eps), places=int(ok.sum()), home=home)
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
