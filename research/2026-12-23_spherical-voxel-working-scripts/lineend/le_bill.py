"""The bill (Q1611 to Q1613): a trapped rate is not a weight; an end that is held and one that is free; the charge's push against the bowl.

Q1611: the bias along one line, turned by 2 phi at a kink that N waves share, each filled to the share nu. In print: rate cos(phi), phi = pi nu,
whole weight N sin(pi nu) / pi. Second way: my own sum over all levels of a ring with one kink and its mirror, with a soft edge high up, and the
bias's own cost fixed by the empty vacuum on the same terms.
"""
import math

import numpy as np
from scipy.optimize import minimize_scalar

from le_lib import ALPHA, BIAS, BOWL, HBARC, ME, MH, MP_OVER_ME, OWN, VOXEL, save


def ring(phi, edge, length=36.0):
    """Levels of the ring with a kink and its mirror, and the sea's and the bias's cost against the even ring."""
    n = int(3.6 * edge * length / (2 * math.pi))
    k = 2 * math.pi / length * np.arange(-n, n + 1)
    pts = 8 * n
    x = length * np.arange(pts) / pts - length / 2
    s = math.sin(phi)
    bias = math.cos(phi) - 1j * s * (np.tanh(s * (x + length / 4)) - np.tanh(s * (x - length / 4)) - 1)
    hat = np.fft.fft(bias) / pts * np.exp(1j * math.pi * np.fft.fftfreq(pts, 1 / pts))     # x starts at -length/2
    diff = np.subtract.outer(np.arange(2 * n + 1), np.arange(2 * n + 1))
    D = hat[diff % pts]
    H = np.block([[np.diag(k), D], [D.conj().T, -np.diag(k)]])
    level = np.linalg.eigvalsh(H)
    G = lambda u: np.sqrt(u) * np.exp(-u / edge ** 2)
    dG = lambda u: np.exp(-u / edge ** 2) * (0.5 / np.sqrt(u) - np.sqrt(u) / edge ** 2)
    grip = 2 * np.sum(dG(k ** 2 + 1)) / length                                            # one over the push, from the empty ring
    sea = -0.5 * np.sum(G(level ** 2)) + np.sum(G(k ** 2 + 1))
    own = 0.5 * grip * float(np.sum(np.abs(bias) ** 2 - 1)) * length / pts
    inner = np.sort(level[np.abs(level) < 0.9999 * np.sqrt(1)])
    trapped = inner[np.argsort(np.abs(np.abs(inner) - abs(math.cos(phi))))[:2]]
    return sea, own, float(np.abs(trapped).mean())


print_out = {}
for nu in (0.25, 0.5, 0.75):
    phi = math.pi * nu
    runs = {}
    for edge in (10.0, 14.0):
        sea, own, rate = ring(phi, edge)
        # `sea` has every level below nought filled and none above. The kink's level cos(phi) is filled to nu, its mirror's -cos(phi) to 1 - nu
        waves = 2 * nu * math.cos(phi) if math.cos(phi) > 0 else 2 * (1 - nu) * -math.cos(phi)
        runs[edge] = (sea + own + waves, sea, own, rate)
    # what is left of the soft edge goes as one over its square
    whole = (runs[14.0][0] * 196 - runs[10.0][0] * 100) / 96 / 2
    print_out[str(nu)] = {"trapped rate: closed, found": [math.cos(phi), runs[14.0][3]], "whole weight per wave kind: closed sin(pi nu)/pi, my sum": [math.sin(phi) / math.pi, whole],
                          "whole over free waves: closed, my sum": [math.sin(phi) / phi, whole / nu], "of it at the higher edge, for the pair: sea, bias": [runs[14.0][1], runs[14.0][2]]}

# ---- an end that is held and one that is free: the same formula, field energy with the filled sea (Weisskopf), shell by shell up to pi/(2a)
reach = math.pi / (2 * VOXEL)                      # with this edge the heavy limit is the classical field outside a radius a
own = lambda weight, a=VOXEL: ALPHA / math.pi * weight * math.asinh(math.pi / (2 * a) * HBARC / weight)      # GeV
classical = ALPHA * HBARC / (2 * VOXEL)
heavy = 1e6 * HBARC / VOXEL
steps = {"%.0e GeV" % w: own(w) / ME for w in (ME, 1.0, 1e3, 1e6, 1e9, 1e12, 1e15, 1e18)}

# ---- the charge's push against the bowl
radius = (ALPHA / (8 * math.pi * BOWL)) ** 0.25     # 1/GeV
push, bowl = ALPHA / (2 * radius), 4 / 3 * math.pi * BOWL * radius ** 3
found = minimize_scalar(lambda R: ALPHA / (2 * R) + 4 / 3 * math.pi * BOWL * R ** 3, bounds=(1e-4, 1e-2), method="bounded", options=dict(xatol=1e-12))

e = math.sqrt(1 - ALPHA ** 2)
pull = -ALPHA ** 2 / e * ME * 1e9
save("bill", {
    "a kink that N waves share": print_out,
    "end on a voxel of 3.5e-29 m": {
        "field outside it if the end is held, electron weights": classical / ME, "the same formula with the sea, for a very heavy end": own(heavy) / ME,
        "the same formula for an end that weighs what an electron does, in its weights": own(ME) / ME,
        "by the end's own weight, in electron weights": steps, "weight from which on an end counts as held there, GeV": HBARC / VOXEL,
        "weight that holds an end to 1e-19 m, GeV, electron weights": [HBARC / 1e-19, HBARC / 1e-19 / ME],
        "field outside the electron's own length, share of its weight": ALPHA / 2},
    "charge against bowl": {"radius, m": radius * HBARC, "field, bowl, sum, GeV": [push, bowl, push + bowl], "by search: radius in m, sum in GeV": [found.x * HBARC, found.fun],
                            "sum over the bias's level": (push + bowl) / BIAS, "sum over the electron's weight": (push + bowl) / ME, "electron's own length over the radius": OWN / (radius * HBARC),
                            "fourth root of the bowl that would give the electron's weight, MeV": ME / ((push + bowl) / BOWL ** 0.25) * 1000},
    "hydrogen's books, eV": {"pull, stored in the field": pull, "wave: rest and motion above its free weight": e * ME * 1e9 - pull - ME * 1e9, "light that went off": (1 - e) * ME * 1e9,
                             "if the shortfall of the rate is added to the field's energy": pull - (1 - e) * ME * 1e9},
    "a proton that holds the end moves by, share of the depth": 1 / MP_OVER_ME,
    "added after the fixed lines": {
        "the bias's own length, hbar c over the ripple, m; the electron's own length over it": [HBARC / MH, MH / ME],
        "a pole made by a three-number bias whose push is light's own weighs at least its charged partners over 1/137: partners' weight for 0.511 MeV, keV": ALPHA * ME * 1e6,
        "a uranium nucleus and a proton in electron weights": [238.0508 * 0.93149410 / ME - 92, MP_OVER_ME],
        "a wave runs and flips alike at the wave number, 1/m": 1 / OWN}})
