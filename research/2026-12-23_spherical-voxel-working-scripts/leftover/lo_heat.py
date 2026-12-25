"""How strong the grip has to be if the rings are not to store heat (Q495).

Usage: lo_heat.py <c> <folder for the output>
The smallest thing that can go wrong is one contact whose sign is turned over. It makes six rings wrong and costs 12 K, K = c g^3 hops. If signs can change at all, heat makes
exp(-12 K / T) of them per contact. (The line was fixed at 5e-28 m, the bound for three ports. Four ports allow 3.5e-29 m at the most, section 9Z of the living document.) For the rings to have been at rest, what they hold must be a small share of what light and the light particles held when the universe last had 6 MeV."""
import json, os, sys
import numpy as np
from scipy.optimize import brentq

HC = 1.973269804e-16                                                                                # GeV m, Planck's constant (put in) times the speed of light


def least(c, spacing, share=.01, T=6e-3, kinds=10.75):
    hop = HC / (2 * spacing)                                                                        # the electron's top speed is 2 hops d / hbar at a swap of 1.5
    contacts = 2 / ((4 / np.sqrt(3)) ** 3 / 8) * (HC / spacing) ** 3                                # contacts in a volume, in GeV^3: two for each voxel of our net
    light = np.pi ** 2 / 30 * kinds * T ** 4
    x = brentq(lambda x: np.log(contacts * x * T / light / share) - x, 2, 1000)                     # x = 12 K / T
    K = x * T / 12
    return {"spacing in m": spacing, "hop in GeV": hop, "12 K over T": x, "K in MeV": K * 1e3, "K in hops": K / hop, "least grip in hops": (K / hop / c) ** (1 / 3), "least cost of a turned contact in GeV": 12 * K}


if __name__ == "__main__":
    c, folder = float(sys.argv[1]), sys.argv[2]
    out = {"c": c, "at the spacing of the fixed line": least(c, 5e-28), "at the most that four ports allow": least(c, 3.5e-29), "if they may hold as much as light itself": least(c, 5e-28, share=1.), "if they may hold a millionth": least(c, 5e-28, share=1e-6),
           "other spacings": [least(c, d) for d in (1.5e-31, 1e-33, 1.616e-35)],
           "cost of a turned contact in GeV at the most that four ports allow, for grips of": {g: 12 * c * g ** 3 * HC / 7e-29 for g in (1e-3, 1e-2, .1, .2)}}
    os.makedirs(folder, exist_ok=True)
    json.dump(out, open(os.path.join(folder, "heat.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
