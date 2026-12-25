"""Q1936 to Q1938: what light's own noise does to the walls' thicknesses, and the numbers for the marks on the drawing. Writes out/marks.json.

The noise is half the sum of all beats of the net of lumps, averaged over the wave numbers. With B = C^-1/2 D1' L^-1/2 the beats are B's
singular values. A wall thicker by the factor e^x has C e^-x, and a seam's L goes as the sum over its three walls of f e^x (f: the wall's piece
of the triangle of the middles). So B turns into e^(x/2) B e^(-y/2) with y = ln sum f e^x, and first and second derivatives follow from the
singular vectors. Checked by finite steps."""
import time
from v2_lib import *

t0 = time.time()
res = {}


def shares(n):
    """f[s, w]: wall w's piece of the triangle of the three middles round seam s"""
    f = np.zeros((n.ns, n.nw))
    for s_, key in enumerate(n.seams):
        x = np.array([n.f.pts[i] + np.array(T) @ n.f.cell for i, T in key])
        e1, e2 = x[1] - x[0], x[2] - x[0]
        nn = np.cross(e1, e2)
        cen = x[0] + np.cross((e1 @ e1) * e2 - (e2 @ e2) * e1, nn) / (2 * nn @ nn)
        for t_, (a_, b_) in zip(np.nonzero(n.r == s_)[0], ((0, 1), (1, 2), (2, 0))):
            f[s_, n.c[t_]] += np.cross(x[a_] - cen, x[b_] - cen) @ nn / (nn @ nn)
    assert np.allclose(f.sum(1), 1)
    return f


def noise(n, f, ks, x):
    c, l = n.C * np.exp(-x), n.L * (f @ np.exp(x))
    return np.mean([.5 * np.linalg.svd(n.D1(k) / np.sqrt(c)[None, :] / np.sqrt(l)[:, None], compute_uv=False).sum() for k in ks])


# 1/(a+b) as a sum of exponentials, so that the pairs of waves need not be gone through one by one: even steps in ln t, good to 1e-7
u = np.arange(-17, 6.41, .4)
T, W = np.exp(u), .4 * np.exp(u)
_a = np.geomspace(.05, 400, 50)
assert max(abs((W * np.exp(-a * T)).sum() * a - 1) for a in _a) < 2e-5, max(abs((W * np.exp(-a * T)).sum() * a - 1) for a in _a)


def slopes(n, f, ks):
    """gradient and matrix of second derivatives of the noise in x = ln(thickness), averaged over ks"""
    g, Hx = np.zeros(n.nw), np.zeros((n.nw, n.nw))
    for k in ks:
        B = (n.D1(k) / np.sqrt(n.C)[None, :] / np.sqrt(n.L)[:, None]).conj().T
        U, s, Vh = np.linalg.svd(B, full_matrices=False)
        keep = s > 1e-9 * s[0]
        U, s, V = U[:, keep], s[keep], Vh.conj().T[:, keep]
        Z = np.vstack([U, V])                                                           # rows: walls, then seams
        J = np.vstack([np.eye(n.nw), f])                                                # dx -> (dx, dy)
        au, av = np.abs(U) ** 2, np.abs(V) ** 2
        ew, ms = au @ s, av @ s                                                         # sum_i s_i |U_wi|^2, and for seams
        g += .5 * (ew - ms @ f)
        #  1/8 sum_ij (si-sj)^2/(si+sj) |a_ij + b_ij|^2, waves only: (si+sj) - 4 si sj/(si+sj)
        K0 = Z @ Z.conj().T
        K1 = (Z * s) @ Z.conj().T
        G = 2 * np.real(K1 * K0.conj())
        for t, w in zip(T, W):
            Kt = (Z * (s * np.exp(-s * t))) @ Z.conj().T
            G -= 4 * w * np.abs(Kt) ** 2
        G /= 8
        #  the pairs of a wave with something at rest: 1/4 sum_i s_i |a_0i|^2, on the walls' side and on the seams' side
        for blk, X in ((slice(0, n.nw), U), (slice(n.nw, None), V)):
            P = -X @ X.conj().T
            P[np.diag_indices(len(P))] += 1
            G[blk, blk] += .25 * np.real(((X * s) @ X.conj().T) * P.conj())
        #  second order of the factors: 1/4 X^2 and 1/4 Y^2, and -1/2 X B Y
        G[np.diag_indices(len(G))] += .25 * np.concatenate([ew, ms])
        M = -.25 * np.real(((U * s) @ V.conj().T) * (U @ V.conj().T).conj())
        G[:n.nw, n.nw:] += M
        G[n.nw:, :n.nw] += M.T
        h = J.T @ G @ J
        #  and what y bends by itself: -1/2 m_s (sum f x^2 - (sum f x)^2)
        h += -.5 * np.diag(ms @ f) + .5 * (f.T * ms) @ f
        Hx += h
    m = len(ks)
    return g / m / 2, (Hx + Hx.T) / 2 / m / 2


rng = np.random.default_rng(7)
rows = []
for foam, nk in ((fc.kelvin(), 10), (fc.weaire_phelan(), 4), (fc.disordered(1, 40), 2), (fc.disordered(2, 40), 2), (fc.disordered(3, 40), 2), (fc.disordered(1, 40, 3), 2)):
    n = Lumps(foam)
    f = shares(n)
    ks = even_grid(foam, nk)
    ks = ks[:len(ks) // 2]                                                              # the other half are their mirror images
    g, Hx = slopes(n, f, ks)
    # finite steps along a few ways, on some of the wave numbers
    kk = ks[:3]
    gg, HH = slopes(n, f, kk)
    miss = [0, 0]
    for _ in range(3):
        x = rng.normal(size=n.nw)
        x /= np.linalg.norm(x)
        h = 3e-3
        p, z, m = (noise(n, f, kk, a * x) for a in (h, 0, -h))
        miss = [max(miss[0], abs((p - m) / 2 / h - gg @ x)), max(miss[1], abs((p - 2 * z + m) / h ** 2 - x @ HH @ x))]
    ev, vec = np.linalg.eigh(Hx)
    even = np.ones(n.nw) / np.sqrt(n.nw)
    flat = int(np.argmin(np.abs(ev)))
    rows.append(dict(foam=foam.name, voxels=foam.N, walls=n.nw, waves=len(ks), noise_a_voxel=noise(n, f, ks, np.zeros(n.nw)) / foam.N, first_derivative_of_the_even_way=float(g.sum()),
                     second_of_the_even_way=float(even @ Hx @ even), first_derivatives=[float(g.min()), float(g.max())], negative=int((ev < -1e-9).sum()), flat=int((abs(ev) <= 1e-9).sum()),
                     positive=int((ev > 1e-9).sum()), share_negative_of_ways_to_trade=float((ev < -1e-9).sum() / (n.nw - 1)), most_negative=float(ev[0]), least_negative=float(np.delete(ev, flat).max()),
                     mean=float(ev.sum() / (n.nw - 1)), flat_is_even=float(abs(vec[:, flat] @ even)), finite_steps_off_by=[float(a) for a in miss], ways=ev.tolist() if n.nw < 10 else None))
    print({k: v for k, v in rows[-1].items()}, f'{time.time()-t0:.0f} s', flush=True)
res['noise'] = rows
# the same on Kelvin's foam for light's two waves alone, by finite steps in the only way to trade that keeps its symmetry: large walls against small
n = Lumps(fc.kelvin())
f = shares(n)
big = n.C > n.C.mean()
x = np.where(big, 3., -4.)
x /= np.linalg.norm(x)
ks = even_grid(fc.kelvin(), 10)[:500]
light = lambda a: np.mean([.5 * n.beats(k, C=n.C * np.exp(-a * x), L=n.L * (f @ np.exp(a * x)))[1:3].sum() for k in ks])
h = .02
res['noise_light_alone_large_against_small'] = dict(second=(light(h) - 2 * light(0) + light(-h)) / h ** 2, first=(light(h) - light(-h)) / 2 / h, all_waves=float(x @ slopes(n, f, ks)[1] @ x))

# ---------------------------------------------------------------- Q1937: the tie
me = 9.1093837139e-31
lam = HBAR / me / C
tie = D / lam                                                                           # turned amplitude for each voxel passed, and for each radian of c/d
swing = 2 * np.pi * tie                                                                 # and in one full swing at the beat c/d
dB = lambda x: 20 * np.log10(x)
loss = 1e-11
res['tie'] = dict(per_voxel=tie, dB=dB(tie), loss_of_energy_in_a_swing=loss,
                  amplitude_beside_amplitude_a_full_swing_dB=dB(swing / (loss / 2)), if_a_swing_is_the_time_across_a_voxel_dB=dB(tie / (loss / 2)), as_frozen_energy_beside_amplitude_dB=dB(tie / loss),
                  loss_that_leaves_it_bare=2 * swing, lights_floor_measured_Hz=2.4e-4, electron_Hz=me * C ** 2 / H, ratio=me * C ** 2 / H / 2.4e-4)
# ---------------------------------------------------------------- Q1938: clocks (arXiv 2010.06620: 14 +- 11 in 1e9)
res['clocks'] = dict(best=14e-9, sigma=11e-9, two_sigma=(14 + 2 * 11) * 1e-9, one_and_two=[25e-9, 36e-9])
save('marks', res)
print(json.dumps({k: v for k, v in res.items() if k != 'noise'}, indent=1, default=float))
print(f'{time.time()-t0:.0f} s')
