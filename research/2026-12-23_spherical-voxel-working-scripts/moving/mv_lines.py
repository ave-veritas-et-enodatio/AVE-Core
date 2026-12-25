"""Closed figures: Q1719, Q1720, Q1725 to Q1728, Q1730, long waves for Q1731, the energy ledger, and whirls. SI units. Run after mv_rest.py,
mv_noise.py and mv_mass.py, whose outputs it reads.

Q1728's sum over a random jiggle uses the published probability that a weak disturbance of the metric makes a pair of light's quanta, 1/(80 pi) times
the square of the Weyl tensor (arXiv 2502.12249, eq. 14, with its charge 16 for a gauge field; both signs of the rate folded into one). The Weyl
tensor of a drift is worked here from its definition. Writes out/lines.json."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mv_mass                                                                                                # noqa: E402
import numpy as np                                                                                            # noqa: E402

OUT = os.path.join(HERE, "out")
C, G, HBAR, EV = 299792458.0, 6.67430e-11, 1.054571817e-34, 1.602176634e-19
ME = 9.1093837e-31
S, PL = 3.5e-29, np.sqrt(HBAR * G / C ** 3)                                  # spacing: the most four ports allow; and the Planck length
YEAR = 3.15576e7
AGE_EARTH, AGE = 4.54e9 * YEAR, 13.8e9 * YEAR
V = 369.82e3                                                                 # the Sun's way through the far light, m/s
out = {}


def beat(s):
    return HBAR * C / s


# ---- Q1719: a spin whose axes do not turn with the voxels
g = 9.81
turn = 2 * g * V / C ** 2                                                    # half the curl of the drift 4 u v
neutron, electron = 2 * 6.7e-34 * 1e9 * EV / HBAR, 2 * 1.5e-22 * EV / HBAR   # a tilt b on the spin: the two ways lie 2b apart
out["Q1719"] = dict(turn=turn, years=2 * np.pi / turn / YEAR, neutron_limit=neutron, neutron_over=neutron / turn, electron_limit=electron,
                    electron_over=electron / turn)

# ---- Q1720: the drift that carries the electron, against the one that carries light
u_sun = G * 1.98841e30 / (C ** 2 * 1.495979e11)
drift = 4 * u_sun * V / C
u_gal = (2.2e5 / C) ** 2 * 3                                                 # by head: depth of the Galaxy at the Sun, three times (v/c)^2
out["Q1720"] = dict(sag_of_the_sun=u_sun, drift_over_c=drift, shares_agree_to=[2 * lim / drift for lim in (6e-15, 3e-13)],
                    with_the_galaxy_by_head=[2 * lim / (4 * u_gal * V / C) for lim in (6e-15, 3e-13)])

# ---- Q1725: how much shear a turning body asks for: drift 2 G J sin/(c^2 r^2), rate w = 2 G J/(c^2 r^3), shear 3 w
R_E, J_E, OM_E = 6.371e6, 5.86e33, 7.2921e-5
w_E = 2 * G * J_E / (C ** 2 * R_E ** 3)
I_P, R_P = 1e38, 1.2e4
w_P = 2 * G * I_P * 2 * np.pi * 716 / (C ** 2 * R_P ** 3)
out["Q1725"] = dict(earth_turn=w_E, earth_shear_rate=3 * w_E, earth_shear_since_it_formed=3 * w_E * AGE_EARTH, pulsar_turn=w_P, pulsar_shear_rate=3 * w_P,
                    neighbors_pass_at=3 * w_P * S)

# ---- Q1726: what may be lost
#  the Earth: swaps a second = (swaps a bubble for each unit of shear, counted in mv_rest.py) x shear rate summed over the outside, up to the Moon
each = float(np.mean(json.load(open(os.path.join(OUT, "rest.json")))["swaps_a_bubble_for_each_unit_of_shear"]))
outside = 3 * w_E * R_E ** 3 * (np.pi / 4) * 4 * np.pi * np.log(3.844e8 / R_E)
for name, s in (("four_ports", S), ("planck", PL)):
    n = each * outside / s ** 3
    out.setdefault("Q1726", {})[name] = dict(swaps_a_second=n, joule_a_swap=1e12 / n, beats_a_swap=1e12 / n / beat(s))
beta = 6.75e-4 / 3.0857e22
eta_w = beta * C ** 3 / (16 * np.pi * G)
w_L5 = 2 * G * I_P * (2 * np.pi / 3.463e-3) / (C ** 2 * R_P ** 3)
eta_p = 4.2e25 / (8 * np.pi * w_L5 ** 2 * R_P ** 3)
out["Q1726"]["rub"] = dict(by_waves=eta_w, by_pulsar=eta_p, unit=HBAR / S ** 3, waves_over_unit=eta_w * S ** 3 / HBAR, pulsar_over_unit=eta_p * S ** 3 / HBAR,
                           planck_unit=HBAR / PL ** 3)

# ---- Q1727: a pull in the walls, as in soap: shear modulus about 0.5 sigma/R
Rb = (3 / (4 * np.pi)) ** (1 / 3) * S
sig = 2e10 * Rb / 0.5
out["Q1727"] = dict(newton_a_meter=sig, over_unit=sig / (HBAR * C / S ** 3), unit=HBAR * C / S ** 3)


# ---- Q1728: voxels that jiggle for real
def weyl2(q, om, beta):
    """square of the Weyl tensor of h_0i = beta_i exp i(q x - om t), c = 1; eta = (-,+,+,+)"""
    eta = np.diag([-1.0, 1, 1, 1])
    h = np.zeros((4, 4), complex)
    h[0, 1:] = h[1:, 0] = beta
    k = np.array([-om, *q])                                                  # lower: k_a x^a = q x - om t
    e = np.einsum
    R = 0.5 * -(e("b,c,ad->abcd", k, k, h) + e("a,d,bc->abcd", k, k, h) - e("a,c,bd->abcd", k, k, h) - e("b,d,ac->abcd", k, k, h))
    Ric = e("ac,abcd->bd", eta, R)
    Rs = e("bd,bd", eta, Ric)
    W = R - 0.5 * (e("ac,bd->abcd", eta, Ric) + e("bd,ac->abcd", eta, Ric) - e("ad,bc->abcd", eta, Ric) - e("bc,ad->abcd", eta, Ric)) \
        + Rs / 6 * (e("ac,bd->abcd", eta, eta) - e("ad,bc->abcd", eta, eta))
    assert abs(e("ac,abcd->bd", eta, W)).max() < 1e-12
    up = e("ae,bf,cg,dh,efgh->abcd", eta, eta, eta, eta, W)
    return float((W * up.conj()).sum().real)


# sideways and lengthwise drift, seen to go as q^2 (om^2 - q^2) and as q^2 om^2 (or the like): print the ratios
test = []
for q, om in ((0.3, 1.0), (0.6, 1.0), (0.9, 1.0), (0.5, 2.0)):
    side_, along = weyl2([0, 0, q], om, [1, 0, 0]), weyl2([0, 0, q], om, [0, 0, 1])
    test.append([side_ / (q ** 2 * (om ** 2 - q ** 2)), along / (q ** 2 * om ** 2)])
a_side, a_along = test[0]
assert np.ptp([t[0] for t in test]) < 1e-9 and np.ptp([t[1] for t in test]) < 1e-9


def glow(s, w, E):
    """energy of the light made, a cubic meter, second and unit of energy, at the energies E (joule): voxels independent of each other, mean square
    speed w^2, each forgetting its speed as exp(-t^2/2 tau^2), tau = s/w"""
    tau = s / w
    x = np.linspace(0.01, 9, 900)                                            # om tau
    y = np.linspace(0.005, 0.995, 100)                                       # c q/om
    X, Y = np.meshgrid(x, y, indexing="ij")
    Q = X * Y / (C * tau)
    Om = X / tau
    K = 2 * a_side * Q ** 2 * ((Om / C) ** 2 - Q ** 2) + a_along * Q ** 2 * (Om / C) ** 2
    Sc = K * w ** 2 / (3 * C ** 2) * s ** 3 * np.sqrt(2 * np.pi) * tau * np.exp(-X ** 2 / 2)
    rate = C / (80 * np.pi) * 4 * np.pi * Q ** 2 * Sc / (2 * np.pi) ** 4     # pairs, per d q and d om
    dq = Om * (y[1] - y[0]) / C
    dom = (x[1] - x[0]) / tau
    n = rate * dq * dom
    power = float((n * HBAR * Om).sum())
    lo, hi = HBAR * Om * (1 - Y) / 2, HBAR * Om * (1 + Y) / 2                # a pair's two quanta: evenly spread between these
    j = np.array([float((2 * n / (hi - lo) * ((e > lo) & (e < hi))).sum()) * e for e in E])
    return power, j


def sky(E):
    """energy a cubic meter and unit of energy of the gamma rays from everywhere, no more than this (L7)"""
    GeV = 1e9 * EV
    I = 7.32e-6 * (E / (0.451 * GeV)) ** -2.10 * 1e4 / GeV                   # a square meter, second, steradian and joule
    return 4 * np.pi / C * I * E * np.where(E < 0.03 * GeV, 20.0, 1.0)


for name, s in (("four_ports", S), ("planck", PL)):
    lo, hi = 1e-13, 1e-2
    for _ in range(60):
        w = np.sqrt(lo * hi)
        E = HBAR * w / s * np.geomspace(0.02, 8, 80)
        p, j = glow(s, w, E)
        if (j * AGE > sky(E)).any():
            hi = w
        else:
            lo = w
    k = int(np.argmax(j * AGE / sky(E)))
    num = p / (HBAR * C ** 2 / s ** 5 * (w / C) ** 10)
    # an electron at rest, kicked by the spin's share, a quarter of the curl of the drift: golden rule, energy hbar^2 q^2/2m
    q = np.linspace(1, 3 * np.sqrt(2 * ME * w / (HBAR * s)), 4000)
    om = HBAR * q ** 2 / (2 * ME)
    kick = np.trapezoid(4 * np.pi * q ** 2 / (2 * np.pi) ** 3 * (1 / 16) * 2 * q ** 2 * w ** 2 / 3 * s ** 3 * np.sqrt(2 * np.pi) * s / w
                        * np.exp(-(om * s / w) ** 2 / 2), q)
    out.setdefault("Q1728", dict(weyl_square=dict(side=a_side, along=a_along)))[name] = dict(
        jiggle_under=w, watt_a_cubic_meter=p, number=num, quanta_MeV=float(E[k] / EV / 1e6), electron_kicks_a_second=float(kick),
        years_between_kicks=1 / kick / YEAR)

# ---- Q1730
out["Q1730"] = dict(beats_four_ports=beat(S) / EV / 3.7e15, beats_planck=beat(PL) / EV / 3.7e15, beat_eV=[beat(S) / EV, beat(PL) / EV],
                    rate_a_second=3.7e15 * EV / HBAR)

# ---- the ledger
nz = json.load(open(os.path.join(OUT, "noise.json")))
stiff = nz["ordered"]["128 bubbles"]["slant"]["light"] * HBAR * C / S ** 4
Erot = 0.5 * 8.034e37 * OM_E ** 2
vol = 4 * np.pi * R_E ** 3 / 3
#  strain sin(polar angle) times (R/r)^3 outside and (r/R)^2 inside, over its size at the ground: its square sums to 2/3 and 2/7 of the ball's room
gam = np.sqrt(2 * Erot / (stiff * (2 / 3 + 2 / 7) * vol))
out["ledger"] = dict(
    earth_turning_energy=Erot, foam_stiffness_Pa=stiff, strain_that_eats_it=gam, earth_stops_after_s=gam / (3 * w_E),
    pulsar_power_at_limit=8 * np.pi * eta_p * w_L5 ** 2 * R_P ** 3,
    glow_over_age_J_m3=out["Q1728"]["four_ports"]["watt_a_cubic_meter"] * AGE,
    beat_joule=beat(S), beat_as_mass=beat(S) / C ** 2,
    a_tenth_of_a_spacing_takes_s=0.1 * S / out["Q1725"]["neighbors_pass_at"], beat_time_s=S / C)

# ---- Q1731: carried on to long waves, as a line in (k s)^2 through the two larger boxes; and what the weight reads
ms = json.load(open(os.path.join(OUT, "mass.json")))["summary"]
kinds = ("light", "electron", "electron, weak second tie", "slow electron")
x = np.array([ms[n]["ks"] ** 2 for n in ("1728", "4096")])
far = {k: float(np.polyfit(x, [ms[n][k]["size"][1] for n in ("1728", "4096")], 1)[1]) for k in kinds}
k0 = ms["4096"]["ks"]
out["Q1731"] = dict(long_waves=far, ratio_long_waves={k: far[k] / far["light"] for k in kinds[1:]}, root_two=float(np.sqrt(2)),
                    slow_electron_on_4096=ms["4096"]["slow electron"]["size"][1],
                    smooth_if_the_weight_reads=dict(pace=float(mv_mass.smooth(k0, 3 * k0, 0.25)[0][-1]), pace_and_crowd=float(mv_mass.smooth(k0, 3 * k0, 0.25, 2.0)[0][-1])))

# ---- added after the lines were fixed: a liquid like helium-4 whirls only in whole steps of h/M
step = 2 * np.pi * HBAR
round_ = 2 * np.pi * R_E ** 2 * w_E                                          # the Earth's drift summed round its equator
dark = 5.25e-10 * S ** 3 / C ** 2                                            # a voxel that weighs only its share of dark energy
out["whirl"] = dict(round_the_equator=round_, weight_for_one_step_kg=step / round_, weight_for_one_step_eV=step / round_ * C ** 2 / EV,
                    dark_energy_voxel_eV=dark * C ** 2 / EV, its_step=step / dark, step_over_need=step / dark / round_)
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(OUT, "lines.json"), "w"), indent=1)
