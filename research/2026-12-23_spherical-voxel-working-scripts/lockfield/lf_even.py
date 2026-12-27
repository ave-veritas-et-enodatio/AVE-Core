"""Q2737 to Q2741 on a cubic net without end: what an electron's own field does if its halves touch, if they are apart, and with a row of N stages between them.
Writes out/even.json.

Units: the cube's side s and the beat hbar c/s. Everything is per e^2 = 4 pi / 137 before the last step, first order.

The row: H = [[K, X+], [X, -K]] with K = sigma.sin p on every stage and X = b(p) - S, b = sum_j (1 - cos p_j), S one step along the row; the left half sits at stage 1,
the right half at stage N, both exactly at nought for p = 0. N = 1 is rule 2's tie at strength 1 alone. Light takes hold of a link at the middle momentum, alike on all stages.

  row_push(N)      the push on the weight, the way through the row in closed form, summed over light's waves and frequencies
  row_push_levels  the same from the row's levels (singular values), as a check for short rows
  left_over(m, N)  what is left with a weight m between the ends of a long row: the electron's energy at rest, steady and moving
  flicker()        the vacuum's own count on a voxel and the field that belongs to it, halves apart by the plain hop"""
import json
import os
import sys
import time

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "4")
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
E2 = 4 * np.pi / 137.035999


def gauss(a, b, n):
    x, w = np.polynomial.legendre.leggauss(n)
    return (b - a) / 2 * x + (a + b) / 2, (b - a) / 2 * w


def wedge(nr=48, ny=36, m=None, thick=False):
    """Light's waves in the zone. The integrand is alike in all 48 parts of the zone, so one wedge with the largest component along x is enough: q = rho (1, y, z).
    m: thick round q = 0 down to that number. thick: also thick round the middle of the zone's face, for long rows. The weights hold 1/(2 pi)^3."""
    if m is None:
        r, wr = gauss(0, np.pi, nr)
    else:
        top = np.arcsinh(np.pi / m)
        t, wt = gauss(0, top, nr)
        r, wr = m * np.sinh(t), wt * m * np.cosh(t)
    t, wt = gauss(0, 1, ny)
    y, wy = (t ** 2, 2 * t * wt) if thick else (t, wt)
    R, Y, Z = np.meshgrid(r, y, y, indexing="ij")
    W = 24 * (wr * r ** 2)[:, None, None] * wy[None, :, None] * wy[None, None, :] / (2 * np.pi) ** 3
    return np.stack([R, R * Y, R * Z], -1).reshape(-1, 3), W.reshape(-1)


def vertex(q):
    """what light's waves q need: rates squared, cos and sin at the middle momentum, and the three sums over the two ways across q"""
    c, d, s = np.cos(q / 2), -np.sin(q / 2), -np.sin(q)
    qh = 2 * np.sin(q / 2)
    w2 = (qh ** 2).sum(1)
    cc = (c ** 2 * (1 - qh ** 2 / w2[:, None])).sum(1)                                   # sum P_jj c_j^2
    dd = (d ** 2).sum(1) - (qh * d).sum(1) ** 2 / w2                                     # sum P_jk d_j d_k
    csd = (c * s * d).sum(1) - (qh * c * s).sum(1) * (qh * d).sum(1) / w2                # sum P_jk c_j s_j d_k
    return w2, cc, dd, csd, (s ** 2).sum(1), (1 - np.cos(q)).sum(1)


def through(N, b, D):
    """the way from one end of the row to the other: x (left to right), t (one half all the way), y (from the right half at stage 1 to the left one at stage N)"""
    k = np.arccosh((1 + b * b + D) / (2 * b))
    if N == 1:
        x = b / (b * b + D)
        return x, 1 / (b * b + D), x
    x = 2 * np.sinh(k) * np.exp(-(N + 1) * k) / (-np.expm1(-2 * (N + 1) * k) + np.exp(-k) / b * np.expm1(-2 * N * k))
    return x, x / b, -D * x / b ** 2


def row_push(N, nr=48, ny=36, h=0.25, far=(-13, 12)):
    """push on the weight per e^2: steady, moving, two lines on one link. Even steps in the log of the frequency."""
    q, W = wedge(nr, ny, thick=True)
    w2, cc, dd, csd, s2, b = vertex(q)
    out = np.zeros(3)
    size = np.sqrt(s2 + w2)
    for u in np.arange(far[0], far[1] + h / 2, h):
        om = size * np.exp(u)
        x, t, y = through(N, b, om ** 2 + s2)
        g = W * om * h / np.pi                                                           # both signs of the frequency
        out[0] += (g * x / w2).sum()
        out[1] -= (g / (om ** 2 + w2) * (2 * csd * t + dd * y - cc * x)).sum()
    if N == 1:
        out[2] = 0.5 * (W * 2 / (2 * np.sqrt(w2))).sum()                                 # sum_j P_jj = 2
    return out


def levels(q, N, m=0.0, a=1.0, back=0.0, dial=0.0):
    """the row's own ties for each q: X = U x V+. a: step along the row, back: a step the other way (the trial's row of section 9UC), m: a weight between the ends"""
    b = (1 - np.cos(q)).sum(1)
    J = (np.eye(N) * -dial - a * np.eye(N, k=1) - back * np.eye(N, k=-1))[None] + b[:, None, None] * np.eye(N)
    J[:, N - 1, 0] += m
    U, x, Vh = np.linalg.svd(J)
    return U, x, Vh


def row_push_levels(N, **kw):
    """the same as row_push from the levels, steady and moving"""
    q, W = wedge(40, 24, thick=True)
    w2, cc, dd, csd, s2, b = vertex(q)
    w = np.sqrt(w2)
    U, x, Vh = levels(q, N, **kw)
    E = np.sqrt(s2[:, None] + x ** 2)
    A, B, C, D = Vh[:, :, 0], Vh[:, :, N - 1], U[:, N - 1, :], U[:, 0, :]
    st = (0.5 / w2[:, None] * x / E * A * C).sum(1)
    HH = csd[:, None] * (A * B + C * D) + x * (dd[:, None] * B * D - cc[:, None] * A * C)
    mv = -(HH / E / (2 * w[:, None] * (E + w[:, None]))).sum(1)
    return np.array([(W * st).sum(), (W * mv).sum(), 0.5 * (W / w).sum() if N == 1 else 0.0])


def left_over(m, N, nr=56, ny=16):
    """energy per e^2 that the own field adds to an electron at rest whose weight m ties the two ends of the row; steady, moving, and the own voxel's part of the steady one"""
    q, W = wedge(nr, ny, m=m)
    w2, cc, dd, csd, s2, b = vertex(q)
    w = np.sqrt(w2)
    U, x, Vh = levels(q, N, m)
    E = np.sqrt(s2[:, None] + x ** 2)
    A, B, C, D = Vh[:, :, 0], Vh[:, :, N - 1], U[:, N - 1, :], U[:, 0, :]
    S = (x / E * A * C).sum(1)                                                           # empty less filled levels, from the left half at stage 1 to the right one at stage N
    st, own = (W * 0.5 * S / w2).sum(), 0.5 * (W / w2).sum() * (W * S).sum()
    nn = 0.5 * (cc[:, None] * (A ** 2 + C ** 2) + dd[:, None] * (B ** 2 + D ** 2))
    HH = csd[:, None] * (A * B + C * D) + x * (dd[:, None] * B * D - cc[:, None] * A * C)
    Tp, Tm = (nn + HH / E) / 2, (nn - HH / E) / 2
    w_ = w[:, None]
    mv = ((Tp / (m - E - w_) + Tm / (m + E + w_)) / (2 * w_)).sum(1)
    return st, (W * mv).sum(), own


def flicker(L=96):
    """halves apart by the plain hop. mean square of a voxel's count in the vacuum, and the energy of its field for each voxel, per e^2"""
    g = 2 * np.pi * (np.arange(L) + 0.5) / L                                              # waves between the net's own nought levels
    q = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1)
    s = np.sin(q)
    n = s / np.sqrt((s ** 2).sum(-1))[..., None]
    corr = sum(abs(np.fft.ifftn(n[..., j])) ** 2 for j in range(3))                       # |S_R|^2
    k = 2 * np.pi * np.arange(L) / L
    lam = sum(4 * np.sin(x / 2) ** 2 for x in np.meshgrid(k, k, k, indexing="ij"))
    lam[0, 0, 0] = np.inf
    V = np.fft.ifftn(1 / lam).real                                                        # voltage of one count, nought on the mean over the box
    V0 = V[0, 0, 0]
    return dict(L=L, own=float(1 - corr[0, 0, 0]), whole=float(1 - corr.sum()), field=float(0.5 * (V0 - (V * corr).sum())), field_own=float(0.5 * V0))


def definite(r, nr=48, ny=36):
    """how far a voxel's count is a fixed number if rule 2's tie of strength r joins the halves at every wall: the mean of tie over level"""
    q, W = wedge(nr, ny)
    b, s2 = r * (1 - np.cos(q)).sum(1), (np.sin(q) ** 2).sum(1)
    return float((W * b / np.sqrt(b ** 2 + s2)).sum())


if __name__ == "__main__":
    t0 = time.time()
    out = {"e2": E2}
    q, W = wedge()
    w2 = vertex(q)[0]
    held, line = 0.5 * (W / w2).sum(), (W / 2 / np.sqrt(w2)).sum()
    out["held"], out["zone"] = float(held), float(W.sum())
    print(f"zone {W.sum():.12f}; a held count's bill {held:.8f} e^2 = {E2*held:.6f} beats; mean of 1/2w {line:.6f}")
    like = float(np.sqrt(3 * E2 * line))
    out["no exclusion"] = dict(weight=like, held=float(E2 * held))
    print(f"no exclusion: weight {like:.4f} beats")
    out["definite"] = {str(r): definite(r) for r in (0.25, 0.5, 1.0, 1.5)}
    print("definiteness on cubes", out["definite"])
    f1, f2 = flicker(64), flicker(128)
    out["flicker"] = [f1, f2]
    print("flicker", f1, f2)

    out["row"] = {}
    for N in list(range(1, 17)) + [20, 24, 28, 32, 34, 35, 36, 37, 38, 39, 40, 42, 44, 48, 56, 64]:
        p = row_push(N)
        out["row"][N] = p.tolist()
    for N in (1, 2, 4, 8, 12, 37, 40, 64):
        fine = row_push(N, 72, 56, 0.2, (-15, 14)).sum()
        a = sum(out["row"][N])
        extra = f"; from the levels {row_push_levels(N).sum():.6e}" if N <= 12 else ""
        print(f"row of {N:2d}: push {E2*a:.6e} beats, finer sums change it by {abs(fine/a-1):.0e}{extra}")
    tot = {N: E2 * sum(p) for N, p in out["row"].items()}
    ns = sorted(tot)
    print("dB a stage:", " ".join(f"{a}-{b}: {20*np.log10(tot[a]/tot[b])/(b-a):.2f}" for a, b in zip(ns[:-1], ns[1:])))
    print("against 0.0134 / N^2 / 2^N:", " ".join(f"{N}: {tot[N]*N**2*2.0**N/0.0134:.2f}" for N in (8, 16, 32, 64)))

    # the trial's row of section 9UC: two steps of one sign, and a tie that passes the even wave untouched
    HOP = 0.75 * (2 / np.sqrt(3)) / 1.232
    a, back = 0.9 * HOP, 0.9 / 2.45 * HOP
    out["trial"] = {}
    for N in (6, 10, 14, 20, 28):
        p = row_push_levels(N, a=a, back=back)
        out["trial"][N] = p.tolist()
    print("the trial's row (two-way steps):", {N: f"{E2*abs(sum(p)):.3e}" for N, p in out["trial"].items()})

    out["left"] = []
    ALPHA = 1 / 137.035999
    unit = 3 * ALPHA / (2 * np.pi)
    for N in (12, 16, 24):
        base = sum(out["row"][N])
        for m in (0.04, 0.02, 0.01, 0.005, 0.0025, 0.001):
            st, mv, own = left_over(m, N)
            st2, mv2, own2 = left_over(m, N, 72, 22) if N == 16 else (st, mv, own)
            share = E2 * (st + mv - base) / m
            rec = dict(N=N, m=m, steady=E2 * st / m, moving=E2 * mv / m, own=E2 * own / m, share=share, const=share / unit - np.log(1 / m), finer=E2 * (st2 + mv2 - st - mv) / m)
            out["left"].append(rec)
            if N == 16:
                print(f"N {N} m {m}: share {share:.6f} (steady {rec['steady']:.6f}, moving {rec['moving']:.6f}, own voxel {rec['own']:.6f}); share/unit - ln(1/m) = {rec['const']:.4f}; finer {rec['finer']:.1e}")
    json.dump(out, open(os.path.join(HERE, "out", "even.json"), "w"), indent=1)
    print(f"{time.time()-t0:.0f} s")
