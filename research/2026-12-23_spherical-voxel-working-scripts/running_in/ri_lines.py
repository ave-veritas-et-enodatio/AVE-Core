"""Q632, Q635, Q637, Q638, Q640 to Q643: the lines that are formulas on measured numbers, each worked a second way where one exists.

Usage: python ri_lines.py   (a few seconds; needs numpy, scipy). Writes lines.json.
"""
import math

import numpy as np
from scipy.integrate import quad, solve_ivp

from ri_common import (AGE, C_FULL, D, EARTH, G, LOAD_BOOKS, M87_SUNS, MSUN_LEN, PC, RHO_BOOKS, SGRA_SUNS, SHARE_BOOKS, SUN, SUNBODY, YEAR, Y, c, e, inside, r_s,
                       report, val)

N = {}
L = []

# ------------------------------------------------------------------------------ Q632: the stream, where it loses
GM, R, A = EARTH["GM"], EARTH["R"], EARTH["moon"]
theta = 1.5 * math.sqrt(2 * GM / R**3)
speed = lambda r: math.sqrt(2 * GM / r)
through_ground = 4 * math.pi * R**2 * speed(R)                       # m^3/s, all of it lost inside
outside = quad(lambda r: 4 * math.pi * r**2 * 1.5 * math.sqrt(2 * GM / r**3), R, A, epsrel=1e-10)[0]
ratio = outside / through_ground
too_weak = (A / R) ** 3                                              # r^2 v constant: pull v dv/dr falls as 1/r^5
N["Q632"] = dict(share_a_second_at_ground=theta, lost_outside_over_inside=ratio, by_formula=(A / R) ** 1.5 - 1, too_weak_at_the_moon=too_weak,
                 lost_a_second_at_ground_of_ten_suns=1.5 * math.sqrt(2 * G * 10 * SUN / r_s(10) ** 3), minutes_to_lose_e_fold=1 / theta / 60)
L.append(("Q632", inside(theta, 2.625e-3, 2.64e-3) and inside(ratio, 460, 475) and inside(too_weak, 1e5, 4e5),
          f"{theta:.3e} a second; outside over inside {ratio:.1f}; {too_weak:.2e} times too weak"))

# ------------------------------------------------------------------------------ Q635: the stream, what a voxel may leave behind
bodies = {"Uranus": (5.7939e15, 2.5362e7, val("uranus_heat_W_m2")), "the Moon": (4.9028e12, 1.7374e6, val("moon_heat_W_m2")), "the Earth": (GM, R, val("earth_heat_W_m2"))}
leaves = {k: flux / math.sqrt(2 * g / r) for k, (g, r, flux) in bodies.items()}
copper = val("copper_unexplained_W_kg") * 8960 / theta
most = max(leaves.values())
N["Q635"] = dict(J_per_m3_gone=leaves, cold_copper=copper, books_J_m3=RHO_BOOKS, books_over={**{k: RHO_BOOKS / v for k, v in leaves.items()}, "cold copper": RHO_BOOKS / copper},
                 per_voxel_J=min(leaves.values()) * D**3, per_voxel_eV=min(leaves.values()) * D**3 / e)
L.append(("Q635", all(inside(v, 3e-6, 9e-6) for v in leaves.values()) and inside(copper, 2e-5, 5e-5) and all(inside(v, 1e28, 1e30) for v in N["Q635"]["books_over"].values()),
          ", ".join(f"{k} {v:.1e}" for k, v in leaves.items()) + f", copper {copper:.1e} J/m^3; books {RHO_BOOKS:.2e}, {RHO_BOOKS/copper:.1e} to {RHO_BOOKS/min(leaves.values()):.1e} times"))

# ------------------------------------------------------------------------------ Q637, Q638: the drain. Lengths in GM/c^2, times in GM/c^3
rr = np.linspace(1.2, 2.0, 800001)
C_num = float(np.sqrt(np.max(rr**3 * (2 - rr))))
C_max = 3 * math.sqrt(3) / 4


def end_of(C):
    """The larger root of r^3 (2 - r) = C^2: where the slice turns round."""
    lo, hi = 1.5, 2.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid**3 * (2 - mid) > C * C else (lo, mid)
    return (lo + hi) / 2


def under_root(r, rc, C):
    """r^4 - 2 r^3 + C^2 with its root at rc taken out by hand: (r - rc) x cubic."""
    a2 = rc - 2
    a1 = rc * a2
    a0 = rc * a1
    return ((r + a2) * r + a1) * r + a0


def slice_time(C):
    """Far time of the steady slice of strength C that starts symmetric at time nought (principal value at the edge)."""
    rc = end_of(C)
    mid = (rc + 2) / 2
    g = lambda r: C * r / math.sqrt(max(under_root(r, rc, C), 0))                     # still to be divided by sqrt(r - rc) (r - 2)
    part1 = quad(lambda s: 2 * g(rc + s * s) / (rc + s * s - 2), 0, math.sqrt(mid - rc), epsabs=1e-12, epsrel=1e-12, limit=400)[0]
    part2 = quad(lambda r: g(r) / math.sqrt(r - rc), mid, 6, weight="cauchy", wvar=2.0, epsabs=1e-12, epsrel=1e-12, limit=400)[0]
    part3 = quad(lambda r: g(r) / math.sqrt(r - rc) / (r - 2), 6, math.inf, epsabs=1e-13, epsrel=1e-12, limit=400)[0]
    return -(part1 + part2 + part3)


def inner_volume(C):
    """Volume of the slice between its turning place and the edge."""
    rc = end_of(C)
    f = lambda s: 2 * (rc + s * s) ** 4 / math.sqrt(max(under_root(rc + s * s, rc, C), 1e-300))
    return 4 * math.pi * quad(f, 0, math.sqrt(2 - rc), epsabs=1e-12, epsrel=1e-12, limit=400)[0]


missing = [0.5, 0.3, 0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 1e-3, 1e-4, 1e-5]
times = [slice_time(C_max * (1 - m)) for m in missing]
t_1 = times[missing.index(0.01)]
folds = [(times[i + 1] - times[i]) / math.log(missing[i] / missing[i + 1]) for i in range(len(missing) - 1)]
grow = []
for m in (1e-3, 1e-4, 1e-5):
    a, b = C_max * (1 - 1.05 * m), C_max * (1 - 0.95 * m)
    grow.append((inner_volume(b) - inner_volume(a)) / (slice_time(b) - slice_time(a)) / (4 * math.pi * C_max))
delta = end_of(C_max * 0.99) - 1.5
published = -3 * math.sqrt(6) / 4 * math.log(delta) - 0.2181
N["Q637"] = dict(C_max_in_GM_c2_squared=C_max, by_search=C_num, in_r_s_squared=C_max / 4, speed_at_edge_in_c=C_max / 4, volume_a_second_in_GM=4 * math.pi * C_max,
                 published_growth=3 * math.sqrt(3) * math.pi, inside_gain_over_what_runs_in={"0.1 per cent short": grow[0], "0.01": grow[1], "0.001": grow[2]},
                 m3_a_second={"our galaxy's hole": 4 * math.pi * C_max * (MSUN_LEN * SGRA_SUNS) ** 2 * c, "ten suns": 4 * math.pi * C_max * (MSUN_LEN * 10) ** 2 * c})
L.append(("Q637", abs(C_max / 4 - 0.325) < 5e-4 and abs(4 * math.pi * C_max - 16.3) < 0.05 and abs(grow[-1] - 1) < 0.01 and abs(C_num / C_max - 1) < 1e-9,
          f"{C_max/4:.4f} of light's speed at the edge; {4*math.pi*C_max:.3f} (GM/c^2)^2 c a second; inside gains {grow[0]:.4f}, {grow[1]:.4f}, {grow[2]:.5f} of it"))
sec = MSUN_LEN * SGRA_SUNS / c
N["Q638"] = dict(time_to_1_per_cent=t_1, by_the_published_law=published, seconds_for_our_galaxys_hole=t_1 * sec, seconds_for_62_suns=t_1 * MSUN_LEN * 62 / c,
                 missing=dict(zip(map(str, missing), times)), one_fold={f"{a} to {b}": q for a, b, q in zip(missing[:-1], missing[1:], folds)}, published_fold=3 * math.sqrt(6) / 8)
L.append(("Q638", inside(t_1, 4.0, 4.6) and abs(folds[-1] / 0.92 - 1) < 0.02 and inside(t_1 * sec, 80, 100),
          f"{t_1:.3f} GM/c^3 (published law {published:.3f}), {t_1*sec:.0f} s for our galaxy's hole; one fold {folds[-1]:.4f} (published {3*math.sqrt(6)/8:.4f})"))

# ------------------------------------------------------------------------------ Q640: a hole that moves
V = val("sun_against_background_m_s")
q = C_FULL * c / V                                                   # r_s^2
tube, bend = 2 * math.sqrt(q), math.sqrt(4 * q / (1 - math.exp(-2 * SHARE_BOOKS)))


def past(b):
    """A parcel at distance b (in sqrt(q)) from the way of the hole: its distance after, or 0 if taken in."""
    f = lambda t, u: [0 - u[0] / (u[0] ** 2 + u[1] ** 2) ** 1.5, 1 - u[1] / (u[0] ** 2 + u[1] ** 2) ** 1.5]
    near = lambda t, u: u[0] ** 2 + u[1] ** 2 - 1e-3
    near.terminal = True
    so = solve_ivp(f, (0, 4e4), [b, -2e4], events=near, rtol=1e-10, atol=1e-12)
    return 0.0 if len(so.t_events[0]) else so.y[0, -1]


lo, hi = 1.5, 2.5
for _ in range(30):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if past(mid) < 0.05 else (lo, mid)
b_bend = bend / math.sqrt(q)
N["Q640"] = dict(speed_m_s=V, tube_radius_in_edge_radii=tube, tube_by_paths=lo * math.sqrt(q), still_place_behind=math.sqrt(q), bent_for_good_within=bend,
                 share_there_by_paths=math.log(b_bend / past(b_bend)), at_600_km_s=dict(tube=2 * math.sqrt(C_FULL * c / 6e5), bent=bend * math.sqrt(V / 6e5)),
                 tube_for_our_galaxys_hole_m=tube * r_s(SGRA_SUNS))
L.append(("Q640", inside(tube, 30, 35) and inside(bend, 60, 100) and abs(lo * math.sqrt(q) / tube - 1) < 0.01,
          f"tube {tube:.1f} edge radii (paths {lo*math.sqrt(q):.1f}), bent within {bend:.1f} (share there {N['Q640']['share_there_by_paths']:.4f})"))

# ------------------------------------------------------------------------------ Q641: friction in the full drain
P_eta = lambda suns, r1: 16 * math.pi * C_FULL**2 * r_s(suns) ** 4 * c**2 / (r1 * r_s(suns)) ** 3                    # W per Pa s, outside r1 edge radii
by_sum = quad(lambda r: 4 * math.pi * r**2 * 12 * (C_FULL * c) ** 2 / r**6, 1, np.inf)[0]                             # with r_s = 1
eta_age = {s: s * SUN * c**2 / (P_eta(s, 1) * AGE) for s in (10.0, SGRA_SUNS, M87_SUNS)}
eta_bh1 = val("gaia_bh1_xrays_W") / P_eta(val("gaia_bh1_suns"), 3)
eta_waves = val("friction_from_waves_Pa_s")
eta_one = eta_age[10.0]
N["Q641"] = dict(heat_over_eta_rs_c2=P_eta(10, 1) / (r_s(10) * c**2), by_sum=by_sum / c**2, eta_to_last_Pa_s=eta_age, waves_allow=eta_waves, waves_over=eta_waves / eta_one,
                 eta_if_seen_gaia_bh1=eta_bh1, share_of_weight_spent_at_waves_limit=eta_one and eta_waves / eta_one,
                 eta_if_seen={"SgrA* 5e28 W": 5e28 / P_eta(SGRA_SUNS, 3), "M87* 1e35 W": 1e35 / P_eta(M87_SUNS, 3)})
L.append(("Q641", abs(P_eta(10, 1) / (r_s(10) * c**2) - 5.3) < 0.05 and all(inside(v, 3e8, 5e8) for v in eta_age.values()) and inside(eta_waves / eta_one, 5, 6) and inside(eta_bh1, 30, 100),
          f"{P_eta(10,1)/(r_s(10)*c**2):.3f} eta r_s c^2; under {eta_one:.2e} Pa s at any mass, {eta_waves/eta_one:.2f} times under the waves' {eta_waves:.1e}; {eta_bh1:.0f} Pa s at Gaia BH1"))

# ------------------------------------------------------------------------------ Q642: a yield load
ball = 2 * math.pi / val("ball_in_a_yielding_stuff")                 # push needed over k R^2
rs87 = r_s(M87_SUNS)
offset_pc = val("M87_offset_arcsec") / 206264.806 * val("M87_away_pc")
per_pull, cluster, deg = val("M87_offset_per_pull")
pull_cluster = G * cluster * SUN / (math.radians(deg) * val("M87_away_pc") * PC) ** 2
pull_here = pull_cluster * offset_pc / per_pull                      # what the stars' core pulls back with at that offset
r10 = 10 / 206264.806 * val("M87_away_pc") * PC
pull_most = val("M87_stars_speed_m_s") ** 2 / r10
k_offset = M87_SUNS * SUN * pull_here / (ball * rs87**2)
k_most = M87_SUNS * SUN * pull_most / (ball * rs87**2)
work = lambda suns, out: 8 * math.sqrt(3) * math.pi * C_FULL * r_s(suns) ** 2 * c * math.log(out)                    # W per Pa, from the edge out to `out` edge radii
work_sum = quad(lambda r: 4 * math.pi * r**2 * math.sqrt(2) * math.sqrt(6) / r**3, 1, bend)[0] * C_FULL * c           # the same by a sum, r_s = 1
k_drain = M87_SUNS * SUN * c**2 / (AGE * work(M87_SUNS, bend))
ks = [k_offset, k_most, k_drain]
v_orb = 7.2e3
suns1 = val("gaia_bh1_suns")
N["Q642"] = dict(push_over_k_R2=ball, offset_pc=offset_pc, pull_at_offset=pull_here, greatest_pull=pull_most, k_goes_round_by_offset_Pa=k_offset, k_goes_round_by_greatest_pull_Pa=k_most,
                 k_drains_Pa=k_drain, work_by_sum_over_formula=work_sum / (work(M87_SUNS, bend) / rs87**2), books_load_Pa=LOAD_BOOKS, books_over_the_loosest=LOAD_BOOKS / max(ks),
                 seconds_until_the_books_load_would_use_up_our_galaxys_hole=SGRA_SUNS * SUN * c**2 / (LOAD_BOOKS * work(SGRA_SUNS, bend)),
                 seconds_until_the_books_load_would_stop_ten_suns_at_370_km_s=10 * SUN * V / (LOAD_BOOKS * ball * r_s(10) ** 2),
                 other_holes_Pa=dict(gaia_bh1_goes_round_on_its_orbit_1e9_years=suns1 * SUN * v_orb / (ball * r_s(suns1) ** 2 * 1e9 * YEAR),
                                     gaia_bh1_drains=suns1 * SUN * c**2 / (AGE * work(suns1, bend)), SgrA_drains=SGRA_SUNS * SUN * c**2 / (AGE * work(SGRA_SUNS, bend))),
                 k_if_heat_were_seen_Pa={"SgrA* 5e28 W": 5e28 / work(SGRA_SUNS, bend / 3), "M87* 1e35 W": 1e35 / work(M87_SUNS, bend / 3)}, air_Pa=101325)
L.append(("Q642", inside(k_offset, 1, 100) and inside(k_most, 500, 5000) and inside(k_drain, 200, 2000) and LOAD_BOOKS / max(ks) >= 1e17,
          f"goes round: {k_offset:.1f} Pa by its place, {k_most:.0f} Pa by the greatest pull; drains: {k_drain:.0f} Pa; books {LOAD_BOOKS:.2e}, {LOAD_BOOKS/max(ks):.1e} times"))

# ------------------------------------------------------------------------------ Q643: weight and supply
intake = lambda suns: 4 * math.pi * C_FULL * r_s(suns) ** 2 * c      # m^3/s
weight = M87_SUNS * SUN * c**2 / (intake(M87_SUNS) * AGE)
H0 = Y.val("H0_far") * 1e3 / (1e6 * PC)
taken = {m: val("holes_suns_per_Mpc3") / m * intake(m) / (1e6 * PC) ** 3 / (3 * H0) for m in (1e8, 3e8, 1e9, 1e10)}
ball_of = lambda suns, t: (3 * C_FULL * r_s(suns) ** 2 * c * t) ** (1 / 3) / PC
N["Q643"] = dict(energy_plus_pressure_under_J_m3=weight, books_over=RHO_BOOKS / weight, share_of_growth_taken_in_if_all_holes_weigh=taken,
                 volume_taken_in_1e10_years_as_a_ball_pc={"our galaxy's": ball_of(SGRA_SUNS, AGE), "M87's": ball_of(M87_SUNS, AGE)},
                 seconds_until_the_books_weight_would_double_M87=weight / RHO_BOOKS * AGE)
L.append(("Q643", inside(weight, 5e3, 2e4) and inside(RHO_BOOKS / weight, 1e19, 1e21) and all(v < 1e-18 for v in taken.values()),
          f"under {weight:.2e} J/m^3; books {RHO_BOOKS/weight:.1e} times that; holes take in {taken[3e8]:.1e} of growth ({taken[1e10]:.1e} if all had 1e10 suns)"))

# ------------------------------------------------------------------------------ added after, not part of any line
N["added_after"] = dict(
    line_defects_per_m2_for_the_stream_to_slip_at_the_ground=theta / (D * c), spacing_of_those_lines_nm=1e9 / math.sqrt(theta / (D * c)),
    shape_flow_a_second_at_ground=math.sqrt(2 * GM / R**3), friction_of_the_stream_by_cold_copper_Pa_s=val("copper_unexplained_W_kg") * 8960 / (3 * 2 * GM / R**3),
    least_drift_for_a_proton_as_one_m_s=1.67262192e-27 * c**2 / 6.62607015e-34 * D, voxels_a_second_at_full_drain=C_FULL * c / D,
    growth_feeds_the_drain_within_pc=(C_FULL * r_s(SGRA_SUNS) ** 2 * c / H0) ** (1 / 3) / PC,
    # the least drain: one voxel in for each swing of the pictures' light
    least_drain=dict(m_s=val("pictures_hz") * D, metres_in_1e10_years=val("pictures_hz") * D * AGE, share_of_full=val("pictures_hz") * D / (C_FULL * c),
                     lets_the_books_load_be_paid_by_the_weight=LOAD_BOOKS * work(SGRA_SUNS, bend) * val("pictures_hz") * D / (C_FULL * c) * AGE / (SGRA_SUNS * SUN * c**2)),
    # a hole that takes in just what it runs into, the medium closing behind it, its weight paying: counted roughly as k x pi r_s^2 x speed
    loosest_yield_load_M87_Pa=M87_SUNS * SUN * c**2 / (AGE * math.pi * rs87**2 * V),
    hours_through_our_galaxys_hole_at_370_and_600_km_s=[2 * r_s(SGRA_SUNS) / v / 3600 for v in (V, 6e5)],
    air_at_sea_level_Pa=101325.0,
    # a voxel that keeps its volume, outside a star put together from far away: stretched toward the star by GM/(r c^2) and squeezed sideways by half of that, to first order
    stretch_at_the_surface={"the Earth": GM / (R * c**2), "the Sun": SUNBODY["GM"] / (SUNBODY["R"] * c**2), "J0740+6620": Y.val("J0740_mass") * MSUN_LEN / (Y.val("J0740_km") * 1e3)},
    # a gravity's wave as caught on Earth, if it is a wave of the medium's shape and carries the standard energy: stiffness c^2 w^2/(16 pi G), load = stiffness x height
    load_of_a_caught_wave_Pa=c**2 * (2 * math.pi * 150) ** 2 / (16 * math.pi * G) * val("GW150914_height"),
    least_drift_for_x_rays_of_1_keV_m_s=1e3 * e / 6.62607015e-34 * D)
N["added_after"]["books_over_the_loosest_of_all"] = LOAD_BOOKS / N["added_after"]["loosest_yield_load_M87_Pa"]
N["added_after"]["caught_wave_over_the_loosest_of_all"] = N["added_after"]["load_of_a_caught_wave_Pa"] / N["added_after"]["loosest_yield_load_M87_Pa"]

if __name__ == "__main__":
    report("lines.json", L, N)
