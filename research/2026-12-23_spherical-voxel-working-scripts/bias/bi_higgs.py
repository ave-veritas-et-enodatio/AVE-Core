"""Q1106 to Q1108. What the Higgs measurements say on a bias that noise alone makes, on a slide whose bowl is noise, and on the bias's push on itself.

Q1106. V(h) = (m^2/2) h^2 + (1/64 pi^2) sum over kinds of n_i M_i(h)^4 (ln M_i(h)^2 + c_i), with M_i = m_i h/v; n counts ways to swing, minus for loads. Everything that enters is B = (1/64 pi^2 v^4) sum n_i m_i^4:  V = (m^2/2) h^2 + B h^4 (ln(h^2/v^2) + c).
Flat bottom at nought: m = 0. Boiling point: V(0) = V(v). The bend by itself is the third slope at v over the textbook's 3 mh^2/v.
Q1107. Partners that end the noise: mh/mt = sqrt(3) M/(pi f) if alike (published), and the pion's extra weight from light's noise with the two lightest partners rho and a1 (published 1967).
Q1108. The self-push grown two steps deep by the script of section 9HF."""
from bi_lib import *
from scipy.optimize import brentq, minimize_scalar
import st_growth as sg

PLANCK = 1.220890e19


def third(c):
    """Third slope of B h^4 (ln h^2 + c) + (m^2/2) h^2 at its lowest point h = 1, over 3 x second slope; by differences, not by formula."""
    m2 = -(4 * c + 2); f = lambda h: m2 / 2 * h * h + h ** 4 * (math.log(h * h) + c); e = 1e-2
    F = [f(1 + j * e) for j in range(-4, 5)]
    d1 = (F[2] - 8 * F[3] + 8 * F[5] - F[6]) / 12 / e; d2 = (-F[2] + 16 * F[3] - 30 * F[4] + 16 * F[5] - F[6]) / 12 / e ** 2; d3 = (F[1] - 8 * F[2] + 13 * F[3] - 13 * F[5] + 8 * F[6] - F[7]) / 8 / e ** 3
    return {"first slope": d1, "second slope": d2, "depth against nought": f(1.), "bend by itself over the textbook's": d3 / (3 * d2)}


def bowl(mt=MT, mh=MH):
    known = {"W": 6 * MW ** 4, "Z": 3 * MZ ** 4, "ripple": mh ** 4, "top quark": -12 * mt ** 4}; tot = sum(known.values()); plain = tot - known["top quark"]
    out = {"known kinds, sum of n m^4, GeV^4": known, "top quark over the rest": -known["top quark"] / plain, "sum": tot}
    for name, c, k in (("flat bottom at nought", -.5, 8), ("boiling point", -1., 4)):
        need = 64 * math.pi ** 2 * V * V * mh * mh / k - tot
        out[name] = {"second slope = k B v^2, k": k, "unknown plain waves, (sum of n m^4)^(1/4), GeV": need ** .25, "one more coat of four numbers would weigh, GeV": (need / 4) ** .25, **third(c)}
    return out


def deepest(**k):
    """Power of ten of the scale at which the self-push is least, and its value there."""
    s = sg.go(sg.start(**k), k.get("mt", MT), 1e25, dense=True).sol
    r = minimize_scalar(lambda x: s(x * math.log(10))[4], bounds=(12, 25), method="bounded", options={"xatol": 1e-6}); return float(r.x), float(r.fun)


def two_phases(**k):
    """Ripple's weight for which the least self-push is just nought."""
    return brentq(lambda mh: deepest(mh=mh, **k)[1], 118, 140, xtol=1e-4)


if __name__ == "__main__":
    out = {"bowl": bowl(), "bowl, inputs moved": {n: {k: bowl(**a)[k]["unknown plain waves, (sum of n m^4)^(1/4), GeV"] for k in ("flat bottom at nought", "boiling point")} for n, a in {"top 172.28": {"mt": 172.28}, "top 172.86": {"mt": 172.86}, "ripple 125.02": {"mh": 125.02}, "ripple 125.24": {"mh": 125.24}}.items()}}
    # what the noise's own bowl would be with the measured kinds and the size they had before the top quark was found
    b0 = 6 * MW ** 4 + 3 * MZ ** 4; out["ripple if only W and Z made the bowl, flat bottom, GeV"] = math.sqrt(8 * b0 / (64 * math.pi ** 2 * V * V))
    f0 = 1067.; rows = {}
    for f in (1067., 1382., 2000., 5000.):
        mt = brentq(lambda m: sg.up(1.5 * f)[3] ** .5 * V / math.sqrt(2) - m, 100, 200); alike = math.pi * f * MH / (math.sqrt(3) * mt)
        two = {}
        for q in (1.5, 3.):                                                                          # the other partner q times as heavy
            two["other partner %g times as heavy: lighter one, GeV" % q] = MH / mt * math.pi * f / math.sqrt(6) * math.sqrt((q * q - 1) / math.log(q)) / q
        rows["%g GeV" % f] = {"top quark's pull there as a weight, GeV": mt, "partners if alike, GeV": alike, "over f": alike / f, **two, "answer of the W and Z": math.sqrt(1 - V * V / f / f), "trim, 1 in": f * f / V / V, "least f for partners alike at 1,630 GeV": 1630 * math.sqrt(3) * mt / math.pi / MH}
    out["slide of a push with level f"] = rows
    al = 1 / 137.035999; pi0, pip = 134.9768, 139.57039
    ex = lambda r, a: 3 * al / 4 / math.pi * r * r * a * a / (a * a - r * r) * math.log(a * a / r / r) / (pi0 + pip)
    out["charged pion's extra weight, MeV"] = {"measured": pip - pi0, "rho 775.3 and a1 1230": ex(775.3, 1230.), "rho 775.3 and a1 at root 2 of it (1967)": ex(775.3, 775.3 * math.sqrt(2)), "a1 1190": ex(775.3, 1190.), "a1 1270": ex(775.3, 1270.)}
    out["self-push at its lowest point"] = {sg.name(k): dict(zip(("power of ten of the scale, GeV", "value"), deepest(**k))) for k in sg.SPREAD}
    out["the same as a length for the measured values, m"] = HC / 10 ** deepest()[0]
    out["ripple for two phases equally deep, GeV"] = {sg.name(k): two_phases(**k) for k in ({}, {"mt": 172.28}, {"mt": 172.86}, {"mt": 171.5}, {"mt": 172.7}, {"a3": .1171}, {"a3": .1189}, {"mt": 173.34, "a3": .1184})}
    save("higgs", out)
