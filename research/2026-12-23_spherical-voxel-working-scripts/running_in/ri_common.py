"""Numbers and small tools shared by the scripts of the running-in step.

Constants come from ../yield/yi_common.py, which loads the books' own file of constants.
Measured numbers carry the page they were read from.
"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "yield"))
import yi_common as Y                                                # noqa: E402

c, G, hbar, e = Y.c, Y.G, Y.hbar, Y.e
D = Y.D_GRAIN                                                        # m, the coarsest spacing used on this branch
SUN, MSUN_LEN, PC, YEAR = Y.SUN, Y.MSUN_LEN, Y.PC, Y.YEAR
RHO_BOOKS = Y.C.RHO_BULK * c**2                                      # J/m^3, the books' energy of a cubic metre of medium
LOAD_BOOKS = Y.C.RHO_BULK * c**2 * 2 * Y.alpha                       # Pa, the books' yield load
SHARE_BOOKS = math.sqrt(Y.alpha)                                     # the books' yield share, 0.0854
C_FULL = 3 * math.sqrt(3) / 4 / 4                                    # the full drain, in units of r_s^2: W = C_FULL (r_s/r)^2
AGE = 1e10 * YEAR                                                    # s, the time a hole is asked to have lasted

EARTH = dict(GM=3.986004418e14, R=6.371e6, moon=3.844e8)             # standard
SUNBODY = dict(GM=1.32712440018e20, R=6.957e8, au=1.495978707e11)    # standard

# value, page
M = {
    "earth_heat_W_m2": (0.0916, "https://en.wikipedia.org/wiki/Earth%27s_internal_heat_budget"),
    "moon_heat_W_m2": (0.018, "https://www.osti.gov/biblio/5787569"),
    "uranus_heat_W_m2": (0.078, "https://arxiv.org/pdf/2502.20722"),
    "copper_unexplained_W_kg": (1e-11, "https://arxiv.org/pdf/1801.06857"),
    "knocks_in_water": ((8941 + 2901, 92.0), "https://www.arxiv.org/pdf/hep-ex/0501064"),   # events, kiloton-years
    "light_PeV": (2.48, "https://arxiv.org/html/2310.10100v4"),
    "light_way_kpc": (1.4, "https://arxiv.org/html/2310.10100v4"),
    "pictures_hz": (2.3e11, "https://arxiv.org/pdf/2311.09484"),
    "return_limit": (0.059, "https://arxiv.org/pdf/2610.12429"),     # share of the height
    "gaia_bh1_suns": (9.62, "https://arxiv.org/pdf/2311.05685"),
    "gaia_bh1_xrays_W": (2.8e22, "https://arxiv.org/pdf/2311.05685"),
    "friction_from_waves_Pa_s": (2.3e9, "https://arxiv.org/pdf/1603.02635"),
    "sun_against_background_m_s": (369.82e3, "https://www.aanda.org/articles/aa/full_html/2020/09/aa33880-18/T3.html"),
    "escape_from_galaxy_m_s": ((486e3, 539e3), "https://arxiv.org/pdf/2402.00108"),
    "sun_round_galaxy_m_s": (240e3, "from memory"),
    "M87_offset_arcsec": (0.03, "https://arxiv.org/pdf/1506.07607"),
    "M87_stars_speed_m_s": (210e3, "https://arxiv.org/pdf/1506.07607"),                      # round the middle, at 10 arcsec, from the stars alone
    "M87_offset_per_pull": ((1.1, 1e13, 1.3), "https://arxiv.org/pdf/1506.07607"),           # pc for the full pull of 1e13 suns 1.3 degrees off
    "M87_away_pc": (16.4e6, "https://arxiv.org/pdf/1506.07607"),
    "holes_suns_per_Mpc3": (4.2e5, "https://arxiv.org/pdf/astro-ph/0405585"),
    "GW150914_height": (1.0e-21, "https://arxiv.org/abs/1602.03837"),                       # at its peak, near 150 Hz
    "ball_in_a_yielding_stuff": (0.143, "https://arxiv.org/pdf/2005.08429"),                 # moves only if 2 pi R^2 k / F is under this
}
M87_SUNS = Y.val("mass_M87_ring")
SGRA_SUNS = Y.val("mass_SgrA")


def val(name):
    return M[name][0]


def r_s(suns):
    return 2 * MSUN_LEN * suns


def report(name, lines, numbers):
    """Print the verdicts and keep numbers and verdicts in one file."""
    for q, ok, text in lines:
        print(f"{q}  {'HOLDS' if ok else 'FAILS'}  {text}")
    out = {"lines": {q: {"holds": bool(ok), "text": text} for q, ok, text in lines}, "numbers": numbers}
    (HERE / name).write_text(json.dumps(out, indent=1, default=float) + "\n")


def inside(x, lo, hi):
    return lo <= x <= hi
