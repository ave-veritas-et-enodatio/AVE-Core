"""Which nets let the spheres' sizes vary with every contact kept: the fixed tests K1 to K6 and report R1.
Static only: ranks of fixed matrices, one exact geometric map, static linear solves on finite pieces, sums along lines.
Usage: python3 sizes_tests.py <path to derivation-01/d1.py> <out json>
Units: d = 1 (diameter of the equal spheres). A size change is the fraction sigma of a sphere's radius."""
import sys, json, itertools, importlib.util
import numpy as np
from math import sqrt, pi, log
from scipy.spatial import cKDTree

spec = importlib.util.spec_from_file_location("d1", sys.argv[1]); d1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(d1)
NETS = ['fcc', 'bcc', 'sc', 'diamond', 'srs']
TOL = 1e-9
GEN = [(1, 2, 3), (2, 3, 1), (3, 1, 2), (1, -2, 3), (2, -3, 1), (-3, 1, 2), (1, 2, 5), (1, 4, -2), (3, 1, 5), (2, 5, -3), (1, 3, 7), (5, 2, 7)]
SPE = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1), (1, 2, 0), (0, 1, 3)]
DIRS = GEN + SPE
BCC_YES = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 2, 0), (0, 1, 3)]
out = {}
def P(*a): print(*a); sys.stdout.flush()
def unit(v): v = np.array(v, float); return v / np.linalg.norm(v)

def build(name):
    A, B = d1.net(name); und = []
    for s, s2, b in d1.bonds(A, B):
        if s < s2: und.append((s, s2, b))
        elif s == s2 and [c for c in b if abs(c) > 1e-9][0] > 0: und.append((s, s2, b))
    assert 2 * len(und) == len(d1.bonds(A, B))
    return dict(name=name, A=A, B=B, nb=len(B), bonds=und, z=len(d1.bonds(A, B)) // len(B))

def mats(net, k):
    nb = net['nb']; E = len(net['bonds'])
    C = np.zeros((E, 3 * nb), complex); R = np.zeros((E, nb), complex)
    for e, (s, s2, b) in enumerate(net['bonds']):
        n = b / np.linalg.norm(b); ph = np.exp(1j * np.dot(k, b))
        C[e, 3 * s:3 * s + 3] += -n; C[e, 3 * s2:3 * s2 + 3] += n * ph
        R[e, s] += 0.5; R[e, s2] += 0.5 * ph
    return C, R

def nullspace(M):
    u, s, vh = np.linalg.svd(M); smax = s[0] if len(s) and s[0] > 1e-300 else 0.0
    rank = int((s > TOL * smax).sum()) if smax > 0 else 0
    gap = (float(s[rank - 1] / smax) if rank > 0 else None, float(s[rank] / smax) if (rank < len(s) and smax > 0) else 0.0)
    return vh[rank:].conj().T, rank, gap

def counts(net, k):
    """(independent size patterns, independent motions with no size changing, cleanness of the two ranks)"""
    C, R = mats(net, k); nb = net['nb']
    N, rank, gap = nullspace(np.hstack([C, -R])); sp = N[3 * nb:, :]
    sv = np.linalg.svd(sp, compute_uv=False) if sp.size else np.array([])
    nsize = int((sv > 1e-7).sum())
    Nc, rc, gapc = nullspace(C)
    return nsize, Nc.shape[1], dict(least_kept=gap[0], greatest_dropped=gap[1], size_sv=[float(x) for x in sv])

nets = {n: build(n) for n in NETS}
P("contacts a sphere:", {n: nets[n]['z'] for n in NETS}, " spheres a cell:", {n: nets[n]['nb'] for n in NETS})

# ---------------- K1
k0 = np.array([0.31, 0.47, 0.73]); want = dict(fcc=(0, 0), bcc=(0, 0), sc=(1, 0), diamond=(2, 2), srs=(4, 6)); K1 = {}
for n in NETS:
    a, b, g = counts(nets[n], k0); K1[n] = dict(size=a, fixed=b, want=want[n], ok=(a, b) == want[n], rank_gap=g)
    P("K1", n, "size patterns", a, "motions at fixed size", b, "want", want[n], "least kept sv", g['least_kept'], "greatest dropped", g['greatest_dropped'])
out['K1'] = dict(nets=K1, holds=all(v['ok'] for v in K1.values()))

# ---------------- K2
def grid(net):
    Bm = 2 * pi * np.linalg.inv(net['A']).T
    return [(m, np.array(m) / 8.0 @ Bm) for m in itertools.product(range(8), repeat=3) if m != (0, 0, 0)]
fa = [counts(nets['fcc'], k)[0] for m, k in grid(nets['fcc'])]
K2a = dict(points=len(fa), with_size_pattern=int(sum(1 for x in fa if x > 0)), ok=all(x == 0 for x in fa))
sg = [(m, counts(nets['sc'], k)[0]) for m, k in grid(nets['sc'])]
yes = [m for m, x in sg if x == 1]; no = [m for m, x in sg if x == 0]
K2b = dict(points=len(sg), one=len(yes), none=len(no), ok=(len(yes) == 343 and len(no) == 168 and all(all(c != 0 for c in m) for m in yes) and all(any(c == 0 for c in m) for m in no)))
K2c = []; okc = True
for wl in (200.0, 20.0, 5.0):
    for dvec in DIRS:
        x = counts(nets['bcc'], 2 * pi / wl * unit(dvec))[0]; w = 1 if dvec in BCC_YES else 0
        K2c.append(dict(wave_length=wl, direction=list(dvec), found=x, want=w)); okc = okc and (x == w)
P("K2a fcc grid:", K2a); P("K2b sc grid:", K2b); P("K2c bcc:", "all as expected" if okc else [r for r in K2c if r['found'] != r['want']])
out['K2'] = dict(a=K2a, b=K2b, c=K2c, c_ok=okc, holds=bool(K2a['ok'] and K2b['ok'] and okc))
# R1(a): bcc on its grid
a_c = 2 / sqrt(3); bg = [(k, counts(nets['bcc'], k)[0]) for m, k in grid(nets['bcc'])]
def inplane(k): return any(abs((c / (2 * pi / a_c) + 0.5) % 1.0 - 0.5) < 1e-9 for c in k)
R1a = dict(points=len(bg), with_size_pattern=int(sum(1 for k, x in bg if x > 0)), of_those_off_the_cube_planes=int(sum(1 for k, x in bg if x > 0 and not inplane(k))), points_in_a_cube_plane=int(sum(1 for k, x in bg if inplane(k))))
P("R1a bcc grid:", R1a)

# ---------------- K3 two colours
def colour(net, L=4):
    A, B, nb = net['A'], net['B'], net['nb']; Ai = np.linalg.inv(A); adj = {}
    for s, s2, b in net['bonds']:
        c = np.rint((b - B[s2] + B[s]) @ Ai).astype(int)
        for cell in itertools.product(range(L), repeat=3):
            i = (cell, s); j = (tuple((np.array(cell) + c) % L), s2); adj.setdefault(i, []).append(j); adj.setdefault(j, []).append(i)
    start = ((0, 0, 0), 0); col = {start: 0}; todo = [start]; clash = 0
    while todo:
        v = todo.pop()
        for w in adj[v]:
            if w not in col: col[w] = 1 - col[v]; todo.append(w)
            elif col[w] == col[v]: clash += 1
    return col, clash, len(adj)
K3 = {}
for n in NETS:
    net = nets[n]; col, clash, nsph = colour(net); proper = (clash == 0 and len(col) == nsph); rec = dict(two_colours=proper)
    if proper:
        A, B = net['A'], net['B']; pts = []; cl = []
        for cell in itertools.product(range(-3, 4), repeat=3):
            for s in range(net['nb']): pts.append(B[s] + np.array(cell) @ A); cl.append(col[(tuple(np.array(cell) % 4), s)])
        pts = np.array(pts); cl = np.array(cl); rad = np.where(cl == 0, 0.55, 0.45); core = np.where(np.linalg.norm(pts - pts.mean(0), axis=1) < 3.0)[0]
        D = np.linalg.norm(pts[core][:, None, :] - pts[None, :, :], axis=2); S = rad[core][:, None] + rad[None, :]
        touching = np.abs(D - 1.0) < 1e-7; self_ = D < 1e-9
        rec['worst_contact_mismatch'] = float(np.abs(D - S)[touching].max()); rec['unlike_on_every_contact'] = bool((cl[core][:, None] != cl[None, :])[touching].all())
        rest = ~touching & ~self_; rec['least_gap_between_others'] = float((D - S)[rest].min())
        like = rest & (cl[core][:, None] == cl[None, :]); rec['least_distance_like_colours'] = float(D[like].min())
        rec['largest_x'] = rec['least_distance_like_colours'] - 1.0
        rec['ok'] = bool(rec['worst_contact_mismatch'] < 1e-12 and rec['unlike_on_every_contact'] and rec['least_gap_between_others'] > 0)
    K3[n] = rec; P("K3", n, rec)
out['K3'] = dict(nets=K3, holds=bool(all(K3[n]['two_colours'] and K3[n]['ok'] for n in ('sc', 'bcc', 'diamond', 'srs')) and not K3['fcc']['two_colours']))

# ---------------- pieces
def piece(net, rad):
    A, B = net['A'], net['B']; pts = []
    for cell in itertools.product(range(-12, 13), repeat=3):
        for s in range(net['nb']):
            x = B[s] + np.array(cell) @ A
            if np.linalg.norm(x) <= rad + 1e-9: pts.append(x)
    pts = np.array(pts); pr = np.array(sorted(cKDTree(pts).query_pairs(1.0 + 1e-6)))
    dist = np.linalg.norm(pts[pr[:, 0]] - pts[pr[:, 1]], axis=1); assert np.abs(dist - 1).max() < 1e-6
    return pts, pr

# ---------------- K4 inversion
g = np.array([0.36, 0.48, 0.80]); assert abs(np.linalg.norm(g) - 1) < 1e-12
def invert(pts, r, D):
    a = D * g; q = pts - a; den = (q**2).sum(1) - r**2
    return a + D**2 * q / den[:, None], D**2 * r / den
K4 = {}
for n in NETS:
    pts, pr = piece(nets[n], 4.0); N = len(pts); r = np.full(N, 0.5)
    c2, r2 = invert(pts, r, 30.0); dist = np.linalg.norm(c2[pr[:, 0]] - c2[pr[:, 1]], axis=1); ssum = r2[pr[:, 0]] + r2[pr[:, 1]]
    mism = float((np.abs(dist - ssum) / np.minimum(r2[pr[:, 0]], r2[pr[:, 1]])).max())
    Dm = np.linalg.norm(c2[:, None, :] - c2[None, :, :], axis=2) - (r2[:, None] + r2[None, :]); mask = np.ones((N, N), bool); mask[pr[:, 0], pr[:, 1]] = False; mask[pr[:, 1], pr[:, 0]] = False; np.fill_diagonal(mask, False)
    gap = float((Dm[mask] / np.minimum(r2[:, None], r2[None, :])[mask]).min())
    # greatest change of the angle between two contacts of one sphere, seen from its centre
    nbrs = {}
    for i, j in pr: nbrs.setdefault(i, []).append(j); nbrs.setdefault(j, []).append(i)
    dang = 0.0
    for i, js in nbrs.items():
        for a_, b_ in itertools.combinations(js, 2):
            def ang(c, i=i, a_=a_, b_=b_):
                v1 = c[a_] - c[i]; v2 = c[b_] - c[i]; return np.arccos(np.clip(v1 @ v2 / np.linalg.norm(v1) / np.linalg.norm(v2), -1, 1))
            dang = max(dang, abs(ang(c2) - ang(pts)))
    D3 = 3000.0; c3, r3 = invert(pts, r, D3); dev = float(np.abs(r3 / r - 1 - 2 * (pts @ g) / D3).max()); bound = 5 * (4.5 / D3)**2
    K4[n] = dict(spheres=N, contacts=len(pr), worst_contact_mismatch=mism, least_gap_others=gap, largest_over_smallest=float(r2.max() / r2.min()), greatest_angle_change_deg=float(np.degrees(dang)), departure_at_3000=dev, bound=bound,
                 ok=bool(mism < 1e-10 and gap > 0 and r2.max() / r2.min() > 1.4 and dev < bound))
    P("K4", n, K4[n])
out['K4'] = dict(nets=K4, holds=all(v['ok'] for v in K4.values()))

# ---------------- K5 slow waves
r2_ = sqrt(2.0)
def mandel_row(n): return np.array([n[0]**2, n[1]**2, n[2]**2, r2_ * n[1] * n[2], r2_ * n[0] * n[2], r2_ * n[0] * n[1]])
def free_shapes(net):
    nb = net['nb']; E = len(net['bonds']); M = np.zeros((E, 6 + 3 * nb))
    for e, (s, s2, b) in enumerate(net['bonds']):
        n = b / np.linalg.norm(b); M[e, :6] = mandel_row(n); M[e, 6 + 3 * s:9 + 3 * s] += -n; M[e, 6 + 3 * s2:9 + 3 * s2] += n
    N, rank, gap = nullspace(M); blk = N[:6, :].real
    u, s, vh = np.linalg.svd(blk); m = int((s > 1e-7).sum()); return u[:, :m]
def S_of(k):
    S = np.zeros((6, 3))
    S[0, 0] = k[0]; S[1, 1] = k[1]; S[2, 2] = k[2]
    S[3, 1] = k[2] / r2_; S[3, 2] = k[1] / r2_; S[4, 0] = k[2] / r2_; S[4, 2] = k[0] / r2_; S[5, 0] = k[1] / r2_; S[5, 1] = k[0] / r2_
    return S
dM = np.array([1.0, 1, 1, 0, 0, 0])
def slow(Z, k):
    m = Z.shape[1]; Mx = np.hstack([Z, -S_of(k)]); x0 = np.linalg.lstsq(Mx, -dM, rcond=None)[0]; mis = float(np.linalg.norm(Mx @ x0 + dM))
    if mis > 1e-9 or m == 0: return mis, None
    N, rank, gap = nullspace(Mx.astype(complex)); N = N.real
    if N.shape[1]: y = -np.linalg.lstsq(N[:m, :], x0[:m], rcond=None)[0]; x0 = x0 + N @ y
    return mis, float(np.linalg.norm(x0[:m]))
def expected_f(name, dvec):
    k = unit(dvec)
    if name in ('diamond', 'srs'): return sqrt(6.0)
    if name == 'sc': return sqrt(2 * sum(((k[a] / k[b] + k[b] / k[a]) / 2)**2 for a, b in ((0, 1), (0, 2), (1, 2))))
    if name == 'bcc':
        z = [i for i in range(3) if abs(k[i]) < 1e-12][0]; x, y = [i for i in range(3) if i != z]; den = k[x]**2 - k[y]**2
        return sqrt((3 * k[x]**2 / den - 1)**2 + (-3 * k[y]**2 / den - 1)**2 + 1)
want_dim = dict(fcc=0, bcc=2, sc=3, diamond=5, srs=5); K5 = {}; ok5 = True
for n in NETS:
    Z = free_shapes(nets[n]); rows = []; okn = (Z.shape[1] == want_dim[n])
    for dvec in DIRS:
        if n == 'fcc': w = False
        elif n == 'bcc': w = dvec in BCC_YES
        elif n == 'sc': w = all(c != 0 for c in dvec)
        else: w = True
        mis, fn = slow(Z, unit(dvec)); met = mis < 1e-9; clear = met or mis > 1e-3
        ns = counts(nets[n], 2 * pi / 200.0 * unit(dvec))[0]
        ef = expected_f(n, dvec) if w else None
        good = (met == w) and clear and ((ns >= 1) == w) and (not w or abs(fn - ef) < 1e-8)
        rows.append(dict(direction=list(dvec), misfit=mis, met=met, want=w, least_f=fn, expected_f=ef, size_patterns_at_200d=ns, ok=bool(good))); okn = okn and good
    K5[n] = dict(free_shapes=int(Z.shape[1]), want_free_shapes=want_dim[n], rows=rows, ok=bool(okn)); ok5 = ok5 and okn
    P("K5", n, "free changes of shape", Z.shape[1], "want", want_dim[n], "| met in", sum(r['met'] for r in rows), "of 21 | all as expected:", okn,
      "| least misfit where not met:", min([r['misfit'] for r in rows if not r['met']], default=None), "| size patterns at 200 d:", sorted(set(r['size_patterns_at_200d'] for r in rows)))
out['K5'] = dict(nets=K5, holds=bool(ok5))

# ---------------- K6 one over distance
c0 = np.array([0.21, 0.37, 0.13]); gg = unit((0.3, -0.5, 0.8)); K6 = {}
for n in NETS:
    pts, pr = piece(nets[n], 6.0); N = len(pts); E = len(pr); C = np.zeros((E, 3 * N))
    nv = pts[pr[:, 1]] - pts[pr[:, 0]]; nv /= np.linalg.norm(nv, axis=1)[:, None]
    for e, (i, j) in enumerate(pr): C[e, 3 * i:3 * i + 3] = -nv[e]; C[e, 3 * j:3 * j + 3] = nv[e]
    rec = dict(spheres=N, contacts=E)
    for tag, sig in (('one_over_distance', -1.0 / np.linalg.norm(pts - c0, axis=1)), ('even_gradient', pts @ gg)):
        b = 0.5 * (sig[pr[:, 0]] + sig[pr[:, 1]]); u = np.linalg.lstsq(C, b, rcond=None)[0]; rec[tag] = float(np.linalg.norm(C @ u - b) / np.linalg.norm(b))
    K6[n] = rec; P("K6", n, rec)
big3 = max(K6[n]['one_over_distance'] for n in ('sc', 'diamond', 'srs'))
lines = {}
for X in (50, 100, 200, 400):
    sh = []
    for y in (3.0, 4.0):
        xs = np.arange(-X, X + 1, dtype=float); sig = -1.0 / np.sqrt((xs - c0[0])**2 + (y - c0[1])**2 + (0 - c0[2])**2); sh.append(float(-(0.5 * (sig[:-1] + sig[1:])).sum()))
    lines[X] = dict(shortening_A=sh[0], shortening_B=sh[1], difference=sh[0] - sh[1])
rA = sqrt((3 - c0[1])**2 + c0[2]**2); rB = sqrt((4 - c0[1])**2 + c0[2]**2); target = 2 * log(rB / rA)
ok6 = (big3 < 1e-9 and K6['fcc']['one_over_distance'] > 1e6 * big3 and K6['bcc']['one_over_distance'] > 1e6 * big3 and all(K6[n]['even_gradient'] < 1e-9 for n in NETS)
       and abs(lines[400]['difference'] - target) < 1e-3 and abs(lines[400]['difference'] - lines[100]['difference']) < 1e-3)
P("K6 lines on sc:", lines, "target", target)
out['K6'] = dict(nets=K6, largest_of_three=big3, lines={str(k): v for k, v in lines.items()}, rho_A=rA, rho_B=rB, target=target, holds=bool(ok6))

# ---------------- R1
G, c, gE, RE, MS, AU, lP = 6.67430e-11, 2.99792458e8, 9.80665, 6.371e6, 1.98841e30, 1.495978707e11, 1.616255e-35
T = gE / (c**2 * RE); R1c = dict(tide_per_m2=T, L_m_for_5e_28=(5e-28 / T)**(1 / 3), L_m_for_planck=(lP / T)**(1 / 3), U_earth_surface=gE * RE / c**2, U_sun_at_earth=G * MS / (AU * c**2), root6=sqrt(6.0))
R1b = {n: dict(least_distance_like_colours=K3[n].get('least_distance_like_colours'), largest_x=K3[n].get('largest_x')) for n in NETS if K3[n]['two_colours']}
out['R1'] = dict(a=R1a, b=R1b, c=R1c); P("R1b", R1b); P("R1c", R1c)
for key in ('K1', 'K2', 'K3', 'K4', 'K5', 'K6'): P(key, "HOLDS" if out[key]['holds'] else "FAILS")
json.dump(out, open(sys.argv[2], "w"), indent=1)
