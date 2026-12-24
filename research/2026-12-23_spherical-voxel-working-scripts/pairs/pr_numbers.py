"""Arithmetic of making a pair, from the electron's weight, light's speed, Planck's constant and the charge; and what the two roll-offs on the matched film allow.
Usage: pr_numbers.py <folder with the film's saved outputs>"""
import sys, os, json, math, numpy as np
from scipy.optimize import brentq, minimize_scalar
MC2, HBC, HB, H, C, ALPHA, QE = 510998.95, 1.973269804e-7, 6.582119569e-16, 4.135667696e-15, 299792458., 1 / 137.035999177, 1.602176634e-19
LEN = HBC / MC2; RE = ALPHA * LEN; ES = MC2 / LEN; EPS = 8.8541878188e-12
def chance(x):
    """The textbook's chance for two photons, as an area, when each brings x rest energies as seen where the pair's motions cancel."""
    if x <= 1: return 0.
    v = math.sqrt(1 - 1 / x ** 2); return math.pi * RE ** 2 / 2 * (1 - v * v) * ((3 - v ** 4) * math.log((1 + v) / (1 - v)) - 2 * v * (2 - v * v))
def seen(E1, E2, deg): return math.sqrt(E1 * E2 * (1 - math.cos(math.radians(deg))) / 2) / MC2
def basics():
    top = minimize_scalar(lambda x: -chance(x), bounds=(1.01, 3), method="bounded"); xm = float(top.x); lam = 2 * math.pi * LEN; one = lambda E: math.sqrt(2 * E * QE / (EPS * (H * C / E) ** 3)) * QE * (HBC / E) / (MC2 * QE)          # peak field of one photon in a cube of its wavelength, as the strength a
    lm = lam / xm; best = chance(xm); part = best / lm ** 2; e1 = one(MC2); return {"edge of the stopband in Hz": MC2 / H, "electron's length in m": LEN, "time of one turn over 2 pi in s": HB / MC2, "wavelength of a rest-energy photon in m": lam, "wave in between lasts, s": HB / MC2 / math.sqrt(2), "fall between, dB for each electron length": 20 / math.log(10),
        "least energy of the partner, eV, head on": {n: MC2 ** 2 / E for n, E in (("one like itself", MC2), ("green laser light 2.35 eV", 2.353), ("starlight 1 eV", 1.), ("the sky's background 6.3e-4 eV", 6.34e-4))}, "best energy each, MeV": xm * MC2 / 1e6, "best chance, m^2": best, "same in barn": best * 1e28,
        "single photons, each held to one wavelength squared: chance": part, "one meeting in": 1 / part, "photons in each packet for one pair": 1 / math.sqrt(part), "strength a of one rest-energy photon in a cube of its wavelength": e1, "line moved by two such, share of the rest rate": e1 ** 2, "Schwinger's field V/m": ES, "line moved by two such, eV": e1 ** 2 * MC2, "loss in dB times field over E_S": math.pi * 10 / math.log(10)}
def several():
    """A gamma ray of 29.2 GeV against several green laser photons at 163 degrees (SLAC): how many are needed, with weak light."""
    f = lambda n: seen(29.2e9, 2.353 * n, 163.); return {"x seen with one": f(1), "least number": next(n for n in range(1, 20) if f(n) > 1), "x seen with five": f(5)}
def apart():
    """Parting: the pull at one electron length, the speed at the best energy, the bound pair just under the threshold and its measured decay."""
    x = basics()["best energy each, MeV"] * 1e6 / MC2; v = math.sqrt(1 - 1 / x ** 2); return {"pull's energy at one electron length, eV": ALPHA * MC2, "energy each over the threshold below which the pull matters, eV": (math.pi * ALPHA) ** 2 / 2 * MC2, "speed each at the best energy, over light's": v, "bound pair below the threshold, eV": ALPHA ** 2 * MC2 / 4, "its decay by the lowest order, per microsecond": ALPHA ** 5 * MC2 / 2 / HB / 1e6, "measured": 7990.9, "its line's width, eV": ALPHA ** 5 * MC2 / 2, "width over the line's own energy": ALPHA ** 5 / 4}
def slow():
    """Light far below the gap: photons needed for one pair, and what a steady field as strong as the strongest laser focus would pass (1e23 W/cm^2)."""
    f = math.sqrt(2 * 1e27 / (C * EPS)) / ES; return {"green photons for one pair": 2 * MC2 / 2.353, "strongest focus, field over E_S": f, "loss there, dB": math.pi * 10 / math.log(10) / f, "field over E_S for a loss of 200 dB": math.pi * 10 / math.log(10) / 200}
def sweep():
    """Lights of strength a each, two equal, crossed, head on, in rest rates: how far the line climbs, the tie, the most a held drive turns over, and the sweep that turns over half and 99 per cent."""
    out = []
    for a in (.03, .1, .3): G = a * a / 4; out.append({"strength": a, "line climbs": a * a, "tie": G, "held": 1 / (1 + (a * a / 2 / G) ** 2), "sweep for half, rest rates squared": 2 * math.pi * G * G / math.log(2), "for 99 per cent": 2 * math.pi * G * G / math.log(100), "cycles of light at least, for 99 per cent across the climb": a * a / (2 * math.pi * G * G / math.log(100)) / (2 * math.pi)})
    return out
def rolls(folder):
    """The roll-offs at long waves: rate = speed times wave number times (1 - s (wave number times radius)^2), from three coverings taken to a fine one."""
    L = {n: json.load(open(os.path.join(folder, "film_lone_0.5_%d.json" % n)))["rows"] for n in (14, 20, 28)}; out = {}; tab = []
    for i, r in enumerate(L[28]): v = [np.linalg.lstsq(np.c_[np.ones(3), 1 / np.array([14., 20, 28]) ** 2], np.array([L[n][i][c] for n in (14, 20, 28)]), rcond=None)[0][0] for c in (2, 3, 4)]; tab.append([r[0], r[1], *map(float, v)])
    for d in ("100", "110", "111"):
        q = np.array([[t[1], t[2], (t[3] + t[4]) / 2, t[3], t[4]] for t in tab if t[0] == d]); A = np.c_[np.ones(len(q)), q[:, 0] ** 2, q[:, 0] ** 4]; out[d] = dict(zip(("electron", "light", "light, first", "light, second"), (float(-np.linalg.lstsq(A, q[:, c], rcond=None)[0][1]) for c in (1, 2, 3, 4))))
    return tab, out
def ceilings(roll):
    """A photon that falls apart, and an electron that sheds light, each along the axis given: the largest voxel radius at which it does not happen up to the energy seen."""
    mu = 1 / LEN; res = {}
    for d, r in roll.items():
        ae, ag = r["electron"], r["light"]; x = np.linspace(1e-4, .5, 200001); part = x * (1 - x) * (ae * (x ** 3 + (1 - x) ** 3) - ag); y = np.linspace(1e-4, 1 - 1e-4, 200001); shed = (ag * y ** 3 - ae * (1 - (1 - y) ** 3)) * (1 - y) / y; row = {"photon falls apart": bool(part.max() > 0), "electron sheds light": bool(shed.max() > 0)}
        if part.max() > 0: row.update({"radius for light of 3.32 PeV whole, m": mu / math.sqrt(2 * part.max()) / (3.32e15 / HBC) ** 2, "shares of the two": [float(x[part.argmax()]), 1 - float(x[part.argmax()])]})
        if shed.max() > 0: row.update({"radius for electrons of 1.03 PeV, m": mu / math.sqrt(2 * shed.max()) / (1.03e15 / HBC) ** 2, "radius for electrons of 2.3 PeV, m": mu / math.sqrt(2 * shed.max()) / (2.3e15 / HBC) ** 2, "share of it shed at once": float(y[shed.argmax()])})
        res[d] = row
    a = lambda s: {k: roll["100"][k] + (roll["111"][k] - roll["100"][k]) * (1 - s) * 1.5 for k in ("electron", "light")}; g = np.random.default_rng(1).normal(size=(200000, 3)); g /= np.linalg.norm(g, axis=1)[:, None]; s = (g ** 4).sum(1); t = a(s); res["share of all directions in which a photon can fall apart"] = float((t["electron"] > t["light"]).mean()); res["check: electron along 110 from the other two"] = [float(a(.5)["electron"]), roll["110"]["electron"]]; return res
if __name__ == "__main__":
    tab, roll = rolls(sys.argv[1]); r = {"basics": basics(), "several": several(), "apart": apart(), "slow light": slow(), "sweep": sweep(), "roll table (axis, wave number, electron, light twice)": tab, "roll-offs": roll, "ceilings": ceilings(roll)}; json.dump(r, open("numbers.json", "w"), indent=1); print(json.dumps({k: v for k, v in r.items() if not k.startswith("roll table")}, indent=1))
