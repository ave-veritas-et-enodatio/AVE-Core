"""Second ways for section 9HB. Writes out/check.json. Run as: python3 gr_check.py (after gr_node.py, gr_ring.py all 4, gr_twist.py 8)"""
import itertools, json, math, os, sys
from fractions import Fraction as F
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla
HERE = os.path.dirname(os.path.abspath(__file__))
out = lambda n: json.load(open(os.path.join(HERE, 'out', n)))
res = {}

# 1. the weak twist again, on the net with two spin parts a voxel and every level worked at once: each level has to come twice
sys.argv = ['x', '8']
import gr_twist as t
S = t.S
rows = []
for lam in (.3, .5):
    a, b = t.lump('once round')
    n, M = t.N, t.M
    H = np.zeros((4 * M, 4 * M), complex)
    q = lambda w, v: w * np.eye(2) + 1j * sum(v[c] * S[c] for c in range(3))
    for i, x in enumerate(t.X):
        for j in range(3):
            y = x.copy(); y[j] = (y[j] + 1) % n
            k = int(y[0] * n * n + y[1] * n + y[2])
            U = q(a[i], b[i]) @ q(a[k], b[k]).conj().T
            w, V = np.linalg.eig(U)
            U = V @ np.diag(np.exp(1j * lam * np.angle(w))) @ np.linalg.inv(V) * (-1 if x[j] == n - 1 else 1)
            m = np.kron(S[j], U) * -.5j
            H[4 * i:4 * i + 4, 4 * k:4 * k + 4] += m
            H[4 * k:4 * k + 4, 4 * i:4 * i + 4] += m.conj().T
    E = np.linalg.eigvalsh(H)
    E = E[np.argsort(abs(E))][:8]
    h, g, _ = t.matrices('once round', lam)
    e = np.linalg.eigvalsh(h.toarray())
    e = e[np.argsort(abs(e))][:4]
    rows.append(dict(lam=lam, two_parts=sorted(E.tolist()), one_part=sorted(e.tolist())))
res['twist'] = rows
res['twist_worst_difference'] = max(abs(np.array(sorted(r['two_parts'])) - np.repeat(sorted(r['one_part']), 2)).max() for r in rows)

# 2. the node on one voxel as a chain of five states: none, one, two, three, four nodes' worth of waves
nd = out('node.json')
b1 = sum(w * w * c for w, c in nd['weights'])
b2 = (nd['ground'] ** 2 - b1) / 2
res['node'] = dict(first_step_squared=b1, second_step_squared=b2, ground_squared=nd['ground'] ** 2)

# 3. the ring of four voxels again, all 65,536 fillings at once, waves ordered voxel by voxel
L = 4
N = 4 * L
occ = ((np.arange(1 << N)[:, None] >> np.arange(N)) & 1).astype(np.int8)
par = np.cumsum(occ, axis=1) - occ


def takeout(w):
    j = np.nonzero(occ[:, w])[0]
    return sp.csr_matrix(((-1.) ** par[j, w], (j ^ (1 << w), j)), (1 << N, 1 << N))


c = [takeout(w) for w in range(N)]
W = lambda x, s: 4 * x + s
K = sum(-(1 if x < L - 1 else -1) * c[W(x, s)].T @ c[W((x + 1) % L, s)] for x in range(L) for s in range(4))
O = sum(c[W(x, 0)] @ c[W(x, 1)] @ c[W(x, 2)] @ c[W(x, 3)] for x in range(L))
ring = {(r['g'], tuple(r['sector'])): r for r in out('ring_4_all.json')}
rows = []
for g in (2., 4.):
    H = K + K.T + g * (O + O.T)
    e = np.sort(sla.eigsh(H, k=24, which='SA', return_eigenvectors=False, tol=1e-9))
    sect = sorted([(r['lowest'], s) for (gg, s), r in ring.items() if gg == g] + [(ring[g, (0, 0, 0, 0)]['second'], 'next')], key=lambda q: q[0])
    rows.append(dict(g=g, levels=[float(round(v, 6)) for v in e], from_sectors=[(round(v, 6), str(s)) for v, s in sect[:5]]))
res['ring_4'] = rows

# 4. what light asks for: the cubes of the charges of the waves with the label
cubes = {n: sum((y + h) ** 3 for y in [F(-1, 2)] + [F(1, 2 * n)] * n for h in (F(1, 2), F(-1, 2))) for n in range(1, 10)}
res['cubes_of_labelled_waves'] = {n: str(v) for n, v in cubes.items()}
res['cubes_formula_holds'] = all(v == -F(1, 4) * (1 - F(1, n * n)) for n, v in cubes.items())
# 5. how close voxels have to be for a node among the light waves themselves
lt = out('light.json')
res['spacing_for_a_bare_node'] = [5e-28 * math.sqrt(lt['Q824_' + k]['strength_allowed']) for k in ('bare', 'with the growth on the way out')]
# 6. on the ring: which pairs of waves a small term could join and leave the three differences of the strands' counts and the evenness (a quarter turn a voxel) whole
ways = [(sg, s, d) for sg in (1, -1) for s in range(4) for d in (1, -1)]      # taken out or put in, strand, forward or back
mark = lambda w: [w[0] * ((w[1] == 0) - (w[1] == k)) for k in (1, 2, 3)] + [w[0] * w[2]]
kept = [(a, b) for a, b in itertools.combinations(ways, 2) if all((x + y) % (4 if i == 3 else 10 ** 6) == 0 for i, (x, y) in enumerate(zip(mark(a), mark(b))))]
res['ring_pairs'] = dict(tried=len(ways) * (len(ways) - 1) // 2, kept=len(kept), kept_that_join_two_waves=sum(a[1:] != b[1:] for a, b in kept))
json.dump(res, open(os.path.join(HERE, 'out', 'check.json'), 'w'), indent=1)
print(json.dumps(res, indent=1)[:6000])
