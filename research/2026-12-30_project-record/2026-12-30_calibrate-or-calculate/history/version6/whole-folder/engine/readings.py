"""The 26 said as measurements: weights, lives, shares, swap distances, ohms. No name of a theory in it.

readings(n)   from the 26 numbers (weights in GeV, angles in radians, the level in J/m3) to 26 things that a meter reads.
              Each sum is short. How good it is stands beside it, and it's held against its reading.
complete()    do the 26 readings give the 26 numbers back, one for one? The rank of the table of moves says so.
Kept apart from the sweep: it only says the same list in other words. The sums for a pion, a kaon, a J/psi and an Upsilon use one
number each that others worked out on nets of points (FLAG 2024, arXiv 2411.04268) or a textbook's series, and they serve only to
show that the list is complete."""
from math import pi, sqrt, sin, cos, log, asin
import numpy as np
from engine import software as S
HBGEV = S.HB / S.GEV                                                    # GeV s
R = [  # number, what is read, kind of reading, value, error, unit, how good our short sum is, source
    ('alpha', "a Hall bar's step over space's ohms", 'ohms', 25812.807459304513/376.730313412, 1.1e-8, '', 1e-8, 'CODATA 2022'),
    ('dark', 'how fast empty space alone would grow', 'a growth', 1.808e-18, 0.03e-18, '1/s', 0.03, 'PDG 2026'),
    ('me', "an electron's weight", 'a weight', 0.51099895069e-3, 1.6e-13, 'GeV', 1e-9, 'PDG 2026'),
    ('bias', "a muon's life", 'a life', 2.1969811e-6, 2.2e-12, 's', 0.002, 'PDG 2026'),
    ('weak', "the W's weight over the Z's", 'a ratio of weights', 80.3625/91.1879, 9e-5, '', 0.005, 'PDG 2026'),
    ('higgs', "the Higgs' weight", 'a weight', 125.13, 0.11, 'GeV', 1e-3, 'PDG 2026'),
    ('color', "a proton's weight", 'a weight', 0.93827208943, 2.9e-10, 'GeV', 0.06, 'PDG 2026'),
    ('mu', "a muon's weight", 'a weight', 0.1056583755, 2.3e-9, 'GeV', 1e-9, 'PDG 2026'),
    ('tau', "a tau's weight", 'a weight', 1.77693, 9e-5, 'GeV', 1e-9, 'PDG 2026'),
    ('up', "a neutral pion's weight", 'a weight', 0.1349768, 5e-7, 'GeV', 0.05, 'PDG 2026'),
    ('down', "a neutral kaon's weight less a charged one's", 'a weight', 0.497611 - 0.493677, 2e-5, 'GeV', 0.40, 'PDG 2026'),
    ('strange', "a charged kaon's weight", 'a weight', 0.493677, 1.5e-5, 'GeV', 0.05, 'PDG 2026'),
    ('charm', "the J/psi's weight", 'a weight', 3.0969, 6e-6, 'GeV', 0.08, 'PDG 2026'),
    ('bottom', "the Upsilon's weight", 'a weight', 9.4604, 1e-4, 'GeV', 0.03, 'PDG 2026'),
    ('top', "the top quark's weight", 'a weight', 172.60, 0.27, 'GeV', 1e-3, 'PDG 2026'),
    ('nu1', "where a tritium decay's curve ends", 'a weight', None, None, 'eV', 0.0, 'PDG 2026: under 0.45 eV, not read yet'),
    ('nu2', 'swap distance of neutrinos of 1 MeV, the long one', 'a swap distance', 2.4797/7.60e-5, 2.4797/7.60e-5*0.17/7.60, 'm', 0.03, 'PDG 2026'),
    ('nu3', 'swap distance of neutrinos of 1 MeV, the short one', 'a swap distance', 2.4797/(2.445e-3 + 7.60e-5), 9.3, 'm', 0.03, 'PDG 2026'),
    ('q12', 'how often a charged kaon turns into a pion, an electron and a neutrino', 'a rate', 0.0507/1.23794e-8, 0.0004/1.238e-8, '1/s', 0.15, 'PDG 2026'),
    ('q23', 'how often a B gives an electron and something with charm', 'a rate', 0.1033/1.5114e-12, 0.0028/1.5114e-12, '1/s', 0.25, 'PDG 2026'),
    ('q13', 'how often a B gives an electron and nothing with charm', 'a rate', 1.54e-3/1.577e-12, 0.14e-3/1.577e-12, '1/s', 0.35, 'arXiv 2512.08056, electrons above 1 GeV only. Our sum counts all of them'),
    ('qd', "how unlike a B and its mirror twin decay", 'a share', 0.709, 0.011, '', 0.03, 'PDG 2026; one of the readings in it: 0.717 ± 0.013 ± 0.008 (arXiv 2309.09728)'),
    ('n12', "share of the sun's hard neutrinos that arrive unswapped", 'a share', 0.317, 0.018, '', 0.05, 'arXiv 1109.0763'),
    ('n23', 'largest share of muon neutrinos that swap', 'a share', 0.990, 0.015, '', 0.02, 'by hand from the angle in arXiv 2510.19888'),
    ('n13', "largest share of a reactor's neutrinos that swap", 'a share', 0.0851, 0.0024, '', 0.01, 'arXiv 2211.14988'),
    ('nd', 'how unlike neutrinos and their mirror twins swap', 'a share', None, None, '', 0.0, 'not settled'),
]
IDS = [r[0] for r in R]
_SIGMA, _F, _FPI = 0.272, 0.0922/1.062, 0.0922                          # FLAG 2024: what color's vacuum holds, (272 MeV)^3, and a pion's decay constant
_COLOR0 = {}
def readings(n):
    """26 numbers in, 26 readings out"""
    f = S.follows(dict(n)); v = n['bias']*sqrt(2); gf = 1/(sqrt(2)*v**2); r = {}
    lam = S.color_scale(n['color'], n['charm'], n['bottom'])
    if not _COLOR0: from thelist import BY; b = {k: BY[k]['value'] for k in S.IDS26}; _COLOR0['lam'] = S.color_scale(b['color'], b['charm'], b['bottom'])
    B = _SIGMA**3/_F**2 * lam/_COLOR0['lam']; up, down, strange = n['up'], n['down'], n['strange']; em = 0.13957039**2 - 0.1349768**2      # what light adds to a charged one
    r['alpha'] = 1/(2*n['alpha']); r['dark'] = f['growth']; r['me'] = n['me']; r['bias'] = f['muonlife']; r['weak'] = f['w']/f['z']; r['higgs'] = n['higgs']
    r['color'] = f['proton']; r['mu'] = n['mu']; r['tau'] = n['tau']
    kp, k0 = sqrt(B*(up + strange) + em), sqrt(B*(down + strange)); r['up'] = sqrt(B*(up + down)); r['down'] = k0 - kp; r['strange'] = kp
    ab, ac = S.alpha_s(n['bottom'], n['color'])/pi, S.alpha_s(n['charm'], n['color'])/pi
    pole = lambda m, a, k: m*(1 + 4/3*a + k*a*a); pair = lambda m, a, k, at: 2*pole(m, a, k) - 4/9*(at*pi)**2*pole(m, a, k)
    r['charm'] = pair(n['charm'], ac, 10.3, ac); r['bottom'] = pair(n['bottom'], ab, 9.28, 1.35*ab); r['top'] = n['top']
    U = S.mixing(n['n12'], n['n23'], n['n13'], n['nd']); V = S.mixing(n['q12'], n['q23'], n['q13'], n['qd']); m1, m2, m3 = (n[k]*1e9 for k in S.NEUTRINOS)
    r['nu1'] = sqrt(sum(abs(U[0, i])**2*m**2 for i, m in enumerate((m1, m2, m3)))); r['nu2'] = 2.4797/(m2**2 - m1**2); r['nu3'] = 2.4797/(m3**2 - m1**2)
    F = lambda x: 1 - 8*x + 8*x**3 - x**4 - 12*x*x*log(x); w = lambda m: gf**2*m**5/(192*pi**3)/HBGEV
    r['q12'] = w(kp)*0.5*1.0232*(abs(V[0, 1])*0.9698*1.016)**2*0.15936
    mb = 4.65/4.186*n['bottom']; r['q23'] = w(mb)*abs(V[1, 2])**2*F((1.20/1.2729*n['charm']/mb)**2); r['q13'] = w(mb)*abs(V[0, 2])**2
    r['qd'] = sin(2*np.angle(-V[1, 0]*V[1, 2].conjugate()/(V[2, 0]*V[2, 2].conjugate())))
    r['n12'] = abs(U[0, 1])**2*(1 - abs(U[0, 2])**2) + abs(U[0, 2])**4; r['n23'] = 4*abs(U[1, 2])**2*(1 - abs(U[1, 2])**2); r['n13'] = 4*abs(U[0, 2])**2*(1 - abs(U[0, 2])**2)
    r['nd'] = float((U[0, 0]*U[1, 1]*U[0, 1].conjugate()*U[1, 0].conjugate()).imag)
    return r
def complete():
    """turn each of the 26 a little and watch all 26 readings. Rank 26: the readings give the numbers back, one for one"""
    from thelist import BY
    n0 = {k: BY[k]['value'] for k in S.IDS26}; add = set(S.MIX); J = np.zeros((26, 26)); r0 = readings(n0)
    for j, k in enumerate(S.IDS26):
        h = 1e-5; a, b = dict(n0), dict(n0)
        if k in add: a[k] += h; b[k] -= h
        else: a[k] *= np.exp(h); b[k] *= np.exp(-h)
        x, y = readings(a), readings(b)
        for i, q in enumerate(IDS): J[i, j] = (x[q] - y[q])/(2*h)/(abs(r0[q]) or 1)
    s = np.linalg.svd(J/np.linalg.norm(J, axis=1, keepdims=True), compute_uv=False)
    off = {i: (r0[i]/v - 1 if v else None) for i, _, _, v, _, _, _, _ in R}; miss = [i for i, _, _, v, e, _, good, _ in R if v and abs(r0[i] - v) > 3*(e or 0) + good*abs(v)]
    lean = {q: [S.IDS26[j] for j in range(26) if abs(J[i, j])*(1.0 if S.IDS26[j] in add else log(2)) > 0.01 and S.IDS26[j] != q] for i, q in enumerate(IDS)}
    return dict(rank=int(np.sum(s > 1e-7)), weakest=float(s[-1]), values=r0, off=off, miss=miss, leans=lean)

