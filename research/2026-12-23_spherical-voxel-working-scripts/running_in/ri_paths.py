"""Q634: does a freely falling medium cross itself behind a body?

Parcels start far upstream, all with the stream's velocity, and follow Newton's law through the body.
A stream crosses itself where parcels from two sides reach the line behind the body's middle.
Earth: its measured layers of density (PREM). Sun: a standard ball of gas (Emden) in two versions,
central density 76 and 215 g/cm^3; the measured Sun's, about 150, lies between.
Usage: python ri_paths.py   (some 20 s; needs numpy, scipy)
"""
import json
import math

import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp

from ri_common import EARTH, HERE, SUNBODY, inside, val


# ---------------------------------------------------------------- the Earth's density, from memory (PREM), kg/m^3 against r/6371 km
def prem(r_km):
    q = r_km / 6371.0
    for top, poly in ((1221.5, (13.0885, 0, -8.8381)), (3480.0, (12.5815, -1.2638, -3.6426, -5.5281)), (5701.0, (7.9565, -6.4761, 5.5283, -3.0807)),
                      (5771.0, (5.3197, -1.4836)), (5971.0, (11.2494, -8.0298)), (6151.0, (7.1089, -3.8045)), (6346.6, (2.6910, 0.6924)),
                      (6356.0, (2.900,)), (6368.0, (2.600,)), (6371.0, (1.020,))):
        if r_km <= top:
            return 1e3 * sum(w * q**i for i, w in enumerate(poly))
    return 0.0


def gas_ball(n, GM, R):
    """Emden's ball of order n: radii and densities for a given GM and R."""
    G = 6.67430e-11
    end = lambda x, u: u[0]
    end.terminal, end.direction = True, -1
    so = solve_ivp(lambda x, u: [u[1], -max(u[0], 0) ** n - 2 * u[1] / x], (1e-4, 20), [1 - 1e-8 / 6, -1e-4 / 3], events=end, rtol=1e-10, atol=1e-12, dense_output=True)
    x1 = so.t[-1]
    x = np.linspace(1e-4, x1, 4000)
    th = np.maximum(so.sol(x)[0], 0)
    rho = th**n
    r = x / x1 * R
    m = np.trapezoid(4 * math.pi * r**2 * rho, r)
    return r, rho * (GM / G) / m


class Body:
    def __init__(self, r, rho, GM, R):
        g0 = 6.67430e-11
        m = np.concatenate([[0], cumulative_trapezoid(4 * math.pi * r**2 * rho, r)])
        self.r, self.gm, self.GM, self.R = r, g0 * m * (GM / (g0 * m[-1])), GM, R
        self.mass_off = g0 * m[-1] / GM - 1
        self.column = 2 * np.trapezoid(rho, r) * GM / (g0 * m[-1])   # kg/m^2 along a line through the middle

    def pull(self, q):
        d = math.hypot(*q)
        gm = self.GM if d >= self.R else np.interp(d, self.r, self.gm)
        return -gm * np.asarray(q) / max(d, 1e-9 * self.R) ** 3


def crossing(body, w, b):
    """Distance behind the middle, in the body's radii, where a parcel that comes in at distance b (radii) from the line gets to the line."""
    R = body.R
    start = -400.0
    q0 = np.array([b, start])
    s = R / w                                                        # units: R, R/w
    f = lambda t, u: np.concatenate([u[2:], body.pull(u[:2] * R) * s * s / R])
    hit = lambda t, u: u[0]
    hit.terminal, hit.direction = True, -1
    so = solve_ivp(f, (0, 3000), np.concatenate([q0, [0.0, 1.0]]), events=hit, rtol=1e-9, atol=1e-11, max_step=2.0)
    return float(so.y[1, -1]) if len(so.t_events[0]) else math.inf


r = np.linspace(0, 6371.0, 6372)
rho = np.array([prem(v) for v in r])
earth = Body(r * 1e3, rho, EARTH["GM"], EARTH["R"])
v_fall = math.sqrt(2 * SUNBODY["GM"] / SUNBODY["au"])
v_round = math.sqrt(SUNBODY["GM"] / SUNBODY["au"])
w_e = math.hypot(v_fall, v_round)
bs = [0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2, 1.5, 2.0]
behind_earth = {b: crossing(earth, w_e, b) for b in bs}
thin_e = w_e**2 / (2 * math.pi * 6.67430e-11 * earth.column) / EARTH["R"]
out = dict(stream_past_earth_m_s=w_e, falls_m_s=v_fall, goes_round_m_s=v_round, earth_mass_off=earth.mass_off, column_kg_m2=earth.column,
           crosses_at_earth_radii=behind_earth, nearest=min(behind_earth.values()), by_the_thin_lens_rule=thin_e, moon_at=EARTH["moon"] / EARTH["R"], sun={})
for n in (3.0, 3.5):
    rr, dd = gas_ball(n, SUNBODY["GM"], SUNBODY["R"])
    sun = Body(rr, dd, SUNBODY["GM"], SUNBODY["R"])
    for v in val("escape_from_galaxy_m_s"):
        w = math.hypot(v, val("sun_round_galaxy_m_s"))
        z = {b: crossing(sun, w, b) for b in (0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0)}
        out["sun"][f"ball {n}, stream {w/1e3:.0f} km/s"] = dict(central_g_cm3=dd[0] / 1e3, crosses_at_solar_radii=z, nearest=min(z.values()))
# the galaxy's own stream past the Earth
# the galaxy's own stream past the Earth, by the thin lens rule
out["galaxy_stream_past_earth_crosses_at_earth_radii"] = {f"{v/1e3:.0f} km/s": math.hypot(v, val("sun_round_galaxy_m_s")) ** 2 / (2 * math.pi * 6.67430e-11 * earth.column) / EARTH["R"]
                                                         for v in val("escape_from_galaxy_m_s")}
ok = inside(w_e, 51e3, 52e3) and inside(out["nearest"], 7, 14) and out["nearest"] < out["moon_at"] and all(q["nearest"] < 1 for q in out["sun"].values())
out["Q634"] = dict(holds=bool(ok), text=f"stream {w_e/1e3:.2f} km/s crosses {out['nearest']:.2f} Earth radii behind (thin lens {thin_e:.2f}; Moon {out['moon_at']:.1f}); in the Sun at " + ", ".join(f"{q['nearest']:.3f}" for q in out["sun"].values()) + " solar radii")
(HERE / "paths.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
print("Q634", "HOLDS" if ok else "FAILS", out["Q634"]["text"])
