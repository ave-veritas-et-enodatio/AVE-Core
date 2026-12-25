"""Q869: how much harder an electron pushes from close by. Writes out/charge.json.

First way: the measured strengths carried up two steps deep (stuff/st_growth.py). Second way: one step deep from the strengths at the Z's weight. The electron's own pairs: the push at a distance r, one loop (Uehling's potential), in full."""
import json, math, os, sys
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "stuff"))
from st_growth import up, HC

AL = 1 / 137.035999; LAM = 3.8615926744e-13


def light(g1, g2): return 4 * math.pi * (5 / 3 / g1 + 1 / g2)                                        # g1 with the usual 5/3 in it, both squared


def own_pairs(x):
    """Push at a distance x (own lengths) over Coulomb's, less one, per alpha: Uehling, -d/dr of U(r)/r with U = (2/3 pi) int_1^inf du exp(-2 x u)(1 + 1/2u^2) sqrt(u^2-1)/u^2."""
    f = lambda l: (lambda u: math.exp(-2 * x * u) * (1 + 2 * x * u) * (1 + .5 / u ** 2) * math.sqrt(u * u - 1) / u)(math.exp(l) + 0.) if l > 0 else 0.
    return 2 / 3 / math.pi * quad(f, 1e-14, math.log(40 / x + 2), limit=400, epsabs=1e-10)[0]


if __name__ == "__main__":
    out = {}
    for d in (5e-28, 3.5e-29):
        mu = HC / d; z = up(mu); a = light(z[0], z[1]); t = math.log(mu / 91.1876); one = 5 / 3 * (59.01 - 41 / 10 * t / 2 / math.pi) + 29.59 + 19 / 6 * t / 2 / math.pi
        own = own_pairs(d / LAM); out["%g m" % d] = {"1/alpha there": a, "one step deep": one, "pushes harder by": 137.035999 / a, "1/alpha smaller by": 137.035999 - a, "of that by pairs of electrons": own, "with the logarithm alone": 2 / 3 / math.pi * math.log(LAM / d)}
    print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "out", "charge.json"), "w"), indent=1)
