"""The books' heat, entropy and growth of the universe. Works lines Q610 to Q619 of the frozen test note.

Arithmetic on printed formulas, and one matrix check. Nothing is stepped in time.
Writes heat.json. Run: python yi_heat.py   (needs numpy, scipy)
"""
import math

import numpy as np
from scipy.integrate import quad

import yi_common as Y
from yi_common import (D_GRAIN, ELL, G, L_PLANCK, M, MSUN_LEN, PC, SUN, YEAR, alpha, c, e, eps0, hbar, kB, me, report, val)

num, lines = {}, []
MPC = 1e6 * PC
per_s = lambda kms_mpc: kms_mpc * 1e3 / MPC
Tnow = val("T_now")
light = math.pi**2 * (kB * Tnow)**4 / (15 * (hbar * c)**3)           # J/m^3, the oldest light today
light_entropy = 4 / 3 * light / (kB * Tnow)                          # per m^3, units of k_B
H0 = per_s(val("H0_far"))
crit = 3 * H0**2 / (8 * math.pi * G)                                  # kg/m^3
dark = (1 - val("Omega_m")) * crit * c**2                             # J/m^3, measured
Hinf = Y.C.H_INFINITY
dark_books = 3 * Hinf**2 / (8 * math.pi * G) * c**2                   # J/m^3, the books'
num["given"] = dict(oldest_light_J_m3=light, its_entropy_per_m3=light_entropy, dark_energy_J_m3=dark, dark_energy_books_J_m3=dark_books,
                    H_books_per_s=Hinf, H_books_km_s_Mpc=Hinf * MPC / 1e3)

# ---------------------------------------------------------------- Q610 equal sharing
equal = 0.5 * (343 / 4) * kB * Tnow / ELL**3
H_equal = math.sqrt(8 * math.pi * G * equal / (3 * c**2))
num["Q610"] = dict(energy_J_m3=equal, over_light=equal / light, H_per_s=H_equal, over_today=H_equal / H0,
                   at_grain_over_light=equal * (ELL / D_GRAIN)**3 / light)
lines.append(("Q610", equal / light > 1e29 and H_equal / H0 > 1e12, f"{equal:.2e} J/m^3, {equal/light:.1e} times the light; growth {H_equal/H0:.1e} times as fast"))

# ---------------------------------------------------------------- Q611 melting
Tmelt = me * c**2 / kB
fire = [val("fireball_a_K"), val("fireball_b_K")]
freeze_out = 1e6 * e / kB                                             # 1 MeV
least_melt = val("fireball_b_K") - M["fireball_b_K"][1]
num["Q611"] = dict(T_melt_K=Tmelt, fireballs_over=[t / Tmelt for t in fire], freeze_out_K=freeze_out, freeze_out_over=freeze_out / Tmelt,
                   least_melting_K=least_melt)
lines.append(("Q611", min(fire) / Tmelt > 300 and 1.5 < freeze_out / Tmelt < 2.5 and least_melt > 2.6e12,
              f"{fire[0]/Tmelt:.0f} and {fire[1]/Tmelt:.0f} times; helium at {freeze_out/Tmelt:.2f} times; least {least_melt:.2e} K"))

# ---------------------------------------------------------------- Q612 latent heat into light
mu_share = 9e-5 / 1.401                                               # |mu| < 9e-5, mu = 1.401 dE/E
y_share = 4 * 15e-6                                                   # |y| < 15e-6, dE/E = 4 y
share = max(mu_share, y_share)
latent_max = share * light / 0.75                                     # books: light gets 3/4 of the latent density in the long run
z = 0.88582
w = [1 / M[k][1]**2 for k in ("T_z089_a", "T_z089_b")]
Tz = (w[0] * val("T_z089_a") + w[1] * val("T_z089_b")) / sum(w)
dTz = 1 / math.sqrt(sum(w))
expect = Tnow * (1 + z)
ratio_least = (Tz - 2 * dTz) / expect
f_max = (1 - ratio_least**4) / (1 - (1 + z)**-4)                      # share of today's light that is a steady floor
books_small = {n: 0.75 * 1e-4 * d / light for n, d in (("measured dark energy", dark), ("books' dark energy", dark_books))}
floor = {n: (0.75 * d * kk / light)**0.25 * Tnow for n, d, kk in (("1e-4, measured", dark, 1e-4), ("1e-4, books", dark_books, 1e-4),
                                                               ("all, measured", dark, 1), ("all, books", dark_books, 1))}
num["Q612"] = dict(share_allowed=share, latent_most_J_m3=latent_max, over_dark=latent_max / dark, over_dark_books=latent_max / dark_books,
                   T_at_089=Tz, error=dTz, expected=expect, floor_share_most=f_max, books_smaller_figure_share=books_small, floor_K=floor)
lines.append(("Q612", latent_max / dark < 2e-8 and f_max < 0.2 and min(books_small.values()) > 0.9,
              f"latent heat below {latent_max/dark:.1e} of dark energy; floor below {f_max:.3f} of the light; books' smaller figure {min(books_small.values()):.2f} and {max(books_small.values()):.2f}"))

# ---------------------------------------------------------------- Q613 the entropy sum, and the rule read backwards


def books_sum(a, n):
    """-sum ln(1 - G^2) for a step ln(Z2/Z1) = a taken in n equal steps."""
    g = math.tanh(a / (2 * n))
    return -n * math.log1p(-g * g)


a = math.log(4.0)
sums = {n: books_sum(a, n) for n in (1, 2, 4, 10, 100, 1000)}
rng = np.random.default_rng(613)
worst = 0.0
for size in (12, 40, 80):
    K = rng.normal(size=(size, size))                                 # any ties at all; u(n+1) = (2 - K) u(n) - u(n-1)
    I, Z = np.eye(size), np.zeros((size, size))
    step = np.block([[2 * I - K, -I], [I, Z]])
    swap = np.block([[Z, I], [I, Z]])
    worst = max(worst, np.abs(swap @ step @ swap @ step - np.eye(2 * size)).max() / np.abs(step).max()**2)
num["Q613"] = dict(step_ratio=4, sums=sums, n_times_sum=[n * s for n, s in sums.items()], limit_a2_over_4=a * a / 4, worst_error_backwards=worst,
                   mirror="G = 1 gives an endless sum with no heat made", matched_absorber="G = 0 gives nought with all of it made heat")
vals = list(sums.values())
lines.append(("Q613", all(x > y for x, y in zip(vals, vals[1:])) and abs(1000 * sums[1000] / (100 * sums[100]) - 1) < 1e-3 and worst < 1e-12,
              f"sum {', '.join(f'{v:.4g}' for v in vals)} for 1, 2, 4, 10, 100, 1000 steps; backwards to {worst:.1e}"))

# ---------------------------------------------------------------- Q614 the second law at the edge
area = lambda suns, k: 4 * math.pi * (k * MSUN_LEN * suns)**2
gain = {k: (area(11, k) - area(10, k)) * math.log(2) / ELL**2 for k in (2, 7)}
gas = 1e58
S_std = lambda suns: 4 * math.pi * G * (suns * SUN)**2 / (hbar * c)
cell = 2 * math.sqrt(math.log(2)) * L_PLANCK
hidden = D_GRAIN**2 / (4 * L_PLANCK**2)
num["Q614"] = dict(books_gain={f"{k}GM/c^2": g for k, g in gain.items()}, gas=gas, loss_over_gain={f"{k}GM/c^2": gas / g for k, g in gain.items()},
                   standard_entropy_one_sun=S_std(1), standard_gain=S_std(11) - S_std(10), one_bit_cell_m=cell, hidden_in_each_voxel=hidden,
                   hidden_in_each_books_cell=ELL**2 / (4 * L_PLANCK**2), books_entropy_one_sun={f"{k}GM/c^2": area(1, k) * math.log(2) / ELL**2 for k in (2, 7)},
                   temperature_if_the_leak_were_at_7GM_over_standard=4 / 49)
lines.append(("Q614", min(gas / g for g in gain.values()) > 1e22 and abs(cell / 2.7e-35 - 1) < 0.02 and hidden > 1e14,
              f"gas over gain {gas/gain[2]:.1e} and {gas/gain[7]:.1e}; cell {cell:.3e} m; {hidden:.2e} in each voxel"))

# ---------------------------------------------------------------- Q615 the rate of growth
Hb = Hinf * MPC / 1e3
wm = val("Omega_m") * (val("H0_far") / 100)**2
today = math.sqrt(Hb**2 + 1e4 * wm)
far = val("H0_far") * math.sqrt(1 - val("Omega_m"))
num["Q615"] = dict(books_far=Hb, matter=wm, today_if_so=today, measured_far_side=val("H0_far"), measured_near=val("H0_near"), far_future_measured=far,
                   errors_from_far=(today - val("H0_far")) / M["H0_far"][1], errors_from_near=(today - val("H0_near")) / M["H0_near"][1],
                   far_future_with_the_near_rate=math.sqrt(val("H0_near")**2 - 1e4 * wm))
lines.append(("Q615", 78 < today < 80 and 55 < far < 57, f"today would be {today:.1f}; far future measured {far:.1f}"))

# ---------------------------------------------------------------- Q616 freezing without shedding
each = {n: light_entropy * d**3 for n, d in (("l_node", ELL), ("5e-28", D_GRAIN))}
seen = 4 / 3 * math.pi * (46.5e9 * YEAR * c)**3
num["Q616"] = dict(entropy_for_each_cell=each, cells_in_what_we_see={"l_node": seen / ELL**3, "5e-28": seen / D_GRAIN**3},
                   light_entropy_in_what_we_see=light_entropy * seen, metal=1.2,
                   time_to_double_the_lights_entropy_if_one_each_s=light_entropy / (3 * Hinf / ELL**3))
lines.append(("Q616", each["l_node"] < 1e-27 and each["5e-28"] < 1e-70, f"{each['l_node']:.1e} and {each['5e-28']:.1e} for each"))

# ---------------------------------------------------------------- Q617 who pays for growth
own = Y.C.RHO_BULK * c**2
floor_x = (1 - math.sqrt(5)) / 2
give = floor_x - 0.5 * math.log(1 - floor_x**2)                       # integral of 1 + x/(1-x^2) from 0 to the floor
bill = 3 * Hinf * own
bill_dark = 3 * H0 * dark
num["Q617"] = dict(own_energy_J_m3=own, gives_way_at_share=give, gives_way_at_Pa=give * own, bill_W_m3=bill, dark_energy_bill_W_m3=bill_dark,
                   over=bill / bill_dark, growth_if_it_weighed_per_s=math.sqrt(8 * math.pi * G * Y.C.RHO_BULK / 3))
lines.append(("Q617", abs(-give - 0.38) < 0.01 and bill > 1e6 and bill / bill_dark > 1e30,
              f"gives way at {give:.4f} of its energy density; bill {bill:.2e} W/m^3, {bill/bill_dark:.1e} times dark energy's"))

# ---------------------------------------------------------------- Q618 twelve printed figures
xi = Y.C.XI_MACHIAN
laser = math.sqrt(2 * 1e27 / (c * eps0))                              # 1e23 W/cm^2
Theta = 2.3e10
fig = [
    ("B_snap, T", 1.892e9, Y.C.B_SNAP, 1.1),
    ("cut-off, K, from the 1.6 MeV beside it", 2.3e10, 1.6e6 * e / kB, 1.1),
    ("heat below equal sharing, powers of ten", 28.5, -math.log10(math.pi**4 / 5 * (Tnow / Theta)**3), 1.1),
    ("most energy in a mode over the quantum", 1.0, 1 / (16 * math.pi * alpha), 1.1),
    ("last temperature, K", 1e-30, hbar * Hinf / (2 * math.pi * kB), 3.0),
    ("R_H/c, billion years", 14.5, 1 / Hinf / YEAR / 1e9, 1.1),
    ("edge entropy at one sun, k_B (nearer of two radii)", 1e36, area(1, 7) * math.log(2) / ELL**2, 3.0),
    ("first law's shortfall 7 ln2/xi", 3.2e-44, 7 * math.log(2) / xi, 1.1),
    ("fireball over melting", 1e-3, fire[0] / Tmelt, 3.0),
    ("strongest laser over the field rating", 1e-8, laser / Y.C.E_CRIT, 3.0),
    ("dark energy density, kg/m^3", 9.03e-27, dark_books / c**2, 1.1),
    ("diode barrier at 800 K, V", 1.0482, 1.0504 * (1 - 2.6e-6 * 800), 1.1),
]
tab = [dict(figure=n, printed=p, worked=q, off_by=max(p / q, q / p), allowed=t, misses=max(p / q, q / p) > t) for n, p, q, t in fig]
missed = sum(t["misses"] for t in tab)
num["Q618"] = dict(table=tab, missed=missed, xi=xi, laser_V_m=laser, barrier_drift_uV_per_K=(1.0482 - 1.0504) / 800 * 1e6)
lines.append(("Q618", missed >= 6, f"{missed} of 12 miss: " + "; ".join(t["figure"] for t in tab if t["misses"])))

# ---------------------------------------------------------------- Q619 quanta
cap = 0.5 * eps0 * ELL * Y.C.V_SNAP**2 / (2 * c / ELL) / hbar
full = quad(lambda x: x**3 / math.expm1(x), 0, 60, epsabs=1e-13)[0]


def share_with_at_most(n):
    """Energy of light held to at most n quanta a mode, over Planck's."""
    held = lambda y: math.exp(-y) / -math.expm1(-y)                   # 1/(e^y - 1), safe for large y
    f = lambda x: x**3 * (held(x) - (n + 1) * held((n + 1) * x))
    return quad(f, 1e-9, 60, epsabs=1e-13, limit=400)[0] / full


num["Q619"] = dict(ceiling_over_quantum=cap, one_over_16_pi_alpha=1 / (16 * math.pi * alpha), at_most={n: share_with_at_most(n) for n in (1, 2, 3, 20)},
                   closed_form={n: 1 - 1 / (n + 1)**3 for n in (1, 2, 3, 20)})
lines.append(("Q619", abs(cap - 2.7) < 0.05 and abs(share_with_at_most(1) - 7 / 8) < 1e-6 and abs(share_with_at_most(2) - 26 / 27) < 1e-6,
              f"ceiling {cap:.4f} quanta; {share_with_at_most(1):.6f} and {share_with_at_most(2):.6f} of Planck's energy"))

# the oldest expansion rate measured outright, and what the books' limit says of today's
rate_233 = (239.2, 4.8, "https://arxiv.org/abs/2404.03001v1")        # km/s/Mpc at redshift 2.33
num["added_after"] = dict(
    todays_rate_over_the_books_limit_in_errors=(val("H0_near") - Hinf * 1e6 * PC / 1e3) / M["H0_near"][1],
    rate_at_233_over_the_books_limit=rate_233[0] / (Hinf * 1e6 * PC / 1e3),
    doubling_time_if_the_medium_weighed_s=math.log(2) / num["Q617"]["growth_if_it_weighed_per_s"],
    entropy_a_melt_would_hold_over_the_lights=num["Q616"]["metal"] * num["Q616"]["cells_in_what_we_see"]["l_node"] / num["Q616"]["light_entropy_in_what_we_see"],
    books_count_of_an_edge_over_the_standard_one=4 * math.log(2) * (Y.L_PLANCK / ELL)**2,
    floor_if_the_latent_heat_is_all_of_dark_energy_K=num["Q612"]["floor_K"]["all, measured"],
    latent_heat_that_a_floor_of_1e_30_K_needs_over_dark_energy=4 / 3 * light * (1e-30 / Tnow)**4 / dark)

report("heat.json", lines, num)
