# Which packing gives the bulk twice the shear: not by packing fraction, and on none of the five nets while the same in every direction

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`.
Prereg-file: `research/2026-12-23_which-packing-gives-bulk-twice-shear-the-moduli-of-touching-spheres-on-five-nets_prereg.md`
Prereg-commit: `76f76199e826ef5ec5c87d09afbe02cad1ad1c78`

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

- Frozen (N1): "N1 the cap, by head: for the face-centred, body-centred and simple cubic nets with slide stiffness k_t = r k_n and any twist and roll stiffness, the bulk modulus over the Voigt average of the shear moduli is (10/3)/(2 + 3r) to 1e-9 for r = 0, 0.25, 0.5, 2/3, 1 and 2, which is the mean-field figure for any evenly spread packing whose spheres follow the average strain; the figure contains neither the packing fraction nor the number of contacts, is at most 5/3 (Poisson's ratio 1/4), and equals 2 only at r = -1/9"

**Holds.** 54 cases (three nets, six slide ratios, three settings of twist and
roll); greatest difference 2.2e-16.

- Frozen (N2): "N2 the three nets with one sphere to a cell, by head: in units of k_n d^2 over the volume to a sphere the constants are K = 2/3, C44 = (1 + r)/2, C' = (1 + 3r)/4 for the face-centred net; K = 4/9, C44 = (2/9)(2 + r), C' = (2/3) r for the body-centred; K = 1/3, C44 = r/2, C' = 1/2 for the simple cubic; to 1e-9 for the six values of r, and unchanged by twist and roll stiffness; so each is the same in every direction only at r = 1, where K/G = 2/3 and Poisson's ratio is 0"

**Holds.** 54 cases; greatest difference 6.7e-16; greatest departure
from the cubic form 2.2e-16.

- Frozen (N3): "N3 report, the two loose nets with no grip on turning: for the diamond net and the srs net with k_w = k_r = 0, the constants K, C44 and C' for the six values of r; expected for srs from the first derivation, and tested: both shear constants are zero to 1e-9 for every r"

**Holds for srs** (greatest shear constant 4.0e-15).
Diamond is not loose in shear once the contacts resist sliding (section 3.3).

- Frozen (N4): "N4 report, the two loose nets with grips on turning: every set of non-negative r, k_w and k_r found at which the net is the same in every direction (C44 = C' to 1e-9) and K = 2G, by a root search from 400 random starts with r between 0 and 2 and each grip between 0 and 10; the same with twist alone and with roll alone; for each of the six values of r the grips that do it, if any; and the least and greatest K/G each net reaches while the same in every direction, over the same ranges"

**None found**, on either net, in any of the searches (section 3.4).

- Frozen (N5): "N5 report, the table asked for: for the five nets, the contacts to a sphere, the packing fraction, the Poisson's ratio at which the net is the same in every direction, and whether bulk twice shear can be had there with non-negative stiffness; and, for a contact between pressed elastic spheres with k_t/k_n = 2(1 - nu)/(2 - nu), the Poisson's ratio of the sphere's own material that each r would need"

Given in section 3.5.

- Frozen (S1): "S1 verdict: if N1 and N2 hold the verdict opens NOT BY PACKING FRACTION, meaning that wherever the spheres follow the average strain the ratio does not depend on how densely they are packed and cannot reach 2 with any non-negative stiffness; it adds REACHED ON A LOOSE NET WITH GRIPS ON TURNING, naming the nets, if N4 finds non-negative stiffnesses on the diamond or the srs net at which the net is the same in every direction with K = 2G, and NOT REACHED ON ANY OF THE FIVE NETS if it finds none"

**Verdict: NOT BY PACKING FRACTION; NOT REACHED ON ANY OF THE FIVE NETS.**

## 3. Results

Unit for every constant: $k_n d^2$ over the volume to a sphere. $r = k_t/k_n$ is the slide
stiffness over the push stiffness. Twist and roll grips are in units of $k_n d^2$.
$C_{44}$ and $C'$ are the two shear constants of a cubic net; the net is the same in every
direction when they are equal.

### 3.1 The cap (N1)

For a packing whose spheres move with the average strain and whose contacts point evenly
in all directions, $K/G = (10/3)/(2 + 3r)$. Checked exactly on the three nets with one
sphere to a cell, as the direction average.

| Slide over push, r | Bulk over shear | Poisson's ratio |
|---|---|---|
| 0 | 1.6667 | 0.2500 |
| 1/4 | 1.2121 | 0.1765 |
| 1/2 | 0.9524 | 0.1111 |
| 2/3 | 0.8333 | 0.0714 |
| 1 | 0.6667 | 0.0000 |
| 2 | 0.4167 | -0.1667 |

The corpus's 2 would need $r = -1/9$: a contact that helps sliding along.

### 3.2 The three nets with one sphere to a cell (N2)

| Net | K | $C_{44}$ | $C'$ | Same in every direction at | Bulk over shear there | Poisson's ratio there |
|---|---|---|---|---|---|---|
| face-centred | 2/3 | (1 + r)/2 | (1 + 3r)/4 | r = 1 | 0.6667 | 0.0000 |
| body-centred | 4/9 | (2/9)(2 + r) | (2/3) r | r = 1 | 0.6667 | 0.0000 |
| simple cubic | 1/3 | r/2 | 1/2 | r = 1 | 0.6667 | 0.0000 |

Twist and roll grips change none of these: every sphere turns with its neighbours.

### 3.3 Diamond and srs with no grip on turning (N3)

| Net | r | K | $C_{44}$ | $C'$ | Motions in a cell that cost nothing, beyond the three shifts |
|---|---|---|---|---|---|
| diamond | 0 | 0.2222 | 0.0000 | 0.0000 | 6 |
| diamond | 1/4 | 0.2222 | 0.1667 | 0.0833 | 3 |
| diamond | 1/2 | 0.2222 | 0.2500 | 0.1667 | 3 |
| diamond | 2/3 | 0.2222 | 0.2857 | 0.2222 | 3 |
| diamond | 1 | 0.2222 | 0.3333 | 0.3333 | 3 |
| diamond | 2 | 0.2222 | 0.4000 | 0.6667 | 3 |
| srs | 0 | 0.1667 | 0.0000 | 0.0000 | 16 |
| srs | 1/4 | 0.1667 | 0.0000 | 0.0000 | 4 |
| srs | 1/2 | 0.1667 | 0.0000 | 0.0000 | 4 |
| srs | 2/3 | 0.1667 | 0.0000 | 0.0000 | 4 |
| srs | 1 | 0.1667 | 0.0000 | 0.0000 | 4 |
| srs | 2 | 0.1667 | 0.0000 | 0.0000 | 4 |

srs with no grip does not resist shear at all, at any slide stiffness: it behaves as a
liquid would, with a bulk stiffness and nothing else. Diamond resists shear as soon as its
contacts resist sliding.

### 3.4 Diamond and srs with grips on turning (N4)

| Net | Roots, three stiffnesses free | Twist alone | Roll alone | At the six fixed r | Points found where the net is the same in every direction | Bulk over shear at those points |
|---|---|---|---|---|---|---|
| diamond | 0 of 400 | 0 of 400 | 0 of 400 | 0 of 600 | 4,961 | 0.6667 to 0.6667 |
| srs | 0 of 400 | 0 of 400 | 0 of 400 | 0 of 600 | 545 | 0.5167 to 0.6542 |

A root is a set of stiffnesses, all zero or more, with the net the same in every direction
and the bulk twice the shear. Ranges searched: r from 0 to 2, each grip from 0 to 10. The
last two columns come from a grid of 1,681 pairs of r and
twist, solving for the roll grip. On diamond the grips change nothing and the only such
point is r = 1.

### 3.5 The table asked for (N5)

| Net | Contacts to a sphere | Packing fraction | K | Same in every direction at | Bulk over shear there | Poisson's ratio there | Bulk twice shear there? |
|---|---|---|---|---|---|---|---|
| face-centred | 12 | 0.7405 | 0.6667 | r = 1 | 2/3 | 0 | no |
| body-centred | 8 | 0.6802 | 0.4444 | r = 1 | 2/3 | 0 | no |
| simple cubic | 6 | 0.5236 | 0.3333 | r = 1 | 2/3 | 0 | no |
| diamond | 4 | 0.3401 | 0.2222 | r = 1, any grips | 2/3 | 0 | no |
| srs | 3 | 0.1851 | 0.1667 | r above 1 with grips adding to more than 1/4 | 0.517 to 0.654 in the ranges searched; between 11/30 and 2/3 always | -0.088 to -0.006; below 0 always | no |

The bulk constant is the number of contacts over 18 on all five: it is what the average
strain gives, with nothing relaxed. Every difference between the nets is in the shear.

What a pressed contact between elastic spheres would need (*published*, section 7:
$k_t/k_n = 2(1-\nu_s)/(2-\nu_s)$ with $\nu_s$ the Poisson's ratio of the sphere's own
material, so r lies between 2/3 and 1 for ordinary materials):

| r | Poisson's ratio the sphere's material would need |
|---|---|
| 0 | 1.000 (outside -1 to 1/2) |
| 1/4 | 0.857 (outside -1 to 1/2) |
| 1/2 | 0.667 (outside -1 to 1/2) |
| 2/3 | 0.500 |
| 1 | 0.000 |
| 2 | none |

## 4. Verdict

By the rule fixed beforehand: **NOT BY PACKING FRACTION; NOT REACHED ON ANY OF THE FIVE NETS.**

Three of the lines (N1, N2 and the srs half of N3) were expected and two of those were
worked by head beforehand. The line that could have gone either way was N4. I guessed
before working it that srs would have roots; it has none. That guess is in the test note's
section 6 and it was wrong.

## 5. Why none is found (added after the tests were worked)

The numbers of N3 and N4 fit closed forms, read off as fractions and then checked at
2,000 random sets of stiffnesses (greatest relative misfit
9.9e-10 on srs, 6.0e-13 on
diamond):

- Diamond, any grips: $K = 2/9$, $C_{44} = r/(1 + 2r)$, $C' = r/3$.
- srs: $K = 1/6$, $1/C_{44} = 2 + 2/r + 1/(4(k_w + k_r))$,
  $1/C' = 1 + 3/r + 3/(2(3k_w + k_r))$.

From these (*mine*, by head). Diamond is the same in every direction only at r = 1, where
the ratio is 2/3. On srs, setting the two shear constants equal gives
$1 - 1/r = 3/(2(3k_w + k_r)) - 1/(4(k_w + k_r))$, whose right side lies between
$1/(4s)$ and $5/(4s)$ with $s = k_w + k_r$. So it needs r above 1 and s above 1/4: slide
stiffer than push, and a strong grip. The ratio is then
$K/G = 1/3 + 1/(3r) + 1/(24s)$, which on that set lies between 11/30 and 2/3 and never
reaches either. A wider scan with the computed constants (r up to 1000, grips up to
10,000, 1,452 points) agrees: least 0.3670, greatest
0.6666, least r 1.0002, least sum of grips
0.2520.

In plain words: a regular net is the same in every direction only where its contacts
carry sliding at least as stiffly as pushing, and that makes it stiff in shear. On all
five, evenness in direction and softness in shear pull opposite ways. Poisson's ratio of
a direction-free regular net of these spheres is zero or below; the corpus needs 2/7.

One more thing the closed forms show. On srs a grip of only 1/32 of $k_n d^2$ already
gives half the shear stiffness of an unlimited grip (at r = 1, equal grips:
$C_{44} = 8\kappa/(32\kappa + 1)$). A weak grip does a great deal.

## 6. A lead, not a result: the ratio as an average over directions (added after the tests were worked)

If the medium is made of many grains turned every way, or is an uneven version of a net,
it is the same in every direction on average and its shear stiffness lies between two
standard bounds (Voigt above, Reuss below), with a standard self-consistent estimate
between them (the cubic equation of Hershey and Kröner, *from memory, not retrieved
today*; checked here to return the right figure when the net is direction-free and to lie
between the bounds at 500 random settings). Where each of these makes the bulk twice the
shear:

| Net | Knob | Voigt | Self-consistent | Reuss | $C_{44}/C'$ inside one grain there |
|---|---|---|---|---|---|
| face-centred | slide ratio r | never | never | never |  |
| body-centred | slide ratio r | never | 0.0966 | 0.1838 | 3.96 to 7.24 |
| simple cubic | slide ratio r | never | 0.1624 | 0.2308 | 0.16 to 0.23 |
| diamond | slide ratio r | 0.1971 | 0.2123 | 0.2308 | 2.05 to 2.15 |
| srs, r = 2/3 | twist and roll grips equal | 0.0272 | 0.0298 | 0.0331 | 1.92 to 2.01 |
| srs, r = 1 | twist and roll grips equal | 0.0230 | 0.0253 | 0.0281 | 2.05 to 2.15 |
| srs, r = 2/3 | twist grip alone | 0.0474 | 0.0493 | 0.0515 | 1.54 to 1.56 |
| srs, r = 1 | twist grip alone | 0.0404 | 0.0419 | 0.0437 | 1.59 to 1.61 |
| srs, r = 2/3 | roll grip alone | 0.0674 | 0.0858 | 0.1103 | 2.63 to 3.19 |
| srs, r = 1 | roll grip alone | 0.0554 | 0.0711 | 0.0937 | 3.00 to 3.65 |

- **The face-centred net never gets there** by any of the three, at any r (its greatest
  is 1.8667, by the Reuss bound at r = 0).
- **Body-centred, simple cubic and diamond** get there only with sliding four to ten
  times softer than pushing (r from 0.097 to 0.231), which a pressed elastic
  contact gives only for a sphere material with Poisson's ratio above
  0.87, past the limit of 1/2.
- **srs gets there with an ordinary contact** (r between 2/3 and 1) and a weak grip on
  turning, about 0.023 to 0.033 of $k_n d^2$ with twist and roll equal. For a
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
  random packing are $K \propto C_n$ and $\mu \propto C_n + (3/2) C_t$ with the same
  factor of contacts and packing fraction in both, so their ratio is
  $(5/3)\,C_n/(C_n + \tfrac32 C_t)$: the same as N1, and the packing fraction cancels
  there too. With $C_t/C_n = 2(1-\nu)/(2-\nu)$ for a pressed elastic contact, as read:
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
   travels $\sqrt{10/3} \approx 1.83$ times faster than a sideways one, as the corpus's
   claim register now says; the storage-taxonomy leaf still lists "√2" for it in its
   table, with its own later note flagging the step (Sources). Not edited here.
4. **A second, faster wave comes with the ratio.** Any elastic medium with bulk twice
   shear carries a push-pull wave at 1.83 times its sideways speed. Nothing observed
   travels faster than light. The corpus accepts this figure; I only note that the ratio
   brings it along.

## 9. Two things the wave speeds show

- On srs with no grip, the one travelling wave of the first derivation is reproduced here
  ($v^2$ = 0.18478 = 17/92; Sources), and it is *faster* than the static
  bulk constant gives (0.16667 = 1/6), because loose motions of the cell join the
  wave. A net with motions that cost nothing is not an ordinary elastic solid: its static
  constants and its wave speeds are different things.
- With any grip the two agree exactly (grip 0.01: $v^2$ = 0.19880 and
  0.06061 against $C_{11}$ = 0.19880 and $C_{44}$ =
  0.06061). On diamond with no grip, neighbours turning opposite ways cost
  nothing and carry waves of their own (6 branches from rest, against 3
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

- `manuscript/ave-kb/common/q-g47-substrate-scale-cosserat-closure.md`:28: "This is the **trace-reversal identity** required by General Relativity for transverse-traceless gravitational-wave propagation."
- `manuscript/ave-kb/common/form-deriving-value-importing.md`:87: "| **K = 2G** (ν_vac = 2/7) | **GR-IMPORTED** (echo for the value) |"
- `research/2026-06-15_k2g-constitutive-provenance_result.md`:6: "**Outcome:** **A** (predicted) — K=2G is NOT constitutively forced. **GR-imported — end of line.**"
- same file :72: "- **Cosserat micropolar** (Axiom 1, substrate-native): K₀=4k_a+8k_s, G₀=8k_s ⟹ K=2G ⟺ **ρ=2**."
- same file :73: "- **Keating central-force** (Phase-1, validated vs carbon diamond C₄₄ to −0.36%): K=2G ⟺ **ρ*∈{3.67,5.30,6.62}**."
- `manuscript/ave-kb/common/axiom-register.md`:192: "**K=0 at $\rho=2$ and K=2G at $\rho\approx9.7734$**"
- `manuscript/ave-kb/vol1/claim-quality.md`:447: "The canonical LONGITUDINAL P-WAVE speed is c_L = √((K+4G/3)/ρ) = √(10/3) c ≈ 1.83c at K=2G"
- `manuscript/ave-kb/common/dual-reactance-storage-taxonomy.md`:51: "bulk/shear modulus ratio at the EMT trace-reversal operating point → √2 longitudinal/photon speed ratio"
- same file :304: "K/G=2 as static import survives, but the '→ √2 longitudinal speed' derivation step mints a bulk propagation speed from it"
- `research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`:97: "$v_L^2 = \tfrac{17}{92}\,k_n d^2/m$ for every $k_t > 0$ and the same in all directions. With a"
