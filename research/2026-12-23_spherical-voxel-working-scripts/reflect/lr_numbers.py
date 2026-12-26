"""Q2509 and Q2519, and the sizes quoted in the note."""
from lr_lib import *

foam = json.load(open(os.path.join(OUT, "foam.json"))); kap = foam["kappa in hbar c over the width squared"]; K = kap["24 voxel layers to a ripple"]; K0 = K + (K - kap["16 voxel layers to a ripple"]) / ((24 / 16) ** 2 - 1)   # endless ripple
HC = HBAR * CL; unit = foam["hbar c over a voxel's width, in the unit of the hum"]; un = foam["Q2508"]["uneven"]


def charge(Z, A):                                                                              # share of a body's weight that goes with ln(1/137's inverse), Damour and Donoghue 2010
    return (-1.4 + 8.2 * Z / A + 7.7 * Z * (Z - 1) / A ** (4 / 3)) * 1e-4


def numbers():
    H, Fe, Pt, Ti = charge(1, 1), charge(26, 56), .0038, .0019; clock = (14 + 2 * 11) * 1e-9; fall = (1.5 + 2 * math.hypot(2.3, 1.5)) * 1e-15; out = {"kappa, hbar c over the width squared": K0, "in newton at 3.5e-29 m": K0 * HC / WIDE ** 2, "gravity's own stiffness c^4/(4 pi G), N": CL ** 4 / (4 * math.pi * GN),
           "share of weight: hydrogen, iron": [H, Fe], "limit from clocks on d ln Z/d(sag), two errors": clock, "limit from falling weights, two errors": fall}
    for name, a in (("3.5e-29 m", WIDE), ("Planck length", PLANCK)):
        r = (a / PLANCK) ** 2 / (4 * math.pi * K0); out[name] = {"shift of ln Z over the Sun's sag if only the hum held the ohms": H * r, "over the clocks' limit": H * r / clock, "Pt against Ti in the Earth's pull, over the limit": (Pt - Ti) * Fe * r / fall, "strength of that push against gravity, iron to iron": Fe * Fe * r}
    out["width at which the hum would do, clocks, over the Planck length"] = math.sqrt(clock / H * 4 * math.pi * K0); out["and falling weights"] = math.sqrt(fall / ((Pt - Ti) * Fe) * 4 * math.pi * K0)
    beat = HC / WIDE; out["Q2519"] = {"price of ohms that hold a wave of the electron's size, J, at 3.5e-29 m": 8 * math.pi / 3 * K0 * HC * LBAR / WIDE ** 2, "the same at the Planck length": 8 * math.pi / 3 * K0 * HC * LBAR / PLANCK ** 2, "the electron, J": ME * CL ** 2, "price over the electron": 8 * math.pi / 3 * K0 * (LBAR / WIDE) ** 2}
    out["sizes at 3.5e-29 m"] = {"hbar c over the width, J": beat, "one sharp step on a chain that sends back all but nothing: J per unit of Gamma^2": beat / 4, "the same for a step like glass, 4 per cent back, J": beat / 4 * .04,
        "foam: cost per voxel of random walls and seams 1 per cent uneven, J": un["cost per voxel over the square of the unevenness, least and mean"]["0.01"][1] * 1e-4 / unit * beat, "hum per voxel, in hbar c over the width": un["hum per voxel of the even foam"] / unit,
        "steady counter-pull per voxel on all walls together and on all seams together, in hbar c over the width": [un["hum per voxel of the even foam"] / unit / 2] * 2,
        "light's own push against the hum's stiffness: energy density of light that would undo the hum's hold on a ripple 2 voxels long, J/m3": K0 * HC / WIDE ** 2 * (math.pi / WIDE) ** 2, "strongest laser, J/m3": 1.1e27 / CL,
        "electron's tie: ohms e-fold every, voxels": LBAR / 2 / WIDE, "share sent back from voxel to voxel by the electron's tie, amplitude": WIDE / LBAR, "in decibel": 20 * math.log10(WIDE / LBAR)}
    return out


if __name__ == "__main__":
    save("numbers", numbers())
