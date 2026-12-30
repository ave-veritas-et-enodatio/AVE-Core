"""What stays put when the free settings are turned (calculated by the shape or the order) and what moves (calibrated).
1. The hat family: hold who touches whom, turn the shape's dial a:b.
2. A one-dimensional ladder of coils and capacitors in golden-mean order: hold the order, turn the strengths.
Lumped, lossless, small signal."""
import sys, json, math, numpy as np; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from hat import *
phi = (1 + 5**.5) / 2
def family(lev=3):
    sh = hat_start()
    for _ in range(lev): sh = metas(patch(sh))
    P = polys(sh['H'].tiles(), HAT); sc = np.linalg.norm(P[0][2][1] - P[0][2][0]); 
    # corners: glue equal corners, note each side's direction and kind (short a = 1, long b = sqrt3 in the hat, in units of the kite's short side)
    key = {}; ids = []
    def vid(p):
        k = (round(p[0] * 1000), round(p[1] * 1000))
        for dx in (0, 1, -1):
            for dy in (0, 1, -1):
                if (k[0] + dx, k[1] + dy) in key: return key[(k[0] + dx, k[1] + dy)]
        key[k] = len(key); return key[k]
    # the hat has 13 corners and one flat corner in its longest side: add it, so that all 14 sides are a or b
    e = [np.linalg.norm(HAT[(i + 1) % 13] - HAT[i]) for i in range(13)]; long_ = int(np.argmax(e)); base = []
    for i in range(13):
        base.append(HAT[i]);
        if i == long_: base.append((HAT[i] + HAT[(i + 1) % 13]) / 2)
    base = np.array(base); le = np.array([np.linalg.norm(base[(i + 1) % 14] - base[i]) for i in range(14)]); kinds = np.where(le < 1.2 * le.min(), 0, 1); out = []
    tiles = [(n, M, base @ M[:, :2].T + M[:, 2]) for n, M in sh['H'].tiles()]; V = [[vid(p) for p in q] for _, _, q in tiles]
    adj = {}
    for (n, M, q), v in zip(tiles, V):
        for i in range(14): d = q[(i + 1) % 14] - q[i]; d = d / np.linalg.norm(d); adj.setdefault(v[i], []).append((v[(i + 1) % 14], kinds[i], d)); adj.setdefault(v[(i + 1) % 14], []).append((v[i], kinds[i], -d))
    from shapely.geometry import Polygon
    for a, b in ((1, 3**.5), (1, 1.2), (1, 3.0), (3**.5, 1), (1, 0.4)):
        X = {V[0][0]: np.zeros(2)}; todo = [V[0][0]]; worst = 0
        while todo:
            u = todo.pop()
            for w, k, d in adj[u]:
                x = X[u] + d * (a, b)[k]
                if w in X: worst = max(worst, np.abs(X[w] - x).max())
                else: X[w] = x; todo.append(w)
        Q = [(n, M, np.array([X[i] for i in v])) for (n, M, _), v in zip(tiles, V)]; G = [Polygon(q) for _, _, q in Q]; ok = all(g.is_valid for g in G)
        from shapely.ops import unary_union; U = unary_union([g.buffer(1e-7, join_style=2) for g in G]); area = sum(g.area for g in G); fill = U.area; nb, deg, inner = neighbors(Q, G)
        ang = np.array([x[2] for x in nb]); l = np.array([x[3] for x in nb]); f = [abs(np.sum(l * np.exp(1j * q * ang)) / l.sum()) for q in (2, 4, 6)]
        r = dict(a=a, b=round(b, 4), closes=float(worst), overlap=float((area - fill) / area), mirrored=sum(n == 'mirror' for n, _, _ in Q) / len(Q), neighbors=float(np.mean(deg[inner])), area_over_a2=float(G[0].area / a**2), shows=[round(float(x), 4) for x in f]); out.append(r); print(r)
    return out

def golden_word(n):
    s, t_ = 'A', 'AB'
    while len(t_) < n: s, t_ = t_, t_ + s
    return t_
def ladder(word, ratio, what='coil'):
    """beats of a closed ladder: capacitor 1 to ground at each part, coil L_A = 1 or L_B = ratio in each link"""
    n = len(word); y = np.array([1.0 if c == 'A' else 1 / ratio for c in word]); K = np.zeros((n, n)); i = np.arange(n); j = (i + 1) % n
    K[i, i] += y; K[j, j] += y; K[i, j] -= y; K[j, i] -= y; return np.sqrt(np.abs(np.linalg.eigvalsh(K)))
def bands(w, top=5):
    g = np.diff(w); o = np.argsort(-g)[:top]; return sorted((round((i + 1) / len(w), 5), round(float(g[i]), 4), round(float(w[i]), 4)) for i in o)
if __name__ == '__main__':
    print('hat family: the shape\'s dial a:b turned, who touches whom held'); F = family(3); L = {}
    word = golden_word(987); word = word[:987]; print('\ngolden-mean ladder,', len(word), 'links; share A', word.count('A') / len(word), '1/phi =', 1 / phi)
    print('(share of beats below a stop band, its width, its lower edge)')
    for r in (1.05, 1.5, 3, 10): L[r] = bands(ladder(word, r)); print(f'  coils 1 : {r}', L[r])
    print('  expected shares from the order alone: ', {f'{m}{n:+d}/phi': round((m + n / phi) % 1, 5) for m, n in ((0, 1), (1, -1), (-1, 2), (2, -2), (2, -3), (-1, 3))})
    ab = 'AB' * 493; print('neat rows ABAB, coils 1 : 3', bands(ladder(ab, 3), 1)); rng = np.random.default_rng(1); mix = ''.join(rng.permutation(list(word))); print('same links shuffled, coils 1 : 3', bands(ladder(mix, 3), 3)); mix = ''.join(np.random.default_rng(2).permutation(list(word))); print('shuffled again          ', bands(ladder(mix, 3), 3))
    json.dump(dict(family=F, ladder={str(k): v for k, v in L.items()}), open('/tmp/work/out/stays.json', 'w'), indent=1)
