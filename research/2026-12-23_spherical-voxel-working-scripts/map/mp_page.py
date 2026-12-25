"""A few more figures for the note and the page, worked after the lines: how far off light's speed is for shorter waves, what one voxel misreads there,
the parts in farads and henries, the four-by-four sign table that is the map at one voxel, and more units of a voxel's own."""
import json
import numpy as np
from mp_lib import *

out = {}
net = four(); nn = net.vec
C = 6 * net.V / net.z; L = C                                            # in eps0 d and mu0 d
dd = np.vstack([dirs(200, 7), [[1, 0, 0]], nn[:1], [[1, 1, 0] / np.sqrt(2)]])


def waves(k):
    K = net.K(k)
    w, v = np.linalg.eigh(K.conj().T @ K)
    return np.sqrt(np.maximum(w[-2:], 0) / (L * C)), v[:, -2:]


rows = {}
for hops in (4, 6, 10, 30, 100, 1000):
    kd = 2 * np.pi / hops; slow = []; one = []; two = []
    for u in dd:
        w, v = waves(kd * u); slow += list(1 - w / kd)
        for e in v.T:
            E0 = 0.75 * nn.T @ e
            FA = 0.75 * nn.T @ (e * np.exp(1j * nn @ (kd * u) / 2)); FB = 0.75 * nn.T @ (e * np.exp(-1j * nn @ (kd * u) / 2))
            pair = (FA + FB * np.mean(np.exp(1j * nn @ (kd * u)))) / 2
            one.append(np.linalg.norm(FA - E0) / np.linalg.norm(E0)); two.append(np.linalg.norm(pair - E0) / np.linalg.norm(E0))
    rows[hops] = dict(light_too_slow_by=[float(min(slow)), float(max(slow))], one_voxel_misreads_the_field_by_up_to=float(max(one)), with_its_four_neighbours=float(max(two)))
out['by_wavelength_in_hops'] = rows

eps0, mu0, c, hbar, e, kB = 8.8541878188e-12, 1.25663706127e-6, 299792458.0, 1.054571817e-34, 1.602176634e-19, 1.380649e-23
for d in (3.5e-29,):
    Cf, Lh = C * eps0 * d, L * mu0 * d; t = d / c; En = hbar / t
    out['parts_at_%g' % d] = dict(capacitor_F=Cf, coil_H=Lh, root_L_over_C_ohm=float(np.sqrt(Lh / Cf)), rate_of_one_coil_and_one_capacitor=float(1 / np.sqrt(Lh * Cf)), in_c_over_d=float(1 / np.sqrt(L * C)))
    out['voxel_units_at_%g' % d] = dict(time_s=t, energy_J=En, current_A=e / t, force_N=En / d, temperature_K=En / kB, weight_kg=En / c ** 2)
    out['most_energetic_light_seen'] = {f'{E:g} eV': dict(kd=E * e * d / (hbar * c), hops_to_a_wave=2 * np.pi * hbar * c / (E * e * d), too_slow_by_up_to=(E * e * d / (hbar * c)) ** 2 / 13.5) for E in (1e15, 2.5e15)}

# the map at one voxel: four ports in the order of the test note
n = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / S3
H = np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]])
F = np.array([.3, -1.1, .7]); f = n @ F                                  # what the four ports read of a field, counted outward
out['sign_table'] = dict(turns_itself_back=bool(np.allclose(H @ H / 4, np.eye(4))), common_part_of_a_field=float(abs(H[0] @ f)),
                         field_from_the_three_differences=(S3 / 4 * H[1:] @ f).tolist(), field_put_in=F.tolist(), factor=S3 / 4)
json.dump(out, open('out/page.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
