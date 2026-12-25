"""Q1909 to Q1911, and the numbers of the table of parts: the loads across light's line, the pair clamp in level and in rate, the bend of the line, what
timing allows, the line's noise, the ties to the vacuum's bias, and where each simple law is off by 1 per cent. Printed formulas, integrals and arithmetic."""
from ci_lib import *
import mpmath as mp
from scipy.integrate import quad
from scipy.optimize import brentq

out = {}
light = json.load(open(os.path.join(HERE, 'out', 'light.json')))
GEV = 1e9 * Q
WD = C / D                                                                   # c/d in radians a second

# ---------------------------------------------------------------- Q1909: the loads
f2 = lambda x: x * (1 - x)


def one_load(Q2):
    """growth of light's coupling by one pair wave of charge 1 against the squared wave number in units of its own (hbar k / m c)^2: one loop"""
    return 2 * ALPHA / np.pi * quad(lambda x: f2(x) * np.log1p(Q2 * f2(x)), 0, 1, epsabs=0, epsrel=1e-12)[0]


def its_slope(Q2):
    """the same for each neper of the squared wave number, over its last value alpha/3 pi"""
    return 6 * quad(lambda x: f2(x) * Q2 * f2(x) / (1 + Q2 * f2(x)), 0, 1, epsabs=0, epsrel=1e-12)[0]


half = brentq(lambda q: its_slope(q * q) - .5, .1, 30)
ML = dict(electron=.51099895e-3, muon=.1056583755, tau=1.77693)              # GeV, PDG 2026
had_bp = lambda q: .0023092 * np.log1p(3.9925370 * q * q)                    # Burkhardt and Pietrzyk's fit under 0.7 GeV, as printed in arXiv:2209.03234
pade = lambda x: 4 * np.pi * ALPHA * (.102226 * x + .040299 * x ** 2) / (1 + 2.074048 * x + .342168 * x ** 2 - .002788 * x ** 3)      # arXiv:2511.01623, from 0.25 GeV^2
assert abs(pade(1.) - 382.9e-5) < 2e-6 and abs(pade(.5) - 264.0e-5) < 1e-5   # its own table, 382.9(2.3) and 264.0(2.2)
lep = lambda q: sum(one_load((q / m) ** 2) for m in ML.values())
one = {nm: brentq(lambda q: lep(q) + h(q * q if nm == 'lattice' else q) - .01, .02, 3) for nm, h in (('fit to data', had_bp), ('lattice', pade))}
q1 = one['fit to data']
# in coordinate space: the push between two charges, 1 per cent over Coulomb's law far off (Uehling)
ue = lambda r: 2 * ALPHA / (3 * np.pi) * quad(lambda u: np.exp(-2 * r * u) * (1 + 1 / (2 * u * u)) * np.sqrt(u * u - 1) / u ** 2 * 1, 1, np.inf, limit=400)[0]
out['Q1909'] = dict(half_slope_at_electron_weights=float(half), half_slope_at_of_electron_length=float(1 / half),
                    one_per_cent_at_GeV=one, one_per_cent_at_m=float(HBAR * C / (q1 * GEV)),
                    parts_there=dict({n: float(one_load((q1 / m) ** 2)) for n, m in ML.items()}, hadrons=float(had_bp(q1))),
                    lone_wave_of_light='w^2 - c^2 k^2 = 0 at every beat: the load answers with its value at rest, which is part of eps0 already',
                    potential_up_at_one_tenth_and_one_electron_length=[float(ue(.1)), float(ue(1.))])

# ---------------------------------------------------------------- Q1910: the pair clamp
g = lambda gam: 4 / np.pi * quad(lambda y: np.sqrt((1 - y * y) / (1 + gam ** 2 * y * y)), 0, 1, epsabs=0, epsrel=1e-12)[0]     # Brezin and Itzykson 1970
g_half = brentq(lambda x: g(x) - .5, 1, 20)
pre = (Q * ES) ** 2 / (4 * np.pi ** 3 * HBAR ** 2 * C)                       # pairs for each cubic meter and second at E_S, before the exponential
VT = 1e-18 * 1e-14
first = brentq(lambda x: np.log(pre * VT * x * x) - np.pi / x, .01, .5)
tenfold = (np.pi / first + 2) / np.log(10)                                   # powers of ten in the rate for each neper in the field
ec = lambda z: -2 / mp.sin(z) ** 2 * (1 - z * mp.cot(z)) + mp.mpf(2) / 3     # second derivative of z cot z - 1 + z^2/3


def small_extra(x, delta=.6):
    """small-signal capacitance along a steady field E = x E_S, less 1: one loop, exact in the field, the path of the integral turned off the real axis"""
    r = mp.expj(delta)
    f = lambda t: mp.exp(-t * r) * (ec(x * t * r) if abs(x * t) > 1e-3 else -12 * (x * t * r) ** 2 / 45 - 60 * (x * t * r) ** 4 / 945) / t
    return float(-(mp.mpf(ALPHA) / (2 * mp.pi)) * mp.re(mp.quad(f, [0, .01, .1, .5, 1, 2, 4, 8, 16, 32, 64])))


along_b = lambda x: ALPHA / (3 * np.pi) * quad(lambda u: np.exp(-u) * (x * u / np.tanh(x * u) - 1) / u, 0, np.inf, limit=300)[0]     # capacitance along a steady flux
BS = ES / C
b1 = brentq(lambda x: along_b(x) - .01, 1, 100)
out['Q1910'] = dict(E_S=ES, exponent_at_gamma_1=float(g(1.)), gamma_with_half=float(g_half), first_pair_over_E_S=float(first), first_pair_V_per_m=float(first * ES),
                    powers_of_ten_in_the_rate_for_one_per_cent_in_field=float(.01 * tenfold), rate_steeper='exponent pi E_S/E there: %.1f' % (np.pi / first),
                    beat_for_gamma_1_at_the_first_pair_Hz=float(first * W0 / 2 / np.pi), beat_for_half_exponent_there_Hz=float(g_half * first * W0 / 2 / np.pi),
                    gamma_of_a_laser_of_800_nm_there=float(2 * np.pi * C / 800e-9 / W0 / first),
                    capacitance_up={x: small_extra(x) for x in (.1, .5, 1., 2., 5.)}, weak_field_law=float(2 * ALPHA / (15 * np.pi)),
                    turned_path_checks=[small_extra(1., .4), small_extra(1., .8)], B_S=float(BS), along_flux_1_per_cent_at_T=float(b1 * BS), along_flux_at_B_S=float(along_b(1.)))

# ---------------------------------------------------------------- Q1911: timing
EPL = 1.220890e19                                                            # GeV
EQG2 = 6e-8 * EPL
uu = np.vstack([dirs(4000, 1911), np.eye(3)[:1], [[1, 1, 1] / RT3], [[1, 1, 0] / np.sqrt(2)]])
k0 = 1e-2
lag = (1 - np.sqrt(closed_form(uu * k0)) / k0) / k0 ** 2                     # crests; a pulse lags three times that
hbc = HBAR * C / GEV
dmax = np.sqrt(1.5 / (3 * lag)) * hbc / EQG2
pev = 2.48e6
edge_lo, edge_hi = 1.5, RT3
kd1 = [float(np.sqrt(.01 / (3 * lag.max()))), float(np.sqrt(.01 / (3 * lag.min())))]
z_imp = float(2 * np.sqrt(2 * .01)) / 2                                      # a T or pi section's impedance goes as sqrt(1 - x^2): 1 per cent at x = 0.141
out['Q1911'] = dict(crest_lag_over_kd2=[float(lag.min()), float(lag.max())], pulse_lag_over_kd2=[float(3 * lag.min()), float(3 * lag.max())], E_QG2_GeV=EQG2,
                    spacing_allowed_m=[float(dmax.min()), float(dmax.max())], over_the_electrons_bound=[float(dmax.min() / D), float(dmax.max() / D)],
                    highest_light_over_hard_edge=[float(pev * GEV / HBAR / (RT3 * WD)), float(pev * GEV / HBAR / (1.5 * WD))],
                    its_pulse_lag_at_35e_30_m=[float(3 * q * (pev / hbc * D) ** 2) for q in (lag.min(), lag.max())], pulse_1_per_cent_at_kd=kd1,
                    pulse_1_per_cent_Hz=[float(x * WD / 2 / np.pi) for x in kd1], impedance_1_per_cent_at_x=float(np.sqrt(1 - .99 ** 2)),
                    impedance_1_per_cent_Hz=[float(np.sqrt(1 - .99 ** 2) * h * WD / 2 / np.pi) for h in (1.5, RT3)],
                    hard_edge_Hz=[float(h * WD / 2 / np.pi) for h in (1.5, RT3)], minus_3dB_Hz=[float(h * WD / 2 / np.pi) for h in (1.5 * .9102, RT3)])

# ---------------------------------------------------------------- the table of parts
T0 = 2.7255
VEV = 246.21965 / np.sqrt(2)
wt = dict(electron=.51099895e-3, muon=.1056583755, tau=1.77693, W=80.3692, Z=91.1880, top=172.56)
C_c, L_r = C0 * EPS0 * D, L0 * MU0 * D
fl = 1e-18 * Q / HBAR
I23 = 1e27
out['parts'] = dict(
    contact_capacitor_F=float(C_c), ring_coil_H=float(L_r), ohms=float(np.sqrt(L_r / C_c)), beat_of_the_pair_Hz=float(1 / np.sqrt(C_c * L_r) / 2 / np.pi),
    floor_of_light_at_most_Hz=float(fl / 2 / np.pi), coil_to_ground_on_a_contact_at_least_H=float(1 / (fl ** 2 * C_c)),
    capacitor_in_a_ring_at_least_F=float(1 / (fl ** 2 * L_r)),
    electron=dict(edge_Hz=float(W0 / 2 / np.pi), length_m=float(LAM), mismatch_at_a_voxel=float(D / LAM / 3), store_seconds=float(D / 6 / C), voxels_in_an_electron_length_cubed=float(LAM ** 3 / (NET.V * D ** 3)),
                  quality_at_least=float(W0 * 6.6e28 * 365.25 * 86400)),
    hum=dict(corner_Hz=float(np.log(3) * KB * T0 / H), dBm_per_Hz=float(10 * np.log10(H * np.log(3) * KB * T0 / H / 1e-3)), T=T0),
    bias=dict(level_GeV=float(VEV), ties={n: float(m / VEV) for n, m in wt.items()}, ripple_GeV=125.20, ripple_Hz=float(125.20 * GEV / H), ripple_Q=float(125.20 / 4.1e-3),
              W_floor_Hz=float(wt['W'] * GEV / H), Z_floor_Hz=float(wt['Z'] * GEV / H)),
    strongest_light=dict(W_per_cm2=1e23, V_per_m=float(np.sqrt(2 * I23 * Z0)), over_E_S=float(np.sqrt(2 * I23 * Z0) / ES), capacitance_up=float(3.0975e-4 * 2 * I23 * Z0 / ES ** 2)),
    noise_per_voxel_eV=light['Q1912'], highest_light_Hz=float(pev * GEV / H), pair_threshold_Hz=float(W0 / np.pi),
    electron_ampere_and_tesla=[float(Q * W0), float(BS)])
save('rest', out)
