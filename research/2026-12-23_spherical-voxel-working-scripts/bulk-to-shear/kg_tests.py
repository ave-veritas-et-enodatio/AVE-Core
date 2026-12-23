"""Which packing gives the bulk twice the shear: elastic constants of equal touching spheres
with a four-stiffness contact (push, slide, twist, roll) on five nets.
Static linear algebra only: sums over the contacts of fixed nets, the solution of fixed linear
equations, and root searches over stiffness ratios (the path a search takes means nothing).
Nothing is stepped in time. Units: d = 1, k_n = 1; constants in k_n d^2 over the volume to a sphere.
Usage: kg_tests.py <path to the first derivation's d1.py> <output json>"""
import sys, json, importlib.util
import numpy as np
from math import sqrt, pi
from scipy.optimize import least_squares, brentq

spec = importlib.util.spec_from_file_location("d1", sys.argv[1]); d1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(d1)
OUT = sys.argv[2]
NETS = ['fcc', 'bcc', 'sc', 'diamond', 'srs']
NAMES = {'fcc': 'face-centred', 'bcc': 'body-centred', 'sc': 'simple cubic', 'diamond': 'diamond', 'srs': 'srs'}
RS = [0.0, 0.25, 0.5, 2.0 / 3.0, 1.0, 2.0]

def voigt_basis():
    E = []
    for i in range(3):
        M = np.zeros((3, 3)); M[i, i] = 1; E.append(M)
    for (i, j) in ((1, 2), (0, 2), (0, 1)):
        M = np.zeros((3, 3)); M[i, j] = M[j, i] = 0.5; E.append(M)   # engineering shear of 1
    return E
VB = voigt_basis()

class Net:
    def __init__(self, name):
        self.name = name
        A, B = d1.net(name); self.A, self.B = A, B; self.N = N = len(B)
        bl = d1.bonds(A, B); self.R = R = d1.rows(bl, N); nb = len(R); self.nb = nb
        self.z = nb / N                                   # directed contacts per sphere
        self.vol = abs(np.linalg.det(A)) / N              # volume to a sphere
        self.phi = (pi / 6) / self.vol
        C = np.zeros((6 * nb, 6 * N)); D = np.zeros((6 * nb, 6))
        for i, (rs, r2, s, s2, b) in enumerate(R):
            C[6 * i:6 * i + 6, 6 * s:6 * s + 6] += rs
            C[6 * i:6 * i + 6, 6 * s2:6 * s2 + 6] += r2
            for J, E in enumerate(VB):
                D[6 * i:6 * i + 6, J] = r2[:, :3] @ (E @ b)
        self.C, self.D = C, D
    def table(self, r, kw, kr):
        """6x6 table of elastic constants, k_n d^2 over the volume to a sphere"""
        Kd = d1.Kdiag(self.nb, 1.0, r, kw, kr)
        H = (self.C.T * Kd) @ self.C; Bm = (self.C.T * Kd) @ self.D; Dm = (self.D.T * Kd) @ self.D
        w, V = np.linalg.eigh(H); keep = w > 1e-10 * max(w.max(), 1.0)
        Hp = (V[:, keep] / w[keep]) @ V[:, keep].T
        return (Dm - Bm.T @ Hp @ Bm) / self.N, int((~keep).sum())
    def consts(self, r, kw, kr):
        T, nz = self.table(r, kw, kr)
        C11 = (T[0, 0] + T[1, 1] + T[2, 2]) / 3; C12 = (T[0, 1] + T[0, 2] + T[1, 2]) / 3; C44 = (T[3, 3] + T[4, 4] + T[5, 5]) / 3
        cub = np.zeros((6, 6)); cub[:3, :3] = C12; cub[range(3), range(3)] = C11; cub[range(3, 6), range(3, 6)] = C44
        return dict(K=(C11 + 2 * C12) / 3, C11=C11, C12=C12, C44=C44, Cp=(C11 - C12) / 2, cubic_misfit=float(abs(T - cub).max()), free=nz)

def GV(c): return (2 * c['Cp'] + 3 * c['C44']) / 5
def GR(c): return 0.0 if min(c['Cp'], c['C44']) <= 1e-14 else 5 / (2 / c['Cp'] + 3 / c['C44'])
def nu(K, G): return (3 * K - 2 * G) / (2 * (3 * K + G))

res = {}
nets = {n: Net(n) for n in NETS}
print("nets built:", {n: (nets[n].N, nets[n].z, round(nets[n].phi, 4)) for n in NETS}, flush=True)

# ---- check: long-wave speeds of the first derivation's script against C11 and C44 (face-centred, [100])
chk = []
for r in (0.25, 1.0):
    n = nets['fcc']; c = n.consts(r, 0.3, 0.7)
    e, vec, nd, first, w = d1.longwave(n.R, n.N, np.zeros(3), np.array([1.0, 0, 0]), (1.0, r, 0.3, 0.7, 0.1), d1.ALL(n.N))
    e = np.sort(e.real)[::-1][:3]
    chk.append(dict(r=r, v2=[float(x) for x in e], C11=c['C11'], C44=c['C44'], diff=float(max(abs(e[0] - c['C11']), abs(e[1] - c['C44']), abs(e[2] - c['C44'])))))
res['check_fcc_speeds'] = chk
print("check fcc speeds:", chk, flush=True)
assert max(x['diff'] for x in chk) < 1e-9

# ---- N1 and N2
GRIPS = [(0.0, 0.0), (0.3, 0.7), (5.0, 2.0)]
form = {'fcc': lambda r: (2 / 3, (1 + r) / 2, (1 + 3 * r) / 4), 'bcc': lambda r: (4 / 9, (2 / 9) * (2 + r), (2 / 3) * r), 'sc': lambda r: (1 / 3, r / 2, 0.5)}
n1 = []; n2 = []
for name in ('fcc', 'bcc', 'sc'):
    for r in RS:
        for (kw, kr) in GRIPS:
            c = nets[name].consts(r, kw, kr)
            ratio = c['K'] / GV(c); want = (10 / 3) / (2 + 3 * r)
            n1.append(dict(net=name, r=r, kw=kw, kr=kr, ratio=ratio, want=want, diff=abs(ratio - want)))
            K0, C440, Cp0 = form[name](r)
            n2.append(dict(net=name, r=r, kw=kw, kr=kr, K=c['K'], C44=c['C44'], Cp=c['Cp'], wantK=K0, wantC44=C440, wantCp=Cp0,
                           diff=max(abs(c['K'] - K0), abs(c['C44'] - C440), abs(c['Cp'] - Cp0)), cubic_misfit=c['cubic_misfit']))
res['N1'] = dict(rows=n1, worst=max(x['diff'] for x in n1), holds=bool(max(x['diff'] for x in n1) < 1e-9), cases=len(n1))
iso = []
for name in ('fcc', 'bcc', 'sc'):
    c = nets[name].consts(1.0, 0.0, 0.0); iso.append(dict(net=name, K=c['K'], G=c['C44'], Cp=c['Cp'], ratio=c['K'] / c['C44'], nu=nu(c['K'], c['C44'])))
res['N2'] = dict(rows=n2, worst=max(x['diff'] for x in n2), worst_cubic=max(x['cubic_misfit'] for x in n2), holds=bool(max(x['diff'] for x in n2) < 1e-9), cases=len(n2), at_r1=iso)
print("N1 holds", res['N1']['holds'], res['N1']['worst'], " N2 holds", res['N2']['holds'], res['N2']['worst'], flush=True)

# ---- N3: the two loose nets with no grip on turning
n3 = []
for name in ('diamond', 'srs'):
    for r in RS:
        c = nets[name].consts(r, 0.0, 0.0)
        n3.append(dict(net=name, r=r, K=c['K'], C44=c['C44'], Cp=c['Cp'], free=c['free'], cubic_misfit=c['cubic_misfit'], GV=GV(c), GR=GR(c)))
srs_shear = max(max(abs(x['C44']), abs(x['Cp'])) for x in n3 if x['net'] == 'srs')
res['N3'] = dict(rows=n3, srs_worst_shear=srs_shear, srs_zero=bool(srs_shear < 1e-9))
print("N3:", [(x['net'], x['r'], round(x['K'], 6), round(x['C44'], 6), round(x['Cp'], 6), x['free']) for x in n3], flush=True)

# ---- N4: grips on turning
rng = np.random.default_rng(20261223)
def resid(net, r, kw, kr):
    c = net.consts(r, kw, kr); K = c['K']
    return np.array([(c['C44'] - c['Cp']) / K, (K - 2 * GV(c)) / K])
def frozen_ok(net, r, kw, kr):
    c = net.consts(r, kw, kr)
    if c['Cp'] <= 0 or c['C44'] <= 0: return False, None
    a = abs(c['C44'] / c['Cp'] - 1); b = abs(c['K'] / c['C44'] - 2)
    return (a < 1e-9 and b < 1e-9), (a, b)
def search(net, free, fixed, starts):
    """free: names among r, kw, kr; fixed: dict of the others"""
    lo = [0.0] * len(free); hi = [2.0 if f == 'r' else 10.0 for f in free]
    found = []
    for s in range(starts):
        x0 = [rng.uniform(l, h) for l, h in zip(lo, hi)]
        def f(x):
            p = dict(fixed); p.update(dict(zip(free, x))); return resid(net, p['r'], p['kw'], p['kr'])
        try:
            sol = least_squares(f, x0, bounds=(lo, hi), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400)
        except Exception as ex:
            continue
        p = dict(fixed); p.update(dict(zip(free, sol.x)))
        ok, ab = frozen_ok(net, p['r'], p['kw'], p['kr'])
        if ok: found.append((p['r'], p['kw'], p['kr']))
    return found
def dedupe(L, tol=1e-6):
    out = []
    for p in L:
        if not any(max(abs(a - b) for a, b in zip(p, q)) < tol for q in out): out.append(p)
    return sorted(out)
n4 = {}
for name in ('diamond', 'srs'):
    net = nets[name]; d = {}
    f3 = search(net, ['r', 'kw', 'kr'], {}, 400)
    d['three_free'] = dict(starts=400, roots=len(f3),
                           r=[min(p[0] for p in f3), max(p[0] for p in f3)] if f3 else None,
                           kw=[min(p[1] for p in f3), max(p[1] for p in f3)] if f3 else None,
                           kr=[min(p[2] for p in f3), max(p[2] for p in f3)] if f3 else None,
                           sample=[list(p) for p in sorted(f3)[::max(1, len(f3) // 12)][:14]])
    ft = dedupe(search(net, ['r', 'kw'], {'kr': 0.0}, 400)); d['twist_alone'] = dict(starts=400, roots=[list(p) for p in ft])
    fr = dedupe(search(net, ['r', 'kr'], {'kw': 0.0}, 400)); d['roll_alone'] = dict(starts=400, roots=[list(p) for p in fr])
    per = []
    for r in RS:
        fx = dedupe(search(net, ['kw', 'kr'], {'r': r}, 100)); per.append(dict(r=r, starts=100, roots=[list(p) for p in fx]))
    d['per_r'] = per
    # range of K/G while the same in every direction: grid of r and twist, roll solved for
    rr = np.linspace(0, 2, 41); ww = np.concatenate([[0.0], np.logspace(-3, 1, 40)]); kk = np.concatenate([[0.0], np.logspace(-4, 1, 121)])
    lo = (np.inf, None); hi = (-np.inf, None); count = 0; cells = 0
    for r in rr:
        for kw in ww:
            cells += 1
            def g(kr):
                c = net.consts(r, kw, kr); return (c['C44'] - c['Cp']) / c['K']
            gv = [g(k) for k in kk]
            for i in range(len(kk) - 1):
                if gv[i] == 0.0 or gv[i] * gv[i + 1] < 0:
                    kr = kk[i] if gv[i] == 0.0 else brentq(g, kk[i], kk[i + 1], xtol=1e-14, rtol=1e-14)
                    c = net.consts(r, kw, kr)
                    if c['C44'] <= 1e-12: continue
                    q = c['K'] / c['C44']; count += 1
                    if q < lo[0]: lo = (q, (float(r), float(kw), float(kr)))
                    if q > hi[0]: hi = (q, (float(r), float(kw), float(kr)))
    d['range'] = dict(grid_cells=cells, isotropic_points=count, least=[float(lo[0]), lo[1]] if count else None, greatest=[float(hi[0]), hi[1]] if count else None)
    n4[name] = d
    print("N4", name, "three free roots", len(f3), "twist alone", ft, "roll alone", fr, flush=True)
    print("   per r:", [(p['r'], p['roots']) for p in per], flush=True)
    print("   range:", d['range'], flush=True)
res['N4'] = n4

# ---- N5: the table
def need_nu_s(r): return None if abs(2 - r) < 1e-12 else 2 * (1 - r) / (2 - r)
res['N5'] = dict(nets=[dict(net=n, name=NAMES[n], z=nets[n].z, phi=nets[n].phi, vol=nets[n].vol) for n in NETS],
                 contact=[dict(r=r, nu_s=need_nu_s(r)) for r in RS])

# ---- added after the tests were fixed (labelled so in the note): the long-wave speeds on srs and diamond against the constants
extra = []
for name in ('srs', 'diamond'):
    net = nets[name]
    for (r, kw, kr) in ((1.0, 0.0, 0.0), (1.0, 0.01, 0.01), (1.0, 1.0, 1.0), (0.5, 0.2, 0.05)):
        c = net.consts(r, kw, kr); row = dict(net=name, r=r, kw=kw, kr=kr, K=c['K'], C11=c['C11'], C44=c['C44'], Cp=c['Cp'], free=c['free'])
        for lab, kh in (('100', np.array([1.0, 0, 0])), ('110', np.array([1.0, 1, 0]) / sqrt(2))):
            e, vec, nd, first, w = d1.longwave(net.R, net.N, np.zeros(3), kh, (1.0, r, kw, kr, 0.1), d1.ALL(net.N))
            row['v2_' + lab] = [float(x) for x in np.sort(e.real)[::-1]]; row['null_' + lab] = int(nd)
        extra.append(row)
res['extra_speeds'] = extra
for x in extra: print("extra", x['net'], x['r'], x['kw'], x['kr'], "K", round(x['K'], 6), "C11", round(x['C11'], 6), "C44", round(x['C44'], 6), "Cp", round(x['Cp'], 6), "free", x['free'], "v2[100]", [round(v, 6) for v in x['v2_100'][:6]], "null", x['null_100'], flush=True)

json.dump(res, open(OUT, 'w'), indent=1)
print("written", OUT)
