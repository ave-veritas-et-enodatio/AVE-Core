# Question 157r, do swaps and new voxels ask for Grant's flip rule: the simple numbers worked again, my own way, no shared code.
# (1) signs by words of an algebra, (2) what one place with a trace weighs on an electron, on the net with four ports, (3) the half minute,
# (4) the flicker's level at a new voxel and at a swap, on foams of my own, with seams that keep their strength and with seams that act as short wires.
# Not worked here: how long a swap takes, light at a swap, the voxels' drift, the overlap of filled seas, boxes of 16 corners.
# Usage: python3 -I swap_numbers.py ../matched-handoff      (that folder has the foam, handoff_numbers.py)
import itertools, math, sys, time
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
t0 = time.time(); J = 1769.0; ME = 8.1871e-14                                          # a pair at voxels 3.5e-29 m apart (taken over), an electron's weight, both in joules
def clock(): return f"[{time.time()-t0:.0f} s]"

# ------------------------------------------------------------------ (1) signs. A word is a product of parts; each part squares to a sign, two parts trade with a sign
class Algebra:
    def __init__(self, sq, trade): self.sq, self.trade = sq, trade
    def mul(self, *words):
        s, w = 1, []
        for sg, u in words:
            s *= sg
            for x in u:
                i = len(w)
                while i and w[i-1] > x: s *= self.trade(w[i-1], x); i -= 1
                if i and w[i-1] == x: s *= self.sq(x); del w[i-1]
                else: w.insert(i, x)
        return s, tuple(w)
def make(zeta, eta, both, alike):
    """zeta: a seam passed twice; eta: a corner passed twice; both: two unlike ends that sit at one corner trade; alike: the second end's step has the first one's sign"""
    sq = lambda x: zeta if x[0] == "seam" else 1
    def trade(x, y):
        if x[0] == "seam" or y[0] == "seam" or x[1] != y[1]: return 1                  # different places know nothing of each other
        if x[0] == y[0] == "port": return eta
        if x[0] == y[0] == "end": return both
        return 1                                                                       # a port against an end: drops out, since each half step has one of each
    A = Algebra(sq, trade)
    def inv(w): 
        s, u = 1, w[1]
        r = (w[0], tuple(reversed(u)))
        for x in u: s *= sq(x)
        return s * r[0], r[1]
    def half(v, e, X): return A.mul((1, (("port", v, e),)), (1, (("end", v, X),)))      # an end X at corner v, on seam e
    def step(a, b, e, X):                                                              # X goes from corner a to corner b along seam e
        k = 1 if X == "A" else alike
        return A.mul((k, ()), (1, (("seam", 0, e),)), half(b, e, X), inv(half(a, e, X)))
    return A, inv, step
def place(kind):
    """old and new place as lists of seams (name, corner, corner); outer seams run to corners u0, u1, ..."""
    if kind == "voxel":
        old = [(f"o{i}", f"u{i}", "c") for i in range(4)]
        new = [(f"o{i}", f"u{i}", f"n{i}") for i in range(4)] + [(f"i{a}{b}", f"n{a}", f"n{b}") for a, b in itertools.combinations(range(4), 2)]
    else:                                                                              # swap: corners p, q with three outer seams each and one between them; then three corners, each with one of p's and one of q's
        old = [(f"o{i}", f"u{i}", "p" if i < 3 else "q") for i in range(6)] + [("mid", "p", "q")]
        new = [(f"o{i}", f"u{i}", f"n{i%3}") for i in range(6)] + [(f"i{a}{b}", f"n{a}", f"n{b}") for a, b in itertools.combinations(range(3), 2)]
    return old, new
def ways(seams, a, b):
    adj = {}
    for e, v, w in seams: adj.setdefault(v, []).append((e, w)); adj.setdefault(w, []).append((e, v))
    out = []
    def go(v, path, seen):
        if v == b: out.append(path); return
        for e, w in adj[v]:
            if w not in seen and (w == b or not w.startswith("u")): go(w, path + [(v, w, e)], seen | {w})
    go(a, [], {a}); return sorted(out, key=len)
for kind in ("swap", "voxel"):
    old, new = place(kind); m = sum(1 for x in old if x[1].startswith("u")); d = [0, 0, 0]
    for i, j in itertools.combinations(range(m), 2):
        d[1 + np.sign(len(ways(new, f"u{i}", f"u{j}")[0]) - len(ways(old, f"u{i}", f"u{j}")[0]))] += 1
    print(f"{kind}: {sum(d)} ways through, {d[2]} get a seam and a corner more, {d[0]} one less, {d[1]} stay")
def passes(kind, zeta, eta, both=None, alike=1, two=False):
    """does every closed round count after the change what it counted before? inner rings may be given any fixed sign, if they square to plus"""
    old, new = place(kind); A, inv, step = make(zeta, eta, both if both else eta, alike); m = sum(1 for x in old if x[1].startswith("u"))
    def walk(path, X): return A.mul(*[step(v, w, e, X) for v, w, e in reversed(path)])
    # inner rings: must be plain numbers in their effect (trade with every way) and square to plus
    corners = sorted({v for e, v, w in new if v.startswith("n")} | {w for e, v, w in new if w.startswith("n")})
    seam = {frozenset((v, w)): e for e, v, w in new}
    for tri in itertools.combinations(corners, 3):
        r = [(tri[k], tri[(k+1) % 3], seam[frozenset((tri[k], tri[(k+1) % 3]))]) for k in range(3)]
        R = walk(r, "A")
        if A.mul(R, R) != (1, ()): return False
        for X in ("A", "B") if two else ("A",):
            RX = walk(r, X)
            if A.mul(RX, inv(R)) != (1, ()): return False                              # both ends find the ring free
    P = {}
    for i, j in itertools.permutations(range(m), 2):
        for X in ("A", "B") if two else ("A",): P[i, j, X] = (walk(ways(old, f"u{i}", f"u{j}")[0], X), walk(ways(new, f"u{i}", f"u{j}")[0], X))
    for a, b in itertools.product(P, repeat=2):                                        # twice the same way, and two ways in either order, for one end after the other
        for q in (0, 1):
            x, y = P[a][q], P[b][q]; f, g = A.mul(x, y), A.mul(y, x); s = f[0] * g[0] if f[1] == g[1] else 0
            sq = A.mul(x, x); t = sq[0] if sq[1] == () else 0
            if q == 0: keep = (s, t)
            elif keep != (s, t): return False
    if two:                                                                            # both in the place at once: A comes in by i, B by j, in either order
        for i, j in itertools.permutations(range(m), 2):
            r = []
            for S in (old, new):
                into = {}
                for e, v, w in S:
                    if v.startswith("u"): into[v] = (v, w, e)
                x, y = step(*into[f"u{i}"], "A"), step(*into[f"u{j}"], "B"); f, g = A.mul(x, y), A.mul(y, x); r.append(f[0] * g[0])
            if r[0] != r[1]: return False
        for i in range(m):                                                             # B's step against A's: a way over three seams must not show it
            for j in range(m):
                if i != j:
                    r = [A.mul(P[i, j, "B"][q], inv(P[i, j, "A"][q])) for q in (0, 1)]
                    if r[0][0] != r[1][0]: return False
    return True
for kind in ("swap", "voxel"):
    print(f"{kind}, one end: " + "; ".join(f"seam {z:+d} corner {e:+d} -> {'goes by without a trace' if passes(kind, z, e) else 'leaves a trace'}" for z in (-1, 1) for e in (-1, 1)))
    good = [(e, b, a) for e in (-1, 1) for b in (-1, 1) for a in (-1, 1) if passes(kind, -1, e, b, a, two=True)]
    print(f"{kind}, two unlike ends at once, seams count minus: of 8 rules (two corners, one corner, second end's step) these leave no trace: {good}")

# ------------------------------------------------------------------ (2) what a trace weighs: one electron on the net with four ports, boxes that repeat
def four_ports(n):
    base = np.array([[0, 0, 0], [0, .5, .5], [.5, 0, .5], [.5, .5, 0]]); D = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 4
    A = np.array([b + c for c in itertools.product(range(n), repeat=3) for b in base]); key = {tuple(np.round(4 * x).astype(int) % (4 * n)): i for i, x in enumerate(A)}
    B = {tuple(np.round(4 * (x + D[0])).astype(int) % (4 * n)): i + len(A) for i, x in enumerate(A)}
    return 2 * len(A), [(i, B[tuple(np.round(4 * (x + d)).astype(int) % (4 * n))], d / np.linalg.norm(d)) for i, x in enumerate(A) for d in D]
def rest(N, bonds, room, extra=None):
    """lowest level times the box's room over a corner's room: bonds (a, b, step, turn)"""
    r, c, v = [], [], []; D = np.zeros(N)
    for a, b, t, th in bonds:
        D[a] += t * math.sqrt(room[b] / room[a]); D[b] += t * math.sqrt(room[a] / room[b])
        r += [b, a]; c += [a, b]; v += [-t * np.exp(1j * th), -t * np.exp(-1j * th)]
    if extra is not None: D += extra
    H = sp.csc_matrix((v, (r, c)), (N, N)) + sp.diags(D).tocsc(); x = np.sqrt(room).astype(complex)
    H1 = H + sp.identity(N) * 1e-7
    from scipy.sparse.linalg import splu
    lu = splu(H1.tocsc())
    for _ in range(12): x = lu.solve(x); x /= np.linalg.norm(x)
    return (x.conj() @ (H @ x)).real * N
def newvoxel(n, turns, k=1.0, shut=False):
    N, seams = four_ports(n); room = np.ones(N + 3); T = .75
    # corner 0 becomes four, each with a quarter of its room; outer triangles stay, inner ones are 1/sqrt(6) of them
    four = [0, N, N + 1, N + 2]; room[four] = .25; out = 0; bonds = []
    for a, b, d in seams:
        if a == 0: a = four[out]; out += 1
        bonds.append((a, b, T / math.sqrt(room[a] * room[b]), 0.0))
    for (i, j), th in zip(itertools.combinations(range(4), 2), turns): bonds.append((four[i], four[j], k * T / math.sqrt(6) / .25, th))
    return N + 3, bonds, room
q = math.pi / 2
# A wall that ran through the old corner now has one corner more. If ends share, its two ways round then count a quarter of a cycle, left or right. So has each inner ring.
# All walls outside were plain. So each of the six ways from an outer seam to another gets plus or minus a quarter: 64 ways to do it
ways64 = list(itertools.product((q, -q), repeat=6))
def rings(t): a, b, c, d, e, f = t; return [(a + d - b), (a + e - c), (b + f - c), (d + f - e)]
assert all(abs(abs((r + math.pi) % (2 * math.pi) - math.pi) - q) < 1e-9 for t in ways64 for r in rings(t))
free = [rest(*newvoxel(n, [0] * 6)) for n in (3, 4)]
print(f"flip rule, all rings plain: the place weighs {max(abs(np.array(free))):.0e} pairs over the number of corners")
def limit(f, ns=(3, 4, 5, 6, 8)):
    y = np.array([f(n) for n in ns]); return np.polyfit([1 / n for n in ns], y, 2)[-1]
small = {}
for t in ways64: small.setdefault(round(rest(*newvoxel(3, t)), 6), t)                  # ways that are each other's mirror image or turn weigh the same
res = {k: limit(lambda n: rest(*newvoxel(n, t))) for k, t in small.items()}
print(f"a trace at one new voxel: {len(res)} different weights among 64 ways: " + ", ".join(f"{x:.3f}" for x in sorted(res.values())) + f" pairs over the number of corners  {clock()}")
t = small[max(res, key=res.get)]
big = limit(lambda n: rest(*newvoxel(n, t, k=1e5)))
WATSON = 1.79288                                                                       # visits of a walk on this net to its start (from memory; the number beside it is worked here)
print(f"the same with very strong new seams: {big:.3f}; a corner that is shut for good, by hand 4 x 0.75/{WATSON} = {3/WATSON:.4f}")
DIR = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3); PAIR = (1, 2, 0)   # a new corner's two outer seams lie beside each other, not straight across
def swapplace(n, th, ph, k=1.0):
    N, seams = four_ports(n); a0, b0, _ = seams[0]; T = .75; room = np.ones(N + 1)     # corners a0, b0 and one more; all seams alike
    three = [a0, b0, N]; bonds = []
    for a, b, d in seams[1:]:
        turn = 0.0; key = int(np.argmax(DIR @ d)) - 1
        if a == a0: a = three[key]
        if b == b0: c = PAIR.index(key); b = three[c]; turn = ph[c]                    # a way that passed both corners passes one now: a quarter again
        bonds.append((a, b, T, turn))
    bonds += [(three[0], three[1], k * T, th[0]), (three[1], three[2], k * T, th[1]), (three[2], three[0], k * T, th[2])]
    return N + 1, bonds, room
sw = {}
for z in itertools.product((q, -q), repeat=6): sw.setdefault(round(rest(*swapplace(4, z[:3], z[3:])), 6), z)
sres = sorted(limit(lambda n: rest(*swapplace(n, z[:3], z[3:]))) for z in sw.values())
print(f"a trace at one swap, all seams alike: {len(sres)} different weights among 64 ways, {sres[0]:.3f} to {sres[-1]:.3f} pairs over the number of corners; without a trace {abs(rest(*swapplace(3, [0]*3, [0]*3))):.0e}  {clock()}")

# ------------------------------------------------------------------ (3) the half minute
H0 = 70 / 3.0857e19; grow = 3 * H0
for per in (6.0, 6.77):
    lo, hi = 1 / (grow / per * min(res.values()) * J / ME), 1 / (grow / per * big * J / ME)
    print(f"{per} corners a voxel, voxels come in at {grow:.2e} of all a second ({1/grow/3.156e16:.1f} billion years for each): an electron's own weight again in {hi:.0f} to {lo:.0f} s; {grow/per:.1e} of all corners a second")
print(f"one pair is {J/ME:.2e} electron weights; clocks: {8+36}e-18 a year at the most, a trace {3.156e7/lo:.1e} a year")

# ------------------------------------------------------------------ (4) the flicker's level. Seams (a, b, triangle, normal from a to b, length), rooms of the corners; voxel's room 1 on the mean
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]); s0 = np.eye(2); sx, sz = SIG[0], SIG[2]
UNIT = .5 * 6 * 2 ** (2 / 3) * math.sqrt(2) / 4                                        # a pair: the pull in Kelvin's even foam
def level(room, seams, wire=None, sign=None):
    """gain of one kind's flicker in pairs (positive: lower). wire: these seams have a step without limit; sign: seams of the wrong sign"""
    N = len(room); H = np.zeros((4 * N, 4 * N), complex); D = np.zeros(N)
    for k, (a, b, w, n) in enumerate(seams):
        g = .5 * w / math.sqrt(room[a] * room[b]) / UNIT; t = .75 * g
        if wire and k in wire: t = wire[k]
        s = -1 if sign and k in sign else 1
        D[a] += t * math.sqrt(room[b] / room[a]); D[b] += t * math.sqrt(room[a] / room[b])
        X = s * (-t * np.kron(sz, s0) + 1j * g * np.kron(sx, np.einsum("c,cst->st", n, SIG)))
        H[4*b:4*b+4, 4*a:4*a+4] += X; H[4*a:4*a+4, 4*b:4*b+4] += X.conj().T
    H[np.arange(4 * N), np.arange(4 * N)] += np.repeat(D, 4) * np.tile([1, 1, -1, -1], N)
    return np.abs(np.linalg.eigvalsh(H)).sum() / 2 - 2 * D.sum()
src = open(sys.argv[1] + "/handoff_numbers.py").read().split("def foam(n, rng):")[0]
ns = {}; exec(src, ns); throw = ns["throw"]
from scipy.spatial import Delaunay
def cut(p, L):
    n = len(p); sh = np.array(list(itertools.product((-1, 0, 1), repeat=3))); allp = (p[None] + sh[:, None] * L).reshape(-1, 3); who = np.tile(np.arange(n), 27); im = np.repeat(sh, n, axis=0)
    T = Delaunay(allp); v = allp[T.simplices]; a = v[:, 1:] - v[:, :1]; det = np.linalg.det(a); good = abs(det) > 1e-9; cc = np.full((len(a), 3), 1e9)
    cc[good] = np.linalg.solve(a[good], ((a[good] ** 2).sum(2) / 2)[:, :, None])[:, :, 0] + v[good, 0]; cell = np.floor(cc / L).astype(int); home = np.where((cell == 0).all(1))[0]
    name = lambda t: tuple(sorted((int(who[i]), *(int(q) for q in im[i] - cell[t])) for i in T.simplices[t])); ids = {name(t): i for i, t in enumerate(home)}
    room = abs(det[home]) / 6; seams = []; tet = [v[t] for t in home]; far = []
    for i, t in enumerate(home):
        for f in range(4):
            u = T.neighbors[t][f]; j = ids[name(u)]
            if (i, f) > (j, list(T.neighbors[u]).index(t)): continue
            tri = v[t][np.delete(np.arange(4), f)]; m = np.cross(tri[1] - tri[0], tri[2] - tri[0]); A = np.linalg.norm(m) / 2; m = m / (2 * A)
            if m @ (tri[0] - v[t][f]) < 0: m = -m
            back = list(T.neighbors[u]).index(t); seams.append((i, j, A, m)); far.append((v[t][f], tri, v[u][back], (cc[u] - cc[t]) @ m))
    return room, seams, tet, far, [cc[t] for t in home]
vol = lambda *q: abs(np.linalg.det(np.array(q[1:]) - q[0])) / 6
def tri_of(x, y, z, frm):
    m = np.cross(y - x, z - x); A = np.linalg.norm(m) / 2; m = m / (2 * A); return A, (m if m @ (x - frm) > 0 else -m)
def swap(room, seams, far, k):
    """seam k goes, a wall between the two voxels at its ends opens: two corners become three"""
    a, b, _, _ = seams[k]; P, T3, Q, _ = far[k]; N = len(room); new = [(T3[i], T3[(i + 1) % 3]) for i in range(3)]; at = [a, b, N]
    r = np.append(room, 0.0)
    for c, (x, y) in zip(at, new): r[c] = vol(x, y, P, Q)
    if abs(r[at].sum() - room[a] - room[b]) > 1e-9: return None                        # the way from P to Q must go through the triangle
    S = []; same = lambda u, v: np.allclose(u, v, atol=1e-9)
    for l, (i, j, A, n) in enumerate(seams):
        if l == k: continue
        def where(end, other_side):                                                    # which of the three new corners takes over this outer seam
            f = far[l]; shift = None; tri = f[1]
            for c, (x, y) in zip(at, new):
                for z in (P, Q):
                    for trans in itertools.product((-1, 0, 1), repeat=3):
                        q = np.array([x, y, z]) + np.array(trans) * BOX
                        if abs(np.sort(q.sum(0)) - np.sort(tri.sum(0))).max() < 1e-7 and all(min(np.linalg.norm(u - w) for w in tri) < 1e-7 for u in q): return c, (z is P)
            return None
        w = where(i, j) if (i in (a, b) or j in (a, b)) else None
        if w:
            c, isP = w; owner = a if isP else b
            if i == owner: i = c
            elif j == owner: j = c
            else: raise RuntimeError
        S.append((i, j, A, n))
    for m in range(3):                                                                 # the three new seams: triangles P, Q and one of the three
        x = T3[m]; c1, c2 = at[m], at[(m - 1) % 3]; A, n = tri_of(x, P, Q, T3[(m + 1) % 3]); S.append((c1, c2, A, n))
    return r, S
def voxel_at(room, seams, tet, far, i, mid):
    """corner i becomes four round a new voxel at mid"""
    N = len(room); at = [i, N, N + 1, N + 2]; v = tet[i]; r = np.append(room, np.zeros(3))
    for f in range(4): r[at[f]] = vol(mid, *v[np.delete(np.arange(4), f)])
    if abs(r[at].sum() - room[i]) > 1e-9: return None
    S = []
    for l, (a, b, A, n) in enumerate(seams):
        for end in (0, 1):
            if (a, b)[end] == i:
                P, T3, Q, _ = far[l]; mine = None
                for f in range(4):
                    q = v[np.delete(np.arange(4), f)]
                    for trans in itertools.product((-1, 0, 1), repeat=3):
                        if all(min(np.linalg.norm(u + np.array(trans) * BOX - w) for w in T3) < 1e-7 for u in q): mine = f
                if end == 0: a = at[mine]
                else: b = at[mine]
        S.append((a, b, A, n))
    for f, h in itertools.combinations(range(4), 2):
        rest_ = [x for x in range(4) if x not in (f, h)]; A, n = tri_of(mid, v[rest_[0]], v[rest_[1]], v[h]); S.append((at[f], at[h], A, n))
    return r, S
rng = np.random.default_rng(1571); swaps, wires, vox, voxw, wrong, wrongw, per = [], [], [], [], [], [], []
for b in range(6):
    p, BOX = throw(24, rng, .85); room, seams, tet, far, cc = cut(p, BOX); base = level(room, seams); per.append((base / len(room), base / 24, len(room)))
    order = np.argsort([abs(f[3]) for f in far]); got = 0
    for k in order:
        a, c = seams[k][:2]
        if a == c or sum({a, c} == {x[0], x[1]} for x in seams) > 1: continue
        s = swap(room, seams, far, k)
        if s is None: continue
        r, S = s; swaps.append(level(r, S) - base)
        wires.append([level(r, S, wire={len(S) - 1 - m: x for m in range(3)}) - level(room, seams, wire={k: x}) for x in (3e3, 3e5)])
        wrong.append(level(r, S) - level(r, S, sign={len(S) - 1}))
        got += 1
        if got == 4: break
    got = 0
    for i in rng.permutation(len(room)):
        v = tet[i]; M = np.vstack([v.T, np.ones(4)]); bary = np.linalg.solve(M, np.append(cc[i], 1.0))
        if bary.min() < .08: continue
        r, S = voxel_at(room, seams, tet, far, i, cc[i]); vox.append(level(r, S) - base)
        if got < 2:
            one = [level(r, S, wire={len(S) - 1 - m: x for m in range(6)}) for x in (3e3, 3e5)]; voxw.append([y - base for y in one])
            wrongw += [one[1] - level(r, S, wire={len(S) - 1 - m: 3e5 for m in range(6)}, sign={len(S) - 1 - h}) for h in (0, 3)]
        got += 1
        if got == 7: break
q3 = lambda x: f"{min(x):.2f} to {max(x):.2f}, {np.median(x):.2f} in the middle"
print(f"six foams of my own, 24 voxels, {min(x[2] for x in per)} to {max(x[2] for x in per)} corners: one kind's flicker lies {min(x[0] for x in per):.3f} to {max(x[0] for x in per):.3f} pairs a corner under none, {min(x[1] for x in per):.2f} to {max(x[1] for x in per):.2f} a voxel  {clock()}")
print(f"{len(swaps)} swaps that open a wall, at the shortest seams: lower by {q3(swaps)} pairs = {min(swaps)*J:,.0f} to {max(swaps)*J:,.0f} J, {np.median(swaps)*J:,.0f}")
print(f"  with the seam and the three new ones as short wires: off by {abs(np.array(wires)[:, 0]).max():.0e} pairs at the most for a step of 3,000, {abs(np.array(wires)[:, 1]).max():.0e} for 300,000")
print(f"  one new seam of the wrong sign costs {q3(wrong)} pairs = {min(wrong)*J:,.0f} to {max(wrong)*J:,.0f} J")
print(f"{len(vox)} new voxels at corners: lower by {q3(vox)} pairs = {min(vox)*J:,.0f} to {max(vox)*J:,.0f} J, {np.median(vox)*J:,.0f}")
print(f"  with the six new seams as short wires: off by {abs(np.array(voxw)[:, 0]).max():.0e} and {abs(np.array(voxw)[:, 1]).max():.0e} pairs at the most ({len(voxw)} voxels); one of the six with the wrong sign costs {q3(wrongw)} pairs = {min(wrongw)*J:,.0f} to {max(wrongw)*J:,.0f} J  {clock()}")

# a voxel's share of the flicker, in larger pieces: what new room brings
g = np.array(list(itertools.product(range(3), repeat=3)), float); bcc = np.concatenate([g, g + .5]) * 2 ** (1 / 3) + .01; BOX = 3 * 2 ** (1 / 3)
room, seams, *_ = cut(bcc, BOX); k_ = level(room, seams); print(f"Kelvin's even foam, {len(room)} corners: {k_/len(room):.3f} pairs a corner, {k_/54:.2f} a voxel = {k_/54*J:,.0f} J")
more = []
for b in range(3):
    p, BOX = throw(64, rng, .85); room, seams, *_ = cut(p, BOX); more.append(level(room, seams) / 64)
print(f"three foams as they fell, 64 voxels: {min(more):.2f} to {max(more):.2f} pairs a voxel = {min(more)*J:,.0f} to {max(more)*J:,.0f} J. Light's noise there: 10,523 J a voxel, the other way (worked here before)  {clock()}")
print(f"24 kinds: {24*k_/54*J:,.0f} to {24*max(more)*J:,.0f} J a voxel; new voxel at a corner, in the middle {24*np.median(vox)*J:,.0f} J; swap {24*min(swaps)*J:,.0f} to {24*max(swaps)*J:,.0f} J")
