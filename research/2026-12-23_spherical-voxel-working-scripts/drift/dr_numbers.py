"""Test 13, lines Q2761, Q2766, Q2767, Q2768 (times) and Q2771: what the fits say about a new voxel beside an old one, why rare
means sharp, what a drift would do to gravity and 1/137 if the voxels' size carried it, and the energy per cubic meter.
Reads out/fits.json and out/shape.json, writes out/numbers.json. Closed formulas and sums, nothing is fitted here."""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dr_sky import NEW, OG, ONU, ONU0, OREST, fill, run_down, shape                # noqa: E402
import numpy as np                                                   # noqa: E402
from scipy.optimize import brentq                                    # noqa: E402
from scipy.stats import chi2, norm                                   # noqa: E402

U0 = 5.25e-10                                                        # J/m^3, the level as the datasheet has it
HBAR, EV, C = 1.054571817e-34, 1.602176634e-19, 299792458.0
MPC, YEAR = 3.0856775814913673e22, 3.15576e7
WIDTH = 3.5e-29                                                      # m, the branch's old ceiling (out for an electron since section 9QD)
BEAT = 903.0                                                         # J, a voxel's beat at that width
NOISE = 10200.0                                                      # J, light's own noise in one voxel at rest at that width (sections 9WC, 9WA and the datasheet)
SUN = 4.57                                                           # 10^9 years
MATTER, H0 = 0.315, 0.674                                            # for ages and shares, Planck's round numbers
GDOT, ADOT = 2.4e-14, 6.8e-19                                        # a year: lunar ranging (arXiv 2012.12032), clocks (arXiv 2301.03433)
RUN = 2 / (3 * math.pi) * 8                                          # 1/137 as 1/alpha moves by this for each factor of e in length, all quarks and leptons counted
CMB = 7.565723e-16 * 2.7255 ** 4                                     # J/m^3, the oldest light

fits = {(r["set"], r["early"]): r for r in json.load(open(os.path.join(HERE, "out", "fits.json")))["fits"]}
more = json.load(open(os.path.join(HERE, "out", "shape.json")))["fits"]
out = {}


def say(*a):
    print(*a)


def sigma(gain, dials):
    return float(norm.isf(chi2.sf(gain, dials) / 2))


# ------------------------------------------------------------------------------------------------ ages, by the closed formula of a flat universe
def age(z, om=MATTER, h=H0):
    ol = 1 - om
    return 977.79 / (100 * h) * 2 / (3 * math.sqrt(ol)) * math.asinh(math.sqrt(ol / om) * (1 + z) ** -1.5)


def ago(z):
    return age(0) - age(z)


zsun = brentq(lambda z: ago(z) - SUN, 0.01, 3)
out["ages"] = {"now": age(0), "sun_z": zsun, "younger_than_sun": 1 - (1 + zsun) ** -3, "since_half": 1 - 1.5 ** -3, "half_ago": ago(0.5),
               "younger_two_thirds": ago((1 - 2 / 3) ** (-1 / 3) - 1)}
say(f"AGES: today {age(0):.2f} billion years; as old as the Sun is redshift {zsun:.3f}; younger than the Sun {100 * out['ages']['younger_than_sun']:.1f} % of the voxels between the galaxies; "
    f"since redshift 0.5 ({ago(0.5):.2f} billion years ago) {100 * (1 - 1.5 ** -3):.1f} %")

# ------------------------------------------------------------------------------------------------ a new voxel beside an old one
say("\nNEW BESIDE OLD (Q2761), with the early sky")
out["alike"], out["two"] = {}, {}
for n in [None] + NEW:
    r = fits[(n, True)]
    w, e, t = r["w"]["w"], r["w"]["err"], r["two"]
    out["alike"][str(n)] = [-(w + 2 * e), -(w - 2 * e)]
    d = {"sigma": sigma(t["gain"], 2), "now": t["cost_now"], "at1": t["cost_1"], "alike_z": t["alike_z"], "peak_z": t["peak_z"], "peak_ago": ago(t["peak_z"])}
    z = np.linspace(0, 2.33, 2331)
    cost = -(t["w0"] + t["wa"] * z / (1 + z)) * shape("two", (t["w0"], t["wa"]), t["p"], z)       # over what a voxel holds today
    k = int(np.argmax(cost))
    d.update({"hump": float(cost[k]), "hump_z": float(z[k]), "hump_ago": ago(float(z[k]))})
    out["two"][str(n)] = d
    say(f"  {str(n):12s} one number: a new voxel costs {-(w + 2 * e):.3f} to {-(w - 2 * e):.3f} of what one holds (2 sigma); two numbers ({t['gain']:.1f}, {d['sigma']:.2f} sigma): now {t['cost_now']:.3f}, "
        f"at redshift 1 {t['cost_1']:.3f}, alike at {t['alike_z']:.2f}, the level peaks {d['peak_ago']:.1f} billion years ago; a new one cost most at redshift {d['hump_z']:.2f}, {d['hump_ago']:.1f} billion years ago, {d['hump']:.2f} of what one holds today")
say("  two numbers without the early sky: " + ", ".join(f"{n} {sigma(fits[(n, False)]['two']['gain'], 2):.2f} sigma" for n in [None] + NEW))
say("  first-told sets: " + ", ".join(f"{n} {sigma(fits[(n, True)]['two']['gain'], 2):.2f} / {sigma(fits[(n, False)]['two']['gain'], 2):.2f}" for n in ("Pantheon+ 2022", "Union3 2023", "DES 2024")))
say("  dates of the best 'young unlike old': " + ", ".join(f"{n} z {fits[(n, True)]['young']['zs']:.3f} = {ago(fits[(n, True)]['young']['zs']):.2f} billion years ago, ratio {fits[(n, True)]['young']['ratio']:.2f}" for n in NEW))

# ------------------------------------------------------------------------------------------------ does a make live? (rule of section 6)
say("\nBEHIND THE TWO NUMBERS (a make lives if it is within 4 for two of the three sets)")
out["behind"] = {}
for m in ("late", "inner", "leak", "swing", "young", "fed"):
    b = [fits[(n, True)]["two"]["gain"] - (fits[(n, True)][m]["gain"] if m not in ("late", "inner") or fits[(n, True)][m]["dial"] > 0 else 0.0) for n in NEW]
    out["behind"][m] = b
    say(f"  {m:6s} " + "  ".join(f"{n} {v:5.2f}" for n, v in zip(NEW, b)) + ("   LIVES by the letter" if sum(v <= 4 for v in b) >= 2 else ""))
for what in ("falls", "pair"):
    b = [next(q["gain"] for q in more if q["what"] == what and q["set"] == n and not q["near"]) for n in NEW]
    out["behind"][what] = [fits[(n, True)]["two"]["gain"] - v for n, v in zip(NEW, b)]
    say(f"  added after, {'any history that only falls' if what == 'falls' else 'matter fills an empty vacuum that leaks'}: " + "  ".join(f"{n} {v:5.2f}" for n, v in zip(NEW, out["behind"][what])))
say("  the rise alone, as the root of what the swing or the leak lacks: " + ", ".join(f"{n} {math.sqrt(min(out['behind']['swing'][i], out['behind']['leak'][i])):.2f}" for i, n in enumerate(NEW))
    + "; against the best history that only falls: " + ", ".join(f"{math.sqrt(v):.2f}" for v in out["behind"]["falls"]))

# ------------------------------------------------------------------------------------------------ rare means sharp
steep = math.log(1e54)
e_half = math.sqrt(MATTER * 1.5 ** 3 + 1 - MATTER)
late = e_half ** (1 / steep) - 1
slip = (age(0) / age(0.5)) ** (1 / steep) - 1
out["rare"] = {"steep": steep, "late": late, "slip": slip, "pace_half": e_half}
say(f"\nRARE MEANS SHARP (Q2766): once in 1e54 beats is a steepness of {steep:.0f}; the level since redshift 0.5 moves by {100 * late:.2f} % (coming in late) or {100 * slip:.2f} % (old ones that slip)")
h0 = 100 * H0 * 1e3 / MPC
unit = HBAR * h0 / EV
out["beat"] = {}
for n in NEW:
    q = fits[(n, True)]["swing"]
    h = q["p"][0]
    b = [math.sqrt(v) * unit * h / H0 if v else None for v in (q["dial"], q["two_up"], q["one_down"], q["one_up"])]
    out["beat"][n] = {"best": b[0], "two_up": b[1], "one": b[2:], "powers": math.log10(BEAT / EV / b[0])}
    say(f"  a swing of the whole vacuum: {n} beat {b[0]:.2e} eV (1 sigma {b[2]:.2e} to {b[3]:.2e}, at most {b[1]:.2e} at 2 sigma), {out['beat'][n]['powers']:.1f} powers of ten under a voxel's {BEAT / EV:.2e} eV")
rec = run_down("swing", 0.01, 0.315, 9e-5, 0.685 - 9e-5)
v, q = rec[-1, 2], rec[-1, 3]
kin = q * q / 6
pot = 0.01 * v * v / 6
o = 0.685
f = (1 / math.sqrt(o) - (1 / o - 1) * math.atanh(math.sqrt(o))) ** 2
out["slow"] = {"stepped": 2 * kin / (kin + pot) / 0.01, "closed": 2 / 9 * f / o}
say(f"  check, a slow swing: 1 + w today over (m/H0)^2 = {out['slow']['stepped']:.4f} stepped, {out['slow']['closed']:.4f} by the closed formula")

# ------------------------------------------------------------------------------------------------ if the size did it
say("\nIF THE VOXELS' SIZE CARRIED IT (Q2767)")
out["size"] = {}
hub = h0 * YEAR
for n in NEW:
    t = fits[(n, True)]["two"]
    mean = math.log(t["half"]) / (ago(0.5) * 1e9)
    now = 3 * (1 + t["w0"]) * hub
    d = {}
    for p in (3, 4):
        d[p] = {"size_since_half": t["half"] ** (1 / p) - 1, "g_mean": 2 * mean / p / GDOT, "g_now": 2 * now / p / GDOT, "a_mean": mean / p * RUN / 137 / ADOT, "a_now": now / p * RUN / 137 / ADOT}
    out["size"][n] = d
    say(f"  {n:12s} size up by {100 * d[4]['size_since_half']:.1f} to {100 * d[3]['size_since_half']:.1f} % since redshift 0.5; gravity's strength too fast by {d[4]['g_mean']:.0f} to {d[3]['g_mean']:.0f} times (mean pace), "
        f"{d[4]['g_now']:.0f} to {d[3]['g_now']:.0f} (today's pace); 1/137 by {d[4]['a_mean']:.1e} to {d[3]['a_mean']:.1e} (mean), {d[4]['a_now']:.1e} to {d[3]['a_now']:.1e} (today)")
full = NOISE / WIDTH ** 3
out["rest"] = {"noise": full, "share": U0 / full, "size": 0.1 * U0 / full / 4}
say(f"  light's noise holds {full:.2e} J/m^3, the level is {U0 / full:.1e} of it; if the level is what is left of it, 10 per cent of the level are 1 part in {4 * full / U0 / 0.1:.0e} in size")

# ------------------------------------------------------------------------------------------------ a vacuum that is not at rest yet
say("\nNOT AT REST YET (Q2768)")
out["leak"] = {}
for n in [None] + NEW:
    q = fits[(n, True)]["leak"]
    h = fits[(n, True)]["h"]
    out["leak"][str(n)] = {"best": 9.7779 / h / q["dial"] if q["dial"] > 0 else None, "at_least": 9.7779 / h / q["two_up"], "flat_worse": fits[(n, True)]["none"]["flat"], "curved_worse": fits[(n, True)]["none"]["curved"]}
    say(f"  {str(n):12s} leak time " + (f"{out['leak'][str(n)]['best']:.0f}" if q["dial"] > 0 else "without end") + f", at least {out['leak'][str(n)]['at_least']:.0f} billion years at 2 sigma; no level at all {q and fits[(n, True)]['none']['flat']:.0f} worse")

# ------------------------------------------------------------------------------------------------ energy per cubic meter of today's room since redshift 0.5
say("\nENERGY per cubic meter of today's room since redshift 0.5, in 1e-10 J (Q2771)")
A = np.exp(np.linspace(math.log(1 / 1.5), 0, 20001))
V3 = A ** 3
out["energy"] = {}


def book(name, u, tau, gift=None, heat=0.0):
    """u the level and tau the pull over today's level on A; gift the energy handed over by matter for each step of ln a, per room"""
    pull = float(np.trapezoid(tau, V3))
    given = float(np.trapezoid(gift * V3, np.log(A))) if gift is not None else 0.0
    had, has = float(u[0] * V3[0]), float(u[-1] * V3[-1])
    b = {"had": had * U0, "pull": pull * U0, "matter": given * U0, "stored": has * U0, "heat": heat * U0, "gap": (had + pull + given - has) * U0}
    out["energy"][name] = b
    say(f"  {name:34s} there before {b['had'] * 1e10:.3f} + the pull {b['pull'] * 1e10:.3f} + matter {b['matter'] * 1e10:.3f} = stored {b['stored'] * 1e10:.3f} (of it heat {b['heat'] * 1e10:.3f}); gap {b['gap'] * 1e10:+.4f}")


one = np.ones_like(A)
book("steady", one, one)
for n in NEW:
    r = fits[(n, True)]
    t = r["two"]
    u = shape("two", (t["w0"], t["wa"]), t["p"], 1 / A - 1)
    book(f"two numbers, {n}", u, -(t["w0"] + t["wa"] * (1 - A)) * u)
for n in NEW:
    q = fits[(n, True)]["leak"]
    h, wbc, wb = q["p"]
    h2 = h * h
    ol = (h2 - wbc - OREST) / h2
    rec = run_down("leak", q["dial"], (wbc + ONU0) / h2, (OG + 2 * ONU) / h2, ol)
    k = np.log(A)
    hold, warm = np.interp(k, rec[:, 0], rec[:, 2]) / ol, np.interp(k, rec[:, 0], rec[:, 3]) / ol
    book(f"leak, {n}", hold + warm, hold, heat=float(warm[-1]))
    out["energy"][f"leak, {n}"]["over_light"] = float(warm[-1]) * U0 / CMB
    say(f"      heat {100 * warm[-1]:.1f} % of the level, {warm[-1] * U0 / CMB:.0f} times the oldest light")
    q = fits[(n, True)]["swing"]
    h, wbc, wb = q["p"]
    h2 = h * h
    ol = (h2 - wbc - OREST) / h2
    rec = run_down("swing", q["dial"], (wbc + ONU0) / h2, (OG + 2 * ONU) / h2, ol)
    pot = q["dial"] * np.interp(k, rec[:, 0], rec[:, 2]) ** 2 / 6 / ol
    u = np.interp(k, rec[:, 0], rec[:, 1]) / ol
    book(f"swing, {n}", u, 2 * pot - u, heat=0.0)
    out["energy"][f"swing, {n}"]["moving"] = float(1 - pot[-1])
    q = fits[(n, True)]["fed"]
    h, wbc, wb = q["p"]
    d, wc, ol = q["dial"], wbc - wb, h * h - wbc - OREST
    u = shape("fed", (d,), q["p"], 1 / A - 1)
    book(f"matter feeds, {n}", u, u, gift=d * wc * A ** (-3 - d) / ol)
    out["energy"][f"matter feeds, {n}"]["share_since_early"] = 1 - 1091.0 ** -d
    say(f"      {100 * (1 - 1091.0 ** -d):.1f} % of that matter's energy since the oldest light; swing: {100 * out['energy'][f'swing, {n}']['moving']:.1f} % of the level is motion today")
for r in more:
    if r["what"] == "pair" and r["set"] and not r["near"]:
        n = r["set"]
        h, wbc, wb = r["p"]
        h2 = h * h
        wc, ol = (wbc - wb) / h2, (h2 - wbc - OREST) / h2
        rec = fill(r["leak"], (wbc + ONU0) / h2, (OG + 2 * ONU) / h2, ol, wc, r["share"])
        for word, first in (("since redshift 0.5", math.log(1 / 1.5)), ("since it began", rec[0, 0])):
            k = np.linspace(first, 0, 20001)
            a = np.exp(k)
            held, warm = np.interp(k, rec[:, 0], rec[:, 2]) / ol, np.interp(k, rec[:, 0], rec[:, 3]) / ol
            pull, gift = float(np.trapezoid(held, a ** 3)), float(np.trapezoid(r["share"] * wc / ol * a ** (-r["share"]), k))
            had = float((held[0] + warm[0]) * a[0] ** 3)
            out["energy"][f"matter fills an empty vacuum that leaks, {word}, {n}"] = {"had": had * U0, "pull": pull * U0, "matter": gift * U0, "stored": U0, "heat": float(warm[-1]) * U0, "gap": (had + pull + gift - 1) * U0}
            say(f"  added after, matter fills an empty vacuum that leaks, {n}, {word}: there before {had * U0 * 1e10:.3f} + the pull {pull * U0 * 1e10:.3f} + matter {gift * U0 * 1e10:.3f} = stored 5.250 (of it heat {warm[-1] * U0 * 1e10:.3f}, "
                f"{warm[-1] * U0 / CMB:.0f} times the oldest light); gap {(had + pull + gift - 1) * U0 * 1e10:+.4f}")
nought = {}
for n in [None] + NEW:                                               # where 'matter feeds' would have the level at nought
    q = fits[(n, True)]["fed"]
    h, wbc, wb = q["p"]
    d, wc, ol = q["dial"], wbc - wb, h * h - wbc - OREST
    nought[str(n)] = (1 + ol * (3 + d) / (d * wc)) ** (1 / (3 + d)) - 1
out["fed_nought"] = nought
say("  'matter feeds' at one share for all times has the level under nought before redshift " + ", ".join(f"{v:.1f} ({k})" for k, v in nought.items()))
out["cmb"] = CMB
say(f"  the oldest light holds {CMB:.2e} J/m^3; light's noise in the voxels that came in since redshift 0.5: {full * (1 - 1.5 ** -3):.1e} J for each cubic meter at the old ceiling, unpaid")

with open(os.path.join(HERE, "out", "numbers.json"), "w") as f:
    json.dump(out, f, indent=1, sort_keys=True)
