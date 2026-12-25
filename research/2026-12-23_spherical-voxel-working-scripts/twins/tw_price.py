"""Line Q831 (section 9HC): what the same small turn w at every contact along one side costs the filled sea, with the label on the voxels and with the label spread.
The net of section 9H is built on a cell of 2 x 2 x 2 voxels for every wave number of the cell; one label value turns by +w and the other by -w.
Energies in hops, per voxel. Writes out/price.json. Run as: python3 tw_price.py"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1.])]
X = np.array(list(itertools.product((0, 1), repeat=3)))
IX = {tuple(x): i for i, x in enumerate(X)}
ETA = np.array([[1, (-1) ** x[0], (-1) ** (x[0] + x[1])] for x in X], float)
def om():
    P = lambda p: np.linalg.matrix_power(S[0], p[0]) @ np.linalg.matrix_power(S[1], p[1]) @ np.linalg.matrix_power(S[2], p[2])
    return np.array([(P(x).conj().T @ P(1 - x))[0, 0] for x in X])
OM = om()
PERM = list(itertools.permutations(range(3)))


def parts(k):
    """Hop D and hand G on the cell; k is an array of (many, 3) wave numbers a voxel, taken over half the usual range."""
    n = len(k)
    T = np.zeros((3, n, 8, 8), complex)
    for j in range(3):
        for i, x in enumerate(X):
            y = x.copy()
            y[j] ^= 1
            T[j, :, i, IX[tuple(y)]] = np.exp(1j * k[:, j])      # one step along side j
    H = lambda m: m.conj().transpose(0, 2, 1)
    D = sum(ETA[:, j][None, :, None] * (-.5j * (T[j] - H(T[j]))) for j in range(3))
    C = [(t + H(t)) / 2 for t in T]
    G = OM[None, :, None] * sum(C[p[0]] @ C[p[1]] @ C[p[2]] for p in PERM) / 6
    return D, G


def grid(M):
    a = np.pi * (np.arange(M) + .5) / M
    return np.array(np.meshgrid(a, a, a, indexing='ij')).reshape(3, -1).T


def sea(M, w, spread, side=0):
    k, tot = grid(M), 0.
    I = np.eye(8)
    for block in np.array_split(k, max(1, len(k) // 4000)):
        D0, G0 = parts(block)
        assert abs(G0 - G0.conj().transpose(0, 2, 1)).max() < 1e-12
        for s in (1, -1):
            b = block.copy()
            b[:, side] += s * w
            D, G = parts(b)
            if spread:
                PL, PR = (I - G) / 2, (I + G0) / 2
                D = PL @ D @ PL + PR @ D0 @ PR
            e = np.linalg.eigvalsh(D)
            tot += e[e < 0].sum()
    return tot / (8 * len(k))


if __name__ == '__main__':
    res = dict(rows=[], check=[])
    for M in (12, 20, 28):
        for spread in (False, True):
            e0 = sea(M, 0., spread)
            for w in (.05, .1, .2):
                d = sea(M, w, spread) - e0
                res['rows'].append(dict(grid=M, spread=spread, w=w, sea_at_rest=e0, cost=d, stiffness=2 * d / w**2))
                print(f"cell grid {M} {'spread' if spread else 'on the voxel'} w={w}: sea at rest {e0:.6f}, cost {d:+.3e}, twice cost over w^2 {2 * d / w**2:+.5f}", flush=True)
    for side in (1, 2):
        d = sea(20, .1, True, side) - sea(20, 0., True, side)
        res['check'].append(dict(side=side, stiffness=2 * d / .01))
        print('along another side:', side, 2 * d / .01)
    kap = [r['stiffness'] for r in res['rows'] if r['spread'] and r['grid'] == 28 and r['w'] == .05][0]
    lev, g = 0.1973269804e-15 / 5e-28, .6517
    m = g / 2 * np.sqrt(abs(kap)) * lev
    res['W'] = dict(stiffness=kap, hop_GeV=lev, weak_strength=g, weight_GeV=m, needed_over_natural_squared=(80.369 / m) ** 2)
    print(res['W'])
    json.dump(res, open(os.path.join(HERE, 'out', 'price.json'), 'w'), indent=1)
