"""Does the push-pull wave carry a turn of one sense: wave vectors of touching spheres with centres free.
Static linear algebra only (wave vectors and frequencies of fixed matrices). Nothing is stepped in time.
Units d = 1, m = 1, k_n = 1.  Usage: hand_tests.py <path to the first derivation's d1.py> <output json>"""
import sys, json, importlib.util
import numpy as np
from math import sqrt, log
spec = importlib.util.spec_from_file_location("d1", sys.argv[1]); d1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(d1)
OUT = sys.argv[2]
def build(name):
    if name == 'srs_mirror':
        A, B = d1.net('srs'); B = -B
    else:
        A, B = d1.net(name)
    N = len(B); R = d1.rows(d1.bonds(A, B), N); return dict(name=name, N=N, R=R, nb=len(R))
NETS = {n: build(n) for n in ('fcc', 'bcc', 'sc', 'diamond', 'srs', 'srs_mirror')}
assert NETS['srs']['nb'] == 12 and NETS['srs_mirror']['nb'] == 12
D3 = {'100': np.array([1.0, 0, 0]), '110': np.array([1.0, 1, 0]) / sqrt(2), '111': np.array([1.0, 1, 1]) / sqrt(3)}
rng = np.random.default_rng(1607); RD = rng.normal(size=(20, 3)); RD /= np.linalg.norm(RD, axis=1)[:, None]
DIRS = list(D3.items()) + [(f"random {i + 1}", RD[i]) for i in range(20)]

def amps(net, y, beta):
    """mass-weighted vector -> shifts and turns of each sphere, cell means"""
    N = net['N']; x = (d1.Minv_sqrt(N, beta, d1.ALL(N)) * y).reshape(N, 6); u = x[:, :3]; th = x[:, 3:]
    return u, th, u.mean(0), th.mean(0)
def screw(net, y, kh, beta):
    u, th, U, T = amps(net, y, beta); a = U @ kh; b = T @ kh
    if abs(a) < 1e-14: return None
    z = b * np.conj(a) / abs(a) ** 2
    yy = y.reshape(net['N'], 6); turn_share = float((abs(yy[:, 3:]) ** 2).sum() / (abs(yy) ** 2).sum())
    return dict(s=float(z.real), quarter=float(z.imag), along=float(abs(a) ** 2 / max((abs(U) ** 2).sum(), 1e-300)), turn_share=turn_share)
def long_pp(net, kh, par):
    """push-pull wave in the long-wave limit: (v2, vector, number of motions from rest, number that travel)"""
    e, V, nd, first, w = d1.longwave(net['R'], net['N'], np.zeros(3), kh, par, d1.ALL(net['N'])); e = e.real
    trav = [i for i in range(len(e)) if e[i] > 1e-9]; best = None
    for i in trav:
        u, th, U, T = amps(net, V[:, i], par[4]); f = abs(U @ kh) ** 2 / max((abs(U) ** 2).sum(), 1e-300) * (abs(U) ** 2).sum()
        if best is None or f > best[0]: best = (f, i)
    i = best[1]; return float(e[i]), V[:, i], int(nd), len(trav)
def finite_pp(net, kh, q, par):
    D = d1.Dk(net['R'], net['N'], q * kh, par, d1.ALL(net['N'])); w, V = np.linalg.eigh(D); best = None
    for i in range(len(w)):
        if w[i] < 1e-12: continue
        u, th, U, T = amps(net, V[:, i], par[4]); f = abs(U @ kh) ** 2
        if best is None or f > best[0]: best = (f, i)
    i = best[1]; return float(w[i]), V[:, i], w
res = {}

# H1 the control
h1 = []
for name in ('fcc', 'bcc', 'sc', 'diamond'):
    for (kw, kr) in ((0.0, 0.0), (0.3, 0.7)):
        par = (1.0, 1.0, kw, kr, 0.1)
        for lab, kh in D3.items():
            v2, y, nd, nt = long_pp(NETS[name], kh, par); a = screw(NETS[name], y, kh, 0.1)
            w2, y2, _ = finite_pp(NETS[name], kh, 0.2, par); b = screw(NETS[name], y2, kh, 0.1)
            h1.append(dict(net=name, kw=kw, kr=kr, dir=lab, long=a, finite=b, v2=v2))
worst1 = max(max(abs(x['long']['s']), abs(x['long']['quarter']), abs(x['finite']['s'])) for x in h1)
res['H1'] = dict(rows=h1, cases=len(h1), worst=worst1, worst_quarter_finite=max(abs(x['finite']['quarter']) for x in h1), holds=bool(worst1 < 1e-9))
print("H1 holds", res['H1']['holds'], worst1, "quarter at finite q", res['H1']['worst_quarter_finite'], flush=True)

# H2, H3 loose srs and its mirror
def loose(netname, beta=0.1, rs=(0.25, 0.5, 2 / 3, 1.0, 2.0)):
    out = []
    for r in rs:
        par = (1.0, r, 0.0, 0.0, beta)
        for lab, kh in DIRS:
            v2, y, nd, nt = long_pp(NETS[netname], kh, par); a = screw(NETS[netname], y, kh, beta)
            y0 = np.zeros((NETS[netname]['N'], 6)); y0[:, :3] = kh; y0 = y0.reshape(-1) / np.linalg.norm(y0)
            out.append(dict(r=r, dir=lab, v2=v2, from_rest=nd, travel=nt, s=a['s'], quarter=a['quarter'], along=a['along'], turn_share=a['turn_share'], plain_push_share=float(abs(np.vdot(y0, y)) ** 2)))
    return out
h2 = loose('srs'); h3 = loose('srs_mirror')
by_r = {}
for x in h2: by_r.setdefault(x['r'], []).append(x['s'])
summ = [dict(r=r, least=min(v), greatest=max(v), least_size=min(abs(a) for a in v), one_sign=bool(all(a > 0 for a in v) or all(a < 0 for a in v))) for r, v in by_r.items()]
h2ok = all(z['least_size'] > 1e-6 and z['one_sign'] for z in summ)
res['H2'] = dict(rows=h2, summary=summ, holds=bool(h2ok), travel_counts=sorted(set(x['travel'] for x in h2)), from_rest=sorted(set(x['from_rest'] for x in h2)),
                 worst_quarter=max(abs(x['quarter']) for x in h2), v2=[min(x['v2'] for x in h2), max(x['v2'] for x in h2)])
worst3 = max(abs(a['s'] + b['s']) for a, b in zip(h2, h3))
res['H3'] = dict(worst_sum=worst3, holds=bool(worst3 < 1e-9), rows=h3)
print("H2 holds", h2ok, summ, "travel", res['H2']['travel_counts'], "from rest", res['H2']['from_rest'], "quarter", res['H2']['worst_quarter'], flush=True)
print("H3 holds", res['H3']['holds'], worst3, flush=True)

# H4 gripped srs
QS = [0.2, 0.1, 0.05, 0.025]; h4 = []
for kap in (0.01, 0.1, 1.0):
    par = (1.0, 1.0, kap, kap, 0.1)
    for lab, kh in D3.items():
        ss = []
        for q in QS:
            w2, y, w = finite_pp(NETS['srs'], kh, q, par); a = screw(NETS['srs'], y, kh, 0.1); ss.append(dict(q=q, s=a['s'], quarter=a['quarter'], along=a['along'], v2=w2 / q ** 2))
        big = abs(ss[0]['s']) > 1e-9
        power = log(abs(ss[2]['s']) / abs(ss[3]['s'])) / log(2) if abs(ss[3]['s']) > 1e-14 else None
        h4.append(dict(grip=kap, dir=lab, by_q=ss, fades=bool((not big) or abs(ss[3]['s']) < abs(ss[0]['s']) / 3), above=bool(big), power=power))
res['H4'] = dict(rows=h4, holds=bool(all(x['fades'] for x in h4)), any_above=bool(any(x['above'] for x in h4)))
print("H4 holds", res['H4']['holds'], [(x['grip'], x['dir'], [f"{z['s']:.3e}" for z in x['by_q']], None if x['power'] is None else round(x['power'], 3)) for x in h4], flush=True)

# H5 sideways waves on gripped srs
h5 = []
par = (1.0, 1.0, 0.1, 0.1, 0.1)
for lab in ('100', '111'):
    kh = D3[lab]
    for q in (0.1, 0.05):
        D = d1.Dk(NETS['srs']['R'], NETS['srs']['N'], q * kh, par, d1.ALL(NETS['srs']['N'])); w = np.sort(np.linalg.eigvalsh(D))[:3]; om = np.sqrt(np.abs(w))
        h5.append(dict(dir=lab, q=q, omega=[float(x) for x in om], g=float((om[1] - om[0]) / ((om[1] + om[0]) / 2) / q)))
res['H5'] = h5
print("H5", h5, flush=True)

# H6 loose srs at r = 1: inertia, shares
h6 = []
for beta in (0.01, 0.1, 1.0):
    rows = [x for x in loose('srs', beta=beta, rs=(1.0,))]
    h6.append(dict(inertia=beta, s=[min(x['s'] for x in rows), max(x['s'] for x in rows)], turn_share=[min(x['turn_share'] for x in rows), max(x['turn_share'] for x in rows)],
                   plain_push_share=[min(x['plain_push_share'] for x in rows), max(x['plain_push_share'] for x in rows)], v2=[min(x['v2'] for x in rows), max(x['v2'] for x in rows)],
                   not_travelling=sorted(set(x['from_rest'] - x['travel'] for x in rows))))
res['H6'] = h6
print("H6", h6, flush=True)
json.dump(res, open(OUT, 'w'), indent=1); print("written", OUT)
