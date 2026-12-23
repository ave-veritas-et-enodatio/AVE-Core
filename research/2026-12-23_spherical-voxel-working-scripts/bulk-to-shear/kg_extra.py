"""Added after the tests of the bulk-twice-shear step were fixed and worked (labelled so in the note).
Closed forms read off the numbers, the bound they give, and direction-averaged figures.
Static linear algebra and root finding on fixed functions only.
Usage: kg_extra.py <path to d1.py> <path to kg_tests.py> <output json>"""
import sys, json
import numpy as np
from scipy.optimize import brentq
d1path, tests, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.argv = [tests, d1path, OUT]
exec(open(tests).read().split("res = {}")[0])
srs = Net('srs'); dia = Net('diamond'); nets = {n: Net(n) for n in NETS}
rng = np.random.default_rng(7); ex = {}

# E1 closed forms, checked at random stiffnesses
worst = {'srs': 0.0, 'diamond': 0.0}
for i in range(2000):
    r = 10 ** rng.uniform(-2, 2); kw = 10 ** rng.uniform(-3, 2); kr = 10 ** rng.uniform(-3, 2)
    c = srs.consts(r, kw, kr)
    f44 = 1 / (2 + 2 / r + 1 / (4 * (kw + kr))); fp = 1 / (1 + 3 / r + 3 / (2 * (3 * kw + kr)))
    worst['srs'] = max(worst['srs'], abs(c['C44'] / f44 - 1), abs(c['Cp'] / fp - 1), abs(c['K'] - 1 / 6))
    c = dia.consts(r, kw, kr)
    worst['diamond'] = max(worst['diamond'], abs(c['C44'] / (r / (1 + 2 * r)) - 1), abs(c['Cp'] / (r / 3) - 1), abs(c['K'] - 2 / 9))
ex['E1'] = dict(points=2000, worst_relative=worst)
print("E1", worst, flush=True)

# E2 the same-in-every-direction set on srs, wide scan with the computed constants
lo = (9, None); hi = (0, None); cnt = 0; minr = 9e9; mins = 9e9
for i in range(4000):
    r = 10 ** rng.uniform(-2, 3); kw = 0.0 if i % 5 == 0 else 10 ** rng.uniform(-4, 3)
    g = lambda kr: (lambda c: (c['C44'] - c['Cp']) / c['K'])(srs.consts(r, kw, kr))
    ks = np.concatenate([[0.0], np.logspace(-5, 4, 91)]); gv = [g(k) for k in ks]
    for j in range(len(ks) - 1):
        if gv[j] * gv[j + 1] < 0:
            kr = brentq(g, ks[j], ks[j + 1], xtol=1e-15, rtol=1e-14); c = srs.consts(r, kw, kr)
            if kw + kr < 1e-9 or c['C44'] < 1e-9: continue      # no grip at all: both shear constants are zero, not a direction-free solid
            q = c['K'] / c['C44']; cnt += 1
            minr = min(minr, r); mins = min(mins, kw + kr)
            if q < lo[0]: lo = (q, (r, kw, kr))
            if q > hi[0]: hi = (q, (r, kw, kr))
ex['E2'] = dict(samples=4000, isotropic_points=cnt, least=[lo[0], list(lo[1])], greatest=[hi[0], list(hi[1])], least_r=minr, least_grip_sum=mins,
                bound_low=11 / 30, bound_high=2 / 3)
print("E2", ex['E2'], flush=True)

# E3 direction-averaged figures (Voigt, Reuss, self-consistent) and where each makes the bulk twice the shear
def Gsc(c):
    K, a, b = c['K'], c['Cp'], c['C44']
    if min(a, b) <= 1e-14: return 0.0
    co = [8.0, 9 * K + 4 * a, -3 * b * (K + 4 * a), -6 * K * a * b]
    rt = [x.real for x in np.roots(co) if abs(x.imag) < 1e-9 and x.real > 0]
    return rt[0] if len(rt) == 1 else None
def cross(fun, lo, hi, n=400):
    xs = np.logspace(np.log10(lo), np.log10(hi), n); v = [fun(x) for x in xs]; out = []
    for i in range(n - 1):
        if v[i] is None or v[i + 1] is None: continue
        if v[i] * v[i + 1] < 0: out.append(brentq(fun, xs[i], xs[i + 1], xtol=1e-15, rtol=1e-13))
    return out
avg = {'V': GV, 'R': GR, 'S': Gsc}
# one-knob nets: slide ratio r only
e3 = {}
for name in ('fcc', 'bcc', 'sc', 'diamond'):
    d = {}
    for lab, G in avg.items():
        f = lambda r: (lambda c: None if G(c) is None else nets[name].consts(r, 0, 0)['K'] - 2 * G(c))(nets[name].consts(r, 0, 0))
        roots = cross(f, 1e-4, 100.0)
        d[lab] = [dict(r=x, ratio_C44_over_Cp=(lambda c: c['C44'] / c['Cp'])(nets[name].consts(x, 0, 0))) for x in roots]
    c0 = nets[name].consts(1e-9, 0, 0)
    d['at_r_0'] = dict(K_over_GV=c0['K'] / GV(c0), GR=GR(c0))
    e3[name] = d
# srs: grips
d = {}
for mode, fn in (('equal', lambda k: (k, k)), ('twist_alone', lambda k: (k, 0.0)), ('roll_alone', lambda k: (0.0, k))):
    rowsm = []
    for r in RS + [10.0, 1000.0]:
        if r == 0: rowsm.append(dict(r=r, note='no shear stiffness at any grip')); continue
        row = dict(r=r)
        for lab, G in avg.items():
            f = lambda k: (lambda c: None if G(c) is None else c['K'] - 2 * G(c))(srs.consts(r, *fn(k)))
            roots = cross(f, 1e-5, 1e4)
            row[lab] = [dict(grip=x, ratio_C44_over_Cp=(lambda c: c['C44'] / c['Cp'])(srs.consts(r, *fn(x)))) for x in roots]
        rowsm.append(row)
    d[mode] = rowsm
e3['srs'] = d
ex['E3'] = e3
for name in ('fcc', 'bcc', 'sc', 'diamond'): print("E3", name, e3[name], flush=True)
for mode in d:
    for row in d[mode]: print("E3 srs", mode, row, flush=True)

# E4 self-consistent average: check it returns G when the net is the same in every direction and lies between the bounds
c = nets['fcc'].consts(1.0, 0, 0); chk1 = abs(Gsc(c) - c['C44'])
inside = True
for i in range(500):
    c = srs.consts(10 ** rng.uniform(-1, 1), 10 ** rng.uniform(-3, 1), 10 ** rng.uniform(-3, 1)); g = Gsc(c)
    inside &= (g is not None) and (GR(c) - 1e-12 <= g <= GV(c) + 1e-12)
ex['E4'] = dict(isotropic_error=float(chk1), between_bounds_500=bool(inside))
print("E4", ex['E4'])
json.dump(ex, open(OUT, 'w'), indent=1, default=float); print("written", OUT)
