"""Lines Q816, Q817 and Q824 (section 9HB). Writes out/light.json.
Q816: what a filled sea does to light's plane if the two hands sit at different wave numbers. Q817 and Q824: arithmetic.
Lengths in voxel spacings, energies in hops. Nothing is stepped in time. Run as: python3 gr_light.py"""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ALPHA, D, HBARC = 1 / 137.035999, 5e-28, 1.973269804e-16       # HBARC in GeV m
YEAR, LIGHTYEAR = 3.15576e7, 9.4607e15


def slab(K, N=240):
    """Sideways response of the filled sea in e^2/h for each voxel spacing, from the sum over wave numbers, and the count slice by slice."""
    k = (np.arange(N) + .5) / N * 2 * np.pi - np.pi
    kx, ky = np.meshgrid(k, k, indexing='ij')
    out = []
    for kz in k:
        d = np.array([np.sin(kx), np.sin(ky), 2 + np.cos(K) - np.cos(kx) - np.cos(ky) - np.cos(kz)])
        dx = np.array([np.cos(kx), 0 * kx, np.sin(kx)])
        dy = np.array([0 * kx, np.cos(ky), np.sin(ky)])
        r = np.sqrt((d ** 2).sum(0))
        out.append(float((d * np.cross(dx, dy, axis=0)).sum(0).__truediv__(r ** 3).sum() * (2 * np.pi / N) ** 2 / (4 * np.pi)))
    return np.array(out).sum() / N, np.array(out)


def layers(kx, ky, q, w, K=np.pi / 3, phase=0.):
    """The same net with a ripple w cos(2Kz) on its last part, three voxels to a period: 6 by 6."""
    sx, sy, sz = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.])
    H = np.zeros((6, 6), complex)
    for z in range(3):
        m = 2 + np.cos(K) - np.cos(kx) - np.cos(ky) + w * np.cos(2 * K * z + phase)
        H[2 * z:2 * z + 2, 2 * z:2 * z + 2] += np.sin(kx) * sx + np.sin(ky) * sy + m * sz
        zz = (z + 1) % 3
        t = -.5 * sz * (np.exp(1j * q) if zz == 0 else 1)      # q is the phase over one period of three voxels
        H[2 * z:2 * z + 2, 2 * zz:2 * zz + 2] += t
        H[2 * zz:2 * zz + 2, 2 * z:2 * z + 2] += t.conj().T
    return H


def count(w, q, M=36, phase=0.):
    """The whole number that gives the sideways response of three filled levels at one q (Fukui, Hatsugai and Suzuki)."""
    k = 2 * np.pi * np.arange(M) / M
    U = np.array([[np.linalg.eigh(layers(a, b, q, w, phase=phase))[1][:, :3] for b in k] for a in k])
    L = lambda A, B: (lambda z: z / abs(z))(np.linalg.det(np.einsum('abij,abik->abjk', A.conj(), B)))
    Ux, Uy = L(U, np.roll(U, -1, 0)), L(U, np.roll(U, -1, 1))
    return float(np.angle(Ux * np.roll(Uy, -1, 0) / np.roll(Ux, -1, 1) / Uy).sum() / (2 * np.pi))


def rest(w, phase=0.):
    """Half the least distance between filled and empty levels, near the two waves."""
    best = (9., 0.)
    qs = np.linspace(-np.pi, np.pi, 721)
    for it in range(4):
        v = [(float(np.diff(np.linalg.eigvalsh(layers(0., 0., q, w, phase=phase))[2:4])[0] / 2), q) for q in qs]
        best = min(v)
        qs = np.linspace(best[1] - 2 * (qs[1] - qs[0]), best[1] + 2 * (qs[1] - qs[0]), 81)
    return best[0]


res = {}
sky = math.radians(.277) / (13.8e9 * LIGHTYEAR)
rows = []
for K in (.5, 1., 1.5):
    s, per = slab(K)
    turn = ALPHA * s / D                                        # Z0 sigma / 2 with Z0 e^2/h = 2 alpha
    rows.append(dict(K=K, response=s, by_head=K / math.pi, off=abs(abs(s) / (K / math.pi) - 1), turn_rad_per_m=abs(turn), over_sky=abs(turn) / sky, slices=sorted({round(float(x)) for x in per[np.abs(np.abs(2 * np.pi * (np.arange(240) + .5) / 240 - np.pi) - K) > .1]})))
res['Q816_turning'] = rows
res['Q816_sky_rad_per_m'] = sky
res['Q816_largest_K_an_electron_alone_may_have'] = sky * D * math.pi / ALPHA
rp = []
for ph in (0., .7):
    for w in (.02, .04, .08):
        rp.append(dict(phase=ph, w=w, rest=rest(w, ph), over_half_w=rest(w, ph) / (w / 2)))
res['Q816_ripple_rest_rate'] = rp
res['Q816_response_with_ripple_per_three_voxels'] = [dict(w=w, q=q, phase=ph, count=count(w, q, phase=ph)) for w in (.1, .3) for q in (-2.5, -1., 0., 1.7, 3.) for ph in (0., .7)]
res['Q816_response_without_ripple_per_three_voxels'] = 3 * 2 * (math.pi / 3) / (2 * math.pi)
s1 = slab(1.)[0]
res['Q816_family'] = dict(electron=s1, down=3 * s1 / 9, up=3 * 4 * slab(-1.)[0] / 9 * -1, total=s1 + 3 * s1 / 9 - 3 * 4 * s1 / 9)

# Q817: the coat's overtones, from the saved figures of section 9AN
o = json.load(open(os.path.join(HERE, '..', 'coatlight', 'others.json')))
t = json.load(open(os.path.join(HERE, '..', 'coatlight', 'tie_12_10.json')))
low = sorted(set(round(x, 6) for x in o['lowest others']))
me, MW = .51099895e-3, 80.369
now = t['the same in electrons']
need = MW / me
soft = t['stiffness of the depth']
f = lambda S: now * math.sqrt((1 - math.cos(math.pi / S)) * S / ((1 - math.cos(math.pi / 43)) * 43)) if S < 1e6 else now * math.sqrt((math.pi / S) ** 2 / 2 * S / ((1 - math.cos(math.pi / 43)) * 43))
S = 43.
while f(S) > need:
    S *= 1.01
res['Q817'] = dict(overtones=low, second_over_first=low[1] / low[0], third_over_first=low[2] / low[0], first_in_electrons_43_sheets=now, W_in_electrons=need, sheets_if_one_over_S=43 * now / need, sheets_at_lights_measured_strength=S, second_GeV=MW * low[1] / low[0], limit_GeV=6000., limit_over_W=6000 / MW)

# Q824: a proton's three strands and an electron's ending in one voxel, as a four-wave term kappa (hbar c) d^2
mp, mpi, W0, tau = .938272, .134977, .13, 2.4e34
scale = HBARC / D
for A, name in ((1., 'bare'), (2.5, 'with the growth on the way out')):
    gam = mp / (32 * math.pi) * (1 - mpi ** 2 / mp ** 2) ** 2 * (A * W0 / scale ** 2) ** 2
    years = 6.582119569e-25 / gam / YEAR
    kap = math.sqrt(years / tau)
    res['Q824_' + name] = dict(voxel_scale_GeV=scale, years_at_full_strength=years, strength_allowed=kap, sheets=math.log(1 / kap) / (4 * math.log(1 / .46)))
json.dump(res, open(os.path.join(HERE, 'out', 'light.json'), 'w'), indent=1)
print(json.dumps(res, indent=1))
