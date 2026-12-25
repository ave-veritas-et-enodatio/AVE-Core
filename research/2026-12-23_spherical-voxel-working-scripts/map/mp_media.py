"""Q1009, Q1010: voxels with a size of their own (M3), and a kept count that voxels can take up (M4). Four-port net, still fields and levels."""
import json
import numpy as np
from mp_lib import *

net = four(); nn = net.vec; V = net.V; C = 6 * V / net.z; L = 4 / np.sqrt(3)
sh = np.array([c[2] for c in net.contacts])
out = {}


def green(n, ground=0.0):
    """answer phi of the net to one unit at a voxel A; links of strength C, a store 'ground' to earth at every voxel; A and B values, cell by cell"""
    m = np.fft.fftfreq(n); kc = np.stack(np.meshgrid(m, m, m, indexing='ij'), -1)
    f = np.exp(2j * np.pi * (kc @ sh.T)).sum(-1)
    a = 4 * C + ground
    den = a * a - (C * abs(f)) ** 2
    if ground == 0:
        den[0, 0, 0] = 1
    pA, pB = a / den, C * f.conj() / den                                  # B's value with B counted from its own cell
    if ground == 0:
        pA[0, 0, 0] = pB[0, 0, 0] = 0
        lift = 1 / (16 * C * n ** 3)                                      # the k = 0 pattern A up, B down
    else:
        lift = 0
    A = np.fft.ifftn(pA).real + lift; B = np.fft.ifftn(pB).real - lift
    idx = np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing='ij'), -1); idx = (idx + n // 2) % n - n // 2
    best = None
    for flip in (0, 1):
        B2 = np.roll(B[::-1, ::-1, ::-1], 1, (0, 1, 2)) if flip else B
        q = np.stack([C * (A - np.roll(B2, tuple(-s), (0, 1, 2))) for s in sh], -1)
        d = q.sum(-1) + ground * A; d[0, 0, 0] -= 1
        e = abs(d).max()
        if best is None or e < best[0]:
            best = (e, B2, q)
    return A, best[1], best[2], idx, best[0]


def levels(k, lam, path):
    """lam: range asked for; path: lengthwise coil on a contact in units of lam^2/C (1 is the matched case, c = 1)"""
    Cg = V / lam ** 2; Lc = path * lam ** 2 / C
    D, K = net.D(k), net.K(k)
    M = np.linalg.inv(C * D @ D.conj().T + Cg * np.eye(2))
    T = C * np.eye(4) - C * D.conj().T @ M @ D * C                          # the voxels' own numbers follow
    P = K.conj().T @ K / L + np.eye(4) / Lc
    return np.sqrt(np.sort(np.linalg.eigvals(np.linalg.solve(T, P)).real))


if __name__ == "__main__":
    # ------------------------------------------------------------ M3
    n = 64
    A, B, q, idx, err = green(n)
    RA = idx @ net.cell; rA = np.linalg.norm(RA, axis=-1); RB = RA + net.pos[1]; rB = np.linalg.norm(RB, axis=-1)
    Ginf = 0.4482203943 / C                                                  # endless net, at the voxel itself
    shift = Ginf - A[0, 0, 0]
    bgfix = lambda r: -r ** 2 / (6 * 2 * n ** 3 * V)                          # the even background's own share, taken off
    sizeA = A + shift + bgfix(rA); sizeB = B + shift + bgfix(rB)
    x, y, e = [], [], []
    mid = RA[..., None, :] + nn / 2; rm = np.linalg.norm(mid, axis=-1)
    Ebg = -mid / (3 * 2 * n ** 3 * V); qc = q - C * np.einsum('...ij,ij->...i', Ebg, nn)
    en = qc ** 2 / (2 * C)
    for a in np.arange(3, 16, 1.0):
        s = (rA >= a) & (rA < a + 1); t = (rm >= a) & (rm < a + 1)
        x.append(np.exp(np.log(rA[s]).mean())); y.append(sizeA[s].mean()); e.append((np.exp(np.log(rm[t]).mean()), en[t].mean()))
    e = np.array(e)
    iA = np.unravel_index(np.argmin(abs(rA - 5) + 100 * (abs(rA - 5) > .7)), rA.shape); r5 = float(rA[iA]); g = float(sizeA[iA])
    two = lambda s: 1 / (Ginf + s * g) - 1 / Ginf                             # sizes held: S^2/(G0 +- G) against twice S^2/2G0
    force = lambda s: -s * g                                                 # push held: -F^2 (+-) G
    count = lambda s: s * g                                                  # count held: +q^2 (+-) G
    out['M3'] = dict(solve_error=err, power_of_size=slope(x, y), power_of_energy_per_volume=slope(e[:, 0], e[:, 1]), distance=r5,
                     change_of_energy_two_alike=dict(sizes_held=two(+1), push_held=force(+1), count_held=count(+1)),
                     change_of_energy_two_opposite=dict(sizes_held=two(-1), push_held=force(-1), count_held=count(-1)))
    # its wave: one number on each voxel, with an inertia, links C: slowest branch
    k = 1e-3 * dirs(20, 9)
    w = [np.sqrt(C * (4 - abs(np.exp(1j * nn @ q0).sum()))) / 1e-3 for q0 in k]
    out['M3']['its_own_long_wave_speed'] = [float(min(w)), float(max(w))]

    # ------------------------------------------------------------ M4: range, light's lowest rate, push-pull wave
    out['M4'] = {}
    for lam in (3.0, 6.0):
        Cg = V / lam ** 2
        A, B, q, idx, err = green(64, Cg)
        s = (rA > 1.5 * lam) & (rA < 5 * lam) & (rA < 24)
        p = np.polyfit(rA[s], np.log(rA[s] * A[s]), 1)
        fe = (q ** 2 / (2 * C)); se = Cg * A ** 2 / 2; seB = Cg * B ** 2 / 2
        row = dict(solve_error=err, range_asked=lam, range_found=float(-1 / p[0]))
        # squeeze energy against field energy by distance
        sq = {}
        for a, b in ((1, 2), (2, 3), (4, 5), (8, 9), (12, 13)):
            t = (rm >= a) & (rm < b); u = (rA >= a) & (rA < b); v = (rB >= a) & (rB < b)
            dens = (se[u].sum() + seB[v].sum()) / (u.sum() + v.sum()) / V; fd = fe[t].mean() * 2 / V
            rr = (a + b) / 2; sq[f'{a}-{b}'] = [float(dens / fd), float((rr / lam) ** 2 / (1 + rr / lam) ** 2)]
        row['squeeze_over_field_found_and_formula'] = sq
        sh_in = {R: float(1 - (Cg * (A[rA < R].sum() + B[rB < R].sum()))) for R in (3, 6, 12, 18)}
        row['count_left_inside'] = sh_in
        for path in (1.0, 100.0):
            k0 = levels(np.array([1e-6, 0, 0]), lam, path)[:3]
            kk = np.array([0.01, 0.02, 0.03]); lv = np.array([levels(np.array([q0, 0, 0]), lam, path)[:3] for q0 in kk])
            row[f'path_{path:g}'] = dict(lowest_rates=k0.tolist(), one_over_range=1 / lam,
                                         speeds_squared=[float(np.polyfit(kk ** 2, np.sort(lv, 1)[:, i] ** 2, 1)[0]) for i in range(3)])
        out['M4'][f'range {lam:g}'] = row
    own = 1.973269804e-7 / 510998.95                                          # hbar c / m c^2 in metres
    hc = 1.973269804e-7
    out['M4']['bounds'] = dict(own_length=own, range_for_1e_18_eV=hc / 1e-18, squeeze_over_field_at_own_length_1e_18=(own / (hc / 1e-18)) ** 2,
                               range_for_1e_14_eV=hc / 1e-14, squeeze_over_field_at_own_length_1e_14=(own / (hc / 1e-14)) ** 2)
    json.dump(out, open('out/media.json', 'w'), indent=1, default=float)
    print(json.dumps(out, indent=1, default=float))
