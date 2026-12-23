"""Write the result note for the law of the contact's delay from stored output.
Usage: delay_mknote.py <prereg> <out> <prereg_commit> <repo root>   (reads delay_table.json beside it)"""
import json, re, sys, os
H = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(os.path.join(H, "delay_table.json")))
prereg, outp, commit, root = sys.argv[1:5]; F = {}
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: F[m.group(1)] = m.group(2)
assert len(F) == 6, sorted(F)
fz = lambda k: f'- Frozen ({k}): "{F[k]}"'
def sci(x, d=1):
    s = f"{x:.{d}e}"; a, e = s.split("e"); return f"{a}e{int(e)}"
g = lambda x: f"{x + 0.0:.3g}"
verdict = T["verdict"]; assert T["passed"] == ["5"]
keep = {"1": "ball mass; spring constant", "2": "ball mass and size; the ball's own stiffness", "3": "an action; a speed", "4": "the gap's speed and impedance",
        "5": "an action; a force", "6": "an action; an energy", "7": "an action; a pressure", "8": "a force; ball mass"}
fail = {"1": "Fine-structure constant shifts by U; clocks do not slow; light a quarter", "2": "Fine-structure constant shifts by half of U; clocks half; light under a quarter",
        "3": "Impedance and clocks right; light from far off not slowed at all", "4": "As 3", "5": "**Passes** (by construction)",
        "6": "Rest energy does not change with spacing: nothing has weight", "7": "Impedance and clocks right; light two thirds", "8": "Fine-structure constant shifts by 1.5 U; clocks run fast; light a quarter"}
def row(r):
    if r["no_weight"]: return f"| {r['n']} | {r['name']} | {keep[r['n']]} | {g(r['e_kappa'])} | {g(r['e_rho'])} | none | | | | {fail[r['n']]} |"
    return f"| {r['n']} | {r['name']} | {keep[r['n']]} | {g(r['e_kappa'])} | {g(r['e_rho'])} | {g(r['closing_per_U'])} | {g(r['alpha_shift_per_U'])} | {g(r['clock_slowing_per_U'])} | {g(r['light_slowing_per_2U'])} | {fail[r['n']]} |"
rows = "\n".join(row(r) for r in T["rows"]); L5 = T["L5"]; M = T["measured"]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
pre = os.path.relpath(prereg, root)
EO = 'research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md'
cites = [(pre, "| 5 | The tilt of a link that carries a fixed force | Work against that force; a fixed action | An action; the force |"),
         (pre, "need $e_\\kappa = 1$. So I know before working the table that reading 5 passes and that"),
         (EO, "$$g^2 = \\frac{\\hbar}{\\sqrt{\\kappa\\rho}} = 4\\pi\\alpha, \\qquad \\kappa = \\frac{\\hbar c}{16\\sqrt2\\,\\pi\\alpha\\,d}, \\qquad \\rho = \\frac{\\sqrt2\\,\\hbar\\,d}{\\pi\\alpha\\,c} .$$"),
         ('manuscript/ave-kb/common/mathematical-closure.md', "$T_{EM} = m_e c^2/\\ell_{node}$"),
         ('manuscript/ave-kb/common/trampoline-framework.md', "**Machian** — depends on $u_0$ via $T_{EM} = n_{\\text{bonds}} \\cdot k_0 \\cdot d \\cdot u_0 \\cdot$ geometric")]
src = []; last = None
for f, exc in cites:
    n = find(f, exc); src.append(f'- same file :{n}: "{exc}"' if f == last else f'- `{f}`:{n}: "{exc}"'); last = f
src = "\n".join(src)
body = f"""# A law for the contact's delay: only a fixed force on each contact, with a fixed action, gives the measured slowing

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`.
Prereg-file: `{pre}`
Prereg-commit: `{commit}`

The readings, the formulas and the pass rule were fixed in that commit before the table
was worked and before any measured figure was looked up. Hypothesis level. Nothing here is
a ruling. Paper only: arithmetic on exponents.

**Tags.** Kind: bookkeeping by counting dimensions, set against three measured facts.
Where: bulk, far from any pattern. How fast: static. How strong: small signal. Depends on
our net: no.

## 0. The result in plain words

**One reading of eight passes, and it passes by construction.** If each contact carries
the same force however close the spheres are, and the action on a contact does not
change, then the delay on a contact lengthens exactly as the spacing closes and the
impedance stays put. That gives the measured slowing of clocks, the measured slowing of
light and no shift of the fine-structure constant. I knew this before working the table
and said so in the test note: it is the answer to "what would have to be kept fixed",
not a reading the branch already had.

**Why it is a force.** With the action fixed there is one freedom left: how the energy on
a ring goes with the spacing. A kept speed makes it go as one over the spacing, and then
nothing is seen from far off. A kept energy makes it not change, and then nothing has
weight. A kept pressure makes it go as the cube, and light is slowed by two thirds of
what is measured. Only a kept force makes it go as the spacing itself, and only that
gives the whole.

**What fails and how.** The readings built from balls and springs have nothing that
fixes the action. On them the fine-structure constant would shift near a mass by about
as much as clocks do. The measured limit is about a hundred million times smaller.

**What it says about a pattern.** A pattern's rest energy is then that force times its
length. A pattern behaves as a length of line under a fixed pull. The corpus's own
tension is defined in just that form for the electron (Sources 4).

**What is not there.** Why a contact should carry the same force at any spacing; where
the fixed action comes from; and why the spacing closes near a mass.

## 1. The lines fixed beforehand, and what each gave

{fz('L1')}

{fz('L2')}

Applied as written. Section 2.

{fz('L3')}

Applied as written. Reading 5 passes; no other does.

{fz('L4')}

Section 3.

{fz('L5')}

Section 4.

{fz('S1')}

**Verdict: {verdict}.**

## 2. The table

Exponents are the powers of the spacing with which the stiffness on a ring and the
inertia on a contact go. The last four columns want none, 0, 1 and 1.

| | Reading | Kept fixed | Stiffness | Inertia | Closing per U | Shift of the fine-structure constant per U | Slowing of clocks per U | Slowing of light per 2U | Outcome |
|---|---|---|---|---|---|---|---|---|---|
{rows}

A negative closing means the spheres stand farther apart near a mass. Reading 2 uses a
standing overlap of 1 part in 100 of the ball's size; a lighter press makes its stiffness
exponent larger still and changes no outcome.

Reading 3 is his remark of 14:20Z today, spoken and recorded as data: "Wouldn't the
frequency increase as the box will gets compressed?" It does on that reading, and the
slowing of light then cancels exactly, which is the sense in which it keeps things the
same for anyone inside. Reading 4 is the branch's own bookkeeping to date, in which the
medium is free space cut into pieces (Sources 3).

## 3. Measured, looked up after the note was fixed

As read through a tool, not checked by eye.

| What | Measured | Wanted here |
|---|---|---|
| Light slowed near the Sun (Bertotti, Iess and Tortora 2003, Cassini) | $\\gamma = 1 + ({M['gamma_minus_1'][0] * 1e5:.1f} \\pm {M['gamma_minus_1'][1] * 1e5:.1f})\\times10^{{-5}}$, so the slowing per 2U is 1 within about 1 part in 100,000 | 1 |
| Clocks slowed in the Earth's field (Delva and others 2018, Galileo satellites) | departs from U by $({M['redshift_deviation'][0] * 1e5:+.2f} \\pm {M['redshift_deviation'][1] * 1e5:.2f})\\times10^{{-5}}$ | 1 |
| Shift of the fine-structure constant with U (Lange and others 2021, ytterbium clocks) | $({M['alpha_shift_per_U'][0] * 1e9:.0f} \\pm {M['alpha_shift_per_U'][1] * 1e9:.0f})\\times10^{{-9}}$ per U | 0 |

The pass rule's 1 part in 1,000 is far looser than these and no outcome is near it.

## 4. Sizes on reading 5 (reported; bookkeeping, not a test)

Taking the stiffness on a ring from the branch's bookkeeping (Sources 3) and dividing by
the spacing gives the force, up to a pure number of order one that the reading does not
supply:

| Spacing | Force on a contact |
|---|---|
| The largest grain the branch allows, $5\\times10^{{-28}}$ m | {sci(L5['force_at_5e-28_m_N'])} N, and more for a smaller grain |
| The Planck length, {sci(L5['planck_length_m'], 2)} m | {sci(L5['force_at_planck_length_N'])} N; $c^4/G$ is {sci(L5['c4_over_G_N'])} N |
| {sci(L5['spacing_for_corpus_tension_m'], 2)} m, which is {L5['that_over_electron_length']:.2f} times the electron's length | {L5['corpus_tension_N']:.3f} N, the corpus's tension |

So the corpus's tension cannot be the force on a grain's contact: it would put the grain
at the electron's own length, which his ruling of 2026-12-21 and the fast-electron bound
exclude. On this reading it would be the electron's own pull. The corpus also prints that tension as depending
on the lattice's stretch (Sources 5), which is a spring and not a fixed force.

On this reading the hardware has an action and a force and no speed of its own. The
speed of light far from matter is then a consequence of the spacing there, going as its
square. That the Planck length pairs with a force near $c^4/G$ is dimension counting and
nothing more.

## 5. Verdict

By the rule fixed beforehand: **{verdict}.**

It is bookkeeping. It could not surprise and did not. Its worth is that the open debt is
now one plain statement: the pull on a contact does not depend on the spacing.

## 6. For Grant

1. Is a fixed pull on each contact acceptable as hardware, in place of a speed?
2. Is the action hardware too? This is the open ruling on Planck's constant.
3. Is the corpus's 0.212 N the electron's own pull and not the grain's, as the sizes say?

## 7. Limits

- The list may miss a reading. What each reading keeps fixed is my assumption in every row.
- No mechanism is given for a contact that pulls equally at every spacing.
- Rests on the coupling note's assumptions: a pattern is a fixed count of grains, its
  rest energy goes as the stiffness on a ring, and its inertia is its rest energy over
  $c^2$. The last has not been shown on the branch.
- Why the spacing closes near a mass is not attempted. The muon's ratio is not touched.

## 8. Files

In `research/2026-12-23_spherical-voxel-working-scripts/contact-delay/`: delay_table.py
with delay_table.json and run_log.txt; delay_mknote.py (writes this note from the stored
output).

## Sources

{src}
"""
open(outp, "w", encoding="utf-8").write(body); print("written", outp, len(body.split("\n")), "lines")
