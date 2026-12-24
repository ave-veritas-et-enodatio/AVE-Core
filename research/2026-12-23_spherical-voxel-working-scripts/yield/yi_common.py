"""Numbers shared by the yield and heat scripts.

The books' constants are loaded from src/ave/core/constants.py of this repository by its path,
so none of them is typed a second time. Measured numbers carry the page they were read from.
"""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def load_constants():
    spec = importlib.util.spec_from_file_location("ave_constants", ROOT / "src/ave/core/constants.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


C = load_constants()
c, G, hbar, kB, e, me, alpha = C.C_0, C.G, C.HBAR, C.K_B, C.e_charge, C.M_E, C.ALPHA
eps0, mu0 = C.EPSILON_0, C.MU_0
ELL = C.L_NODE                      # the books' cell; ruled the electron's own length on 2026-12-21
D_GRAIN = 5e-28                     # m, the coarsest spacing used on this branch
L_PLANCK = (hbar * G / c**3) ** 0.5

SUN = 1.98847e30                    # kg, standard
PC = 3.0856775814913673e16          # m, standard
YEAR = 365.25 * 86400.0
UAS = 3.141592653589793 / 180 / 3600 / 1e6   # one millionth of a second of arc, in radians
MSUN_LEN = G * SUN / c**2           # GM/c^2 of one sun, m

# value, error down, error up, page
M = {
    "ring_M87_uas": (42.0, 3.0, 3.0, "https://dspace.mit.edu/handle/1721.1/133292.2"),
    "dist_M87_pc": (16.8e6, 0.7e6, 0.7e6, "https://arxiv.org/pdf/2611.05486"),
    "mass_M87_stars": (5.38e9, 0.26e9, 0.26e9, "https://arxiv.org/pdf/2611.05486"),
    "mass_M87_ring": (6.5e9, 0.7e9, 0.7e9, "https://dspace.mit.edu/handle/1721.1/133292.2"),
    "ring_SgrA_uas": (51.8, 2.3, 2.3, "https://arxiv.org/pdf/2311.08680"),
    "shadow_SgrA_uas": (48.7, 7.0, 7.0, "https://arxiv.org/pdf/2311.08680"),
    "dist_SgrA_pc": (8277.0, 34.0, 34.0, "from memory"),
    "mass_SgrA": (4.30e6, 0.01075e6, 0.01075e6, "https://www.arxiv.org/abs/2112.07478"),
    "J0740_mass": (2.08, 0.07, 0.07, "https://www.arxiv.org/abs/2406.14467v2"),
    "J0740_km": (12.92, 1.13, 2.09, "https://www.arxiv.org/abs/2406.14467v2"),
    "J0437_mass": (1.418, 0.037, 0.037, "https://arxiv.org/abs/2407.06789v1"),
    "J0437_km": (11.36, 0.63, 0.95, "https://arxiv.org/abs/2407.06789v1"),
    "J0030_compact": (0.156, 0.010, 0.008, "https://authors.library.caltech.edu/records/p7g3f-efq19"),
    "H0_far": (67.4, 0.5, 0.5, "https://arxiv.org/abs/1807.06209v3"),
    "Omega_m": (0.315, 0.007, 0.007, "https://arxiv.org/abs/1807.06209v3"),
    "H0_near": (73.04, 1.04, 1.04, "https://arxiv.org/abs/2112.04510v3"),
    "T_now": (2.7255, 0.0006, 0.0006, "from memory"),
    "T_z089_a": (5.08, 0.10, 0.10, "https://web3.arxiv.org/abs/1212.5456"),
    "T_z089_b": (5.13, 0.06, 0.06, "https://arxiv.org/pdf/2509.20760"),
    "fireball_a_K": (2.01e12, 0.23e12, 0.23e12, "https://portal.fis.tum.de/en/publications/temperature-measurement-of-quark-gluon-plasma-at-different-stages/"),
    "fireball_b_K": (3.25e12, 0.60e12, 0.60e12, "https://portal.fis.tum.de/en/publications/temperature-measurement-of-quark-gluon-plasma-at-different-stages/"),
    "fireball_GeV_fm3": (12.3, 1.0, 1.0, "https://arxiv.org/abs/1603.04775v2"),
    "proton_push_Pa": (1e35, None, None, "https://www.energy.gov/science/henp/articles/quarks-under-pressure-proton"),
    "magnetar_T": (2e11, None, None, "https://arxiv.org/pdf/1309.4167"),
    "echo_limit_amp": (0.21, None, None, "https://arxiv.org/pdf/2302.12158"),
}


def val(name):
    return M[name][0]


def report(name, lines, numbers):
    """Print the verdicts and keep numbers and verdicts in one file."""
    for q, ok, text in lines:
        print(f"{q}  {'HOLDS' if ok else 'FAILS'}  {text}")
    out = {"lines": {q: {"holds": bool(ok), "text": text} for q, ok, text in lines}, "numbers": numbers}
    (HERE / name).write_text(json.dumps(out, indent=1, default=float) + "\n")
