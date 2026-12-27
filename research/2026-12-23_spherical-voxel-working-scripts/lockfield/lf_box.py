"""An electron with its own field to first order, on a box of voxels that repeats, with a row of N stages at every voxel. Used by lf_uneven.py.

Boxes, voltages and light's waves are those of test 6 (strain/st_box.py), unchanged. Lengths in s, levels in beats, everything per e^2.

The electron: H = [[K, X+], [X, -K]] at N stages, K the hop by a wall's area, X = T - S, T rule 2's tie by area over gap (here less there), S one step along the row.
Turn the right halves' stages round, r~(n) = r(N + 1 - n), and take a = (l + i r~)/root 2, b = (l - i r~)/root 2. Then H only leads from b to a and back, by Q = K + i R X,
so the levels are the singular values of Q = U x W+ and 'empty less filled' is Z = U W+ between b and a. The left half's even wave sits at stage 1 of l, the right half's
at stage 1 of r~, so all that is asked for stands in one corner of Z:

  half against half   (Z + Z+)/2     own voxel: a_i
  left to right       (Z - Z+)/2i    own voxel: c_i, the definiteness

row_push(box, N, r) returns the push on the weight and on the level (steady, link, moving) and a_i, c_i."""
import os
import sys

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "strain"))
import st_box as sb                                                                                           # noqa: E402

E2 = sb.E2


def net(box, r):
    """hop (walls x 2 x 2) and tie (walls) that a wall's voxel a gets from b; K and T as matrices"""
    n, a, b = box["N"], box["a"], box["b"]
    f = 1 / np.sqrt(box["room"][a] * box["room"][b])
    hop = np.einsum("l,li,ist->lst", -0.5j * f * box["area"], box["dir"], sb.SIG)
    tie = -0.5 * r * box["cap"] * f
    K = np.zeros((n, 2, n, 2), complex)
    np.add.at(K.transpose(0, 2, 1, 3), (a, b), hop)
    np.add.at(K.transpose(0, 2, 1, 3), (b, a), hop.conj().transpose(0, 2, 1))
    T = np.zeros((n, n))
    np.add.at(T, (a, b), tie)
    np.add.at(T, (b, a), tie)
    i = np.arange(n)
    stay = np.zeros(n)
    np.add.at(stay, a, 0.5 * r * box["cap"] / box["room"][a])
    np.add.at(stay, b, 0.5 * r * box["cap"] / box["room"][b])
    T[i, i] += stay
    return hop, tie, K.reshape(2 * n, 2 * n), T


def row(K, T, N):
    """Q = U x W+ of the row, its two still waves (the even waves at the ends) taken out"""
    m = len(K)
    T2 = np.kron(T, np.eye(2))
    Q = np.kron(np.eye(N), K)
    turn, step = np.eye(N)[::-1], np.zeros((N, N))
    for i in range(1, N):
        step[i, N - i] = 1
    Q = Q + 1j * (np.kron(turn, T2) - np.kron(step, np.eye(m)))
    U, x, Wh = np.linalg.svd(Q)
    return U[:, :-2], x[:-2], Wh[:-2], x[-2:].max()


def row_push(box, N, r=1.0):
    n, a, b = box["N"], box["a"], box["b"]
    e = np.sqrt(box["room"] / box["room"].sum())
    hop, tie, K, T = net(box, r)
    U, x, Wh, still = row(K, T, N)
    m = 2 * n
    Z = U[:m] @ Wh[:, :m]
    half, cross = (Z + Z.conj().T) / 2, (Z - Z.conj().T) / 2j                              # stage 1 with stage 1; left half, and left to right
    i = np.arange(n)
    H4, C4 = half.reshape(n, 2, n, 2), cross.reshape(n, 2, n, 2)
    ai, ci = H4[i, :, i], C4[i, :, i]                                                    # n x 2 x 2
    one = np.eye(2)
    off = max(abs(ai - ai[:, 0, 0].real[:, None, None] * one).max(), abs(ci - ci[:, 0, 0].real[:, None, None] * one).max())
    ee = e[:, None] * e[None] * box["volt"]
    steady = [0.5 * (ee * C4[:, 0, :, 0]).sum().real, 0.5 * (ee * H4[:, 0, :, 0]).sum().real]
    link = -(box["jitter"] * tie * e[a] * e[b]).sum() if N == 1 else 0.0
    # what light's hold on each wall makes of the two even waves (half unit up), split into l and r~ at stage 1 and N
    u, w = U.reshape(N, n, 2, -1), Wh.reshape(-1, N, n, 2)
    ha, hb = 1j * hop[:, :, 0] * e[b][:, None], -1j * hop.conj()[:, 0, :] * e[a][:, None]      # walls x spin, at voxel a and at voxel b
    ta, tb = 1j * tie * e[b], -1j * tie * e[a]
    uh = np.einsum("lsn,ls->nl", u[0][a].conj(), ha) + np.einsum("lsn,ls->nl", u[0][b].conj(), hb)
    wh = np.einsum("nls,ls->nl", w[:, 0][:, a], ha) + np.einsum("nls,ls->nl", w[:, 0][:, b], hb)
    ut = u[N - 1][a, 0].conj().T * ta + u[N - 1][b, 0].conj().T * tb
    wt = w[:, N - 1][:, a, 0] * ta + w[:, N - 1][:, b, 0] * tb
    A = box["wave"]
    al = [(uh + 1j * ut) @ A / np.sqrt(2), (ut - 1j * uh) @ A / np.sqrt(2)]                # a part, for the left and for the right even wave
    be = [(wh - 1j * wt) @ A / np.sqrt(2), (wt + 1j * wh) @ A / np.sqrt(2)]                # b part
    ra = box["rate"]
    f = -1 / (x[:, None] + ra[None]) / (2 * ra)
    mv = np.array([[(f * (al[p].conj() * be[q] + be[p].conj() * al[q])).sum() for q in (0, 1)] for p in (0, 1)])
    return dict(N=N, weight=float(steady[0] + link + mv[0, 1].real), level=float(steady[1] + (mv[0, 0] - mv[1, 1]).real / 2), weight_parts=[steady[0], float(link), float(mv[0, 1].real)],
                level_parts=[steady[1], float((mv[0, 0] - mv[1, 1]).real / 2)], left=float(max(abs(mv[0, 1].imag), abs((mv[0, 0] + mv[1, 1])) / 2)), off=float(off), still=float(still),
                next=float(x.min()), a=ai[:, 0, 0].real, c=ci[:, 0, 0].real)


def plain(box):
    """halves apart by the plain hop: a_i, and the vacuum's own flicker: mean square of each voxel's count and the energy of its field for each voxel, per e^2"""
    n = box["N"]
    K = net(box, 0.0)[2]
    ev, U = np.linalg.eigh(K)
    sg = np.where(abs(ev) < 1e-9, 0.0, np.sign(ev))                                      # the even waves, and in good order the plain hop's other waves at nought
    S = ((U * sg) @ U.conj().T).reshape(n, 2, n, 2)
    i = np.arange(n)
    own = S[i, :, i]
    a = own[:, 0, 0].real
    off = float(abs(own - a[:, None, None] * np.eye(2)).max())
    corr = np.eye(n) - 0.5 * np.einsum("isjt,isjt->ij", S, S.conj()).real                 # both halves alike: 1/4 tr over four waves
    return dict(a=a, off=off, square=np.diag(corr).copy(), field=float(0.5 * (box["volt"] * corr).sum() / n), next=float(abs(ev)[sg != 0].min()))


if __name__ == "__main__":
    import time
    import lf_even as le
    for m, Ns in ((4, (1, 2, 3, 4, 6)), (3, (1, 2, 5))):                                    # against the closed sums over the same waves
        box = sb.cubes(m)
        g = 2 * np.pi * np.arange(m) / m
        q = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)[1:]
        for N in Ns:
            t0 = time.time()
            p = row_push(box, N)
            w2, cc, dd, csd, s2, b = le.vertex(q)
            w = np.sqrt(w2)
            U, x, Vh = le.levels(q, N)
            E = np.sqrt(s2[:, None] + x ** 2)
            A, B, C, D = Vh[:, :, 0], Vh[:, :, N - 1], U[:, N - 1, :], U[:, 0, :]
            st = (0.5 / w2[:, None] * x / E * A * C).sum() / m ** 3
            HH = csd[:, None] * (A * B + C * D) + x * (dd[:, None] * B * D - cc[:, None] * A * C)
            mv = -(HH / E / (2 * w[:, None] * (E + w[:, None]))).sum() / m ** 3
            li = 0.5 * (1 / w).sum() / m ** 3 if N == 1 else 0.0
            print(f"cubes {m}: {N} stages: push {p['weight']:.10e} (steady, link, moving {p['weight_parts'][0]:.6e} {p['weight_parts'][1]:.6e} {p['weight_parts'][2]:.6e}), sums {st+li+mv:.10e} ({st:.6e} {li:.6e} {mv:.6e});"
                  f" level {p['level']:.0e} left {p['left']:.0e} off {p['off']:.0e} still {p['still']:.0e} next {p['next']:.3f} c {p['c'].mean():.4f}  {time.time()-t0:.1f} s")
    box = sb.bubbles(64, 0)
    old = sb.push(box, 1.0, steps=False)
    t0 = time.time()
    new = row_push(box, 1)
    print(f"one stage on a foam, against test 6's program: weight {new['weight']:.8f} {old['weight']:.8f}, level {new['level']:.8e} {old['level']:.8e}")
    for N in (2, 4, 8):
        t0 = time.time()
        p, q = row_push(box, N), row_push(sb.mirrored(box), N)
        print(f"bubbles 64: {N} stages: weight {E2*p['weight']:.3e} level {E2*p['level']:+.3e}, in the mirror {E2*q['weight']:.3e} {E2*q['level']:+.3e}; a_i rms {p['a'].std():.4f} c_i mean {p['c'].mean():.2e} off {p['off']:.0e} still {p['still']:.0e} next {p['next']:.3f}  {time.time()-t0:.1f} s")
    print({k: (v if np.ndim(v) == 0 else (float(np.mean(v)), float(np.std(v)))) for k, v in plain(box).items()})
