# Cross-checks beside the frozen list of the ring step. Static algebra and whole-number determinants only.
import sys, json, math, itertools
import numpy as np
import mpmath as mp
sys.path.insert(0, '/tmp/calc/eom'); sys.path.insert(0, '/tmp/calc/ring')
from br_dress import build
import importlib.util
src = open('/tmp/calc/ring/ring_tests.py').read().split('# ---------- controls ----------')[0]
exec(src)   # constants, tables(), spec(), bareiss(), rank_mod_p(), second_state_test(), word()
ex = {}
T = {L: tables(L) for L in (4, 5, 6)}
t4 = T[4]; K = t4['K']; R, C = K.shape; absK = np.abs(K); Ki = np.rint(K).astype(np.int64)

# 1. a minor of the block of 256 chosen by elimination modulo 2: its determinant must be odd
A = (Ki % 2).copy(); rows = list(range(R)); piv_rows = []; piv_cols = []; r = 0
perm = np.arange(R)
for c in range(C):
    p = None
    for i in range(r, R):
        if A[i, c]: p = i; break
    if p is None: continue
    A[[r, p]] = A[[p, r]]; perm[[r, p]] = perm[[p, r]]
    for i in np.nonzero(A[:, c])[0]:
        if i != r: A[i] ^= A[r]
    piv_rows.append(int(perm[r])); piv_cols.append(c); r += 1
sub = Ki[np.ix_(sorted(piv_rows), piv_cols)]
d = bareiss([[int(x) for x in row] for row in sub])
ex['odd_minor_256'] = dict(size=len(piv_rows), determinant=str(d), odd=bool(d % 2 != 0))
print('odd minor', ex['odd_minor_256'], flush=True)

# 2. C2 for each of the ten contacts of r0
r0 = 0; contacts_r0 = [int(c) for c in np.nonzero(K[r0])[0]]
c2 = {}
for n, c0 in enumerate(contacts_r0):
    others = [int(q) for q in np.nonzero(K[:, c0])[0] if q != r0]
    keep = [q for q in range(R) if q not in others]
    res = second_state_test(K[keep], 100 + n)
    c2[str(c0)] = dict(gcd=res['gcd'], minors_used=res['minors_used'], holds=res['holds'], rank=res['rank'])
    # the slip of r0 alone is a whole turn of c0: column c0 of the cut table
    col = K[keep][:, c0]; c2[str(c0)]['column_is_r0_alone'] = bool(np.abs(col).sum() == 1 and abs(col[keep.index(r0)]) == 1)
ex['C2_all_contacts'] = c2; print('C2 all', c2, flush=True)

# 3. least cost of r0 with one neighbour on each block (the earlier step's 19.83 kappa was on 864 spheres)
one = {}
for L, t in T.items():
    Kb = t['K']; P, _, rank = spec(Kb); Rb = Kb.shape[0]
    off = np.abs(P[0]).copy(); off[0] = 0
    one[str(t['N'])] = E0 * (2 * (1 - rank / Rb) - 2 * off.max())
ex['least_cost_r0_and_one_neighbour_kappa'] = one; print(one, flush=True)

# 4. where the cheapest rim ring lies, for the missing contact and the missing sphere
P0 = spec(K)[0]
def hole_where(dead_contacts, special_spheres):
    dead_rings = sorted(set(int(q) for c in dead_contacts for q in np.nonzero(K[:, c])[0]))
    keepr = [q for q in range(R) if q not in dead_rings]; keepc = [c for c in range(C) if c not in dead_contacts]
    Ph = spec(K[np.ix_(keepr, keepc)])[0]; cost = E0 * (1 - np.diag(Ph))
    dead_union = (absK[dead_rings].sum(0) > 0)
    rows = []
    for i, q in enumerate(keepr):
        if (absK[q] * dead_union).sum() == 0: continue
        cs = np.nonzero(K[q])[0]; sph = set(t4['tail'][cs]) | set(t4['head'][cs])
        rows.append((round(float(cost[i]), 6), len(sph & set(special_spheres)),
                     int(sum(1 for z in dead_rings if (absK[q] * absK[z]).sum() > 0)), int((absK[q] * dead_union).sum())))
    rows.sort()
    from collections import Counter
    cnt = Counter(rows)
    return [dict(cost_kappa=k[0], special_spheres_on_ring=k[1], removed_rings_touched=k[2], contacts_shared=k[3], rings=v) for k, v in sorted(cnt.items())][:8], len(rows)
c0 = contacts_r0[0]; ends = [int(t4['tail'][c0]), int(t4['head'][c0])]
ex['E_where'], ex['E_rim'] = hole_where([c0], ends)
s0 = ends[0]; cs = [int(c) for c in np.nonzero((t4['tail'] == s0) | (t4['head'] == s0))[0]]
nb_s = sorted(set(int(x) for c in cs for x in (t4['tail'][c], t4['head'][c])) - {s0})
ex['F_where'], ex['F_rim'] = hole_where(cs, nb_s)
print('E where', ex['E_where']); print('F where', ex['F_where'], flush=True)

# 5. the exact one-angle hop of a ring of ten alone (the earlier step's figure)
mp.mp.dps = 80
def band_edges(S):
    S = mp.mpf(S); zc = mp.sqrt(2 * S)
    def Dp(nu, z): return z / 2 * mp.pcfd(nu, z) - mp.pcfd(nu + 1, z)
    fD = lambda nu: mp.pcfd(nu, zc) + mp.pcfd(nu, -zc)
    fN = lambda nu: Dp(nu, zc) - Dp(nu, -zc)
    g = 2 / mp.sqrt(mp.pi) * mp.sqrt(S) * mp.exp(-S)
    nuD = mp.findroot(fD, (g * mp.mpf('0.5'), g * mp.mpf('1.5')), solver='secant', tol=mp.mpf(10) ** (-70))
    nuN = mp.findroot(fN, (-g * mp.mpf('0.5'), -g * mp.mpf('1.5')), solver='secant', tol=mp.mpf(10) ** (-70))
    return nuD, nuN
S10 = mp.pi * mp.mpf('137.035999177') / (4 * mp.sqrt(10)); hw = mp.sqrt(mp.mpf(10) / 32)
nuD, nuN = band_edges(S10)
ex['lone_ring_hop_exact'] = float(hw * (nuD - nuN) / 4); ex['lone_ring_hop_exact_over_Rmax'] = ex['lone_ring_hop_exact'] / RMAX
ex['lone_ring_hw'] = float(hw)
# the one-angle exact band for the biased ring's exponent, as an illustration only
for nm, Sg in (('256', 6.6214832277468645), ('864', 6.849697400070917)):
    a, b = band_edges(Sg); ex['one_angle_exact_over_formula_at_S_' + nm] = float((a - b) / 4 / (mp.sqrt(Sg) * mp.exp(-Sg) / mp.sqrt(mp.pi)))
print({k: v for k, v in ex.items() if k.startswith('lone') or k.startswith('one_angle')}, flush=True)

# 6. the family of G4 read from stored output: members in the band of S2
o = json.load(open('/tmp/calc/ring/ring_tests.json'))
lo = max(v[str(k)]['S_max'] for v in o['C'].values() for k in range(9)); hi = min(v['9']['S_min'] for v in o['C'].values())
ex['family'] = dict(members=int(sum(v[str(k)]['n'] for v in o['C'].values() for k in range(10))), greatest_S_k_le_8=lo, least_S_k_9=hi,
                    any_in_band=bool(any(o['constants']['S_over'] < v[str(k)][s] < o['constants']['S_clear'] for v in o['C'].values() for k in range(10) for s in ('S_min', 'S_max'))),
                    least_cost_k8_kappa=min(v['8']['cost_min'] for v in o['C'].values()), greatest_cost_k8_kappa=max(v['8']['cost_max'] for v in o['C'].values()))
print(ex['family'])
json.dump(ex, open('/tmp/calc/ring/ring_extra.json', 'w'), indent=1)
