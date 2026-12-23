"""Fill the result note. Usage: rest_mknote.py <prereg> <template> <out> <prereg commit> <repo root> <rest_tests.json> <ring_extra.json>"""
import sys, re, json, os
pre, tpl, outp, commit, root, j1, j2 = sys.argv[1:8]
o = json.load(open(j1)); x = json.load(open(j2))
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
fro = []
for l in open(pre, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fro.append('- Frozen (%s): "%s"' % (m.group(1), m.group(2)))
assert len(fro) == 8, len(fro)
def sci(v, n=2):
    s = ("%." + str(n) + "e") % v; m, e = s.split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
q1, q2, q3, q4, q5, q6, r1 = (o[k] for k in ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "R1"))
sp = q2["spheres"]
R = "research/"
SA = R + "2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md"
SP = R + "2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md"
WR = R + "2026-12-23_what-holds-a-wide-pattern-open-nothing-in-the-medium-as-it-stands-the-pattern-is-a-small-signal-only-a-kept-action-braces-it-and-the-weight-fixes-one-number_result.md"
RR = R + "2026-12-23_the-pattern-as-a-spinning-superconducting-ring-magnetic-flux-too-large-and-too-magnetic-electric-flux-at-the-electrons-length-a-pierced-voxel-only-the-seat-pair-making-a-gap_result.md"
EQ = R + "2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md"
groups = [
 [(SA, "Light gets a rest frequency $\\sqrt{J/\\rho}$, at every wave vector, for"), (None, "| four new branches | $J/\\rho + (J/I)\\,\\mu$, with $\\mu = 3 - \\varepsilon$ |"),
  (None, "$$\\ell_J = c\\,\\sqrt{\\rho/J} = d\\,\\sqrt{32\\,\\kappa/J},$$"), (None, "to this order. So the inertia is $m^* = \\hbar^2/t d^2$ and"),
  (None, "f = 0.0063400 = 0.8688\\,\\alpha"), (None, "reading of M2 it is zero: the outward sum of the partners at a sphere equals the partner of")],
 [(SP, "W1 two parts, one speed: at the zone corner P"), (None, "E2 both hands: two-part waves of opposite hand meet at one level and one wave vector"),
  (None, "E3 speed: the two-part wave's speed v can be set equal to light's without any wave of the same unit going faster than light")],
 [(WR, "| C. Nothing holds it: a wave with a rest rate |"), (None, "medium with a rest rate, and its length is not a held size. Then the weight stands")],
 [(RR, "G9 what looks in (arithmetic; the formulas are textbook, from memory)"), (None, "G8 the making of a pair against a voxel's own limit (arithmetic)"),
  (None, "logarithm of the smallest length: 0.119 of the weight at the branch's largest")],
 [(EQ, "\\kappa = \\frac{\\hbar c}{16\\sqrt2\\,\\pi\\alpha\\,d}")],
 [(R + "2026-12-23_how-the-spheres-couple-to-what-light-travels-on-light-sees-a-delay-and-an-impedance-and-spacing-alone-gives-half_result.md", "delay and an impedance. That is Volume 9's bond, a line with a delay and a")],
 [(pre, "- Q5: "), (None, "- S1: ")],
]
src = []
for n, g in enumerate(groups, 1):
    src.append("Sources %d:" % n); src.append(""); last = None
    for f, exc in g:
        q = exc.strip().replace("**", "").replace('"', '\\"')
        if f is None: f = last; src.append('- same file :%d: "%s"' % (find(f, exc), q))
        else: src.append('- `%s`:%d: "%s"' % (f, find(f, exc), q))
        last = f
    src.append("")
S = {
 "PRE": pre, "PRECOMMIT": commit, "FROZEN": "\n".join(fro), "SOURCES": "\n".join(src).rstrip(),
 "gap": "%.3f" % q4["gap_MeV"], "turn": sci(r1["one_turn_seconds"]), "K": sci(q4["hbar_over_e"], 3), "V": "{:,.0f}".format(q4["volts_at_rest_rate"]),
 "Jk": sci(q5["J_over_kappa"]), "link": sci(q5["link_over_hop"]), "lJ": "%.9f" % q5["second_length_over_lambda_bar"], "Ir": sci(q5["I_over_rho"]),
 "mumin": "%.6f" % min(q5["mu_over_kd2"]), "mumax": "%.6f" % max(q5["mu_over_kd2"]), "hop": "%.4f" % q5["hop_for_light_speed"], "fcount": sci(q5["count_rest_energy_electrons"]),
 "r1": sci(q6["rate_over_grain_rate"]), "r2": sci(q6["at_planck_length"]),
 "q1d": "%.6f" % q1["common"]["delay_factor"], "q1g": "%.1g" % q1["common"]["reflection"], "q1d2": "%.9f" % q1["differential"]["delay_factor"],
 "q1g2": "%.10f" % q1["differential"]["reflection"], "q1a": "%.4f" % q1["differential"]["a_over_2"],
 "q2c": "%.0e" % max(max(s["coplanar"] for s in sp), 1e-16), "q2cos": "%.6f" % sp[0]["cosines"][0],
 "q2z": "%.0e" % max(max(max(s["hand_plus"]["common"], s["hand_minus"]["common"]) for s in sp), 1e-16),
 "q2n": "%.0e" % max(max(max(s["hand_plus"]["negative"], s["hand_minus"]["positive"]) for s in sp), 1e-16),
 "q3e": "%.0e" % max(q3["worst_eigenvalue_error"], 1e-16), "q3env": "%.9f" % q3["envelope_ratio"],
 "jos": sci(r1["josephson_hz_per_volt"], 4), "Om": sci(r1["rest_rate_rad_per_s"], 3), "wk": "%.3f" % x["weisskopf_share_at_grain"],
}
T = open(tpl, encoding="utf-8").read()
for k, v in S.items():
    assert ("<<%s>>" % k) in T, k; T = T.replace("<<%s>>" % k, v)
left = re.findall(r"<<[A-Za-z0-9_]+>>", T); assert not left, left
open(outp, "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines")
