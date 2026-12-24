"""Q636: how fast may a voxel go? Slowly enough not to knock matter, fast enough not to dim the highest light.

In the stream a share theta of the medium goes each second, one voxel at a time and at random. A voxel
goes in a time T: smoothly, as exp(-t^2/2T^2). First-order quantum rules throughout.

Matter may feel it in two ways.
  flow     only through the flow it makes, a sink of one voxel's volume, by v.p, the term that makes gravity in the stream
  contact  also as a push of height hbar c / d over the volume d^3 of the voxel while it goes
Light finds an empty spot of a voxel's size while it lasts (Rayleigh).
Usage: python ri_noise.py   (a second; needs numpy)
"""
import json
import math

import numpy as np

from ri_common import D, EARTH, HERE, PC, YEAR, c, e, hbar, val

MN, ME = 1.67262192e-27, 9.1093837e-31
theta = 1.5 * math.sqrt(2 * EARTH["GM"] / EARTH["R"] ** 3)           # share a second at the ground
v_esc = math.sqrt(2 * EARTH["GM"] / EARTH["R"])
FULL = math.sqrt(2 * math.pi)                                        # a voxel that goes as exp(-t^2/2T^2) is away FULL x T

# ---------------------------------------------------------------- light: the longest T
k_light = val("light_PeV") * 1e15 * e / (hbar * c)
spot = 8 * math.pi / 3 * k_light**4 * (D / 2) ** 6                   # m^2
way_earth = 3 * v_esc                                                # the share lost a second, summed along the way in: m/s
v_gal = np.mean(val("escape_from_galaxy_m_s"))
way_galaxy = 2 * v_gal / (8200 * PC) * val("light_way_kpc") * 1e3 * PC
T_max = 1 / (FULL * spot / D**3 * (way_earth + way_galaxy))
missing_allowed = 1 / (spot / D**3 * val("light_way_kpc") * 1e3 * PC)

# ---------------------------------------------------------------- matter
events, ktyr = val("knocks_in_water")
seen = events / (ktyr * 1e6 / 1.66053907e-27 * YEAR)                 # knocks a second and nucleon, all of them
LIMIT_W_KG = val("copper_unexplained_W_kg")
g = hbar * c * D**2                                                  # J m^3, the contact push summed over its volume


def rate(q, m):
    """hbar x rate of a free particle that took up wave number q from rest, J."""
    p = hbar * q * c
    return np.sqrt((m * c * c) ** 2 + p**2) - m * c * c


def over_q(m, T, least_J=0.0, power=0):
    """Integral of q^2 exp(-(w T)^2) (hbar w)^power dq / (2 pi^2) over all knocks of at least least_J."""
    top = 40 * max(1 / (c * T), math.sqrt(2 * m / (hbar * T)))
    q = np.geomspace(1e-7 * top, top, 60001)
    w = rate(q, m)
    f = q**2 * np.exp(-np.minimum((w / hbar * T) ** 2, 700)) * w**power * (w >= least_J)
    return np.trapezoid(f, q) / (2 * math.pi**2)


def flow_knocks(m, T, least_J=0.0, power=0):
    return theta * D**3 / 4 * over_q(m, T, least_J, power)          # a second and particle


def contact_knocks(m, T, least_J=0.0, power=0, charge=1.0):
    return theta / D**3 * (charge * g / hbar) ** 2 * 2 * math.pi * T**2 * over_q(m, T, least_J, power)


GEV = 1e9 * e
CU = dict(rho=8960.0, A=63.546, Z=29, sound=4760.0, E_F=7.0 * e, free_electrons=8.49e28)
n_cu = CU["rho"] / (CU["A"] * 1.66053907e-27)


def heat_phonons(T, charge):
    """Contact: watts per kg of copper taken up by the whole crystal, a voxel of the push felt charge x g by each nucleus."""
    return theta / D**3 * (charge * g * n_cu) ** 2 * T**2 / (2 * math.pi * CU["rho"]) * (3 * math.sqrt(math.pi) / 8) / (CU["sound"] * T) ** 5 / CU["rho"]


def heat_electrons(T):
    """Contact: watts per kg taken up by copper's free electrons near their top level."""
    N1 = 3 * CU["free_electrons"] / (4 * CU["E_F"])
    return theta / D**3 * math.pi**1.5 * N1**2 * g**2 * hbar / T / CU["rho"]


def heat_flow(T):
    """Flow: watts per kg, nucleons and electrons taken as free (T shorter than any time of a crystal)."""
    return flow_knocks(MN, T, 0, 1) / MN + flow_knocks(ME, T, 0, 1) * CU["Z"] / CU["A"] / 1.66053907e-27


def least_T(f, limit, lo, hi):
    """The T past which f(T) stays under the limit; f falls with T."""
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if f(mid) > limit else (lo, mid)
    return math.sqrt(lo * hi)


T_knock_flow = least_T(lambda T: flow_knocks(MN, T, GEV), seen, 1e-30, 1e-18)
T_heat_flow = least_T(heat_flow, LIMIT_W_KG, 1e-33, 1e-18)
T_flow = max(T_knock_flow, T_heat_flow)
contact = {}
for name, charge in (("a nucleus counts as one", 1.0), ("each nucleon counts", CU["A"]), ("each quark counts", 3 * CU["A"])):
    contact[name] = least_T(lambda T: heat_phonons(T, charge), LIMIT_W_KG, 1e-15, 1e-6)
T_elec = least_T(heat_electrons, LIMIT_W_KG, 1e-20, 1e-6)
free_between = {f"{T:.0e}": contact_knocks(ME, T, 0, 1) * CU["Z"] / CU["A"] / 1.66053907e-27 for T in (1e-21, 1e-19, 1e-17, 1e-15)}   # W/kg, atoms' electrons as free
window_flow = T_max / T_flow
window_contact = {k: T_max / max(v, T_elec) for k, v in contact.items()}

# ---------------------------------------------------------------- jitter in lengths, flow only: each going voxel draws its surroundings in as d^3/(4 pi r^2)
beam = 0.06                                                          # m
walk = theta * D**3 / (4 * math.pi * beam)                           # m^2/s
f = 100.0
jitter = math.sqrt(2 * 2 * 2 * walk / (2 * math.pi * f) ** 2) / math.sqrt(4e3 / beam)   # crude: independent lengths of one beam's width along 4 km
out = dict(theta=theta, T_longest=T_max, light=dict(spot_m2=spot, by_earth=way_earth, by_galaxy=way_galaxy, share_missing_allowed_on_the_way=missing_allowed),
           seen_knocks_per_s_and_nucleon=seen, T_shortest_flow=T_flow, by_knocks=T_knock_flow, by_heat=T_heat_flow, window_flow=window_flow,
           T_shortest_contact=contact, T_shortest_contact_electrons=T_elec, window_contact=window_contact, contact_W_per_kg_if_free=free_between,
           flow_heat_at_shortest_W_kg=heat_flow(T_flow), jitter_m_per_rthz_at_100hz=jitter, voxels_gone_per_m3_s=theta / D**3)
first = T_flow < 1e-23 and T_max > 1e-12
second = {k: v >= 10 for k, v in window_contact.items()}
out["Q636"] = dict(holds=bool(first and all(second.values())), first_half=bool(first), second_half=second,
                   text=f"flow only: {T_flow:.2e} to {T_max:.2e} s, a factor {window_flow:.1e}; contact: " + ", ".join(f"{k} {v:.2g}" for k, v in window_contact.items()))
(HERE / "noise.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
print("Q636", "HOLDS" if out["Q636"]["holds"] else "FAILS", out["Q636"]["text"])
print(json.dumps(out, indent=1, default=float))
