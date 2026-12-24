"""The arithmetic of the step on a partner. Every input is named with where it comes from.
Usage: pa_paper.py          Writes paper.json here."""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
HBARC = 1.973269804e-7; HBAR = 6.582119569e-16; ME = 510998.95; ALPHA = 1 / 137.035999; YEAR = 3.15576e7; C = 299792458.; D = 5e-28            # eV m, eV s, eV, -, s, m/s, and the coarsest spacing allowed so far, m
MP, MPI = .93827209, .1349768                                                                     # GeV
# running couplings, table 2 of arXiv 2510.01312: energy in GeV, up in 1e-6, down in 1e-5, electron in 1e-6
TABLE = [(1e3, 6.15, 1.35, 2.8227), (1e4, 5.54, 1.22, 2.8492), (1e5, 5.07, 1.12, 2.8637), (1e7, 4.39, .97, 2.8681), (1e9, 3.90, .87, 2.8508), (1e12, 3.37, .75, 2.7978), (1e16, 2.87, .65, 2.6935)]
HEAVY = {"muon": (6.0056e-4, 5.8939e-4), "charm": (1.98e-3, 1.71e-3), "strange": (1.72e-4, 1.50e-4), "tau": (1.0201e-2, 1.0012e-2), "top": (.5838, .5138), "bottom": (8.44e-3, 7.19e-3)}          # the same table at 1e9 and 1e12 GeV
UP, DOWN = 2.16, 4.70                                                                             # MeV at 2 GeV, Particle Data Group 2024
QED, QCD = -1.00, 2.52                                                                            # MeV, arXiv 1406.4088


def couplings(E):
    """Straight lines in the logarithms between the rows of the table."""
    for a, b in zip(TABLE, TABLE[1:]):
        if a[0] <= E <= b[0]: t = math.log(E / a[0]) / math.log(b[0] / a[0]); u, d, e = (math.exp((1 - t) * math.log(x) + t * math.log(y)) for x, y in zip(a[1:], b[1:])); return u * 1e-6, d * 1e-5, e * 1e-6


def proton(d, W=.11, grow=1.):
    """Life in years of a proton that turns into a positron and a pion with full strength at the spacing d."""
    L = HBARC / d * 1e-9; rate = MP / 32 / math.pi * (1 - (MPI / MP) ** 2) ** 2 * (grow * W / L ** 2) ** 2; return HBAR * 1e-9 / rate / YEAR


def price():
    limit = 2.4e34; now = proton(D); return {"energy of the spacing, GeV": HBARC / D * 1e-9, "life at 5e-28 m, years": {"as it stands": now, "with the force three times as strong on the way down": proton(D, grow=3)}, "too short by": limit / now, "largest spacing, m": {"as it stands": D * (now / limit) ** .25, "three times": D * (proton(D, grow=3) / limit) ** .25}, "finer than the present ceiling by": (limit / now) ** .25, "electron's weight there, over the top scale": ME * D * (now / limit) ** .25 / HBARC}


def one_bend():
    out = {}
    for name, d in (("5e-28 m", D), ("6e-32 m", 6e-32)):
        E = HBARC / d * 1e-9; u, dn, e = couplings(E); up, down = UP * e / u, DOWN * e / dn; gap = QED + QCD * (down - up) / (DOWN - UP)
        out[name] = {"energy, GeV": E, "electron, up, down as measured, run up": [1, u / e, dn / e], "with equal weights there, at 2 GeV, MeV": {"up": up, "down": down}, "neutron less proton, MeV": gap, "energy set free when hydrogen turns into a neutron, MeV": -gap + ME * 1e-6}
    out["down less up needed for hydrogen to last, MeV"] = (ME * 1e-6 - QED) / QCD * (DOWN - UP); out["as measured, MeV"] = DOWN - UP; return out


def twin():
    a = (119 / 36 - math.pi ** 2 / 3) * (ALPHA / math.pi) ** 2; return {"shift of the magnetic moment by a loop of a twin": a, "over the agreement of 1e-12": a / 1e-12}


def ring():
    """1/length = w^2 k^2 d / (2 pi)"""
    out = {}
    for name, E, h in (("45.6 GeV, 48 hours", 45.6e9, 48), ("the same, one hour", 45.6e9, 1)): k = E / HBARC; out[name] = {"path, m": h * 3600 * C, "random part allowed, over hbar c / spacing, at 5e-28 m": math.sqrt(2 * math.pi / (k * k * D * h * 3600 * C))}
    w = out["45.6 GeV, 48 hours"]["random part allowed, over hbar c / spacing, at 5e-28 m"]; me = ME * D / HBARC; out["that over the electron's own weight"] = w / me; out["random part allowed at 6e-32 m"] = w * math.sqrt(D / 6e-32)
    cells = (HBARC / ME / D) ** 3; out["voxel repeats in the electron's own length cubed"] = cells; out["what a random part of the allowed size leaves on the average over them, over the electron's weight"] = w / math.sqrt(cells) / me; return out


def heavy():
    """The heavier copies at the spacing's energy. The heaviest charged wave asks for the largest difference between the sides."""
    E = HBARC / D * 1e-9; s = math.log(E / 1e9) / math.log(1e3); y = {k: math.exp((1 - s) * math.log(a) + s * math.log(b)) for k, (a, b) in HEAVY.items()}; e = couplings(E)[2]
    return {"muon, charm, strange": [1, y["charm"] / y["muon"], y["strange"] / y["muon"]], "tau, top, bottom": [1, y["top"] / y["tau"], y["bottom"] / y["tau"]], "top over electron": y["top"] / e, "top's weight there over the spacing's energy": y["top"] * 174.1 / E, "the electron's": e * 174.1 / E, "174 GeV over the spacing's energy": 174.1 / E}


def tremble():
    """Added after, for Grant's question of 23:01Z. How far the boundary trembles at one voxel. The spring is the one of ../pressure: a push P changes the voxels' share by 0.0843 P R^3 / stiffness, over a volume of 8 R^3 for each voxel with its gap; the stiffness is the natural one, hbar v / R; the rate of the swing is guessed at one to three v / R."""
    out = {}
    for d in (D, 5.5e-31):
        R = d / math.sqrt(3); lam = HBARC / ME; offset = R / (1.5 * lam) / 1.75; spring = 8 / .0843; swing = {w: math.sqrt(w / (2 * spring)) for w in (1, 3)}; n = lam ** 3 / (8 * R ** 3)      # half the energy of a swing at rest, w/4, is spring/2 times the mean square
        out["%g m" % d] = {"offset of the share that is the electron's weight": offset, "swing of the share at one voxel, rms": swing, "the same as a path of the boundary, over R": {w: s * 8 / 7.68 for w, s in swing.items()}, "swing over offset": {w: s / offset for w, s in swing.items()}, "voxels in the electron's own length cubed": n, "unsteadiness of the mean over them, over the offset": .1 / math.sqrt(n) / offset, "stiffness needed to bring the swing under the offset, over the natural one": (.1 / offset) ** 2}
    return out


if __name__ == "__main__":
    out = {"price": price(), "one bend": one_bend(), "twin": twin(), "ring": ring(), "heavy": heavy(), "tremble": tremble()}
    json.dump(out, open(os.path.join(HERE, "paper.json"), "w"), indent=1); print(json.dumps(out, indent=1))
