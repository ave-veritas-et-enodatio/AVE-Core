"""Q1007 to Q1010: what surrounds a swollen voxel in four kinds of medium, all on the four-port net.
M1 an ordinary solid (contacts resist stretching, pairs of contacts resist bending); M3 voxels with a size, only differences between
neighbours cost; M4 a kept count of which voxels can take some up. M2 is mp_field.py. Still fields only, as sums over all waves."""
import json
import numpy as np
from scipy.optimize import brentq
from mp_lib import *

net = four(); nn = net.vec; V = net.V; sh = np.array([c[2] for c in net.contacts])
out = {}


def W_of(ks, kb):
    """energy of one voxel's four contact stretches x (12 numbers): 1/2 x W x. Half of each contact's stretching belongs to either end."""
    W = np.zeros((12, 12))
    for j in range(4):
        W[3 * j:3 * j + 3, 3 * j:3 * j + 3] += 0.5 * ks * np.outer(nn[j], nn[j])
    for i in range(4):
        for j in range(i):
            b = np.zeros(12); b[3 * j:3 * j + 3] = nn[i]; b[3 * i:3 * i + 3] = nn[j]
            W += kb * np.outer(b, b)
    return W


def GP(kc):
    """kc: lattice phases k.a / 2 pi, shape (..., 3). x = G u, u = (u_A, u_B); P takes a contact's phase to its B end"""
    ph = np.exp(2j * np.pi * (kc @ sh.T))                                # ..., 4
    G = np.zeros(kc.shape[:-1] + (12, 6), complex); P = np.zeros(kc.shape[:-1] + (12,), complex)
    for j in range(4):
        for a in range(3):
            G[..., 3 * j + a, a] = -1; G[..., 3 * j + a, 3 + a] = ph[..., j]; P[..., 3 * j + a] = ph[..., j].conj()
    return G, P


def dyn(kc, W):
    G, P = GP(kc)
    WW = W + P[..., :, None].conj() * W * P[..., None, :]
    return np.einsum('...ji,...jk,...kl->...il', G.conj(), WW, G), G, P, WW


def moduli(W):
    """stiffnesses from long waves; mass per volume 1"""
    def v2(u, e=1e-3):
        k = e * np.array(u, float) / np.linalg.norm(u)
        kc = k @ net.cell.T / (2 * np.pi)
        w = np.linalg.eigvalsh(dyn(kc, W)[0] / V)[:3]
        return w / e ** 2
    a = v2((1, 0, 0)); b = v2((1, 1, 0))
    c11, c44 = a[2], a[0]
    if abs(a[1] - a[0]) > 1e-3 * a[2]:
        c11, c44 = [x for x in a if min(abs(x - y) for y in a if y is not x) > 1e-3 * a[2]][0], np.median(a)
    n = nn.ravel(); K = float(n @ W @ n / (9 * V))
    c12 = (3 * K - c11) / 2
    return dict(c11=float(c11), c12=float(c12), c44=float(c44), K=K, alike=float(2 * c44 / (c11 - c12)), G=float((c11 - c12) / 2),
                speeds_squared_cube_axis=a.tolist(), speeds_squared_face_diagonal=b.tolist())


even = brentq(lambda x: moduli(W_of(1.0, x))['alike'] - 1, 0.02, 3.0)


def swollen(n, W):
    m = np.fft.fftfreq(n); kc = np.stack(np.meshgrid(m, m, m, indexing='ij'), -1)
    D, G, P, WW = dyn(kc, W)
    xs = nn.ravel().astype(complex)                                      # the electron's voxel wants four contacts longer by one unit
    f = np.einsum('...ji,...jk,k->...i', G.conj(), WW, xs)
    D[0, 0, 0] = np.eye(6); f[0, 0, 0] = 0
    u = np.linalg.solve(D, f[..., None])[..., 0]
    pair = -np.einsum('...i,...i->...', f.conj(), u).real                 # energy between two swollen A voxels
    x = np.einsum('...ij,...j->...i', G, u)                               # contact stretches, by the A end
    toR = lambda z: np.fft.ifftn(z, axes=(0, 1, 2)).real
    xA = toR(x); xB = toR(x * P)
    pair = toR(pair)
    star = nn.ravel()
    xsB = toR(np.broadcast_to(xs, x.shape) * P)                           # which contact of which B is the longer one
    eA = xA.copy(); eA[0, 0, 0] -= star; eB = xB - xsB
    EA = 0.5 * np.einsum('...i,ij,...j->...', eA, W, eA); EB = 0.5 * np.einsum('...i,ij,...j->...', eB, W, eB)
    tA = 0.75 * xA @ star; tB = 0.75 * xB @ star                          # volume change per volume: the common part of the stretches
    idx = np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing='ij'), -1); idx = (idx + n // 2) % n - n // 2
    rA = np.linalg.norm(idx @ net.cell, axis=-1); rB = np.linalg.norm(idx @ net.cell + net.pos[1], axis=-1)
    r = np.concatenate([rA.ravel(), rB.ravel()]); E = np.concatenate([EA.ravel(), EB.ravel()]); t = np.concatenate([tA.ravel(), tB.ravel()])
    return r, E, t, pair, idx @ net.cell


if __name__ == "__main__":
    out['bend_over_stretch_alike_in_all_directions'] = even
    for name, kb in (('soft bends, 0.05', 0.05), (f'alike in all directions, {even:.3f}', even), ('stiff bends, 2', 2.0)):
        W = W_of(1.0, kb); mo = moduli(W); K = mo['K']
        row = dict(bulk_over_shear=K / mo['G'], unevenness_of_shear=mo['alike'], moduli=mo)
        n = 48
        r, E, t, pair, RR = swollen(n, W)
        N = len(r)
        far = r > 1.5                                                        # beyond the first neighbours
        # displaced volume, with the periodic net's even share put back
        order = np.argsort(r); rs = r[order]
        dv = V * t
        # inside R: sum of dv + R-part of the even share; ask that the sum over a wide shell is flat
        sel = (r > 1.5) & (r < 14)
        swell = float(V * t[r < 1.5].sum() + 0.0)
        b = -float((V * t).sum() - 0)                                        # nought by construction
        tot = swell / (1 - (r < 1.5).sum() / N)                              # even share: every voxel lost swell/N
        dv = dv + tot / N
        row['swelling_of_electron_and_first_neighbours'] = float(dv[r < 1.5].sum())
        row['sum_of_volume_changes_in_shells_over_swelling'] = {f'{a}-{b2}': float(dv[(r >= a) & (r < b2)].sum() / dv[r < 1.5].sum()) for a, b2 in ((1.5, 3), (3, 5), (5, 8), (8, 12), (12, 18))}
        row['running_sum_of_volume_over_swelling'] = {R: float(dv[r < R].sum() / dv[r < 1.5].sum()) for R in (1.5, 2, 3, 4, 6, 8, 12, 16)}
        row['share_of_squeeze_in_the_energy_outside'] = float((0.5 * K * V * (dv[far] / V) ** 2).sum() / E[far].sum())
        row['share_of_squeeze_by_shell'] = {f'{a}-{b2}': float((0.5 * K * V * (dv[(r >= a) & (r < b2)] / V) ** 2).sum() / E[(r >= a) & (r < b2)].sum()) for a, b2 in ((1.5, 3), (3, 6), (6, 12), (12, 20))}
        row['share_of_all_energy_beyond_first_neighbours'] = float(E[far].sum() / E.sum())
        row['of_the_energy_outside_the_electrons_voxel_within_3_hops'] = float(E[(r > 0.5) & (r <= 3)].sum() / E[r > 0.5].sum())
        row['of_the_energy_beyond_first_neighbours_within_3_hops'] = float(E[far & (r <= 3)].sum() / E[far].sum())
        x, y, z = [], [], []
        for a in np.arange(3, 14, 1.0):
            s = (r >= a) & (r < a + 1); x.append(np.exp(np.log(r[s]).mean())); y.append(E[s].mean() / V); z.append(np.sqrt((t[s] ** 2).mean()))
        row['power_of_energy_per_volume_3_to_14_hops'] = slope(x, y)
        row['power_5_to_14'] = slope(x[2:], y[2:])
        # two swollen voxels, both of kind A
        d = np.linalg.norm(RR, axis=-1).ravel(); p = pair.ravel(); p = p - 0
        rows = []
        for a in np.arange(3, 14, 1.0):
            s = (d >= a) & (d < a + 1); rows.append((np.exp(np.log(d[s]).mean()), np.sqrt((p[s] ** 2).mean()), p[s].min(), p[s].max(), p[s].mean()))
        rows = np.array(rows)
        row['two_swollen_voxels'] = dict(power=slope(rows[:, 0], rows[:, 1]), power_5_to_14=slope(rows[2:, 0], rows[2:, 1]), at=rows[:, 0].tolist(), root_mean_square=rows[:, 1].tolist(), least=rows[:, 2].tolist(), most=rows[:, 3].tolist(), mean=rows[:, 4].tolist())
        out['M1 ' + name] = row

    json.dump(out, open('out/squeeze_solid.json', 'w'), indent=1, default=float)
    print(json.dumps(out, indent=1, default=float))
