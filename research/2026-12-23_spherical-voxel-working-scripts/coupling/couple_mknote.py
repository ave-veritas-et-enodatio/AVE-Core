"""Write the coupling result note from stored output.
Usage: couple_mknote.py <prereg> <out> <prereg_commit> <repo root>   (reads couple_tests.json beside it)"""
import json, re, sys, os
H = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(os.path.join(H, "couple_tests.json")))
prereg, outp, commit, root = sys.argv[1:5]; F = {}
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: F[m.group(1)] = m.group(2)
assert len(F) == 6, sorted(F)
fz = lambda k: f'- Frozen ({k}): "{F[k]}"'
def sci(x, d=1):
    s = f"{x:.{d}e}"; a, e = s.split("e"); return f"{a}e{int(e)}"
Q1, Q2, Q3, Q4, C = T["Q1"], T["Q2"], T["Q3"], T["Q4"], T["cases"]
assert Q1["holds"] and Q2["holds"] and Q3["holds"] and Q4["holds"]
verdict = T["verdict"]
names = {"matched (2 rho, kappa/2)": "Matched: inertia doubled, stiffness halved", "rho x4": "Inertia times 4", "kappa x4": "Stiffness times 4", "both x2": "Both doubled"}
rows = "\n".join(f"| {names[k]} | {o['Z1_over_Z2']:g} | {o['delay2_over_delay1']:g} | {sci(o['400']['misfit'])} | {sci(o['800']['misfit'])} | {o['800']['misfit'] / o['400']['misfit']:.2f} | {sci(o['800']['misfit_ratio_1'])} | {sci(o['800']['polarisation_split'])} |" for k, o in C.items())
lv = "\n".join(f"| {names[k]} | " + ", ".join(f"{x:.6f}" for x in o['800']['lattice_levels']) + " | " + ", ".join(f"{x:.6f}" for x in o['800']['formula_levels']) + " |" for k, o in C.items())
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
pre = os.path.relpath(prereg, root)
cites = [(pre, "- **R1: $a_\\rho + a_\\kappa = 0$.** The impedance, and with it $\\sqrt{\\kappa\\rho}$, does not"),
         (pre, "- **R2: $a = 1$.** The delay on a contact lengthens by the same fraction as the spacing"),
         (pre, "| A. Elements fixed; only the spacing changes | holds | 0 | Equal change for free. Light slower where spheres are closer (his ruled sign). Half the slowing; clocks do not slow, so nothing has weight |"),
         (pre, "- **The source half.** Nothing here says why the spacing near a mass should close as"),
         ('manuscript/ave-kb/CLAUDE.md', "$\\mu(r)$ and $\\varepsilon(r)$ scale together by the same factor so $Z_0$ stays invariant"),
         ('manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex', "(the matched radiative port, $\\Gamma_{\\mathrm{EM}}=0$)")]
src = []; last = None
for f, exc in cites:
    n = find(f, exc); src.append(f'- same file :{n}: "{exc}"' if f == last else f'- `{f}`:{n}: "{exc}"'); last = f
src = "\n".join(src)
body = f"""# How the spheres couple to what light travels on: light sees a delay and an impedance on each contact, and the spacing alone gives half

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`.
Prereg-file: `{pre}`
Prereg-commit: `{commit}`

The definition, its by-head consequences and the tests were fixed in that commit before
any test was worked. Hypothesis level. Nothing here is a ruling. Paper only: frequencies
of fixed matrices and roots of fixed functions. Nothing was stepped in time and no engine
code was used.

**Tags.** Kind: tests of a definition. Where: bulk, far from any pattern. How fast: light
of wavelength long against the grain, medium not changing in time. How strong: small
signal. Depends on our net: the tests are on srs; the counting they support holds on any
net of contacts.

## 0. The result in plain words

**His framing, as a definition.** One material. The spheres' positions are the unobserved
part. The pattern on the contacts, which light travels on, is the observed part. The
coupling is how the second depends on the first.

**What light sees.** On our net light sees two things on each contact and nothing else: a
delay and an impedance. That is Volume 9's bond, a line with a delay and an impedance,
and Volume 9's reflection formula holds across a step on our net to a few parts in
10,000. The spacing of the spheres is not seen by light at all. It enters only when a
count of contacts is turned into a length.

**Equal change is free.** Close the spacing and leave everything on the contacts alone:
both of light's constants, in lab units, rise by the same fraction, the impedance does
not change, and light seen from far off is slower where the spheres are closer. That is
his ruled sign, with no law added.

**But it is half.** It gives half the slowing that is measured near a mass, no slowing of
clocks, and so no weight. The other half needs the delay on each contact to lengthen by
the same fraction as the spacing closes, with the impedance unchanged. The factor of two
in the bending of light is the statement that those two fractions are equal. Nothing on
the branch gives that law: it is the old open debt of what the number on a contact
physically is.

**On his question.** The figure 2 does not have to be a ratio of bulk to shear stiffness
of the spheres. On this definition it is a ratio in the coupling: how much a contact
slows over how much the spacing closes. What looks wrong in the route taken today is
that the unobserved part was asked for an observed figure before anything said how it
shows.

## 1. The lines fixed beforehand, and what each gave

{fz('Q1')}

**Holds.** {Q1['nonzero']} nonzero frequencies, all on the stored formula; worst misfit {sci(Q1['worst_relative'])}.

{fz('Q2')}

**Holds.** Misfit {sci(Q2['misfit_400'])} at 400 layers and {sci(Q2['misfit_800'])} at 800; spread {sci(Q2['spread_400'])} and {sci(Q2['spread_800'])}.

{fz('Q3')}

**Holds.** Section 2.

{fz('Q4')}

**Holds.** With the impedance ratio put to 1 the misfit is 7 to 11 parts in 100.

{fz('Q5')}

Section 2.

{fz('S1')}

**Verdict: {verdict}.**

## 2. Results

A closed row of layers along a cube edge; a quarter of the layers with one pair of
constants and three quarters with another. Misfit is against the two-line formula of the
test note, in which only the delay and the impedance of each block appear.

| Step | Impedance ratio | Delay ratio | Misfit, 400 layers | Misfit, 800 layers | Ratio of the two | Misfit at 800 if the impedance ratio is put to 1 | Greatest difference between polarisations, 800 |
|---|---|---|---|---|---|---|---|
{rows}

The four lowest levels at 800 layers (units $\\sqrt{{\\kappa_1/\\rho_1}}$):

| Step | On the net | Two-line formula |
|---|---|---|
{lv}

The misfit halves when the row is doubled. That is what a sharp step whose place is
known only to a fraction of a layer gives, and it goes to nothing for long rows. In the
matched case nothing is reflected beyond that: the levels stay those of one uniform
line. Patterns of zero frequency: {C['rho x4']['400']['zero_patterns']} at 400 layers and {C['rho x4']['800']['zero_patterns']} at 800 in every case.

## 3. Verdict

By the rule fixed beforehand: **{verdict}.**

Only the first clause was tested, and it was expected: Q2 and Q3 are textbook for long
waves and could hardly fail. The second and third clauses are the by-head lines of the
test note's section 4 (Sources 1 to 3), bookkeeping that rests on the first.

## 4. What it means for his question (*mine; his to rule*)

- **One material with two sets of properties** is now a definition on the branch, and the
  coupling between them is three numbers. One is fixed by counting. The other two, how
  the inertia on a contact and the stiffness on a ring change as the spacing closes, are
  not known.
- **What the measured facts ask of those two numbers** is stated: the impedance must not
  change, and the delay must lengthen as the spacing closes, fraction for fraction. The
  corpus prints the first already, for the graded line and for gravity (Sources 5, 6).
- **Where Volume 9 fits and does not**: its bond, its reflection formula, its matched
  port to light, its breathing motion and its placing of mass on that motion all fit.
  Its charge as a shear port, its fixed transformer, and its line that a turning drive
  gives no volume response do not fit what the branch has. The table is in the test note.
- **The bulk-to-shear work is not wasted but is on the other side.** It says what the
  spheres do among themselves. It does not by itself reach anything observed.

## 5. Not there

- **Why the spacing should close near a mass, and as one over distance.** An elastic
  packing does not do that round a small source (Sources 4). This is the other half of
  the law and nothing on the branch supplies it.
- A law for the delay. Of the four candidates in the test note, the one the measured
  facts need has no mechanism here.
- Shear of the arrangement, gravity's waves, and turning.
- The muon's ratio is not touched by this step.

## 6. For Grant

1. May a pattern be taken as a fixed count of grains, so that rulers follow the spacing?
   The half that comes free rests on it.
2. What is the number on a contact, physically? That is what would say how its delay
   changes when the spheres close up.
3. Is the closing near a mass to be looked for as spheres added or made smaller, since an
   elastic squeeze does not give it?

## 7. Files

In `research/2026-12-23_spherical-voxel-working-scripts/coupling/`: couple_tests.py with
couple_tests.json and run_log.txt (the tests fixed beforehand; it loads cp_bloch.py from
the contact-pattern folder, given as its first argument); couple_mknote.py (writes this
note from the stored output).

## Sources

{src}
"""
open(outp, "w", encoding="utf-8").write(body); print("written", outp, len(body.split("\n")), "lines")
