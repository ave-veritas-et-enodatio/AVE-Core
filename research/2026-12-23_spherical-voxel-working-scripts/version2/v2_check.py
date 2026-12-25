"""The independent check's points on section 9YB (audit thread, 2026-12-25, 21:41Z), tested again. Writes out/check.json.

1. walls as thick as one share of the distance between the generating points, or between the centers of mass: light's speed by direction
2. all coils alike instead of mu0 T / s
3. light's wall voltages against those that are a difference of one number per voxel
5. the two waves part on a net in good order: by how much, at the next step beyond long waves
"""
import time
from v2_lib import *
from fc_lib import Sheets, across, along, disordered, speeds, DIRS

LOOK = list(DIRS.values()) + [(0, 1, 0), (0, 0, 1), (1, -1, 0), (0, 1, 1), (1, 0, 1), (.8, -.36, .48)]


def centers(f):
    """each voxel's center of mass, from pyramids over its walls"""
    m, vol = np.zeros((f.N, 3)), np.zeros(f.N)
    for w in f.walls:
        c = w.poly.mean(0)
        for i, T in (w.a, w.b):
            sh = np.array(T) @ f.cell
            x0 = f.pts[i] + sh
            for a, b in zip(w.poly, np.roll(w.poly, -1, 0)):
                v = abs((c - x0) @ np.cross(a - x0, b - x0)) / 6
                m[i] += v * ((x0 + a + b + c) / 4 - sh)
                vol[i] += v
    return m / vol[:, None]


def spread(f, th):
    e, m = across(f, th), along(Sheets(f, 2), th)
    v = np.array([np.sqrt(speeds(e, m, u)) for u in LOOK])
    return dict(index2=[float((v ** -2.).min()), float((v ** -2.).max())], speed_spread=float(np.ptp(v) / v.mean()))


if __name__ == '__main__':
    t0 = time.time()
    res = dict(foams=[])
    for f in [fc.kelvin(), fc.weaire_phelan()] + [disordered(s, 20) for s in (1, 2, 3)] + [disordered(s, 20, 3) for s in (1, 2, 3)]:
        x = centers(f)
        h2 = np.array([np.linalg.norm(x[w.b[0]] + np.array(w.b[1]) @ f.cell - x[w.a[0]] - np.array(w.a[1]) @ f.cell) for w in f.walls])
        n = Lumps(f)
        row = dict(foam=f.name, generating_points=spread(f, n.h), centers_of_mass=spread(f, h2))
        for name, L in (('coils_by_area', n.L), ('coils_alike', np.full(n.ns, np.exp(np.log(n.L).mean())))):
            v = []
            for u in LOOK:
                k = 1e-3 * np.array(u) / np.linalg.norm(u)
                s = np.sort(np.linalg.svd(n.D1(k) / np.sqrt(n.C)[None, :] / np.sqrt(L)[:, None], compute_uv=False))
                v.append(s[s > 1e-9][:2] / 1e-3)
            row[name] = float(np.ptp(v) / np.mean(v))
        # light's voltages in the store's own measure against all differences of one number per voxel
        k = 1e-2 * np.array((.36, .48, .8))
        w, V = np.linalg.eigh(n.matrix(k))
        light = V[:, np.argsort(w)[n.nv:n.nv + 2]]
        G = np.sqrt(n.C)[:, None] * n.D0(k)
        Q_, _ = np.linalg.qr(G)
        row['light_as_difference_of_potentials'] = float(np.linalg.norm(Q_.conj().T @ light) ** 2)
        row['beats_of_light_over_k'] = (np.sqrt(np.sort(w)[n.nv:n.nv + 2]) / 1e-2).tolist()
        res['foams'].append(row)
        print({k_: (float(f'{v_:.3g}') if isinstance(v_, float) else v_) for k_, v_ in row.items()}, round(time.time() - t0, 1), 's', flush=True)
    part = []
    n = Lumps(fc.kelvin())
    sh = Sheets(fc.kelvin(), 2)
    for u in LOOK[:4]:
        k = np.array(u) / np.linalg.norm(u)
        got = {}
        for q in (.1, .2):
            s = np.sort(np.linalg.svd(n.D1(q * k) / np.sqrt(n.C)[None, :] / np.sqrt(n.L)[:, None], compute_uv=False))
            s = s[s > 1e-9][:2] / q
            w = np.sqrt(sh.waves(q * k, n.h, 3)[1:]) / q * np.sqrt(2)
            got[str(q)] = dict(lumps_parting=float((s[1] - s[0]) / q ** 2), lumps_slowing=float((1 - s.mean()) / q ** 2), walls_parting=float((w[1] - w[0]) / q ** 2), walls_slowing=float((1 - w.mean()) / q ** 2))
        part.append(dict(direction=list(u), **got))
        print(part[-1])
    # by hand: a burst at 250 keV to 1 MeV from 1e10 years away keeps its polarization if the two waves differ by less than a quarter turn
    worst = max(p['0.1']['walls_parting'] for p in part)
    for E in (.25e6, 1e6):
        om = E * Q / HBAR
        lim = np.sqrt(np.pi / 2 / (om * 3.16e17 * worst)) * C / om
        print(E, 'eV: spacing under', lim)
        part.append(dict(photon_eV=E, spacing_under_m=float(lim)))
    res['parting_on_kelvins'] = part
    save('check', res)
    print(round(time.time() - t0, 1), 's')
