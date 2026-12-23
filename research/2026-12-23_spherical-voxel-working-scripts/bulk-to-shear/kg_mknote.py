"""Write the bulk-twice-shear result note from stored output.
Usage: kg_mknote.py <prereg> <out> <prereg_commit> <repo root>   (reads kg_tests.json and kg_extra.json beside it)"""
import json, re, sys, os
H = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(os.path.join(H, "kg_tests.json"))); X = json.load(open(os.path.join(H, "kg_extra.json")))
prereg, outp, commit, root = sys.argv[1:5]; F = {}
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: F[m.group(1)] = m.group(2)
assert len(F) == 6, sorted(F)
fz = lambda k: f'- Frozen ({k}): "{F[k]}"'
f2 = lambda v: f"{v:.2f}"; f3 = lambda v: f"{v:.3f}"; f4 = lambda v: f"{v:.4f}"; f5 = lambda v: f"{v:.5f}"
def sci(x, d=1):
    s = f"{x:.{d}e}"; a, e = s.split("e"); return f"{a}e{int(e)}"
nu = lambda q: (3 * q - 2) / (2 * (3 * q + 1))          # Poisson's ratio from K/G = q
N1, N2, N3, N4, N5 = (T[k] for k in ("N1", "N2", "N3", "N4", "N5")); E1, E2, E3, E4 = (X[k] for k in ("E1", "E2", "E3", "E4"))
assert N1["holds"] and N2["holds"] and N3["srs_zero"]
for n in ("diamond", "srs"):
    d = N4[n]; assert d["three_free"]["roots"] == 0 and not d["twist_alone"]["roots"] and not d["roll_alone"]["roots"] and all(not p["roots"] for p in d["per_r"])
verdict = "NOT BY PACKING FRACTION; NOT REACHED ON ANY OF THE FIVE NETS"
NAMES = {'fcc': 'face-centred', 'bcc': 'body-centred', 'sc': 'simple cubic', 'diamond': 'diamond', 'srs': 'srs'}
RS = [0.0, 0.25, 0.5, 2.0 / 3.0, 1.0, 2.0]; rl = lambda r: {0.0: "0", 0.25: "1/4", 0.5: "1/2", 1.0: "1", 2.0: "2"}.get(r, "2/3")
# N1 table
n1rows = []
for r in RS:
    q = [x for x in N1["rows"] if x["net"] == "fcc" and abs(x["r"] - r) < 1e-12][0]["want"]
    n1rows.append(f"| {rl(r)} | {f4(q)} | {f4(nu(q))} |")
n1rows = "\n".join(n1rows)
# N2 table
forms = {'fcc': ("2/3", "(1 + r)/2", "(1 + 3r)/4"), 'bcc': ("4/9", "(2/9)(2 + r)", "(2/3) r"), 'sc': ("1/3", "r/2", "1/2")}
n2rows = "\n".join(f"| {NAMES[a['net']]} | {forms[a['net']][0]} | {forms[a['net']][1]} | {forms[a['net']][2]} | r = 1 | {f4(a['ratio'])} | {f4(abs(a['nu']))} |" for a in N2["at_r1"])
# N3 table
n3rows = "\n".join(f"| {NAMES[x['net']]} | {rl(x['r'])} | {f4(x['K'])} | {f4(abs(x['C44']))} | {f4(abs(x['Cp']))} | {x['free'] - 3} |" for x in N3["rows"])
# N4
def rng(d):
    l, g = d["range"]["least"], d["range"]["greatest"]; return l, g
dl, dg = rng(N4["diamond"]); sl, sg = rng(N4["srs"])
assert abs(dl[0] - 2 / 3) < 1e-9 and abs(dg[0] - 2 / 3) < 1e-9 and sg[0] < 2 / 3
n4rows = "\n".join(f"| {NAMES[n]} | 0 of {N4[n]['three_free']['starts']} | 0 of {N4[n]['twist_alone']['starts']} | 0 of {N4[n]['roll_alone']['starts']} | 0 of {sum(p['starts'] for p in N4[n]['per_r'])} | {N4[n]['range']['isotropic_points']:,} | {f4(N4[n]['range']['least'][0])} to {f4(N4[n]['range']['greatest'][0])} |" for n in ("diamond", "srs"))
# N5
iso = {'fcc': ("r = 1", "2/3", "0"), 'bcc': ("r = 1", "2/3", "0"), 'sc': ("r = 1", "2/3", "0"), 'diamond': ("r = 1, any grips", "2/3", "0"),
       'srs': ("r above 1 with grips adding to more than 1/4", f"{f3(sl[0])} to {f3(sg[0])} in the ranges searched; between 11/30 and 2/3 always", f"{f3(nu(sl[0]))} to {f3(nu(sg[0]))}; below 0 always")}
n5rows = "\n".join(f"| {a['name']} | {int(round(a['z']))} | {f4(a['phi'])} | {a['z'] / 18:.4f} | {iso[a['net']][0]} | {iso[a['net']][1]} | {iso[a['net']][2]} | no |" for a in N5["nets"])
def nus(c):
    if c["nu_s"] is None: return "none"
    v = c["nu_s"]; return f"{f3(v)}" + ("" if -1 <= v <= 0.5 + 1e-12 else " (outside -1 to 1/2)")
ctrows = "\n".join(f"| {rl(c['r'])} | {nus(c)} |" for c in N5["contact"])
# E3
def one(L, key):
    return "never" if not L else ", ".join(f4(x[key]) for x in L)
def spread(d):
    v = [x["ratio_C44_over_Cp"] for k in ("V", "S", "R") for x in d.get(k, [])]
    return "" if not v else (f"{f2(min(v))} to {f2(max(v))}" if max(v) - min(v) > 0.005 else f2(v[0]))
e3rows = []
for n in ("fcc", "bcc", "sc", "diamond"):
    d = E3[n]; e3rows.append(f"| {NAMES[n]} | slide ratio r | {one(d['V'], 'r')} | {one(d['S'], 'r')} | {one(d['R'], 'r')} | {spread(d)} |")
for mode, lab in (("equal", "twist and roll grips equal"), ("twist_alone", "twist grip alone"), ("roll_alone", "roll grip alone")):
    for row in E3["srs"][mode]:
        if abs(row["r"] - 2 / 3) < 1e-9 or row["r"] == 1.0:
            e3rows.append(f"| srs, r = {rl(row['r'])} | {lab} | {one(row['V'], 'grip')} | {one(row['S'], 'grip')} | {one(row['R'], 'grip')} | {spread(row)} |")
e3rows = "\n".join(e3rows)
fccR = (2 / 3) / E3["fcc"]["at_r_0"]["GR"]
eq1 = [r for r in E3["srs"]["equal"] if r["r"] == 1.0][0]; eq23 = [r for r in E3["srs"]["equal"] if abs(r["r"] - 2 / 3) < 1e-9][0]
glo = min(eq1["V"][0]["grip"], eq23["V"][0]["grip"]); ghi = max(eq1["R"][0]["grip"], eq23["R"][0]["grip"])
rmin = min(E3[n][k][0]["r"] for n in ("bcc", "sc", "diamond") for k in ("V", "S", "R") if E3[n][k]); rmax = max(E3[n][k][0]["r"] for n in ("bcc", "sc", "diamond") for k in ("V", "S", "R") if E3[n][k])
nus_need = lambda r: 2 * (1 - r) / (2 - r)
# speeds
ex = {(x["net"], x["r"], x["kw"], x["kr"]): x for x in T["extra_speeds"]}
s0 = ex[("srs", 1.0, 0.0, 0.0)]; s1 = ex[("srs", 1.0, 0.01, 0.01)]; d0 = ex[("diamond", 1.0, 0.0, 0.0)]; d1_ = ex[("diamond", 1.0, 0.01, 0.01)]
assert abs(s0["v2_100"][0] - 17 / 92) < 1e-9 and abs(s1["v2_100"][0] - s1["C11"]) < 1e-9 and abs(s1["v2_100"][1] - s1["C44"]) < 1e-9
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
K2G = 'research/2026-06-15_k2g-constitutive-provenance_result.md'; D1 = 'research/2026-12-21_derivation-01-small-signal-wave-equation_result.md'; DR = 'manuscript/ave-kb/common/dual-reactance-storage-taxonomy.md'
cites = [('manuscript/ave-kb/common/q-g47-substrate-scale-cosserat-closure.md', "This is the **trace-reversal identity** required by General Relativity for transverse-traceless gravitational-wave propagation."),
         ('manuscript/ave-kb/common/form-deriving-value-importing.md', "| **K = 2G** (ν_vac = 2/7) | **GR-IMPORTED** (echo for the value) |"),
         (K2G, "**Outcome:** **A** (predicted) — K=2G is NOT constitutively forced. **GR-imported — end of line.**"),
         (K2G, "- **Cosserat micropolar** (Axiom 1, substrate-native): K₀=4k_a+8k_s, G₀=8k_s ⟹ K=2G ⟺ **ρ=2**."),
         (K2G, "- **Keating central-force** (Phase-1, validated vs carbon diamond C₄₄ to −0.36%): K=2G ⟺ **ρ*∈{3.67,5.30,6.62}**."),
         ('manuscript/ave-kb/common/axiom-register.md', "**K=0 at $\\rho=2$ and K=2G at $\\rho\\approx9.7734$**"),
         ('manuscript/ave-kb/vol1/claim-quality.md', "The canonical LONGITUDINAL P-WAVE speed is c_L = √((K+4G/3)/ρ) = √(10/3) c ≈ 1.83c at K=2G"),
         (DR, "bulk/shear modulus ratio at the EMT trace-reversal operating point → √2 longitudinal/photon speed ratio"),
         (DR, "K/G=2 as static import survives, but the '→ √2 longitudinal speed' derivation step mints a bulk propagation speed from it"),
         (D1, "$v_L^2 = \\tfrac{17}{92}\\,k_n d^2/m$ for every $k_t > 0$ and the same in all directions. With a")]
src = []; last = None
for f, exc in cites:
    n = find(f, exc); src.append(f'- same file :{n}: "{exc}"' if f == last else f'- `{f}`:{n}: "{exc}"'); last = f
src = "\n".join(src)
pre = os.path.relpath(prereg, root)
body = f"""# Which packing gives the bulk twice the shear: not by packing fraction, and on none of the five nets while the same in every direction

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`.
Prereg-file: `{pre}`
Prereg-commit: `{commit}`

The tests were fixed in that commit before any was worked; what had been worked by head
beforehand is declared there (its section 5). Sections 5 and 6 below were added after the
tests were worked and are labelled so. Hypothesis level. Nothing here is a ruling. Paper
only: sums over the contacts of fixed nets, the solution of fixed linear equations and root
searches over stiffness ratios. Nothing was stepped in time and no engine code was used.

**Tags.** Kind: the elastic constants of a medium of touching spheres. Where: bulk, every
cell alike, lengths long against a grain. How fast: static. How strong: small signal.
Depends on our net: yes, by design; five nets are compared, and the first result holds for
any evenly spread packing whose spheres move with the average strain.

**Labels.** *Grant*: his words. *Standard*: textbook. *Exact*: algebra or a count. *Mine*:
my argument, unaudited. *Published*: looked up today, after the tests were worked.

## 0. The result in plain words

**No packing fraction does it.** Wherever the spheres move with the average strain, the
ratio of bulk to shear stiffness depends on one thing only: how stiffly a contact resists
sliding compared with pushing. The packing fraction and the number of contacts cancel out
of it. Its greatest value is 5/3 (Poisson's ratio 1/4), reached with no resistance to
sliding at all, and any resistance lowers it. The corpus's figure of 2 (Poisson's ratio
2/7) lies above that cap: it asks for a medium *softer* in shear than any such packing.

**No regular net of the five does it either.** Worked exactly on the face-centred,
body-centred, simple cubic, diamond and srs nets: none has the bulk twice the shear while
being the same in every direction, for any stiffnesses that are zero or more. Being the
same in every direction forces Poisson's ratio to zero on four of them and below zero on
srs.

**What would.** A medium loose enough that its spheres do not follow the average strain,
and uneven or many-grained so that it is the same in every direction only on average.
Of the five nets only srs gets a direction-averaged ratio of 2 with an ordinary contact,
and then it needs a weak grip on turning of one set size, which is put in and not derived
(section 6). Published work on uneven packings says the same from the other side: there
the ratio is not capped and runs from about 1 upward without limit as the packing loosens
(section 7). So the ratio does not pick a lattice by density. It says the medium is
loosely braced, and it fixes one stiffness on whatever net is assumed.

## 1. What was asked

*Grant* (typed, 2026-12-23 15:22Z): "Play the next thing we should do is probably look at
what voice on ratio or packing fraction ratio would be required for these spheres to hit a
bulk-to-shear modulus of to subsume general relativity"

Read as: what Poisson's ratio, or what packing fraction, these spheres would need for
their bulk modulus to be twice their shear modulus (the figure 2 is the corpus's; Sources).

*Grant* (typed, 15:27Z): "We should probably make that our top priority to solve that. So
we don't have a chosen lattice, we have a derived lattice from observed material
properties."

The direct answers: the Poisson's ratio is 2/7, which is the same statement as a ratio of
2 (*exact*); the packing fraction is not what sets it (sections 3.1 and 3.5).

## 2. The lines fixed beforehand, and what each gave

{fz('N1')}

**Holds.** {N1['cases']} cases (three nets, six slide ratios, three settings of twist and
roll); greatest difference {sci(N1['worst'])}.

{fz('N2')}

**Holds.** {N2['cases']} cases; greatest difference {sci(N2['worst'])}; greatest departure
from the cubic form {sci(N2['worst_cubic'])}.

{fz('N3')}

**Holds for srs** (greatest shear constant {sci(max(N3['srs_worst_shear'], 1e-99))}).
Diamond is not loose in shear once the contacts resist sliding (section 3.3).

{fz('N4')}

**None found**, on either net, in any of the searches (section 3.4).

{fz('N5')}

Given in section 3.5.

{fz('S1')}

**Verdict: {verdict}.**

## 3. Results

Unit for every constant: $k_n d^2$ over the volume to a sphere. $r = k_t/k_n$ is the slide
stiffness over the push stiffness. Twist and roll grips are in units of $k_n d^2$.
$C_{{44}}$ and $C'$ are the two shear constants of a cubic net; the net is the same in every
direction when they are equal.

### 3.1 The cap (N1)

For a packing whose spheres move with the average strain and whose contacts point evenly
in all directions, $K/G = (10/3)/(2 + 3r)$. Checked exactly on the three nets with one
sphere to a cell, as the direction average.

| Slide over push, r | Bulk over shear | Poisson's ratio |
|---|---|---|
{n1rows}

The corpus's 2 would need $r = -1/9$: a contact that helps sliding along.

### 3.2 The three nets with one sphere to a cell (N2)

| Net | K | $C_{{44}}$ | $C'$ | Same in every direction at | Bulk over shear there | Poisson's ratio there |
|---|---|---|---|---|---|---|
{n2rows}

Twist and roll grips change none of these: every sphere turns with its neighbours.

### 3.3 Diamond and srs with no grip on turning (N3)

| Net | r | K | $C_{{44}}$ | $C'$ | Motions in a cell that cost nothing, beyond the three shifts |
|---|---|---|---|---|---|
{n3rows}

srs with no grip does not resist shear at all, at any slide stiffness: it behaves as a
liquid would, with a bulk stiffness and nothing else. Diamond resists shear as soon as its
contacts resist sliding.

### 3.4 Diamond and srs with grips on turning (N4)

| Net | Roots, three stiffnesses free | Twist alone | Roll alone | At the six fixed r | Points found where the net is the same in every direction | Bulk over shear at those points |
|---|---|---|---|---|---|---|
{n4rows}

A root is a set of stiffnesses, all zero or more, with the net the same in every direction
and the bulk twice the shear. Ranges searched: r from 0 to 2, each grip from 0 to 10. The
last two columns come from a grid of {N4['srs']['range']['grid_cells']:,} pairs of r and
twist, solving for the roll grip. On diamond the grips change nothing and the only such
point is r = 1.

### 3.5 The table asked for (N5)

| Net | Contacts to a sphere | Packing fraction | K | Same in every direction at | Bulk over shear there | Poisson's ratio there | Bulk twice shear there? |
|---|---|---|---|---|---|---|---|
{n5rows}

The bulk constant is the number of contacts over 18 on all five: it is what the average
strain gives, with nothing relaxed. Every difference between the nets is in the shear.

What a pressed contact between elastic spheres would need (*published*, section 7:
$k_t/k_n = 2(1-\\nu_s)/(2-\\nu_s)$ with $\\nu_s$ the Poisson's ratio of the sphere's own
material, so r lies between 2/3 and 1 for ordinary materials):

| r | Poisson's ratio the sphere's material would need |
|---|---|
{ctrows}

## 4. Verdict

By the rule fixed beforehand: **{verdict}.**

Three of the lines (N1, N2 and the srs half of N3) were expected and two of those were
worked by head beforehand. The line that could have gone either way was N4. I guessed
before working it that srs would have roots; it has none. That guess is in the test note's
section 6 and it was wrong.

## 5. Why none is found (added after the tests were worked)

The numbers of N3 and N4 fit closed forms, read off as fractions and then checked at
{E1['points']:,} random sets of stiffnesses (greatest relative misfit
{sci(E1['worst_relative']['srs'])} on srs, {sci(E1['worst_relative']['diamond'])} on
diamond):

- Diamond, any grips: $K = 2/9$, $C_{{44}} = r/(1 + 2r)$, $C' = r/3$.
- srs: $K = 1/6$, $1/C_{{44}} = 2 + 2/r + 1/(4(k_w + k_r))$,
  $1/C' = 1 + 3/r + 3/(2(3k_w + k_r))$.

From these (*mine*, by head). Diamond is the same in every direction only at r = 1, where
the ratio is 2/3. On srs, setting the two shear constants equal gives
$1 - 1/r = 3/(2(3k_w + k_r)) - 1/(4(k_w + k_r))$, whose right side lies between
$1/(4s)$ and $5/(4s)$ with $s = k_w + k_r$. So it needs r above 1 and s above 1/4: slide
stiffer than push, and a strong grip. The ratio is then
$K/G = 1/3 + 1/(3r) + 1/(24s)$, which on that set lies between 11/30 and 2/3 and never
reaches either. A wider scan with the computed constants (r up to 1000, grips up to
10,000, {E2['isotropic_points']:,} points) agrees: least {f4(E2['least'][0])}, greatest
{f4(E2['greatest'][0])}, least r {f4(E2['least_r'])}, least sum of grips
{f4(E2['least_grip_sum'])}.

In plain words: a regular net is the same in every direction only where its contacts
carry sliding at least as stiffly as pushing, and that makes it stiff in shear. On all
five, evenness in direction and softness in shear pull opposite ways. Poisson's ratio of
a direction-free regular net of these spheres is zero or below; the corpus needs 2/7.

One more thing the closed forms show. On srs a grip of only 1/32 of $k_n d^2$ already
gives half the shear stiffness of an unlimited grip (at r = 1, equal grips:
$C_{{44}} = 8\\kappa/(32\\kappa + 1)$). A weak grip does a great deal.

## 6. A lead, not a result: the ratio as an average over directions (added after the tests were worked)

If the medium is made of many grains turned every way, or is an uneven version of a net,
it is the same in every direction on average and its shear stiffness lies between two
standard bounds (Voigt above, Reuss below), with a standard self-consistent estimate
between them (the cubic equation of Hershey and Kröner, *from memory, not retrieved
today*; checked here to return the right figure when the net is direction-free and to lie
between the bounds at 500 random settings). Where each of these makes the bulk twice the
shear:

| Net | Knob | Voigt | Self-consistent | Reuss | $C_{{44}}/C'$ inside one grain there |
|---|---|---|---|---|---|
{e3rows}

- **The face-centred net never gets there** by any of the three, at any r (its greatest
  is {f4(fccR)}, by the Reuss bound at r = 0).
- **Body-centred, simple cubic and diamond** get there only with sliding four to ten
  times softer than pushing (r from {f3(rmin)} to {f3(rmax)}), which a pressed elastic
  contact gives only for a sphere material with Poisson's ratio above
  {f2(nus_need(rmax))}, past the limit of 1/2.
- **srs gets there with an ordinary contact** (r between 2/3 and 1) and a weak grip on
  turning, about {f3(glo)} to {f3(ghi)} of $k_n d^2$ with twist and roll equal. For a
  pressed elastic contact, twist and roll stiffness are of the order of $k_n a^2$ with
  $a$ the radius of the touching patch (*from memory, not retrieved today*), so this
  size of grip is a patch about a tenth of a diameter in radius.

Why this is a lead and not a result (*mine*):

1. The grip's size is set by the target. That is one knob fixed by one figure, the same
   position the corpus's own three models are in (Sources: stiffness ratios 2, 3.67 to
   6.62, and 9.77). It is not a derived lattice.
2. Nothing on the branch makes grains or an uneven net.
3. Inside one grain the two shear stiffnesses differ by a factor of 1.5 to 3.6 (about 2
   with the grips equal), so a sideways wave would travel 1.2 to 1.9 times faster one
   way than another. Grains would have to be far smaller than any wavelength observed.
4. It does single out srs among the five in one respect: it is the only one loose enough
   to be this soft in shear with an ordinary contact. That is a property of its three
   contacts to a sphere, and any net as loosely braced would share it.

## 7. Published work, looked up after the tests were worked

Retrieved 2026-12-23 through a reading tool that reports from a stored copy; the figures
were not checked by eye against the papers' own pages.

- Makse, Gland, Johnson and Schwartz, "Why Effective Medium Theory Fails in Granular
  Materials" (arXiv cond-mat/9911110). The standard effective-medium formulas for a
  random packing are $K \\propto C_n$ and $\\mu \\propto C_n + (3/2) C_t$ with the same
  factor of contacts and packing fraction in both, so their ratio is
  $(5/3)\\,C_n/(C_n + \\tfrac32 C_t)$: the same as N1, and the packing fraction cancels
  there too. With $C_t/C_n = 2(1-\\nu)/(2-\\nu)$ for a pressed elastic contact, as read:
  "EMT predicts K/μ = 0.71, if we take ν = 0.2 for the Poisson's ratio of glass", "The
  experiments give K/μ ≈ 1.1-1.3", "Our simulations give K/μ ≈ 1.05±0.1", and with the
  sliding force turned down "the shear modulus becomes negligibly small" while the bulk
  modulus does not change.
- van Hecke, "Jamming of soft particles: geometry, mechanics, scaling and isostaticity"
  (arXiv 0911.1384), as read: "the affine assumption gives the correct prediction for the
  bulk modulus, but fails for the shear modulus", and for spheres without friction
  "G ∼ ∆zK", with ∆z the number of contacts above the least that holds a packing rigid.

Reading (*mine*). Both agree with what the five nets show: the bulk stiffness is what the
average strain gives, and all the action is in the shear. In an uneven packing the
spheres do not follow the average strain in shear, the cap of 5/3 does not apply, and the
ratio runs from about 1 (rough spheres, many contacts) upward without limit as sliding
is freed or contacts are lost. It passes 2 somewhere on the way. Where, in packing
fraction and contact number, is a figure the published simulations may already hold; I
have not looked for it. Working it afresh would need many spheres relaxed into place,
which is a run and is not done here.

## 8. Against the corpus (observed physics first)

1. **The target is imported, by the corpus's own register.** The corpus states the ratio
   as what general relativity requires and lists it as imported from general relativity,
   neither forced by the crystal nor by the material law (Sources). No measurement gives
   the vacuum's Poisson's ratio. This note does not test whether general relativity
   requires it of a medium; that is an open paper step of its own.
2. **Each corpus model reaches 2 by setting one stiffness ratio** (Sources). So does the
   lead of section 6. None derives the figure, and none derives a lattice from it.
3. **Two corpus lines still give the old speed.** At bulk twice shear a push-pull wave
   travels $\\sqrt{{10/3}} \\approx 1.83$ times faster than a sideways one, as the corpus's
   claim register now says; the storage-taxonomy leaf still lists "√2" for it in its
   table, with its own later note flagging the step (Sources). Not edited here.
4. **A second, faster wave comes with the ratio.** Any elastic medium with bulk twice
   shear carries a push-pull wave at 1.83 times its sideways speed. Nothing observed
   travels faster than light. The corpus accepts this figure; I only note that the ratio
   brings it along.

## 9. Two things the wave speeds show

- On srs with no grip, the one travelling wave of the first derivation is reproduced here
  ($v^2$ = {f5(s0['v2_100'][0])} = 17/92; Sources), and it is *faster* than the static
  bulk constant gives ({f5(s0['K'])} = 1/6), because loose motions of the cell join the
  wave. A net with motions that cost nothing is not an ordinary elastic solid: its static
  constants and its wave speeds are different things.
- With any grip the two agree exactly (grip 0.01: $v^2$ = {f5(s1['v2_100'][0])} and
  {f5(s1['v2_100'][1])} against $C_{{11}}$ = {f5(s1['C11'])} and $C_{{44}}$ =
  {f5(s1['C44'])}). On diamond with no grip, neighbours turning opposite ways cost
  nothing and carry waves of their own ({d0['null_100']} branches from rest, against 3
  with a grip).

## 10. What this says for the aim, and what is asked of Grant

*Mine; his to rule.*

- One material figure cannot fix a lattice. It fixes one stiffness on whatever net is
  assumed. To derive a lattice from observed properties takes several at once: the same
  in every direction, this ratio, light's two sideways waves with no handedness, and so
  on. This step adds the first two to the list and shows they pull against each other
  on every regular net tried.
- What the ratio does say: the medium is softer in shear than any packing whose spheres
  move with the average strain. It must be loosely braced. That is against dense
  packings and for a net with few contacts, of which srs is one.

Asked of him:

1. Must the net itself be the same in every direction, or only the medium on average
   (many grains, or an uneven packing)? This note assumed the first.
2. May the medium be an uneven packing? Then the ratio picks how far above the loosest
   rigid packing it sits, and the figure has to come from published simulations or from
   a run.
3. Is 2 itself secure enough to build on, or should the claim that general relativity
   requires it be checked on paper first?

## 11. Limits

- Five nets, equal spheres, one four-stiffness contact, small strain. Unequal spheres,
  other nets and uneven packings are not worked.
- "Same in every direction" is tested on the elastic constants only.
- The searches of N4 are static root searches from random starts; the closed forms of
  section 5 then show why they find nothing, for all stiffnesses and not only in the
  ranges searched. The closed forms are read off numbers and checked, not derived by hand.
- The averages of section 6 are bounds and one estimate, not a worked many-grain medium.
- The published figures were read through a tool and not by eye.
- No figure was aimed at. The muon's ratio is not touched by this step.

## 12. Files

In `research/2026-12-23_spherical-voxel-working-scripts/bulk-to-shear/`: kg_tests.py with
kg_tests.json and run_log.txt (the tests fixed beforehand; it loads the contact rows of
the first derivation's script); kg_extra.py with kg_extra.json and extra_log.txt (sections
5 and 6, added afterwards); kg_mknote.py (writes this note from the stored output).

## Sources

{src}
"""
open(outp, "w", encoding="utf-8").write(body); print("written", outp, len(body.split("\n")), "lines")
