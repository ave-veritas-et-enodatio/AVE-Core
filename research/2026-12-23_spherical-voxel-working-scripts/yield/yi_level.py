"""At what level does the vacuum give way? Works lines Q600 to Q609 of the frozen test note.

Arithmetic and closed formulas, and one equation for a wave that passes the hump round a black hole,
solved at a fixed rate in the steady state. Nothing is stepped in time.
Writes level.json. Run: python yi_level.py   (needs numpy, scipy, mpmath, sympy)
"""
import math

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar

from yi_common import (D_GRAIN, ELL, G, L_PLANCK, M, MSUN_LEN, PC, SUN, UAS, c, e, eps0, hbar, kB, report, val)
import yi_common as Y

mp.mp.dps = 120
num, lines = {}, []


def edge(suns):
    """Radius of the edge, 2GM/c^2, in m."""
    return 2 * MSUN_LEN * suns


# ---------------------------------------------------------------- Q600 what sets the edge
wide = {k: val(f"ring_{k}_uas") * UAS * val(f"dist_{k}_pc") * PC for k in ("M87", "SgrA")}


def power(mass_m87):
    return math.log(wide["M87"] / wide["SgrA"]) / math.log(mass_m87 / val("mass_SgrA"))


p_stars, p_ring = power(val("mass_M87_stars")), power(val("mass_M87_ring"))
rel = lambda k: M[k][1] / M[k][0]
p_err = math.sqrt(rel("ring_M87_uas")**2 + rel("ring_SgrA_uas")**2 + rel("dist_M87_pc")**2 + rel("mass_M87_stars")**2) \
    / math.log(val("mass_M87_stars") / val("mass_SgrA"))
r_sgr = edge(val("mass_SgrA"))
wide_pull = 2 * r_sgr * (35 / val("mass_SgrA"))**0.5
wide_dens = 2 * r_sgr * (35 / val("mass_SgrA"))**(1 / 3)
num["Q600"] = dict(disc_M87_m=wide["M87"], disc_SgrA_m=wide["SgrA"], ratio_of_discs=wide["M87"] / wide["SgrA"],
                   ratio_of_masses=val("mass_M87_stars") / val("mass_SgrA"), power=p_stars, power_error=p_err,
                   power_with_mass_from_the_ring=p_ring, width_if_pull_km=wide_pull / 1e3,
                   width_if_density_km=wide_dens / 1e3, width_if_level_km=2 * edge(35) / 1e3,
                   density_inside_edge={n: 3 * SUN * m / (4 * math.pi * edge(m)**3)
                                        for n, m in (("ten_suns", 10), ("SgrA", val("mass_SgrA")), ("M87", val("mass_M87_stars")))},
                   pull_at_edge={n: G * SUN * m / edge(m)**2
                                 for n, m in (("ten_suns", 10), ("SgrA", val("mass_SgrA")), ("M87", val("mass_M87_stars")))})
lines.append(("Q600", 0.95 < p_stars < 1.15 and min(wide_pull, wide_dens) > 50 * 350e3,
              f"power {p_stars:.3f} +- {p_err:.3f}; widths {wide_pull/1e3:.0f} km if pull, {wide_dens/1e3:.0f} km if density"))

# ---------------------------------------------------------------- Q601 what one voxel feels


def stretch(suns, d):
    return d**2 / (2 * edge(suns)**2)


def share_lost(suns, d, k=1):
    """Spacing times slope of ln(clock rate) along a real ruler, for a voxel k spacings from the edge."""
    rs, d = mp.mpf(edge(suns)), mp.mpf(d)
    ruler = lambda x: mp.sqrt((rs + x) * x) + rs * mp.log((mp.sqrt(rs + x) + mp.sqrt(x)) / mp.sqrt(rs))
    x = mp.findroot(lambda y: ruler(y) - k * d, (k * d)**2 / (4 * rs))
    r = rs + x
    rate = mp.sqrt(x / r)
    return d * rs / (2 * r**2 * rate), rate, x


holes = {"one sun": 1, "ten suns": 10, "4.3 million": val("mass_SgrA"), "5.4 billion": val("mass_M87_stars")}
num["Q601"] = {n: dict(edge_m=edge(m), stretch_across_a_voxel=stretch(m, D_GRAIN),
                       level_across_a_voxel=D_GRAIN / (2 * edge(m)),
                       share_of_clock_rate_lost=float(share_lost(m, D_GRAIN)[0]),
                       clock_rate_one_spacing_out=float(share_lost(m, D_GRAIN)[1]),
                       voxels_that_share_the_load=4 * math.pi * edge(m)**2 / D_GRAIN**2) for n, m in holes.items()}
num["Q601"]["share lost at k spacings from the edge of ten suns"] = {k: float(share_lost(10, D_GRAIN, k)[0]) for k in (1, 2, 10, 100)}
s601 = [stretch(m, D_GRAIN) for m in holes.values()]
l601 = [float(share_lost(m, D_GRAIN)[0]) for m in holes.values()]
lines.append(("Q601", s601[1] < 1e-60 and s601[2] < s601[1] and s601[3] < s601[2] and all(abs(x - 1) < 0.01 for x in l601),
              f"stretch at ten suns {s601[1]:.2e}; share lost {', '.join(f'{x:.6f}' for x in l601)}"))

# ---------------------------------------------------------------- Q602 the books' law of slowing
n_books = lambda r: 1 + 2 / r                                       # r in GM/c^2
n_std = lambda r: (1 + 0.5 / r)**3 / (1 - 0.5 / r)                  # standard, same kind of radius
ring_std = minimize_scalar(lambda r: n_std(r) * r, bounds=(0.6, 10), method="bounded", options=dict(xatol=1e-12))
n_other = lambda r, rs: (1 + rs / (2 * r))**3 / (1 - rs / (2 * r))  # the books' second law, Volume 3 chapter 2 line 137
ring_other = {nm: minimize_scalar(lambda r: n_other(r, rs) * r, bounds=(rs * 0.51, 40), method="bounded",
                                  options=dict(xatol=1e-12)).fun for nm, rs in (("r_s = 2GM/c^2", 2.0), ("r_s = GM/c^2", 1.0))}
grid = np.linspace(1e-3, 50, 200001)
slope_books = np.diff(grid * n_books(grid)) / np.diff(grid)
gm_angle = MSUN_LEN * val("mass_SgrA") / (val("dist_SgrA_pc") * PC) / UAS
shadow, shadow_err = val("shadow_SgrA_uas") / 2 / gm_angle, M["shadow_SgrA_uas"][1] / 2 / gm_angle
num["Q602"] = dict(light_at_2GM_over_c=1 / n_books(2.0), light_at_7GM_over_c=1 / n_books(7.0), light_at_one_thousandth_over_c=1 / n_books(1e-3),
                   disc_if_lost_at_2GM=2 + 2, disc_if_lost_at_7GM=7 + 2, disc_if_only_the_center=2.0,
                   least_slope_of_n_times_r=float(slope_books.min()), disc_standard=ring_std.fun, disc_by_the_second_law=ring_other,
                   first_order_slowing=dict(books_first=2.0, books_second_with_r_s_2GM=4.0, books_second_with_r_s_GM=2.0, measured=2.0),
                   measured_SgrA=shadow, measured_SgrA_error=shadow_err,
                   errors_from_5196=abs(ring_std.fun - shadow) / shadow_err, errors_from_9=(9 - shadow) / shadow_err,
                   errors_from_4=(shadow - 4) / shadow_err,
                   ring_radius_M87=dict(mass_from_stars=val("ring_M87_uas") / 2 / (MSUN_LEN * val("mass_M87_stars") / (val("dist_M87_pc") * PC) / UAS),
                                        mass_from_the_ring=val("ring_M87_uas") / 2 / (MSUN_LEN * val("mass_M87_ring") / (val("dist_M87_pc") * PC) / UAS)),
                   ring_radius_SgrA=val("ring_SgrA_uas") / 2 / gm_angle)
lines.append(("Q602", abs(1 / n_books(2.0) - 0.5) < 1e-12 and slope_books.min() > 0 and abs(ring_std.fun - math.sqrt(27)) < 1e-9
              and abs(ring_std.fun - shadow) < shadow_err and (9 - shadow) > 5 * shadow_err,
              f"n = {n_books(2.0):.1f} at 2GM/c^2; discs 4 and 9, standard {ring_std.fun:.3f}, picture {shadow:.2f} +- {shadow_err:.2f}"))

# ---------------------------------------------------------------- Q603 matter seen inside 7GM/c^2
puls = {}
for k in ("J0740", "J0437"):
    m, dm = M[f"{k}_mass"][0], M[f"{k}_mass"][1]
    R, dR = M[f"{k}_km"][0] * 1e3, M[f"{k}_km"][2] * 1e3
    puls[k] = dict(strain=7 * m * MSUN_LEN / R, strain_least=7 * (m - dm) * MSUN_LEN / (R + dR), widths_of_edge=R / edge(m),
                   level_reached=edge(m) / R)
x, dx = M["J0030_compact"][0], M["J0030_compact"][1]
puls["J0030"] = dict(strain=7 * x, strain_least=7 * (x - dx), widths_of_edge=1 / (2 * x), level_reached=2 * x)
touch = 7 * MSUN_LEN * 70
f_at = lambda sep: math.sqrt(G * 70 * SUN / sep**3) / math.pi
num["Q603"] = dict(pulsars=puls, touch_km=touch / 1e3, signal_at_touch_Hz=f_at(touch), signal_at_350_km_Hz=f_at(350e3))
lines.append(("Q603", all(p["strain_least"] > 1 for p in puls.values()) and puls["J0740"]["strain_least"] >= 1.35
              and all(p["widths_of_edge"] >= 2 for p in puls.values()) and 700e3 < touch < 750e3 and 45 < f_at(touch) < 55,
              "7GM/(Rc^2) = " + ", ".join(f"{k} {p['strain']:.2f} (least {p['strain_least']:.2f})" for k, p in puls.items())
              + f"; shells touch at {touch/1e3:.0f} km, {f_at(touch):.1f} Hz"))

# ---------------------------------------------------------------- Q604 a transistor's two limits


def channel(swing, L, u=1.0):
    """Gated channel without friction and with a narrowest place, w = 1 + (x/L)^2. swing = e U0/m = s0^2.
    Returns the share of the swing left at the choke and the slope of flow less wave speed there."""
    flux = lambda y: y * math.sqrt(2 * (swing - y))                  # U v in units of swing
    top = minimize_scalar(lambda y: -flux(y), bounds=(1e-9 * swing, swing * (1 - 1e-12)), method="bounded",
                          options=dict(xatol=1e-14 * swing))
    y0, f0 = top.x, -top.fun
    h = 1e-3 * L

    def diff(x):                                                     # flow less wave speed at x
        want = f0 / (1 + (x / L)**2)
        lo, hi = (y0, swing * (1 - 1e-15)) if x < 0 else (1e-12 * swing, y0)
        y = brentq(lambda q: flux(q) - want, lo, hi, xtol=1e-16 * swing, rtol=1e-15)
        return math.sqrt(2 * (swing - y)) - math.sqrt(y)
    return y0 / swing, (diff(h) - diff(-h)) / (2 * h)


chan = {}
for s0 in (3e5, 1e6):
    for L in (1e-7, 1e-6, 1e-5):
        left, sl = channel(s0**2, L)
        chan[f"s0={s0:g} L={L:g}"] = dict(level_left=left, slope_per_s=sl, slope_times_L_over_s0=sl * L / s0,
                                         temperature_K=hbar * sl / (2 * math.pi * kB))
hole = {}
for nme, m in holes.items():
    r = edge(m)
    sl = 0.5 * math.sqrt(2 * G * SUN * m) * r**-1.5
    T = hbar * sl / (2 * math.pi * kB)
    hole[nme] = dict(choke_at_level=2 * G * SUN * m / (r * c**2), slope_per_s=sl, slope_times_mass=sl * m, temperature_K=T,
                     over_hawking=T / (hbar * c**3 / (8 * math.pi * G * SUN * m * kB)))
num["Q604"] = dict(channel=chan, hole=hole,
                   pair_exponents="Schwinger pi m^2 c^3/(hbar e E), choke 2 pi m c^3/(hbar a) with a = eE/m: ratio 2")
ok604 = all(abs(v["level_left"] - 2 / 3) < 1e-6 for v in chan.values()) \
    and max(v["slope_times_L_over_s0"] for v in chan.values()) - min(v["slope_times_L_over_s0"] for v in chan.values()) < 1e-6 \
    and all(abs(v["choke_at_level"] - 1) < 1e-12 and abs(v["over_hawking"] - 1) < 1e-9 for v in hole.values()) \
    and max(v["slope_times_mass"] for v in hole.values()) / min(v["slope_times_mass"] for v in hole.values()) - 1 < 1e-9
one = chan["s0=1e+06 L=1e-06"]
lines.append(("Q604", ok604, f"level left {one['level_left']:.6f}, slope x length / s0 {one['slope_times_L_over_s0']:.6f}, "
              f"{one['temperature_K']:.2f} K at 1e6 m/s over 1e-6 m; holes: over Hawking's {hole['ten suns']['over_hawking']:.12f}"))

# ---------------------------------------------------------------- Q605 what goes into the kernel
X = sp.symbols("X", real=True)                                       # GM/(rc^2)
# each form is given by the fourth power of the clock rate, which is a plain polynomial, so nothing hangs on roots
forms = {"A = 7GM/rc^2, rate S (Volume 3 ch. 15, 20, 21)": (1 - 49 * X**2)**2,
         "A = r_s/r, rate S (Volume 9 ch. 7 line 27)": (1 - 4 * X**2)**2,
         "A^2 = r_s/r, rate S (research 2026-06-11, line 238)": (1 - 2 * X)**2,
         "A^2 = 1-(1-r_s/r)^2, rate sqrt(S) (research 2026-06-11, line 231)": 1 - (1 - (1 - 2 * X)**2)}
kern = {}
for nme, f4 in forms.items():
    f4 = sp.expand(f4)
    d1, d2 = sp.diff(f4, X).subs(X, 0), sp.diff(f4, X, 2).subs(X, 0)
    first = d1 / 4                                                   # rate = (f4)^(1/4) near f4 = 1
    second = d2 / 8 - sp.Rational(3, 32) * d1**2
    stop = min(q for q in sp.real_roots(sp.Poly(f4, X)) if q > 0)
    kern[nme] = dict(first_order=float(first), second_order=float(second), stops_at_r_over_GM=float(1 / stop))
num["Q605"] = kern
v = list(kern.values())
lines.append(("Q605", v[0]["first_order"] == 0 and v[1]["first_order"] == 0 and v[2]["first_order"] == -1 and v[3]["first_order"] == -1
              and abs(v[2]["stops_at_r_over_GM"] - 2) < 1e-6 and abs(v[3]["stops_at_r_over_GM"] - 2) < 1e-3,
              "first order " + ", ".join(f"{q['first_order']:.0f}" for q in v) + "; stop at " + ", ".join(f"{q['stops_at_r_over_GM']:.3f}" for q in v)))

# ---------------------------------------------------------------- Q606 a standing net that loses nothing
m62 = MSUN_LEN * 62


def delay(d):
    """Light from the light ring down to one spacing d from the edge and back, s. No spin."""
    x = mp.mpf(d)**2 / (4 * 2 * m62)                                 # r - r_s at a real distance d
    tort = lambda y: (2 * m62 + y) + 2 * m62 * mp.log(y / (2 * m62))
    return float(2 * (tort(mp.mpf(m62)) - tort(x)) / c)


def through_the_hump(w, l=2, s=2, r_far=400.0):
    """Share of power that passes the standard hump at rate w (in c^3/GM). Lengths in GM/c^2."""
    V = lambda r: (1 - 2 / r) * (l * (l + 1) / r**2 + 2 * (1 - s**2) / r**3)
    r0 = 2 + 1e-8
    f = lambda r: 1 - 2 / r
    # near the edge psi = exp(-i w r*) (1 + a1 (r - 2)); unknowns psi and dpsi/dr*
    a1 = (l * (l + 1) + 1 - s**2) / (2 * (1 - 4j * w))
    psi0 = 1 + a1 * (r0 - 2)
    y0 = [psi0, -1j * w * psi0 + f(r0) * a1]
    rhs = lambda r, y: [y[1] / f(r), (V(r) - w * w) * y[0] / f(r)]
    sol = solve_ivp(rhs, (r0, r_far), np.array(y0, complex), rtol=1e-11, atol=1e-13, method="DOP853")
    psi, dpsi = sol.y[:, -1]
    rst = r_far + 2 * math.log(r_far / 2 - 1)

    def far(sign):                                                   # exp(sign i w r*) sum a_n r^-n
        a = [1.0 + 0j]
        for n in range(1, 9):
            prev2 = a[n - 2] if n > 1 else 0
            a.append(((n * (n - 1) - l * (l + 1)) * a[n - 1] - 2 * (n * (n - 2) + 1 - s**2) * prev2) / (2j * sign * w * n))
        h = sum(q * r_far**-n for n, q in enumerate(a))
        dh = sum(-n * q * r_far**(-n - 1) for n, q in enumerate(a))
        ph = np.exp(1j * sign * w * rst)
        return ph * h, ph * (1j * sign * w * h + f(r_far) * dh)
    A = np.array([[far(1)[0], far(-1)[0]], [far(1)[1], far(-1)[1]]])
    out, inn = np.linalg.solve(A, np.array([psi, dpsi]))
    return 1 / abs(inn)**2, (abs(out)**2 + 1) / abs(inn)**2


w_ring = 0.37367                                                     # ring-down rate of the two-lobed wave, no spin, standard
passed, total = through_the_hump(w_ring)
limit = val("echo_limit_amp")**2
num["Q606"] = dict(delay_s={"l_node": delay(ELL), "4e-13": delay(4e-13), "5e-28": delay(D_GRAIN), "1.6e-35": delay(1.6e-35)},
                   passed=passed, passed_plus_returned=total, passed_far_400_800=[through_the_hump(w_ring, r_far=q)[0] for q in (200.0, 800.0)],
                   passed_at={str(q): through_the_hump(q)[0] for q in (0.30, 0.34, 0.37367, 0.40, 0.45)},
                   limit_power=limit, first_return_over_limit=passed / limit)
dl = [delay(4e-13), delay(D_GRAIN), delay(1.6e-35)]
lines.append(("Q606", all(0.09 < q < 0.24 for q in dl) and 0.30 <= passed <= 0.60 and passed / limit >= 5,
              f"delays {', '.join(f'{q:.3f}' for q in dl)} s; passes the hump {passed:.3f} (sum {total:.8f}); first return {passed/limit:.1f} times the limit"))

# ---------------------------------------------------------------- Q607 the two prices
vanish = lambda mass_kg, r: 1.5 * math.sqrt(2 * G * mass_kg / r**3)
H0 = val("H0_far") * 1e3 / (1e6 * PC)
earth = vanish(5.9722e24, 6.371e6)
alpha_bound = (14 + 2 * 11) * 1e-9
mu_bound = (7 + 2 * 45) * 1e-8
num["Q607"] = dict(share_per_s_at_earth=earth, share_per_s_at_edge_of_ten_suns=vanish(10 * SUN, edge(10)), growth_per_s=3 * H0,
                   ratio=earth / (3 * H0), slowing_alike_alpha=alpha_bound, slowing_alike_mass_ratio=mu_bound,
                   inflow_speed_at_earth_m_s=math.sqrt(2 * G * 5.9722e24 / 6.371e6))
lines.append(("Q607", abs(earth / 2.6e-3 - 1) < 0.03 and earth / (3 * H0) > 1e14 and max(alpha_bound, mu_bound) < 1e-6,
              f"{earth:.2e} per second, {earth/(3*H0):.1e} times the growth; alike to {max(alpha_bound, mu_bound):.1e}"))

# ---------------------------------------------------------------- Q608 the books' ratings, passed
rating_stress = Y.C.RHO_BULK * c**2 * 2 * Y.alpha                    # Pa, Volume 1 ch. 4 line 271, Volume 4 ch. 1 line 373
R_U, Z = 7.4e-15, 92                                                 # from memory
E_U = Z * e / (4 * math.pi * eps0 * R_U**2)
pull_U = eps0 * E_U**2 / 2
GeVfm3 = 1e9 * e / 1e-45
T_melt = Y.me * c**2 / kB
load = dict(field_at_uranium=E_U, tension_at_uranium_Pa=pull_U, push_in_proton_Pa=val("proton_push_Pa"),
            fireball_J_m3=val("fireball_GeV_fm3") * GeVfm3, fireball_center_J_m3=21.5 * GeVfm3,
            nucleus_J_m3=0.16e45 * 931.494e6 * e, magnetar_T=val("magnetar_T"))
over = dict(stress_by_pull=pull_U / rating_stress, stress_by_push=val("proton_push_Pa") / rating_stress, field=E_U / Y.C.E_CRIT,
            magnetic=val("magnetar_T") / Y.C.B_SNAP, heat=val("fireball_a_K") / T_melt, heat_second=val("fireball_b_K") / T_melt)
num["Q608"] = dict(load=load, over=over, uranium_shift_eV=dict(measured=460.2, error=4.6, reckoned=463.69, page="https://arxiv.org/pdf/2309.15456"),
                   ratings=dict(stress_Pa=rating_stress, field_V_m=Y.C.E_CRIT, magnetic_T=Y.C.B_SNAP, heat_K=T_melt))
lines.append(("Q608", over["stress_by_pull"] > 1e9 and over["stress_by_push"] > 5e12 and over["field"] > 1000 and abs(460.2 - 463.69) < 4.6
              and over["magnetic"] > 50 and over["heat"] > 300,
              ", ".join(f"{k} {q:.3g}" for k, q in over.items())))

# ---------------------------------------------------------------- Q609 where a voxel would be torn
tear = lambda suns, d: (MSUN_LEN * suns * d**2)**(1 / 3)
lightest = lambda d: d * c**2 / (math.sqrt(8) * G)
num["Q609"] = dict(ten_suns_grain_m=tear(10, D_GRAIN), ten_suns_l_node_m=tear(10, ELL), lightest_grain_kg=lightest(D_GRAIN),
                   lightest_l_node_kg=lightest(ELL), ten_suns_planck_m=tear(10, L_PLANCK))
lines.append(("Q609", abs(tear(10, D_GRAIN) / 1.5e-17 - 1) < 0.05 and abs(tear(10, ELL) / 1.3e-7 - 1) < 0.05
              and lightest(D_GRAIN) < 1 and lightest(ELL) < 1e15,
              f"{tear(10, D_GRAIN):.3g} m and {tear(10, ELL):.3g} m; {lightest(D_GRAIN):.3g} kg and {lightest(ELL):.3g} kg"))

# ---------------------------------------------------------------- beyond the lines: how hard the medium is known to have been worked
m, R = val("J0740_mass"), val("J0740_km") * 1e3
pull_ns = G * SUN * m / R**2 / math.sqrt(1 - edge(m) / R)
num["survived"] = dict(
    level_2GM_over_rc2=dict(value=edge(m) / R, where="surface of J0740+6620"),
    pull_m_s2=dict(value=pull_ns, where="surface of J0740+6620, held still", share_of_clock_rate_lost_across_a_voxel=pull_ns * D_GRAIN / c**2,
                   skin_if_that_were_the_limit_m=c**2 / pull_ns),
    stretch_per_s2=dict(value=G * SUN * m / R**3, where="surface of J0740+6620"),
    push_Pa=dict(value=val("proton_push_Pa"), where="inside a proton, steady"),
    energy_J_m3=dict(value=val("fireball_GeV_fm3") * GeVfm3, where="lead on lead, 1 fm/c after, for about 1e-23 s"),
    pull_along_field_lines_Pa=dict(value=pull_U, where="surface of a uranium nucleus"),
    field_V_m=dict(value=E_U, where="surface of a uranium nucleus"),
    magnetic_T=dict(value=val("magnetar_T"), where="SGR 1806-20"),
    heat_K=dict(value=val("fireball_b_K"), error=M["fireball_b_K"][1], where="gold on gold"))
num["skin"] = {f"limit {y:.3g} of the clock rate lost across a voxel": dict(spacings=1 / y, metres=D_GRAIN / y) for y in (1.0, math.sqrt(Y.alpha), Y.alpha)}

# a voxel held still at a real distance q from the edge: pull c^2/q, and by Unruh's rule a heat hbar c/(2 pi kB q), at every mass
felt = hbar * c / (2 * math.pi * kB)                                 # m K
num["added_after"] = dict(
    heat_felt_times_distance_m_K=felt,
    heat_felt_one_spacing_out_K=felt / D_GRAIN,
    distance_where_it_is_the_printed_melting_K_m=felt / T_melt,
    distance_where_it_is_2_65e12_K_m=felt / 2.65e12,
    heat_seen_from_far_ten_suns_K=hole["ten suns"]["temperature_K"],
    energy_of_what_falls_in_over_its_rest_energy_one_spacing_out={n: 1 / num["Q601"][n]["clock_rate_one_spacing_out"] for n in holes},
    push_on_a_voxel_with_the_books_weight_one_spacing_out_Pa=Y.C.RHO_BULK * c**2,
    spacings_out_where_that_push_is_the_books_rating=Y.C.RHO_BULK * c**2 / rating_stress,
    resistance_of_the_edge_ohm_per_square=1 / (eps0 * c),
    packing_at_the_ground_over_the_moons_distance_if_none_vanish=(384400 / 6371)**1.5,
    first_return_amplitude_over_limit=math.sqrt(passed) / val("echo_limit_amp"),
    # a skin that sends a wave off in every direction: the escape cone near the edge is 27 pi/4 times the clock rate squared
    # (standard, arXiv 1904.05363 equation 9), so of the outward half 27/8 times that gets out
    share_that_gets_out_one_spacing_off={n: 27 / 8 * num["Q601"][n]["clock_rate_one_spacing_out"]**2 for n in holes},
    most_a_skin_may_send_straight_back=limit / passed,
    wavelength_of_the_ring_down_one_spacing_out_in_spacings=math.pi / (2 * w_ring))

report("level.json", lines, num)
