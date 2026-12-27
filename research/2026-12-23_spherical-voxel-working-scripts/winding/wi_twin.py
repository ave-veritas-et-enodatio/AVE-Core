"""Added after the lines. Does anything that winds the voxels also remove the right-handed twin? All light points and their hands, for voxels that are all alike and
hold both levels, plus against minus, on the cubic net and on Kelvin's foam (one voxel a cell), at the angle and in the hand of least energy; and for the bare
nets. The search is the one of uneven/un_push.py: boxes with a flux out of them, then Newton's steps. Argument: cubic or kelvin. Writes out/twin_<net>.json."""
import itertools, sys
import numpy as np
from wi_net import HOP, INNER, S, S0, TIES, Net, both, save, spin

name = sys.argv[1]
if name == 'cubic':
    WAYS, B, U = np.concatenate([np.eye(3), -np.eye(3)]), np.eye(3), np.ones(6)
else:
    hexa, square = np.array(list(itertools.product((-.5, .5), repeat=3))), np.concatenate([np.eye(3), -np.eye(3)])
    WAYS, B = np.concatenate([hexa, square]), np.array([[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]])
    U = np.repeat([1.5 * np.sqrt(3), 1.], [8, 6])
    U = U * 14 / U.sum()
M = np.rint(WAYS @ np.linalg.inv(B)).astype(int)                       # every way to a neighbor in whole steps of the cell
LONG = np.linalg.norm(WAYS, axis=1)
BARE = (U * LONG).sum() / 3                                            # speed of the bare left wave


def vacuum(voxel):
    on = np.diag(np.repeat([0.] + [l[0] for l in voxel[0]], 2)).astype(complex)
    T = np.array([u / 2 * Net.port(voxel, d).conj().T @ (1j * spin(d)) @ Net.port(voxel, -d) for u, d in zip(U, WAYS / LONG[:, None])])

    def H(K):
        h = np.tensordot(np.exp(1j * K @ M.T), T, 1)
        return on + h + h.conj().transpose(0, 2, 1)
    return H


def flux(H, k0, half, r, n=16):
    """Flux of all filled levels through a small ball round k0: the hand of the point inside."""
    th, ph = np.meshgrid(np.linspace(0, np.pi, n + 1), np.linspace(0, 2 * np.pi, n + 1)[:-1], indexing='ij')
    ball = k0 + r * np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1)
    V = np.linalg.eigh(H(ball.reshape(-1, 3)))[1][:, :, :half].reshape(n + 1, n, -1, half)
    lk = lambda a, b: np.linalg.det(np.einsum('xyai,xyaj->xyij', a.conj(), b))
    P, Q, R, W = V[:-1], V[1:], np.roll(V[1:], -1, 1), np.roll(V[:-1], -1, 1)
    return float(np.angle(lk(P, Q) * lk(Q, R) * lk(R, W) * lk(W, P)).sum() / (2 * np.pi))


def slopes(H, half, k, h=1e-5):
    U0 = np.linalg.eigh(H(k[None])[0])[1][:, half - 1:half + 1]
    t = np.einsum('ai,nab,bj->nij', U0.conj(), H(np.vstack([k, k + h * np.eye(3), k - h * np.eye(3)])), U0)
    p = np.einsum('cij,nji->nc', S, t).real / 2
    return p[0], (p[1:4] - p[4:]).T / (2 * h)


def touch(H, half, k):
    for _ in range(40):
        p, J = slopes(H, half, k)
        step = np.linalg.lstsq(J, -p, rcond=None)[0]
        k = k + step * min(1, .1 / max(np.linalg.norm(step), 1e-300))
        if np.linalg.norm(step) < 1e-12:
            break
    return k


def light_points(H, half, n):
    w, off = 2 * np.pi / n, .0123
    x = np.arange(n) * w + off
    K = np.stack(np.meshgrid(x, x, x, indexing='ij'), -1).reshape(-1, 3)
    A = np.concatenate([np.linalg.eigh(H(k))[1][:, :, :half] for k in np.array_split(K, 1 + len(K) // 20000)]).reshape(n, n, n, -1, half)
    lk = [np.linalg.det(np.einsum('xyzai,xyzaj->xyzij', A.conj(), np.roll(A, -1, m))) for m in range(3)]
    face = lambda a, b: np.angle(lk[a] * np.roll(lk[b], -1, a) * np.roll(lk[a], -1, b).conj() * lk[b].conj()) / (2 * np.pi)
    f = [face(1, 2), face(2, 0), face(0, 1)]
    out = np.rint(sum(np.roll(f[m], -1, m) - f[m] for m in range(3))).astype(int)
    apart = lambda a, b: np.abs((a - b + np.pi) % (2 * np.pi) - np.pi).max()
    found = []
    for b in np.argwhere(out):
        middle = (b + .5) * w + off
        for s in sorted(itertools.product((0, -.4, .4), repeat=3), key=lambda s: sum(q != 0 for q in s)):
            k = touch(H, half, middle + w * np.array(s))
            e = np.linalg.eigvalsh(H(k[None])[0])
            if e[half] - e[half - 1] < 1e-8 and np.abs(k - middle).max() < 1.5 * w and all(apart(k, p) > 1e-5 for p in found):
                if round(flux(H, k, half, 1e-3)) == out[tuple(b)]:
                    found.append(k)
                    break
    return found, bool(len(found) == np.abs(out).sum())


def report(H, half):
    for n in (20, 28, 40):
        found, whole = light_points(H, half, n)
        if whole:
            break
    pts = []
    turn = np.sign(np.linalg.det(B))
    for k in found:
        _, J = slopes(H, half, k)
        v = J @ B.T                                                    # K = B k with k along the axes, so this is the slope with k
        sp = np.linalg.svd(v, compute_uv=False)
        pts.append({'hand': int(round(flux(H, k, half, 1e-3) * turn)), 'speeds along its three axes, against a bare left wave': (sp / BARE).tolist(),
                    'place': np.round((k / (2 * np.pi)) % 1 % .99999, 4).tolist(), 'level': float(np.linalg.eigvalsh(H(k[None])[0])[half])})
    long = min(pts, key=lambda q: np.abs((np.array(q['place']) + .5) % 1 - .5).max())
    left = [p for p in pts if p['hand'] == long['hand']]
    twins = [p for p in pts if p['hand'] == -long['hand']]
    mean = lambda q: float(np.prod(q['speeds along its three axes, against a bare left wave']) ** (1 / 3))
    return {'search whole': whole, 'left waves': len(left), 'right waves': len(twins), 'speed of the long left wave': mean(long),
            'speeds of the other left waves': sorted(round(mean(p), 4) for p in left if p is not long), 'speeds of the right waves': sorted(round(mean(p), 4) for p in twins),
            'largest level at a light point': max(abs(p['level']) for p in pts)}


out = {'net': name, 'bare net': report(vacuum(([], 0.)), 1)}
rows = []
grid = np.stack(np.meshgrid(*[(np.arange(10) + .5) / 10 * 2 * np.pi] * 3, indexing='ij'), -1).reshape(-1, 3)
for g in TIES:
    for E0 in INNER:
        e = {(h, d): -np.abs(np.linalg.eigvalsh(vacuum(both(h * np.radians(d), -h * np.radians(d), g, E0))(grid))).sum() / 2 / len(grid)
             for h in (1, -1) for d in range(0, 91, 3)}
        h, d = min(e, key=e.get)
        if d in (0, 90):
            rows.append({'tie': g, 'level': E0, 'angle and hand of least energy': [d, h], 'no hand': True})
            continue
        H = vacuum(both(h * np.radians(d), -h * np.radians(d), g, E0))
        r = {'tie': g, 'level': E0, 'angle and hand of least energy': [d, h], **report(H, 3)}
        # the same angle in the other hand: what it costs, and how fast the waves run there
        q = report(vacuum(both(-h * np.radians(d), h * np.radians(d), g, E0)), 3)
        rows.append({**r, 'wound the other way at this angle': {'costs, joules a voxel': (e[-h, d] - e[h, d]) * HOP / 2 / BARE, 'search whole': q['search whole'], 'lefts, rights': [q['left waves'], q['right waves']],
                                                                'speed of the long left wave': q['speed of the long left wave'], 'speeds of the right waves': q['speeds of the right waves']}})
done = [r for r in rows if 'left waves' in r]
out['wound'] = {'settings with a hand': len(done), 'as many lefts as rights in': sum(r['left waves'] == r['right waves'] for r in done), 'search whole in': sum(r['search whole'] for r in done),
                'fewest and most of each': [min(r['left waves'] for r in done), max(r['left waves'] for r in done)],
                'fastest right wave over the long left wave: least, most': [float(f(max(r['speeds of the right waves']) / r['speed of the long left wave'] for r in done)) for f in (min, max)], 'long left wave faster than every right one: in the hand of least energy, in the other hand': [sum(r['speed of the long left wave'] > max(r['speeds of the right waves']) for r in done),
                                                                                                                sum(r['wound the other way at this angle']['speed of the long left wave'] > max(r['wound the other way at this angle']['speeds of the right waves']) for r in done)],
                'against the other hand the left wave is faster and the fastest right one slower, in': sum(r['speed of the long left wave'] > r['wound the other way at this angle']['speed of the long left wave']
                                                                                                          and max(r['speeds of the right waves']) < max(r['wound the other way at this angle']['speeds of the right waves']) for r in done),
                'the other hand at the same angle costs, joules a voxel: least, middle, most': [float(f([r['wound the other way at this angle']['costs, joules a voxel'] for r in done])) for f in (min, np.median, max)],
                'rows': rows}
save('twin_' + name, out, show=False)
import json
print(json.dumps(out['bare net']))
for r in rows:
    print([r['tie'], r['level'], *r['angle and hand of least energy']], [r.get(k) for k in ('search whole', 'left waves', 'right waves', 'speed of the long left wave', 'speeds of the other left waves', 'speeds of the right waves')])
    print('    the other way', r.get('wound the other way at this angle'))
print({k: v for k, v in out['wound'].items() if k != 'rows'})
