"""Line Q840 (section 9HD): a coat of one unit quaternion a voxel, (z1, z2) with |z1|^2 + |z2|^2 = 1. How often it runs through all turns, and how the lines
on which z1 is nought are linked with those on which z2 is.  Closed block of N voxels a side.  Writes out/coat.json.  Run as: python3 ln_coat.py"""
import itertools, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
from ln_trade import curl
rng = np.random.default_rng(840)
CORNERS = [([tuple(int(j in p[:k]) for j in range(3)) for k in range(4)], int(round(np.linalg.det(np.eye(3)[list(p)])))) for p in itertools.permutations(range(3))]


def mul(a, b):
    """Quaternion product, real part first."""
    s, v, t, w = a[..., 0], a[..., 1:], b[..., 0], b[..., 1:]
    return np.concatenate([(s * t - (v * w).sum(-1))[..., None], s[..., None] * w + t[..., None] * v + np.cross(v, w)], -1)


def wraps(q, point):
    """Each cube in six pieces with four corners: count with sign those whose four quaternions enclose the fixed one."""
    n = 0
    for corners, sign in CORNERS:
        Q = np.stack([np.roll(q, [-c for c in cor], (0, 1, 2)) for cor in corners], -1).reshape(-1, 4, 4)
        d = np.linalg.det(Q)
        ok = abs(d) > 1e-12
        c = np.linalg.solve(Q[ok], np.broadcast_to(point, (ok.sum(), 4))[..., None])[..., 0]
        n += sign * int(np.sign(d[ok])[(c > 0).all(1)].sum())
    return n


def slips(z):
    """Whole numbers w on the contacts, so that the phase of z, taken the short way at every contact, winds by 2 pi curl(w) round a ring."""
    t = np.angle(z)
    return np.stack([-np.round((np.roll(t, -1, j) - t) / (2 * np.pi)) for j in range(3)]).astype(int)


def link(q):
    w1, w2 = slips(q[..., 0] + 1j * q[..., 3]), slips(q[..., 2] + 1j * q[..., 1])
    n1, n2 = curl(w1), curl(w2)
    assert np.abs(n1).max() <= 1 and np.abs(n2).max() <= 1
    return int(sum((w1[k] * np.roll(n2[k], -1, k)).sum() for k in range(3))), int(abs(n1).sum()), int(abs(n2).sum())


def steepest(q):
    return float(max(np.degrees(np.arccos(np.clip((q * np.roll(q, -1, j)).sum(-1), -1, 1))).max() for j in range(3)))


def turn(rng):
    v = rng.normal(size=4)
    return v / np.linalg.norm(v)


def lump(N, center, radius, sign):
    x = np.stack(np.meshgrid(*[np.arange(N)] * 3, indexing='ij'), -1) - center
    x = (x + N / 2) % N - N / 2
    r = np.linalg.norm(x, axis=-1)
    t = np.clip(r / radius, 0, 1)
    f = np.pi * (1 - t * t * (3 - 2 * t))
    return np.concatenate([np.cos(f)[..., None], sign * np.sin(f)[..., None] * x / np.maximum(r, 1e-12)[..., None]], -1)


def gentle(N, rng, size):
    """A coat without lumps: long waves only."""
    x = 2 * np.pi * np.stack(np.meshgrid(*[np.arange(N)] * 3, indexing='ij'), -1) / N
    v = np.zeros((N, N, N, 4))
    v[..., 0] = 1
    for k in itertools.product((-1, 0, 1), repeat=3):
        if any(k):
            v += size * (rng.normal(size=4) * np.cos(x @ np.array(k))[..., None] + rng.normal(size=4) * np.sin(x @ np.array(k))[..., None])
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


if __name__ == '__main__':
    N, out, rows, thrown = 24, {}, [], 0
    while len(rows) < 100:
        q = gentle(N, rng, 0.08)
        for _ in range(rng.integers(0, 5)):
            u = turn(rng)
            L = lump(N, rng.uniform(0, N, 3), rng.uniform(7, 11.5), rng.choice([-1, 1]))
            q = mul(q, mul(mul(u, L), u * [1, -1, -1, -1]))
        q = mul(turn(rng), q)                                  # a fixed turn, so that the coat at rest has neither amplitude nought
        s = steepest(q)
        if s > 75:
            thrown += 1
            continue
        a, b = wraps(q, turn(rng)), wraps(q, turn(rng))
        l, n1, n2 = link(q)
        rows.append(dict(wraps=a, wraps_other_point=b, link=l, contacts_on_first_lines=n1, contacts_on_second_lines=n2, steepest=s))
    W = np.array([[r['wraps'], r['wraps_other_point'], r['link']] for r in rows])
    out['coats'] = dict(N=N, tried=len(rows) + thrown, too_steep=thrown, steepest=max(r['steepest'] for r in rows), wraps={str(k): int((W[:, 0] == k).sum()) for k in np.unique(W[:, 0])},
                        two_points_differ=int((W[:, 0] != W[:, 1]).sum()), link_is_wraps=int((W[:, 2] == W[:, 0]).sum()), link_is_minus_wraps=int((W[:, 2] == -W[:, 0]).sum()),
                        contacts_on_first_lines=[min(r['contacts_on_first_lines'] for r in rows), max(r['contacts_on_first_lines'] for r in rows)])
    print(out['coats'])
    # the lump of section 9HB and 9HC, as it stands at the end of the round
    out['round'] = {}
    for n in (8, 10, 12, 16, 24):
        x = np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing='ij'), -1) - (n - 1) / 2
        r = np.linalg.norm(x, axis=-1)
        t = np.clip(r / (n / 2), 0, 1)
        f = np.pi * (1 - t * t * (3 - 2 * t))
        for kind, s in (('once round', 1), ('other way about', -1), ('folded', 0)):
            v = x / r[..., None]
            v = np.concatenate([abs(v[..., :1]), v[..., 1:]], -1) if s == 0 else s * v
            q = np.concatenate([np.cos(f)[..., None], np.sin(f)[..., None] * v], -1)
            got = []
            for _ in range(20):
                g = mul(turn(rng), q)
                got.append((wraps(g, turn(rng)), link(g)[0]))
            out['round'][f'{n} {kind}'] = dict(steepest=steepest(q), wraps_and_link={str(k): got.count(k) for k in sorted(set(got))})
            print(n, kind, out['round'][f'{n} {kind}'])
    # added after: a coat whose first amplitude runs round p times and its second q times on the way round their lines
    out['p_and_q'] = {}
    q1 = mul(turn(rng), lump(40, np.array([19.5, 19.5, 19.5]), 19.5, 1))
    for p, r in ((1, 1), (2, 1), (2, 2), (2, 3), (3, 2)):
        z = np.stack([(q1[..., 0] + 1j * q1[..., 3])**p, (q1[..., 2] + 1j * q1[..., 1])**r], -1)
        z = z / np.linalg.norm(z, axis=-1, keepdims=True)
        g = np.stack([z[..., 0].real, z[..., 1].imag, z[..., 1].real, z[..., 0].imag], -1)
        got = []
        for _ in range(6):
            h = mul(turn(rng), g)
            got.append((wraps(h, turn(rng)), link(h)[0]))
        out['p_and_q'][f'{p},{r}'] = dict(steepest=steepest(g), wraps_and_link={str(k): got.count(k) for k in sorted(set(got))})
        print('first amplitude', p, 'times round, second', r, out['p_and_q'][f'{p},{r}'])
    json.dump(out, open(os.path.join(HERE, 'out', 'coat.json'), 'w'), indent=1)
