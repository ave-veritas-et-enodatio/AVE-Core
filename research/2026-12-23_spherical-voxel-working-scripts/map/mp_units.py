"""Q1011, the table of natural units, and two checks added after: the common part with the even background taken off, and the
swollen ball in AVE-Core's solid (K = 2G). Arithmetic on measured numbers: CODATA 2022, https://physics.nist.gov/cuu/Constants/Table/allascii.txt"""
import json
import numpy as np
from mp_lib import four
from mp_field import flows

pi = np.pi
c, h, e, kB = 299792458.0, 6.62607015e-34, 1.602176634e-19, 1.380649e-23     # exact by definition of the SI
hb = h / (2 * pi)
al, me, G = 7.2973525643e-3, 9.1093837139e-31, 6.67430e-11                    # measured
Z0 = 4 * pi * al * hb / e ** 2; eps0 = 1 / (Z0 * c)
out = {}

# ---------------------------------------------------------------- electron units: hbar = c = m_e = e = 1
L = hb / (me * c); T = L / c; E = me * c ** 2; V = E / e
U = dict(length_m=L, time_s=T, rate_per_s=1 / T, energy_J=E, energy_eV=E / e, weight_kg=me, charge_C=e, voltage_V=V, current_A=e / T,
         impedance_ohm=hb / e ** 2, field_V_per_m=V / L, magnetic_field_T=me ** 2 * c ** 2 / (e * hb), force_N=E / L, temperature_K=E / kB,
         energy_per_volume_J_per_m3=E / L ** 3, flux_per_radian_Wb=hb / e)
out['electron_units_in_SI'] = U
out['seen_in_electron_units'] = dict(
    impedance_of_free_space=Z0 / U['impedance_ohm'], four_pi_alpha=4 * pi * al, eps0=eps0 * V * L / e,
    hydrogen_radius=1 / al, hydrogen_binding=al ** 2 / 2, muon=206.7682827, proton=1836.152673426, tau=3477.23,
    coat_174_GeV=174.10e9 / U['energy_eV'], gravity_G_m2_over_hbar_c=G * me ** 2 / (hb * c), planck_length=np.sqrt(hb * G / c ** 3) / L,
    ave_core_V_yield=np.sqrt(al), ave_core_V_snap=1.0, ave_core_xi_topo=1.0)
out['the_same_in_SI'] = dict(V_yield=np.sqrt(al) * V, V_snap=V, xi_topo_C_per_m=e / L, Z0_ohm=Z0)

# ---------------------------------------------------------------- voxel units: hbar = c = e = 1, d the length
for name, d in (('four ports, 3.5e-29 m', 3.5e-29), ('three ports, 5e-28 m', 5e-28)):
    out['voxel_units_' + name] = dict(time_s=d / c, energy_J=hb * c / d, energy_eV=hb * c / d / e, energy_GeV=hb * c / d / e / 1e9, weight_kg=hb / (c * d), voltage_V=hb * c / d / e,
                                      electrons_weight=d / L, own_length_in_hops=L / d, nepers_from_voxel_to_electron=np.log(L / d), decibels_from_voxel_to_electron=20 * np.log10(L / d),
                                      electrons_rate_turns_in_hops=L / d * 2 * pi)

# ---------------------------------------------------------------- the three sets that agree with themselves, and the one that does not
sets = {}
for name, (ee, zz) in {'e = 1': (1.0, 4 * pi * al), 'Z0 = 1': (np.sqrt(4 * pi * al), 1.0), 'e = sqrt(alpha)': (np.sqrt(al), 4 * pi), 'as printed in the cheat sheet: e = sqrt(alpha) and Z0 = 1': (np.sqrt(al), 1.0)}.items():
    a = ee ** 2 * zz / (4 * pi)
    sets[name] = dict(e=ee, Z0=zz, V_snap=1 / ee, V_yield=np.sqrt(al) / ee, one_over_alpha_that_follows=1 / a, off_by=al / a)
out['sets_of_units'] = sets
out['neper'] = dict(one_neper_in_dB=20 / np.log(10), dB_110_6=110.6 * np.log(10) / 20, dB_176=176 * np.log(10) / 20, dB_199=199 * np.log(10) / 20, dB_21_7=21.7 * np.log(10) / 20)

# ---------------------------------------------------------------- Q1011
d = 3.5e-29
net = four(); Vv = net.V; C = 6 * Vv / net.z
R = L / d
q = dict(own_length_in_hops=R, voxels_in_own_length_cubed=R ** 3 / Vv, voxels_in_a_ball_of_own_length=4 * pi / 3 * R ** 3 / Vv,
         voxels_in_a_ball_of_the_hydrogen_radius=4 * pi / 3 * (R / al) ** 3 / Vv, contacts_in_a_ball_of_own_length=2 * 4 * pi / 3 * R ** 3 / Vv,
         largest_share_on_a_contact_at_own_length=C / (4 * pi * R ** 2), field_outside_own_length_over_weight=al / 2,
         field_outside_a_tenth_of_it=al / 2 * 10, hold_on_one_voxel_in_electron_weights=1.2195047 * al * R)
j = 3.05                                                                  # section 9HG: rms number of lines on a four-port contact at 1/137
q['share_over_jitter'] = q['largest_share_on_a_contact_at_own_length'] / j
out['Q1011'] = q
# a second-order squeeze: the field's own energy per volume against a voxel's own energy per volume (by likeness: a voxel as stiff as hbar c / d^4)
out['second_order'] = dict(energy_per_volume_at_own_length_J_per_m3=al / (8 * pi) * U['energy_per_volume_J_per_m3'], over_voxels_own=al / (8 * pi) * (d / L) ** 4, one_hop_from_a_held_charge=al / (8 * pi))

# ---------------------------------------------------------------- added after: Q1006, first clause, with the even background off
n = 48
qf, rA, err, d0, A, B = flows(n)
N = 2 * n ** 3
mid = rA[..., None, :] + net.vec / 2
qc = qf + C * np.einsum('...ij,ij->...i', mid / (3 * N * Vv), net.vec)
inside = np.linalg.norm(rA, axis=-1) < 0.3 * n * np.linalg.norm(net.cell[0])
sA = qc.sum(-1) - 0.0
sB = sum(np.roll(qc[..., i], tuple(np.array(s)), (0, 1, 2)) for i, (_, _, s) in enumerate(net.contacts))   # inflow at B, contact by contact
# the background is known in place only away from the seam of the periodic box, so look inside it
own = float(sA[0, 0, 0]); sA[0, 0, 0] = 0
out['common_part_with_background_off'] = dict(cells=n ** 3, out_of_the_electrons_voxel=own, largest_on_other_A=float(abs(sA[inside]).max()), largest_on_B=float(abs(sB[inside]).max()), without_taking_it_off=float(err), one_over_N=1 / N)

# ---------------------------------------------------------------- added after: Eshelby's swollen ball where K = 2G
def ball(K, G):
    ec = 3 * K / (3 * K + 4 * G)                                             # what is left of the wished swelling
    ein = 4.5 * K * (1 - ec) ** 2; eout = 6 * G * ec ** 2
    return dict(left_of_the_swelling=ec, share_of_energy_outside=eout / (ein + eout))
r = np.linspace(1, 400, 4_000_001); s = r ** -4.0
out['swollen_ball_K_2G'] = dict(**ball(2.0, 1.0), of_that_within_twice_the_radius=1 - 1 / 8)
out['side_push_over_pull_and_power_of_stress'] = {'solid, 1/2': -3.0, 'ropes, 0': -2.0, 'lines of force, 1': -4.0}
json.dump(out, open('out/units.json', 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
