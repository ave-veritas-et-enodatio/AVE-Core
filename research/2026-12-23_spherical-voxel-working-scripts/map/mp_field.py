"""Q1006: one whole unit held on one voxel of the four-port net. Still field, contact by contact.
Sums over all waves of a periodic net of n^3 cells; the even background that such a net needs is taken off by its known field.
Units: d = 1, eps0 = 1, one unit of charge = 1. A contact's capacitor is C = 4/sqrt 3."""
import json
import numpy as np
from mp_lib import *

net = four(); C = 6 * net.V / net.z; nn = net.vec
rcell = 2 * np.pi * np.linalg.inv(net.cell)                              # columns: reciprocal steps


def solve(n):
    m = np.fft.fftfreq(n)
    M = np.stack(np.meshgrid(m, m, m, indexing='ij'), -1)
    f = np.zeros((n, n, n), complex)
    for (i, j, s) in net.contacts:
        f += np.exp(2j * np.pi * (M @ np.array(s)))                       # A to its four B, cell by cell
    # (4 - [[0, f], [f*, 0]]) phi = q/C  on A, nought on B; phi_A = 4 q / (16 - |f|^2), phi_B = conj(f) q / (16 - |f|^2)
    den = 16 - abs(f) ** 2
    den[0, 0, 0] = 1
    pA, pB = 4 / den, np.conj(f) / den
    pA[0, 0, 0] = 0; pB[0, 0, 0] = 0
    A = np.fft.ifftn(pA).real / C; B = np.fft.ifftn(np.conj(pB)).real / C
    # the k = 0 pattern with A up and B down
    A0 = 1 / (8 * 2 * C) * 2 / n ** 3 / 2; A += A0; B -= A0
    # phases: phi_B(R) belongs to the B voxel of cell R
    return A, B


def flows(n):
    A, B = solve(n)
    idx = np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing='ij'), -1)
    idx = (idx + n // 2) % n - n // 2
    rA = idx @ net.cell
    # which orientation of B did the transform give? pick the one that obeys the node law
    best = None
    for flip in (False, True):
        B2 = np.roll(B[::-1, ::-1, ::-1], 1, (0, 1, 2)) if flip else B
        q = np.stack([C * (A - np.roll(B2, tuple(-np.array(s)), (0, 1, 2))) for (_, _, s) in net.contacts], -1)
        div = q.sum(-1); div0 = div[0, 0, 0]; div[0, 0, 0] = 0
        err = abs(div - div.mean()).max()
        if best is None or err < best[0]:
            best = (err, q, div0, B2)
    return best[1], rA, best[0], best[2], A, best[3]


if __name__ == "__main__":
    out = {}
    for n in (32, 64):
        q, rA, err, d0, A, B = flows(n)
        N = 2 * n ** 3
        mid = rA[..., None, :] + nn / 2                                       # middles of the contacts
        r = np.linalg.norm(mid, axis=-1)
        # background: density -1/(N V), field -r/(3 N V)
        Ebg = -mid / (3 * N * net.V)
        qc = q - C * np.einsum('...ij,ij->...i', Ebg, nn)                      # displaced charge without the background
        # common part on the other voxels: outward sum at A (B follows by the sum rule); exact value is the background share
        out[n] = dict(node_law_error=float(err), out_of_the_electrons_voxel=float(d0), own_four_contacts=q[0, 0, 0].tolist())
        e = qc ** 2 / (2 * C)
        Rmax = 0.30 * n * np.linalg.norm(net.cell[0])
        smooth = np.einsum('...ij,ij->...i', mid / (4 * np.pi * r[..., None] ** 3), nn) * C
        full = C / (4 * np.pi * r ** 2)
        miss = abs(qc - smooth) / full
        shells = {}
        for a, b in ((0.4, 0.6), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 8), (8, 10), (10, 14), (14, 20)):
            s = (r >= a) & (r < b)
            if s.any() and b < Rmax:
                shells[f'{a}-{b}'] = dict(contacts=int(s.sum()), worst_miss=float(miss[s].max()), mean_miss=float(miss[s].mean()))
        out[n]['miss_of_coulomb_by_distance'] = shells
        G0 = 0.4482203943                                                     # return sum of the net over 4: 1.7928815771/4
        U = G0 / (2 * C)
        out[n]['energy_total'] = U
        out[n]['energy_total_in_units_of_e2_over_4pi_eps0_d'] = U * 4 * np.pi
        out[n]['energy_from_this_run'] = float(A[0, 0, 0] / 2)
        own = float(e[0, 0, 0].sum()); out[n]['share_on_own_four'] = own / U
        order = np.argsort(r.ravel()); rs = r.ravel()[order]; ce = np.cumsum(e.ravel()[order])
        inside = lambda x: float(ce[np.searchsorted(rs, x) - 1])
        out[n]['share_outside'] = {x: 1 - inside(x) / U for x in (0.6, 1, 2, 3, 4, 6, 8, 10)}
        out[n]['smooth_share_outside'] = {x: (1 / (8 * np.pi * x)) / U for x in (1, 2, 3, 4, 6, 8, 10)}
        out[n]['of_what_is_outside_r_lies_within_2r'] = {x: (inside(2 * x) - inside(x)) / (U - inside(x)) for x in (1, 2, 3, 4, 5, 6, 8) if 2 * x < Rmax}
        # power of the energy per volume
        x, y = [], []
        for a in np.arange(3, 0.9 * Rmax, 1.0):
            s = (r >= a) & (r < a + 1); x.append(a + .5); y.append(float(e[s].mean()))
        out[n]['power_of_energy_per_volume'] = slope(x, y)
    json.dump(out, open('out/field.json', 'w'), indent=1, default=float)
    print(json.dumps(out, indent=1, default=float))
