"""The pull in turning: how fast do the filled levels change when a rotor turns, and how much of that hangs on where its neighbors point?
Lines Q965 and Q966.

The box, the waves and the patches are those of ../hidden/hd_free.py: H = v sigma.p G11 + D X(r).G with D = v = 1 hop, 64 parts a place, ten numbers a
rotor, X(r) the sum of the rotors with weights exp(-SHARP |r - R|^2 / s^2), brought to length one. SHARP 2 is the smooth patch, 8 the one with thin walls.

With S the sign of H (filled levels -1, empty ones +1) the filled state changes by g = Tr (dS)^2 / 16 for a small turn: Tr (dP)^2 / 2 for the filled
part P = (1 - S) / 2, and half of that because each wave is counted with its partner. Summed over the nine directions of all rotors at once by chance
vectors: turns xi with unit spread along every direction, and a chance vector z of unit spread, give sum g = mean |dS z|^2 / 16. dS z from S at
X + e xi and X - e xi. S z = H sum_l w_l (H^2 + t_l)^-1 z, Zolotarev's best rational form, all shifts from one run of conjugate gradients.

Rotors partly alike: P_j = unit vector along (h, 0, ...) + chance, share M = |mean P|. sum g / rotors = g0 - G M^2 / 2 for small M.
In the same units short waves alone give G0 = 4 D^2 <1 / E^2> a place for each unit of |dX|^2 ("local").
The lock's edge: with a turning energy L^2 / 2I and the pull (1/2I) sum g, the rotors lock where first(G by shells) / 9 = 1, whatever I is
(first() from ../hidden/hd_band.py, the average rule).

Added after: `follow`, the waves are turned on the spot together with X(r), by the least turn at each place; g then counts what still has to change.
SHARP 0, grains. Each place belongs to one rotor and X changes in one step from grain to grain.

cg_turn.py N A SHARP DRAWS LOW [SHARES] [follow]    LOW: a floor for the lowest level, for the rational form. SHARES: values of h.
Writes out/turn_N_A_SHARP[_follow].json
cg_turn.py test                             against exact levels, four numbers a rotor, a box of 4."""
import json, math, os, sys, time

import numpy as np
import scipy.fft as sf
from scipy.special import ellipj, ellipk

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "hidden")]
import hd_free                                                # noqa: E402
from hd_free import Waves, draw, patches                      # noqa: E402

STEP = .03


def owner(N, a):
    """Which rotor is nearest to each place; a place on a wall goes to one of its neighbors, by a small fixed shift."""
    at, _ = patches(N, a)
    x = np.stack(np.meshgrid(*[np.arange(N)] * 3, indexing="ij"), -1) + np.array([1.3e-3, 2.1e-3, 3.7e-3])
    far = [(((x - r + N / 2) % N - N / 2) ** 2).sum(-1) for r in at]
    return np.argmin(far, axis=0)


def weights(N, a, sharp):
    """Weight of a rotor at the origin, in the wave numbers of the box. SHARP 0: grains, each place belongs to one rotor."""
    if sharp == 0:
        return owner(N, a)
    s2, x = 3 * a * a / 4, np.arange(N)
    g = sum(np.exp(-sharp * (x + N * i) ** 2 / s2) for i in range(-2, 3))
    return sf.rfftn(g[:, None, None] * g[None, :, None] * g[None, None])


def field(N, a, w, P):
    """X(r) and the bare length of the sum."""
    if w.dtype.kind == "i":
        return np.moveaxis(P[w], -1, 0), np.ones((N,) * 3)
    at, _ = patches(N, a)
    f = np.zeros((P.shape[1], N, N, N))
    f[(slice(None), *at.T)] = P.T
    f = sf.irfftn(sf.rfftn(f, axes=(1, 2, 3)) * w, s=(N,) * 3, axes=(1, 2, 3))
    size = np.sqrt((f ** 2).sum(0))
    return f / size, size


def zolotarev(lo, hi, n=9):
    """sign(x) = x sum w / (x^2 + t) for lo < |x| < hi; also the largest error."""
    k2 = 1 - (lo / hi) ** 2
    sn = ellipj(np.arange(1, 2 * n) * ellipk(k2) / (2 * n), k2)[0]
    c = sn ** 2 / (1 - sn ** 2)
    odd, even = c[0::2], c[1::2]
    w = np.array([np.prod(even - o) / np.prod(np.delete(odd, i) - o) for i, o in enumerate(odd)])
    x = np.geomspace(1, hi / lo, 4001)
    r = x * (w / (x[:, None] ** 2 + odd)).sum(1)
    scale = 2 / (r.max() + r.min())
    return w * scale * lo, odd * lo ** 2, float(abs(r * scale - 1).max())


def sign(H, z, w, t, tol=3e-5, most=1500):
    """S z by conjugate gradients on H H + t for all t at once."""
    order = np.argsort(t); w, t = w[order], t[order]
    dot = lambda a, b: float(np.vdot(a, b).real)
    r, p = z.copy(), z.copy()
    x, ps = [np.zeros_like(z) for _ in t], [z.copy() for _ in t]
    rr = start = dot(r, r)
    old_a, old_b, zeta, zeta_old = 1., 0., np.ones(len(t)), np.ones(len(t))
    shift = t - t[0]
    live = len(t)
    for i in range(most):
        Ap = H(H(p)) + np.float32(t[0]) * p
        a = rr / dot(p, Ap)
        for l in range(live):
            new = zeta[l] * zeta_old[l] * old_a / (a * old_b * (zeta_old[l] - zeta[l]) + zeta_old[l] * old_a * (1 + shift[l] * a)) if i else zeta[l] / (1 + shift[l] * a)
            al = a * new / zeta[l]
            x[l] += np.float32(al) * ps[l]
            zeta_old[l], zeta[l] = zeta[l], new
        r -= np.float32(a) * Ap
        now = dot(r, r)
        b = now / rr
        for l in range(live):
            ps[l] *= np.float32(b * (zeta[l] / zeta_old[l]) ** 2)
            ps[l] += np.float32(zeta[l]) * r
        p = r + np.float32(b) * p
        old_a, old_b, rr = a, b, now
        while live > 1 and zeta[live - 1] ** 2 * rr < tol ** 2 * start * 1e-2:
            live -= 1
        if rr < tol ** 2 * start:
            break
    return H(sum(np.float32(c) * v for c, v in zip(w, x))), i + 1


def partly(count, h, rng, n=10):
    P = rng.normal(size=(count, n)); P[:, 0] += h
    return P / np.linalg.norm(P, axis=1)[:, None]


def local(N, a, sharp, P):
    """sum over places of |dX|^2, summed over the directions of a rotor, for a rotor."""
    at, _ = patches(N, a)
    if sharp == 0:
        return (P.shape[1] - 1) * N ** 3 / len(at)
    w = weights(N, a, sharp)
    X, size = field(N, a, w, P)
    one = sf.irfftn(w, s=(N,) * 3)
    total = 0.
    for r, n in zip(at, P):
        total += float((np.roll(one, r, axis=(0, 1, 2)) ** 2 / size ** 2 * (P.shape[1] - 2 + np.tensordot(n, X, 1) ** 2)).sum())
    return total / len(at)


def grip(H, X, u):
    """X.G u at every place."""
    return sum(X[i].astype(np.float32) * (c[None, :, None, None, None] * u[:, where]) for i, (where, c) in enumerate(H.G))


def carried(H, X0, X, u, back=False):
    """The waves turned on the spot by the least turn that takes X0 to X, or back."""
    a, b = (X0, X) if back else (X, X0)
    return (u + grip(H, a, grip(H, b, u))) / np.sqrt(2 * (1 + (X * X0).sum(0))).astype(np.float32)


def turning(N, a, sharp, P, rng, w, t, D=1., follow=False):
    """sum of g over a rotor's directions, for a rotor, from one chance turn and one chance vector."""
    W = weights(N, a, sharp)
    X0 = field(N, a, W, P)[0]
    xi = rng.normal(size=P.shape)
    parts = (2, 2 ** (P.shape[1] // 2), N, N, N)
    z = ((rng.normal(size=parts) + 1j * rng.normal(size=parts)) / 2 ** .5).astype(np.complex64)
    xi -= (xi * P).sum(1)[:, None] * P
    out, steps = [], 0
    for s in (1, -1):
        Q = P + s * STEP * xi
        X, _ = field(N, a, W, Q / np.linalg.norm(Q, axis=1)[:, None])
        H = Waves(N, D, [X])
        S, n = sign(H, carried(H, X0, X, z) if follow else z, w, t)
        out.append(carried(H, X0, X, S, True) if follow else S); steps += n
    return float(np.linalg.norm(out[0] - out[1]) ** 2 / (2 * STEP) ** 2 / 16 / len(P)), steps


def test():
    N, a, n = 4, 4, 4
    rng = np.random.default_rng(1)
    P = draw(2, rng, n, mean_out=False)
    W = weights(N, a, 2.)

    def exact(P):
        X, _ = field(N, a, W, P / np.linalg.norm(P, axis=1)[:, None])
        H, size = Waves(N, 1., [X]), 8 * N ** 3
        M = np.stack([H(e.reshape(2, 4, N, N, N).astype(np.complex64)).ravel() for e in np.eye(size)], 1).astype(complex)
        e, U = np.linalg.eigh((M + M.conj().T) / 2)
        return e, (U * np.sign(e)) @ U.conj().T

    e, S = exact(P)
    w, t, off = zolotarev(abs(e).min() * .9, abs(e).max() * 1.05)
    z = (rng.normal(size=(2, 4, N, N, N)) + 1j * rng.normal(size=(2, 4, N, N, N))).astype(np.complex64)
    X, _ = field(N, a, W, P)
    got, steps = sign(Waves(N, 1., [X]), z, w, t, 1e-6)
    print("rational form off by", off, "sign off by", np.linalg.norm(got.ravel() - S @ z.ravel()) / np.linalg.norm(z), steps, "steps, lowest", abs(e).min())
    g = 0.
    for j in range(2):
        for d in np.linalg.svd(P[j][None])[2][1:]:
            Q, h = np.zeros_like(P), 1e-3
            Q[j] = d
            g += np.linalg.norm((exact(P + h * Q)[1] - exact(P - h * Q)[1]) / 2 / h) ** 2 / 16
    many = [turning(N, a, 2., P, rng, w, t)[0] for _ in range(400)]
    k = 2 * math.pi * sf.fftfreq(N)
    E2 = 1 + k[:, None, None] ** 2 + k[None, :, None] ** 2 + k[None, None] ** 2
    print("g a rotor, exact", g / 2, "by chance", np.mean(many), "+-", np.std(many) / 20, "| short waves alone", 4 * (4 / 32) * (1 / E2).mean() * local(N, a, 2., P))


if __name__ == "__main__":
    if sys.argv[1] == "test":
        test(); sys.exit()
    N, a, sharp, draws, low = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
    follow = "follow" in sys.argv
    fields = [float(x) for x in sys.argv[6].split(",")] if len(sys.argv) > 6 + follow else [0., 1., 2.2, 4., 1e9]
    start, count, out = time.time(), len(patches(N, a)[0]), []
    k = 2 * math.pi * sf.fftfreq(N)
    G0 = 4 * float((1 / (1 + k[:, None, None] ** 2 + k[None, :, None] ** 2 + k[None, None] ** 2)).mean())
    w, t, off = zolotarev(low, 5.7)
    for d in range(draws):
        for h in fields:
            rng = np.random.default_rng([a, d])
            P = draw(count, rng) if h == 0 else partly(count, h, rng)
            g, steps = turning(N, a, sharp, P, np.random.default_rng([a, d, 5]), w, t, follow=follow)
            r = {"draw": d, "M": float(np.linalg.norm(P.mean(0))), "g": g, "local": G0 * local(N, a, sharp, P), "steps": steps}
            out.append(r)
            print(N, a, sharp, {x: round(y, 4) for x, y in r.items()}, round(time.time() - start), "s", flush=True)
            json.dump({"box": N, "cube": a, "sharp": sharp, "K": a / 2 ** (1 / 3), "rotors": count, "short waves, a place": G0, "rational form off by": off, "runs": out}, open(os.path.join(HERE, "out", f"turn_{N}_{a}_{sharp:g}{'_follow' if follow else ''}.json"), "w"), indent=1)
