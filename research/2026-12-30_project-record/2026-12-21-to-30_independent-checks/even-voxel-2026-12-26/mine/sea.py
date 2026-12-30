"""One kind of end on a foam of voxels; walls with signs s_w. q = A + B (complex 2n x 2n), level = 2 n E - sum of singular values.
Own code. ||q(s)||_* is convex in s, so s -> sign(gradient) never goes down."""
import itertools, numpy as np
sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); I2 = np.eye(2)
class Net:
    def __init__(s, n, walls, normals, t, seams, shifts=None):
        s.n, s.w, s.nv, s.t, s.seams = n, np.array(walls), np.array(normals, float), np.array(t, float), np.array(seams)
        s.shift = np.zeros((len(walls), 3)) if shifts is None else np.array(shifts, float)
        s.sn = np.tensordot(s.nv, sig, 1)                     # sigma.n for i -> j
    def q(s, signs, r, E, phase=None):
        """phase: angles of the box's three ends (a wave number of the big box)."""
        q = np.zeros((s.n, 2, s.n, 2), complex); q[range(s.n), :, range(s.n), :] = E * I2
        x = signs * s.t; i, j = s.w.T; f = np.ones(len(x), complex) if phase is None else np.exp(1j * s.shift @ np.asarray(phase))
        up = (x * f)[:, None, None] * (-r * I2 + s.sn); dn = (x * f.conj())[:, None, None] * (-r * I2 - s.sn)
        np.add.at(q, (j, slice(None), i, slice(None)), up); np.add.at(q, (i, slice(None), j, slice(None)), dn)
        return q.reshape(2 * s.n, 2 * s.n)
    def level(s, signs, r, E, phases=(None,), grad=False):
        tot, g = 0., np.zeros(len(s.t)); i, j = s.w.T
        for ph in phases:
            U, S, V = np.linalg.svd(s.q(signs, r, E, ph)); tot += S.sum()
            if grad:
                W = (U @ V).conj().reshape(s.n, 2, s.n, 2); f = np.ones(len(s.t)) if ph is None else np.exp(1j * s.shift @ np.asarray(ph))
                g += s.t * np.real(np.einsum("w,wab,wab->w", f, -r * I2 + s.sn, W[j, :, i, :]) + np.einsum("w,wab,wab->w", np.conj(f), -r * I2 - s.sn, W[i, :, j, :]))
        e = 2 * E - tot / len(phases) / s.n
        return (e, g / len(phases)) if grad else e
    def climb(s, signs, r, E, phases=(None,), most=200):
        e, g = s.level(signs, r, E, phases, True)
        for _ in range(most):
            new = np.where(np.abs(g) < 1e-9, signs, np.sign(g))
            if (new == signs).all(): break
            signs = new; e, g = s.level(signs, r, E, phases, True)
        return signs, e
    def wrong(s, signs): return signs[s.seams].prod(1) < 0
def kelvin(L, M=None, N=None):
    """L x M x N cubes, two voxels each; walls 8 along the diagonals, 6 along the edges (7 a voxel); seams: triples of voxels."""
    B = np.array([L, M or L, N or L]); idx = lambda c, b: int(np.ravel_multi_index(np.mod(c, B), B)) * 2 + b
    walls, nv, sh, t = [], [], [], []; per = {}
    dirs = [(np.array(d), 0) for d in np.eye(3, dtype=int)] + [(np.array(d), 1) for d in itertools.product((-1, 0), repeat=3)]
    pos = lambda c, b: np.array(c, float) + .5 * b
    step = [np.array(d, float) for d in itertools.product((-.5, .5), repeat=3)] + [x * np.array(d, float) for d in np.eye(3) for x in (1, -1)]
    look = {}
    for c in itertools.product(*map(range, B)):
        for b in (0, 1):
            p = pos(c, b)
            for d in step[:4] + [x for x in step if abs(np.abs(x).sum() - 1) < 1e-9 and x.sum() > 0] if False else [x for x in step if tuple(x) > (0, 0, 0)]:
                qv = p + d; b2 = int(round((qv[0] % 1) * 2)); c2 = np.floor(qv + 1e-9).astype(int); i, j = idx(c, b), idx(c2, b2)
                wrap = np.floor_divide(c2, B); look[(i, tuple(d))] = len(walls); look[(j, tuple(-d))] = len(walls)
                walls.append((i, j)); nv.append(d / np.linalg.norm(d)); sh.append(wrap); t.append(1.)
    seams = set()
    for (i, d), w in look.items():
        for e in step:
            f = tuple(np.array(d) - e)                       # i -> i+e -> i+d
            if any(np.allclose(f, x) for x in step) and not np.allclose(e, d):
                w2 = look[(i, tuple(e))]; m = [y for y in walls[w2] if y != i]; m = m[0] if m else i
                w3 = look[(m, tuple(np.array(f)))] if (m, tuple(np.array(f))) in look else None
                if w3 is not None: seams.add(tuple(sorted((w, w2, w3))))
    return Net(2 * B.prod(), walls, nv, t, sorted(x for x in seams if len(set(x)) == 3), sh)
def mesh(m): return [2 * np.pi * (np.array(k) + .5) / m for k in itertools.product(range(m), repeat=3)]
if __name__ == "__main__":
    net = kelvin(3); print("voxels", net.n, "walls", len(net.t), "seams", len(net.seams), "(want 7 and 12 a voxel)")
    r = .85; E = 14 * r; one = np.ones(len(net.t)); print("lowest singular value at rest, all plus: %.1e" % np.linalg.svd(net.q(one, r, E), compute_uv=False)[-1])
    rng = np.random.default_rng(0); s = rng.choice([-1., 1.], len(one)); ph = [np.array([.3, 1.1, 2.])]
    e, g = net.level(s, r, E, ph, True); w = 17; h = 1e-5; a, b = s.copy(), s.copy(); a[w] += h; b[w] -= h
    print("gradient check", -g[w] / net.n, (net.level(a, r, E, ph) - net.level(b, r, E, ph)) / 2 / h)
    v = 5; s2 = s.copy(); s2[(net.w == v).any(1)] *= -1; print("turning one voxel over changes", net.level(s2, r, E, ph) - e)
    for m in (1, 2, 3): print("all plus, box 54, mesh", m, net.level(one, r, E, mesh(m)))
