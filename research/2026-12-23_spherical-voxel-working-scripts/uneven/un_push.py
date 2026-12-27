"""Line Q2607. A push that every voxel makes for itself: an inner state v that is frozen answers as Delta^2/w, which is the same as tying it to an idle
state x at every voxel (sections 9HC, 9DQ). Cubic net. 1: the left wave and its twin on two inner states, the twin's frozen. 2: 20 random nets with three
inner states and steps to 18 neighbors, no likeness but time run backward, one inner state frozen: all light points and their hands.
python3 un_push.py PART PARTS; writes out/push_PART.json."""
import itertools, sys
import numpy as np
from un_net import S, S0, save


def strand(k, vL, vR, r, Delta):
    s = np.einsum('c,cab->ab', np.sin(k), S)
    M = r * (1 - np.cos(k)).sum()
    H = np.zeros((6, 6), complex)
    H[:2, :2], H[2:4, 2:4] = -vL * s, vR * s
    H[:2, 2:4] = H[2:4, :2] = M * S0
    H[2:4, 4:] = H[4:, 2:4] = Delta * S0
    return H


def flux(H, k0, half, r, n=16):
    """Flux of all filled levels through a small ball round k0: the hand of the point inside. H takes many wave numbers at once."""
    th, ph = np.meshgrid(np.linspace(0, np.pi, n + 1), np.linspace(0, 2 * np.pi, n + 1)[:-1], indexing='ij')
    ball = k0 + r * np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1)
    U = np.linalg.eigh(H(ball.reshape(-1, 3)))[1][:, :, :half].reshape(n + 1, n, -1, half)
    lk = lambda a, b: np.linalg.det(np.einsum('xyai,xyaj->xyij', a.conj(), b))
    A, B, V, W = U[:-1], U[1:], np.roll(U[1:], -1, 1), np.roll(U[:-1], -1, 1)
    return float(np.angle(lk(A, B) * lk(B, V) * lk(V, W) * lk(W, A)).sum() / (2 * np.pi))


first = []
for vR in (1., .1, .01, 0.):
    for Delta in (.05, .5, 5.):
        pts = []
        for c in itertools.product((0, np.pi), repeat=3):
            c = np.array(c)
            e, U = np.linalg.eigh(strand(c, 1., vR, .5, Delta))
            i = np.where(abs(e) < 1e-9)[0]
            if len(i):
                w = float((abs(U[:4, i]) ** 2).sum() / len(i))
                pts.append({'place': (c / np.pi).astype(int).tolist(), 'light levels': len(i), 'share on the strand': w,
                            'hand': round(flux(lambda K: np.stack([strand(k, 1., vR, .5, Delta) for k in K]), c, 3, .02))})
        first.append({'speed of the twin': vR, 'Delta over r': Delta / .5, 'light points': len(pts), 'hands': [p['hand'] for p in pts],
                      'share on the strand': [round(p['share on the strand'], 5) for p in pts]})

NEAR = [np.array(d) for d in itertools.product((-1, 0, 1), repeat=3) if 0 < sum(map(abs, d)) < 3 and tuple(d) > (0, 0, 0)]


def random_net(rng):
    """Steps that are the same with time run backward: a real table for the inner states times 1, and i times one times a spin."""
    T = [(d, np.kron(rng.normal(size=(3, 3)), S0) + 1j * sum(np.kron(rng.normal(size=(3, 3)), S[c]) for c in range(3))) for d in NEAR]
    on = rng.normal(size=(3, 3))
    on = np.kron(on + on.T, S0)
    v = rng.normal(size=3)
    v /= np.linalg.norm(v)
    tie = 3 * np.kron(v[:, None], S0)

    ds, ts = np.array([d for d, _ in T]), np.array([t for _, t in T])

    def H(k):
        m = np.einsum('kd,dab->kab', np.exp(1j * k @ ds.T), ts)
        h = np.zeros((len(k), 8, 8), complex)
        h[:, :6, :6] = m + m.conj().transpose(0, 2, 1) + on
        h[:, :6, 6:], h[:, 6:, :6] = tie, tie.conj().T
        return h
    q = np.linalg.svd(v[None])[2][1:]                                                 # the two inner states that are left
    Q = np.kron(q, S0)
    return H, lambda k: Q @ H(k[None])[0, :6, :6] @ Q.T


def touch(H, half, k):
    """Newton's way to the place near k where level `half` touches the next: the two levels there as a two by two table, its three uneven parts to nought."""
    for _ in range(40):
        U = np.linalg.eigh(H(k[None])[0])[1][:, half - 1:half + 1]
        near = H(np.vstack([k, k + 1e-5 * np.eye(3), k - 1e-5 * np.eye(3)]))
        t = np.einsum('ai,nab,bj->nij', U.conj(), near, U)
        p = np.einsum('cij,nji->nc', S, t).real / 2
        step = np.linalg.lstsq((p[1:4] - p[4:]).T / 2e-5, -p[0], rcond=None)[0]
        k = k + step * min(1, .1 / max(np.linalg.norm(step), 1e-300))
        if np.linalg.norm(step) < 1e-12:
            break
    return k


def light_points(H, half, n):
    """Every place where level `half` touches the next: small boxes of the zone with a flux out of them, from each of them Newton's steps from up to 27
    starts until a new point of the hand that the flux says is found in the box or less than a box away (a point near a face can count for the neighbor
    box), the hand by a small ball round the point. The search is whole if every box has its own point. With time run backward every point at k has a
    partner at -k: a second check, not used. That the fluxes of all boxes add up to nought is so for any closed zone; it is not used either."""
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
        for s in sorted(itertools.product((0, -.4, .4), repeat=3), key=lambda s: sum(x != 0 for x in s)):
            k = touch(H, half, middle + w * np.array(s))
            e = np.linalg.eigvalsh(H(k[None])[0])
            if e[half] - e[half - 1] < 1e-8 and np.abs(k - middle).max() < 1.5 * w and all(apart(k, p) > 1e-5 for p in found):
                if round(flux(H, k, half, 1e-3)) == out[tuple(b)]:
                    found.append(k)
                    break
    near = min([apart(a, b) for a, b in itertools.combinations(found, 2)] + [1.])
    hands = [flux(H, k, half, min(.02, near / 3)) for k in found]
    return found, hands, bool(len(found) == np.abs(out).sum()), all(any(apart(k, -p) < 1e-5 for p in found) for k in found), float(near)


second = []
part, parts = int(sys.argv[1]), int(sys.argv[2])
for seed in range(20):
    if seed % parts != part:
        continue
    H, left = random_net(np.random.default_rng(2607 + seed))
    for n in (40, 72, 112):                                                            # 8 levels, the middle gap; finer until the search is whole
        p, h, whole, partners, near = light_points(H, 4, n)
        if whole and partners:
            break
    second.append({'net': seed, 'boxes a side': n, 'light points': len(p), 'of one hand': sum(x > .5 for x in h), 'of the other': sum(x < -.5 for x in h),
                   'surplus': round(sum(h)), 'worst miss of a whole number': float(max([abs(x - round(x)) for x in h] + [0])),
                   'every box has its own point': whole, 'every point has its partner at -k': partners, 'nearest two': near})
save('push_%d' % part, {'twin frozen': first if part == 0 else None, 'random nets': second})
