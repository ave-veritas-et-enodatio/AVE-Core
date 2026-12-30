"""The hat and the spectre on a floor: big patches grown by their published rules, then checked and read.

The growing rules follow the published drawing programs of the authors (H, T, P, F clusters for the hat, nine labels for the
spectre); they are written down here from memory, so the checks matter: no two tiles overlap, no hole inside, the growth
number and the share of mirrored tiles against the exact values from the counting tables.
Then: in which directions do neighbors lie (which floors show which directions), and what stays put when the shape's
own dial a:b is turned.
"""
import numpy as np, json, sys, math
from math import pi, cos, sin, sqrt
R3 = sqrt(3) / 2; phi = (1 + sqrt(5)) / 2
def mul(A, B): return np.array([[A[0,0]*B[0,0]+A[0,1]*B[1,0], A[0,0]*B[0,1]+A[0,1]*B[1,1], A[0,0]*B[0,2]+A[0,1]*B[1,2]+A[0,2]], [A[1,0]*B[0,0]+A[1,1]*B[1,0], A[1,0]*B[0,1]+A[1,1]*B[1,1], A[1,0]*B[0,2]+A[1,1]*B[1,2]+A[1,2]]])
def T6(a, b, c, d, e, f): return np.array([[a, b, c], [d, e, f]], float)
I = T6(1, 0, 0, 0, 1, 0)
def trot(a): return T6(cos(a), -sin(a), 0, sin(a), cos(a), 0)
def ttr(x, y): return T6(1, 0, x, 0, 1, y)
def ap(M, p): p = np.asarray(p, float); return M[:, :2] @ p + M[:, 2]
def inv(M): A = np.linalg.inv(M[:, :2]); return np.column_stack([A, -A @ M[:, 2]])
def match_seg(p, q): return T6(q[0]-p[0], p[1]-q[1], p[0], q[1]-p[1], q[0]-p[0], p[1])
def match_two(p1, q1, p2, q2): return mul(match_seg(p2, q2), inv(match_seg(p1, q1)))
def hexpt(x, y): return np.array([x + 0.5 * y, R3 * y])
HAT = np.array([hexpt(*p) for p in [(0,0),(-1,-1),(0,-2),(2,-2),(2,-1),(4,-2),(5,-1),(4,0),(3,0),(2,2),(0,3),(0,2),(-1,2)]])

class Meta:
    def __init__(s, outline, width): s.outline = [np.array(p, float) for p in outline]; s.kids = []; s.width = width
    def add(s, geom, M): s.kids.append((geom, M))
    def ev(s, n, i): g, M = s.kids[n]; return ap(M, g.outline[i % len(g.outline)])
    def tiles(s, M=I):
        for g, K in s.kids: yield from g.tiles(mul(M, K))
class Leaf:
    def __init__(s, name): s.name = name
    def tiles(s, M=I): yield s.name, M

def hat_start():
    a = Leaf('hat'); m = Leaf('mirror')
    H = Meta([(0,0),(4,0),(4.5,R3),(2.5,5*R3),(1.5,5*R3),(-.5,R3)], 2); O = H.outline
    H.add(a, match_two(HAT[5], HAT[7], O[5], O[0])); H.add(a, match_two(HAT[9], HAT[11], O[1], O[2])); H.add(a, match_two(HAT[5], HAT[7], O[3], O[4]))
    H.add(m, mul(ttr(2.5, R3), mul(T6(-.5, -R3, 0, R3, -.5, 0), T6(.5, 0, 0, 0, -.5, 0))))
    T = Meta([(0,0),(3,0),(1.5,3*R3)], 2); T.add(a, T6(.5, 0, .5, 0, .5, R3))
    P = Meta([(0,0),(4,0),(3,2*R3),(-1,2*R3)], 2); F = Meta([(0,0),(3,0),(3.5,R3),(3,2*R3),(-1,2*R3)], 2)
    for X in (P, F): X.add(a, T6(.5, 0, 1.5, 0, .5, R3)); X.add(a, mul(ttr(0, 2*R3), mul(T6(.5, R3, 0, -R3, .5, 0), T6(.5, 0, 0, 0, .5, 0))))
    return dict(H=H, T=T, P=P, F=F)
RULES = [['H'],[0,0,'P',2],[1,0,'H',2],[2,0,'P',2],[3,0,'H',2],[4,4,'P',2],[0,4,'F',3],[2,4,'F',3],[4,1,3,2,'F',0],[8,3,'H',0],[9,2,'P',0],[10,2,'H',0],[11,4,'P',2],[12,0,'H',2],
         [13,0,'F',3],[14,2,'F',1],[15,3,'H',4],[8,2,'F',1],[17,3,'H',0],[18,2,'P',0],[19,2,'H',2],[20,4,'F',3],[20,0,'P',2],[22,0,'H',2],[23,4,'F',3],[23,0,'F',3],[16,0,'P',2],[9,4,0,2,'T',2],[4,0,'F',3]]
def patch(sh):
    r = Meta([], sh['H'].width)
    for u in RULES:
        if len(u) == 1: r.add(sh[u[0]], I)
        elif len(u) == 4:
            g, M = r.kids[u[0]]; o = g.outline; p = ap(M, o[(u[1] + 1) % len(o)]); q = ap(M, o[u[1]]); n = sh[u[2]]; no = n.outline
            r.add(n, match_two(no[u[3]], no[(u[3] + 1) % len(no)], p, q))
        else:
            g, M = r.kids[u[0]]; g2, M2 = r.kids[u[2]]; p = ap(M2, g2.outline[u[3]]); q = ap(M, g.outline[u[1]]); n = sh[u[4]]; no = n.outline
            r.add(n, match_two(no[u[5]], no[(u[5] + 1) % len(no)], p, q))
    return r
def intersect(p1, q1, p2, q2):
    d = (q2[1]-p2[1])*(q1[0]-p1[0]) - (q2[0]-p2[0])*(q1[1]-p1[1]); u = ((q2[0]-p2[0])*(p1[1]-p2[1]) - (q2[1]-p2[1])*(p1[0]-p2[0])) / d; return p1 + u * (q1 - p1)
def metas(pt):
    b1, b2 = pt.ev(8, 2), pt.ev(21, 2); rot = mul(ttr(*b1), mul(trot(-2*pi/3), ttr(*-b1))); rb = ap(rot, b2); p72, p252 = pt.ev(7, 2), pt.ev(25, 2)
    llc = intersect(b1, rb, pt.ev(6, 2), p72); w = pt.ev(6, 2) - llc
    H = [llc, b1]; w = ap(trot(-pi/3), w); H.append(H[1] + w); H.append(pt.ev(14, 2)); w = ap(trot(-pi/3), w); H.append(H[3] - w); H.append(pt.ev(6, 2))
    def make(o, ks):
        o = [np.array(p) for p in o]; m = Meta(o, pt.width * 2)
        for k in ks: g, M = pt.kids[k]; m.add(g, M)
        c = sum(m.outline) / len(m.outline); m.outline = [p - c for p in m.outline]; m.kids = [(g, mul(ttr(*-c), M)) for g, M in m.kids]; return m
    nH = make(H, [0, 9, 16, 27, 26, 6, 1, 8, 10, 15]); nP = make([p72, p72 + (b1 - llc), b1, llc], [7, 2, 3, 4, 28]); nF = make([b2, pt.ev(24, 2), pt.ev(25, 0), p252, p252 + (llc - b1)], [21, 20, 22, 23, 24, 25])
    A = H[2]; B = H[1] + (H[4] - H[5]); C = ap(mul(ttr(*B), mul(trot(-pi/3), ttr(*-B))), A); nT = make([B, C, A], [11]); return dict(H=nH, T=nT, P=nP, F=nF)

S = [(0,0),(1,0),(1.5,-R3),(1.5+R3,.5-R3),(1.5+R3,1.5-R3),(2.5+R3,1.5-R3),(3+R3,1.5),(3,2),(3-R3,1.5),(2.5-R3,1.5+R3),(1.5-R3,1.5+R3),(.5-R3,1.5+R3),(-R3,1.5),(0,1)]
SPEC = np.array(S); LAB = ['Delta','Theta','Lambda','Xi','Pi','Sigma','Phi','Psi']
SUP = dict(Gamma=['Pi','Delta',None,'Theta','Sigma','Xi','Phi','Gamma'], Delta=['Xi','Delta','Xi','Phi','Sigma','Pi','Phi','Gamma'], Theta=['Psi','Delta','Pi','Phi','Sigma','Pi','Phi','Gamma'], Lambda=['Psi','Delta','Xi','Phi','Sigma','Pi','Phi','Gamma'],
           Xi=['Psi','Delta','Pi','Phi','Sigma','Psi','Phi','Gamma'], Pi=['Psi','Delta','Xi','Phi','Sigma','Psi','Phi','Gamma'], Sigma=['Xi','Delta','Xi','Phi','Sigma','Pi','Lambda','Gamma'], Phi=['Psi','Delta','Psi','Phi','Sigma','Pi','Phi','Gamma'], Psi=['Psi','Delta','Psi','Phi','Sigma','Psi','Phi','Gamma'])
def spectre(m, start='Delta'):
    quad = [SPEC[3], SPEC[5], SPEC[7], SPEC[11]]; sysm = {}
    leaf = Leaf('spectre')
    for l in LAB: x = Meta(quad, 1); x.add(leaf, I); sysm[l] = x
    g = Meta(quad, 1); g.add(leaf, I); g.add(leaf, mul(ttr(*SPEC[8]), trot(pi/6))); sysm['Gamma'] = g
    for _ in range(m):
        quad = sysm['Delta'].outline; Ts = [I]; tot = 0; rot = I; tq = list(quad)
        for ang, fr, to in [(60,3,1),(0,2,0),(60,3,1),(60,3,1),(0,2,0),(60,3,1),(-120,3,3)]:
            tot += ang
            if ang: rot = trot(math.radians(tot)); tq = [ap(rot, p) for p in quad]
            d = ap(Ts[-1], quad[fr]) - tq[to]; Ts.append(mul(ttr(*d), rot))
        Rf = T6(-1, 0, 0, 0, 1, 0); Ts = [mul(Rf, x) for x in Ts]; sq = [ap(Ts[6], quad[2]), ap(Ts[5], quad[1]), ap(Ts[3], quad[2]), ap(Ts[0], quad[1])]; new = {}
        for l, subs in SUP.items():
            x = Meta(sq, 1)
            for i, sbs in enumerate(subs):
                if sbs: x.add(sysm[sbs], Ts[i])
            new[l] = x
        sysm = new
    return list(sysm[start].tiles())

def polys(tiles, base): return [(n, M, (base @ M[:, :2].T + M[:, 2])) for n, M in tiles]
def check(P, what):
    from shapely.geometry import Polygon; from shapely.ops import unary_union; from shapely.strtree import STRtree
    G = [Polygon(p) for _, _, p in P]; area = sum(g.area for g in G); U = unary_union([g.buffer(1e-7, join_style=2) for g in G]); holes = 0
    parts = [U] if U.geom_type == 'Polygon' else list(U.geoms); holes = sum(Polygon(h).area for q in parts for h in q.interiors); filled = sum(q.area for q in parts)
    print(f'{what}: {len(P)} tiles, sum of areas {area:.6f}, area covered {filled:.6f} (overlap {area - filled:+.1e}), holes inside {holes:.1e}, pieces {len(parts)}'); return G
def neighbors(P, G):
    """which tiles share a side, and the direction from middle to middle, weighted by the length shared"""
    from shapely.strtree import STRtree
    t = STRtree(G); B = [g.boundary for g in G]; c = np.array([np.array(g.centroid.coords[0]) for g in G]); out = []; deg = np.zeros(len(G), int); lens = np.zeros(len(G))
    ii, jj = t.query([g.buffer(1e-6) for g in G], predicate='intersects')
    for i, j in zip(ii, jj):
        if i >= j: continue
        l = G[i].buffer(1e-6, join_style=2).intersection(B[j]).length
        if l > 0.05: d = c[j] - c[i]; out.append((i, j, math.atan2(d[1], d[0]), l, np.hypot(*d))); deg[i] += 1; deg[j] += 1; lens[i] += l; lens[j] += l
    inner = np.abs(lens - np.array([b.length for b in B])) < 0.02; return out, deg, inner

if __name__ == '__main__':
    res = {}
    # counting tables: what one cluster turns into
    K = ['H', 'T', 'P', 'F']; sh = hat_start(); 
    def count(sh0):
        nm = {id(sh0[k]): k for k in K}; ms = metas(patch(sh0)); M = np.zeros((4, 4), int)
        for c, k in enumerate(K):
            for g, _ in ms[k].kids: M[K.index(nm[id(g)]), c] += 1
        return M, ms
    M, _ = count(sh); w, V = np.linalg.eig(M.astype(float)); o = np.argmax(w.real); v = np.abs(V[:, o].real); hats = v @ [4, 1, 2, 2]; mir = v @ [1, 0, 0, 0]
    print('hat: clusters turn into\n', M, '\ngrowth numbers', np.sort(w.real)[::-1].round(6), ' phi^4 =', phi**4); print('mirrored share', mir / hats, ' 1/(1+phi^4) =', 1 / (1 + phi**4), ' net hand', 1 - 2 * mir / hats, ' sqrt5/3 =', sqrt(5) / 3)
    res.update(hat_growth=float(w.real.max()), hat_mirror=float(mir / hats))
    Ms = np.array([[1, 1], [6, 7]]); print('spectre: growth numbers', np.linalg.eigvals(Ms), ' 4+sqrt15 =', 4 + sqrt(15), ' length', sqrt(4 + sqrt(15)))
    lev = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    for _ in range(lev): sh = metas(patch(sh))
    Ph = polys(sh['H'].tiles(), HAT); G = check(Ph, 'hat patch'); n = sum(x[0] == 'mirror' for x in Ph); print('  mirrored in the patch', n / len(Ph))
    Ps = polys(spectre(lev + 0), SPEC); Gs = check(Ps, 'spectre patch')
    for nm, P_, G_ in (('hat', Ph, G), ('spectre', Ps, Gs)):
        nb, deg, inner = neighbors(P_, G_); keep = [(a, l) for i, j, a, l, d in nb if inner[i] or inner[j]]; a = np.array([x[0] for x in keep]); l = np.array([x[1] for x in keep])
        f = {q: float(abs(np.sum(l * np.exp(1j * q * a)) / l.sum())) for q in (2, 4, 6, 8, 10, 12, 18, 24)}; dg = np.bincount(deg[inner]); print(nm, 'inner tiles', int(inner.sum()), 'neighbors sharing a side', {i: int(c) for i, c in enumerate(dg) if c}, 'mean', round(float(deg[inner].mean()), 4)); print('   direction fingerprint (0 = even, 1 = all on that star):', {k: round(v, 4) for k, v in f.items()}); res[nm] = f
        turn = [round(math.degrees(math.atan2(M_[1, 0], M_[0, 0])) % 360) % 360 for q, M_, _ in P_]; import collections; print('   turns of the tile:', dict(sorted(collections.Counter(turn).items())))
    json.dump(res, open('/tmp/work/out/hat.json', 'w'), indent=1)
