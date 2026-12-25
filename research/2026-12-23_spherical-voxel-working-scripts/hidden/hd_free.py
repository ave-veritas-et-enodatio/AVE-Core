"""One pointer for a whole patch, patches packed as Kelvin's foam, pointers by chance: does a leftover half still get its weight? Line Q956.

H = v sigma.p G11 + D M(r) in a box of N hops a side that repeats, with v = 1, p as in empty space up to the edge of the zone, and M(r) = X(r).G.
G_1 to G_10 and G11 are the 32-part matrices of ten numbers, so a place has 64 parts: one family of 16 two-part waves, each counted with its partner.
X(r) is the sum of the pointers with weights exp(-2 |r - R|^2 / s^2), s the distance of nearest patches, brought to length one at every place.
With an offset in the grip the patches at the middles of the cubes have their pair turned by 90 degrees: M(r) = [A(r) + B(r) i G11] . G with A from the
corners and B from the middles, brought to A^2 + B^2 = 1.

hd_free.py N A DRAWS [offset]       A: the cube's edge in hops, two patches a cube.       Writes out/free_N_A[_offset].json.
pattern() is used by hd_pull.py as well."""
import json, math, os, sys, time

import numpy as np
import scipy.fft as sf

HERE = os.path.dirname(os.path.abspath(__file__))


def matrices(n=10):
    """G_1..G_n and the one that turns them all round, as (which part, which number) pairs. The last one is diagonal."""
    X, Y, Z, I = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]), np.eye(2)
    h, G = n // 2, []
    for i in range(h):
        for p in (X, Y):
            m = np.eye(1)
            for j in range(h):
                m = np.kron(m, Z if j < i else p if j == i else I)
            G.append(m)
    last = np.eye(1)
    for j in range(h):
        last = np.kron(last, Z)
    out = [(np.argmax(abs(g), axis=1), g[np.arange(len(g)), np.argmax(abs(g), axis=1)].astype(np.complex64)) for g in G]
    return out, np.diag(last).real.astype(np.float32), G


def patches(N, a):
    """Places of the pointers and which of the two sorts they are."""
    c = np.arange(0, N, a)
    corner = np.stack(np.meshgrid(c, c, c, indexing="ij"), -1).reshape(-1, 3)
    return np.concatenate([corner, corner + a // 2]), np.repeat([0, 1], len(corner))


def spread(N, a):
    """The weight of a pointer at the origin, in the wave numbers of the box."""
    s2, x = 3 * a * a / 4, np.arange(N)
    g = sum(np.exp(-2 * (x + N * i) ** 2 / s2) for i in range(-2, 3))
    return sf.rfftn(g[:, None, None] * g[None, :, None] * g[None, None])


def pattern(N, a, P, offset=False):
    """X(r), ten numbers a place; with the offset A(r) and B(r)."""
    at, sort = patches(N, a)
    w, out = spread(N, a), []
    for s in (0, 1) if offset else (None,):
        f = np.zeros((P.shape[1], N, N, N))
        for j in range(len(at)):
            if s is None or sort[j] == s:
                f[(slice(None), *at[j])] = P[j]
        out.append(sf.irfftn(sf.rfftn(f, axes=(1, 2, 3)) * w, s=(N,) * 3, axes=(1, 2, 3)))
    size = np.sqrt(sum((f ** 2).sum(0) for f in out))
    return [f / size for f in out], size


def draw(count, rng, n=10, mean_out=True):
    P = rng.normal(size=(count, n))
    P /= np.linalg.norm(P, axis=1)[:, None]
    for _ in range(200 if mean_out else 0):
        P -= P.mean(0)
        P /= np.linalg.norm(P, axis=1)[:, None]
    return P


class Waves:
    def __init__(self, N, D, fields):
        self.N, self.D = N, D
        (self.G, self.last, _), k = matrices(len(fields[0])), 2 * math.pi * sf.fftfreq(N).astype(np.float32)
        self.k = np.stack(np.meshgrid(k, k, k, indexing="ij"))
        self.f = [(D * f).astype(np.float32) for f in fields]

    def __call__(self, u):
        """H u, for u with parts (2, 32, N, N, N)."""
        q = sf.fftn(u, axes=(2, 3, 4), workers=1)
        x, y, z = self.k
        q = np.stack([z * q[0] + (x - 1j * y) * q[1], (x + 1j * y) * q[0] - z * q[1]])
        w = sf.ifftn(q, axes=(2, 3, 4), workers=1) * self.last[None, :, None, None, None]
        for a, (where, c) in enumerate(self.G):
            c = c[None, :, None, None, None]
            w += self.f[0][a] * (c * u[:, where])
            if len(self.f) > 1:                              # M = B.G i G11 acts on G11 u first
                w += self.f[1][a] * (1j * c * (self.last[where][None, :, None, None, None] * u[:, where]))
        return w

    def lowest(self, rng, most=700):
        """The smallest size of a level: Lanczos on H H."""
        shape = (2, len(self.last), self.N, self.N, self.N)
        u = (rng.normal(size=shape) + 1j * rng.normal(size=shape)).astype(np.complex64)
        u /= np.linalg.norm(u)
        old, b, A, B, seen = 0 * u, 0., [], [], []
        for i in range(most):
            w = self(self(u)) - b * old
            a = float(np.vdot(u, w).real)
            w -= a * u
            b = float(np.linalg.norm(w))
            A.append(a); B.append(b)
            old, u = u, w / b
            if i % 20 == 19:
                seen.append(float(np.linalg.eigvalsh(np.diag(A) + np.diag(B[:-1], 1) + np.diag(B[:-1], -1))[0]))
                if len(seen) > 4 and seen[-4] - seen[-1] < 4e-3 * abs(seen[-1]) + 1e-5:
                    break
        return math.sqrt(max(seen[-1], 0)), i + 1


if __name__ == "__main__":
    N, a, draws, offset = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), "offset" in sys.argv[4:]
    start, name, out = time.time(), "_".join(["free", *sys.argv[1:3], *(["offset"] if offset else [])]), []
    (_, last, G) = matrices()
    assert all(np.allclose(p @ q + q @ p, 2 * (i == j) * np.eye(32)) for i, p in enumerate(G) for j, q in enumerate(G)) and all(np.allclose(p * last + last[:, None] * p, 0) for p in G)
    at, _ = patches(N, a)
    K = a / 2 ** (1 / 3)
    for d in range(draws):
        rng = np.random.default_rng(1000 * a + d)
        fields, size = pattern(N, a, draw(len(at), rng), offset)
        low, steps = Waves(N, 1., fields).lowest(rng)
        out.append(low)
        print(name, f"KD/v {K:.3f} draw {d}: lowest level {low:.4f} D, {steps} steps, bare length of the sum {size.min():.3f} to {size.max():.3f}, {time.time() - start:.0f} s", flush=True)
        json.dump({"box": N, "cube": a, "KD/v": K, "pointers": len(at), "offset": offset, "lowest level over D": out, "mean": float(np.mean(out))}, open(os.path.join(HERE, "out", name + ".json"), "w"), indent=1)
