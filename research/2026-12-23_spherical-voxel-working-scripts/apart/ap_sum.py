"""Q754. What a wave that feels only the wires' share finds of a left half: that half's share on a point, and its label's half in a cloud out to hbar/(m_W c).
Light's push and the Z's push are added up as the books have it and set against that, in whole fractions, so that nothing is lost to rounding.
Usage: ap_sum.py     Inputs: Planck's constant, light's speed, the measured weights of W and Z."""
import json, math
from fractions import Fraction as F
from scipy.optimize import brentq

HBARC = 197.3269804e-18                                                                                    # GeV m
MW, MZ = F("80.3625"), F("91.1879")                                                                        # GeV, 2026 list
C2 = MW ** 2 / MZ ** 2; S2 = 1 - C2
LEFT = {"neutrino": (F(-1, 2), F(1, 2)), "electron": (F(-1, 2), F(-1, 2)), "up quark": (F(1, 6), F(1, 2)), "down quark": (F(1, 6), F(-1, 2))}      # share, label


def light_and_z(share, label, q2):
    """Push on the right half of an electron, over e^2: light's and the Z's, with the usual strengths (label - charge sin^2)/(sin cos)."""
    charge = share + label
    return -charge / q2 + S2 * (label - charge * S2) / (S2 * C2) / (q2 + MZ ** 2)


def on_the_first_net(q2):
    """What one unit on a point does to another unit, both felt by the first net only."""
    return (q2 + MW ** 2) / (C2 * q2 * (q2 + MZ ** 2))


found = lambda share, label, q2: share + label * MW ** 2 / (q2 + MW ** 2)
momenta = [F(10) ** (k - 60) * F(d, 10) for k in range(54, 65) for d in range(10, 100, 3)]                 # GeV/c: 1 keV/c to 10 TeV/c and beyond, thirty to a decade
momenta = [p for p in momenta if F(1, 10 ** 6) <= p <= 10 ** 4] + [F(10 ** 4)]
worst = max(abs(light_and_z(y, t, p * p) / (-found(y, t, p * p) * on_the_first_net(p * p)) - 1) for y, t in LEFT.values() for p in momenta if found(y, t, p * p) != 0)

L = HBARC / float(MW)                                                                                      # how far the cloud reaches
inside = lambda x: 1 - (1 + x) * math.exp(-x)                                                              # share of the cloud within x of its reaches
half = brentq(lambda x: inside(x) - .5, .1, 10)
places = {"1e-20 m": 1e-20, "1e-19 m": 1e-19, "as close as LEP2 came, hbar c / 207 GeV": HBARC / 207, "one reach of the cloud": L, "1e-17 m": 1e-17, "1e-16 m": 1e-16, "a proton's radius, 8.4e-16 m": 8.4e-16}
r = {"momenta tried": len(momenta), "from and to, GeV/c": [float(min(momenta)), float(max(momenta))], "largest difference, whole fractions": float(worst),
     "reach of the cloud, m": L, "half of the cloud within, in reaches and m": [half, half * L], "nine tenths within, m": brentq(lambda x: inside(x) - .9, .1, 20) * L,
     "sin^2 from the weights": float(S2),
     "charge within a distance, units": {n: {"m": d, **{k: float(y) + float(t) * inside(d / L) for k, (y, t) in LEFT.items()}} for n, d in places.items()},
     "on the point and in all": {k: [str(y), str(t), str(y + t)] for k, (y, t) in LEFT.items()},
     "how wide a neutrino is by its charges, root of 3 reaches, m": math.sqrt(3) * L,
     "voxels across one reach at 5e-28 m": L / 5e-28,
     "times, s": {"the cloud settles, hbar/(m_W c^2)": 6.582119569e-25 / float(MW), "an electron turns its hand, hbar/(m_e c^2)": 6.582119569e-25 / .51099895e-3}}
r["how much faster the cloud is"] = r["times, s"]["an electron turns its hand, hbar/(m_e c^2)"] / r["times, s"]["the cloud settles, hbar/(m_W c^2)"]
r["Q754 holds"] = worst < F(1, 10 ** 12) and abs(L - 2.46e-18) < .01e-18
json.dump(r, open("sum.json", "w"), indent=1); print(json.dumps(r, indent=1))
