# Whole turns and h on the one-number-per-contact medium: the quantum rule on the angle, and which count can be the electron's charge — RESULT: WHOLE AND TIED; CELL COUNT RULED OUT, SPHERE COUNT ADMITTED; NOT YET THE ELECTRON'S CHARGE

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Algebra, sums over wave vectors of
closed-form expressions, and one eigenvalue problem on a block of 768 contacts. No engine
code, no time-stepped simulation, no relaxation by repeated steps, no KB or manuscript edit,
no claim minted, no matrix row, no status changed.

Prereg-file: research/2026-12-22_contact-pattern-medium-whole-turns-and-h_prereg.md
Prereg-commit: 306896f25358fc37dce7ce1005449c06c62270e6

**What this is.** The result of the step that brings item 10 of the program forward, on the
medium of `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md` and
after `research/2026-12-21_contact-pattern-medium-lock-and-mass_result.md`. The claim, the
one new assumption, the method and the pass tests were committed before anything was
computed (commit `306896f`). Nothing in the frozen part was changed afterwards. Read-outs
that the frozen part did not list are marked "extra".

**Grant's choice.** *Grant* (2026-12-22): "Whole turns and h, brought forward", on the choice
put to him after the lock result.

**What this is not.** It is not a derivation of $\hbar$. The quantum rule (assumption Q) is
put in, with $\hbar$ as an input. Item 10 in its own terms, why only whole turns detach,
stays open.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch. Everything computed here is mine and has not been checked by anyone else.

---

## 0. One screen

1. **WHOLE AND TIED.** With the quantum rule on the contact number, the count on a sphere is
   a whole multiple of $\hbar$ and is kept, with no added law. The two counts are tied: one
   unit of each, multiplied together, is one full turn times $\hbar$, which is $h$. Their
   strengths multiply to one quarter. That is Dirac's relation between a unit of electric
   and a unit of magnetic charge, and here it comes out of the medium.
2. **The count in the cells is RULED OUT as the electron's charge.** At a strength of 1/137
   each ring sum swings through 3.1 turns at rest, so "whole turns" mean nothing. Worked
   from the other end, the lightest thing the medium can then carry has a rest energy of
   $380\,\hbar c/d$: 12.5 TeV even at the loosest grain this branch allows. There is no free
   light. The two previous results took the cell count as the charge. That reading stands
   only without the quantum rule.
3. **The count on the spheres is ADMITTED.** At 1/137 a ring sum swings through 0.046 of a
   turn at rest, whole turns stay out of play (about one chance in $10^{27}$ per ring), and
   light is free. The lock of the previous result is then a magnetic unit of 68.5 charges,
   at $29.8\,\hbar c/d$ (about $10^{13}$ GeV at the grain bound), and under the quantum rule
   it is no longer stuck in its cell.
4. **NOT YET THE ELECTRON'S CHARGE.** Three things are missing.
   - **It cannot move.** The count is kept at every sphere separately, so a unit on one
     sphere stays on that sphere for ever.
   - **It is too heavy.** One unit adds $0.869\,\alpha\hbar c/d$, the same number as before,
     because the net of cells is the mirror image of the net of spheres.
   - **Its sign under time reversal** is that of an electric charge only if the contact
     number itself reverses when time is reversed. The previous results assumed that it
     does not. This is now a sharp condition on what the number is.
5. **Alpha** (extra). With the sphere count as the charge, $\alpha = \hbar/4\pi\sqrt{\kappa\rho}$:
   the quantum of action over the medium's own unit of action. That is a place for $\alpha$
   to come from, not a derivation: nothing here fixes $\sqrt{\kappa\rho}$.
6. **$h$ is put in.** The six acceptance facts recorded for item 10 all follow for free
   light once the rule is granted (§8). They are bought with the assumption, not explained.
7. **Every frozen expectation was right** (§9).

The next step is *Grant's* to choose.

## 1. The frozen tests and how each came out

- Frozen (H1): "H1 whole: under Q the count on every sphere takes only whole multiples of hbar, and is kept in time, with no added law" **Holds.** Each partner is a whole multiple of $\hbar$ because the number is an angle; the count is kept because it is what shifts the sphere's zero mark, to which the energy is blind (§2).
- Frozen (H2): "H2 tie: the strengths of the two units, each read from its own Coulomb energy, multiply to one quarter within 2 per cent, whatever kappa, rho and d are" **Holds.** 0.2470 to 0.2504 along the frozen directions, exactly one quarter at long distance (§3).
- Frozen (H3): "H3 light with the cell unit as the charge: with the cell unit's strength set to 1/137.036, the root-mean-square zero-point swing of a ring sum is below one tenth of a turn" **Fails.** The swing is 3.13 turns (§4).
- Frozen (H4): "H4 light with the sphere unit as the charge: with the sphere unit's strength set to 1/137.036, the root-mean-square zero-point swing of a ring sum is below one tenth of a turn" **Holds.** The swing is 0.0457 of a turn (§4).
- Frozen (H5): "H5 moves: a unit of an admitted count can pass from the place where it sits to a neighbouring place under the medium's own rule of motion" **Fails** for the admitted count: the sphere count is kept at every sphere separately (§5).
- Frozen (H6): "H6 mass: the energy that one unit of an admitted count adds to the medium equals the electron's rest energy for a contact length d below the bound that light sets on this medium, about 5e-28 m" **Fails** for the admitted count: $0.869\,\alpha\hbar c/d$, the electron's only at $d = 2.448$ fm, $4.9\times10^{12}$ times the bound (§6).

Overall:

- Frozen (Whole): "WHOLE AND TIED if H1 and H2 hold; otherwise NOT SHOWN" **WHOLE AND TIED.**
- Frozen (Which): "a count is ADMITTED as the electron's charge if light survives with it (H3 for the cell count, H4 for the sphere count) and RULED OUT if not" **Cell count RULED OUT. Sphere count ADMITTED.**
- Frozen (Charge): "ELECTRON'S CHARGE FOUND if an admitted count also passes H5 and H6; otherwise NOT YET, with what is missing" **NOT YET.** Missing: motion (H5), an allowed mass (H6), and the sign under time reversal, which needs the contact number to reverse with time (§7).

## 2. Whole (H1)

*Standard:* for an angle, with states that are unchanged when the angle gains a whole turn,
the partner takes only the values $\hbar n$ with $n$ a whole number. Here that holds for the
partner $p = \rho\dot a$ on every contact.

The count on a sphere is the sum of $p$ over its three contacts, outward. So it is a whole
multiple of $\hbar$.

It is kept because that sum is exactly the thing that shifts the sphere's zero mark: it
moves the three contact numbers of that sphere together and nothing else. The ring sums do
not change under that shift, and the energy of motion does not either. By M2 the energy is
blind to it, so the count at each sphere commutes with the energy. It is kept at every
sphere separately, not only in total. That last point decides §5.

Nothing was added beyond Q. **H1 holds.**

**The strong reading of M2** (reported). If the zero marks have no meaning at all, then every
state must be unchanged by every shift, every sphere's count is zero, and there is nothing
for reading R to count. The medium then has light and the cell units and no other charge.
The tests here use the weak reading: the energy is blind to the marks, and a sphere may
carry a count.

## 3. The tie (H2)

Two cell units a distance $R$ apart: energy $(2\pi)^2\kappa\,G(R)$, each unit being one full
turn. Two sphere units, each $\hbar$: energy $\hbar^2 G_s(R)/\rho$. On both nets
$R\,G \to \sqrt2\,d/\pi$ at long distance. With $c^2 = 32\,\kappa d^2/\rho$ the two strengths
are

$$\alpha_{\text{cell}} = \frac{4\sqrt2\,\pi\,\kappa d}{\hbar c} = \frac{\pi\sqrt{\kappa\rho}}{\hbar} = \frac{\pi}{g^2},\qquad \alpha_{\text{sphere}} = \frac{\sqrt2\,\hbar\,d}{\pi\rho\,c} = \frac{\hbar}{4\pi\sqrt{\kappa\rho}} = \frac{g^2}{4\pi},$$

$$\alpha_{\text{cell}}\;\alpha_{\text{sphere}} = \frac{8\,\kappa d^2}{\rho\,c^2} = \frac14 .$$

The constants $\kappa$, $\rho$ and $d$ drop out. What is left, 8 over 32, is the two Coulomb
numbers of the net against the number in its speed of light.

| read-out | value |
|---|---|
| $R\,G\,\pi/\sqrt2$ on the net of spheres, three frozen directions, $R$ from 8 to 16 $d$ | 0.9927 to 0.9964 |
| the same on the net of cells (extra) | 0.9953 to 1.0054 |
| product of the two strengths from those | 0.2470 to 0.2504 |
| bounds on the product from every pair of places between 8 and 16 $d$ (5,288 on the net of spheres, 5,286 on the net of cells; extra) | 0.2457 to 0.2541 |
| at long distance | 0.25 exactly |

**H2 holds**: within 1.2 per cent along the frozen directions, within 1.7 per cent at the
worst pair of places, and exactly at long distance.

*Standard, from memory:* $\alpha_e\alpha_g = \tfrac14$ is Dirac's condition for the smallest
electric and magnetic units. In everyday units it reads: electric unit times magnetic unit
equals $h$. Here the electric unit is $\hbar$ of count and the magnetic unit is one full turn,
$2\pi$, and $2\pi\hbar = h$.

*Grant* (2026-12-21), on what could set a least amount: "I e one full turn of the gear". In
this medium that is where the full turn enters: one count is whole because the number is an
angle with one turn as its period, and the other because of the first.

## 4. Light (H3, H4)

### 4.1 The swing of a ring sum at rest

Where whole turns are out of play the medium is a set of independent waves (previous
result). Under Q each wave of frequency $\omega$ has a zero-point motion. Adding them up for
one ring, with all rings alike:

$$\sigma^2 = \bigl\langle(\text{ring sum})^2\bigr\rangle = \frac{\hbar}{2\sqrt{\kappa\rho}}\cdot\frac16\Bigl\langle\sum_{\text{two waves}}\sqrt{\lambda}\Bigr\rangle = \frac{g^2}{2}\,S ,\qquad \lambda = \frac{\rho\,\omega^2}{\kappa}.$$

| read-out | value |
|---|---|
| $S$ on $48^3$ and $96^3$ wave vectors | 1.798535, 1.798535 |
| $S$ on two other grids that avoid the zero wave vector (extra) | 1.798535, 1.798535 |
| $S$ on the corpus's $4^3$ block | 1.7964 |
| closed form of $\lambda$ against the matrices, 200 random wave vectors | agree to $4\times10^{-14}$ |

So $\sigma = 0.948\,g$ radians.

### 4.2 The two cases

| | cell unit as the charge | sphere unit as the charge |
|---|---|---|
| $g^2$ | $\pi/\alpha = 430.5$ | $4\pi\alpha = 0.0917$ |
| swing of a ring sum at rest | 19.7 rad = **3.13 turns** | 0.287 rad = **0.0457 turn** |
| frozen limit | 0.1 turn | 0.1 turn |
| chance of a ring beyond half a turn | 0.87 | $7\times10^{-28}$ |
| outcome | **H3 fails** | **H4 holds** |

For scale: the frozen limit of one tenth of a turn is reached at $g^2 = 0.44$, a strength of
0.035. The change-over found in the literature for cubic grids, put into the same measure by
equal sharing (mine), sits at 0.14 of a turn, which on this net would be a strength near
0.07. So 1/137 is about a factor of five inside the frozen limit and about nine inside that
estimate. The srs net's own change-over is not known to me.

### 4.3 The failing case from the other end (reported)

With $g^2 = 430$ the wave picture cannot be used at all, so take the energy of motion
$\sum p^2/2\rho$ first. Its states are whole numbers $n$ on the contacts, with energy
$(\hbar^2/2\rho)\sum n^2$. With no count on any sphere the numbers must close on themselves.
The least such state is one unit round the shortest closed path of contacts, which is a
ten-ring (shortest closed path on the block: 10). Its energy is

$$E_{\min} = 10\cdot\frac{\hbar^2}{2\rho} = \frac{5\hbar^2}{\rho} = \frac{5\,g^2}{4\sqrt2}\,\frac{\hbar c}{d} = 380.5\,\frac{\hbar c}{d}.$$

The ring energy is then a small addition. As a series it is
$\kappa\,[\pi^2/6 + 2\sum_j(-1)^j\cos(j\,r)/j^2]$, and its leading term, of size $2\kappa$, is
what puts a unit round a ring or takes it off. Against $E_{\min}$ that is
$2\kappa\rho/5\hbar^2 = 2/5g^4 = 2\times10^{-6}$. So the limit applies with a great deal to
spare, and every excitation has a rest energy of about $E_{\min}$. That is 311 times the top
of the classical wave band.

| contact length $d$ | rest energy of the lightest excitation |
|---|---|
| $5\times10^{-28}$ m (bound from light) | $1.5\times10^{14}$ GeV |
| $6\times10^{-18}$ m (weaker bound from fast electrons) | 12.5 TeV |
| 2.45 fm (where the lock had the electron's mass) | 31 GeV |

*Measured, from memory, not retrieved today:* light has no rest energy, to bounds near
$10^{-18}$ eV. **The cell count is ruled out as the electron's charge.**

### 4.4 What this does to the two previous results

Their classical findings stand: two waves, one speed, whole turns in the cells, Coulomb's
law, the lock and its step. What does not survive the quantum rule is the bookkeeping that
set the cell unit equal to the unit of charge ($\kappa = \alpha\hbar c/4\sqrt2\,\pi d$ and what
followed from it). With the sphere unit as the charge it becomes

$$\kappa = \frac{\hbar c}{16\sqrt2\,\pi\,\alpha\,d},\qquad \rho = \frac{\sqrt2\,\hbar\,d}{\pi\,\alpha\,c},\qquad \sqrt{\kappa\rho} = \frac{\hbar}{4\pi\alpha} = 10.9\,\hbar .$$

The lock of the previous result keeps its energy $15.44\,\kappa$, which is now
$29.8\,\hbar c/d$, and it is a unit of the other kind: 68.5 electron charges of magnetic
charge (*Standard, from memory:* the Dirac value $e/2\alpha$).

## 5. Motion (H5)

**The sphere count cannot move.** By §2 it is kept at every sphere separately. A unit on a
sphere is on that sphere for all time. This is exact, and it does not depend on the size of
$g^2$. **H5 fails** for the admitted count.

**The cell unit can** (reported). The lock result found it stuck behind a step of
$\pi^2\kappa/6$. Under Q the two resting states on either side of the step are spread-out
wave functions of the contact numbers, and they overlap. The overlap is
$\exp(-\pi^2T/g^2)$ with

$$T = \frac16\Bigl\langle\sum_{\text{two waves}}\lambda^{-1/2}\Bigr\rangle = 0.06533 .$$

($T$: 0.065309 and 0.065328 on the two grids, 0.065335 extrapolated, 0.065334 on a grid
that avoids the zero wave vector; 0.0630 on the small block, which lacks the long waves.) At
$g^2 = 0.0917$ the exponent is 7.03 and the overlap is $9\times10^{-4}$. So with the sphere
unit as the charge, a cell unit is no longer held in its cell: it can pass, slowly. The rate
itself and the unit's inertia were not worked out.

## 6. Mass (H6)

A sphere unit at rest adds the energy of its field, $(\hbar^2/2\rho)\,G_s(0)$. The net of
spheres and the net of cells have the same $G(0) = 0.782198$, so

$$E = \frac{G(0)\,g^2}{8\sqrt2}\,\frac{\hbar c}{d} = \frac{\pi\,G(0)}{2\sqrt2}\,\frac{\alpha\hbar c}{d} = 0.8688\,\frac{\alpha\hbar c}{d}.$$

It is the lock result's number again. It equals the electron's rest energy at
$d = 2.448$ fm, which is $4.9\times10^{12}$ times the bound that light sets. **H6 fails.**
In this medium a sphere has no energy of its own; all of that is the field.

## 7. Time reversal (reported)

The energy is the same whichever sign the contact number takes when time is reversed. The
two counts are not.

| if the contact number | ring sum | partner $p$ | cell count behaves as | sphere count behaves as |
|---|---|---|---|---|
| keeps its sign | keeps | reverses | electric charge | magnetic charge |
| reverses | reverses | keeps | magnetic charge | electric charge |

The previous results took the first row, with the number as a pattern. With the quantum
rule the cell count cannot be the electron's charge (§4), so the first row would leave this
medium with no electric charge at all. The second row is needed.

So the number at a contact must meet two conditions at once: it is an angle (P), and it
reverses when time is reversed. Sorting the familiar kinds of quantity by those two
(*Standard*; the sorting is mine):

| kind of quantity | an angle? | reverses with time? |
|---|---|---|
| how far something has been turned | yes | no |
| a rate of turning, a velocity, a current, a circulation | no | yes |
| how far one oscillation lags behind another | yes | yes |
| the phase of a quantum wave | yes | yes |

(An oscillation $\cos(\omega t - \varphi)$ run backwards in time is
$\cos(\omega t + \varphi)$: a lag becomes a lead.) With a lag, M2 would read: no sphere has
a preferred zero of timing. This table is a sorting, not a proposal of what the number is.
That is debt 3 of the earlier result ("What the number is"), and it is *Grant's* to rule on.

*Standard, from memory:* in the theory of light the quantity in this place is the vector
potential, summed along the contact. It reverses with time, and Maxwell's own name for it
was the electromagnetic momentum.

## 8. Alpha, $h$, and the acceptance facts (extra)

**Alpha.** With the sphere count as the charge,

$$\alpha = \frac{g^2}{4\pi} = \frac{\hbar}{4\pi\sqrt{\kappa\rho}} .$$

$\sqrt{\kappa\rho}$ has the units of action. It is the medium's own unit of action: the
square root of its stiffness times its inertia, per contact. So $\alpha$ is the quantum of
action measured against the medium's, and it is small because the medium is stiff and heavy
on that scale ($\sqrt{\kappa\rho} = 10.9\,\hbar$). This answers item 7 of the program for
this medium in the same way as before
(`research/2026-12-21_two-layer-reading-and-alpha-as-layer-ratio_note.md`): it is a
relabelling until something fixes $\sqrt{\kappa\rho}$ without using $\alpha$. It does say
which two things would have to be derived.

**$h$.** Put in. What the medium adds is the tie of §3: because one count is an angle, the
other comes in units of $\hbar$, and the two units multiply to $h$.

**The acceptance facts of item 10**
(`research/2026-12-21_boundary-backreaction-and-whole-turns_note.md`, §4), for the admitted
case where light is free:

| | Fact | Under Q |
|---|---|---|
| W1 | the same unit $h$ from radio waves to gamma rays | follows: every wave is an oscillator with levels $\hbar\omega$ apart |
| W2 | the black-body law, no cap on the count in a mode | follows; the only cap is a ring sum nearing half a turn, which in this bookkeeping is a magnetic flux of $h/2e$ through one ring: more than $10^{18}$ tesla at any contact length below $6\times10^{-18}$ m |
| W3 | angular momentum $\hbar$ per unit | follows at long wavelength, where the two equal waves combine into two circular ones; not checked on the net itself |
| W4 | whole units through the near field too | follows |
| W5 | square-root fluctuation of the count in a steady beam | follows |
| W6 | one unit never counted twice, one unit interfering with itself | follows, because Q includes the standard rule for what a measurement finds |

All six are consequences of the standard rule and were put in with it. None is explained by
the medium. The earlier note found no known hardware that passes W6; that stands.

## 9. The frozen expectations

| | Expectation | Outcome |
|---|---|---|
| X1 | H1 holds | right |
| X2 | H2 holds exactly; the units multiply to $h$ | right |
| X3 | H3 fails; $S$ near 1.8, swing about 3 turns; lowest excitation $5\hbar^2/\rho$, about $380\,\hbar c/d$ | right: 1.7985, 3.13 turns, 380.5 |
| X4 | H4 holds; swing about 0.045 turn | right: 0.0457 |
| X5 | H5 fails for the sphere count; the cell unit passes with an exponent near 7 | right: 7.03 |
| X6 | H6 fails; $0.869\,\alpha\hbar c/d$ again | right |
| X7 | whole and tied; cell count ruled out, sphere count admitted; not yet the electron's charge | right |

## 10. Where this leaves the medium

**What it now has.** Two waves of light at one speed with no handedness. Two kinds of whole
count, tied by Dirac's relation. With the quantum rule and the sphere count as the charge:
free light at $\alpha = 1/137$, Coulomb's law, and the facts W1 to W6.

**What it lacks, for an electron.** A charge that can move. A mass that is not the whole
energy of a point charge's field. Spin. A heavier copy. A bend in strong fields: the
previous result's finding stands, and under Q whole turns add only what the chance of a
ring near half a turn allows, about $10^{-27}$.

**What has to be true** (no mechanism named).

1. *For the charge to move.* The energy cannot stay blind to each sphere's zero mark for all
   time and still let a count pass from sphere to sphere. Something that belongs to the
   sphere must be able to hand its count to a neighbour. It must do so without giving the
   contact numbers a zero of their own, or light gains a rest frequency (earlier result,
   §3.6).
2. *For the mass.* All but one part in $5\times10^{12}$ of $0.869\,\alpha\hbar c/d$ must be
   cancelled or absent.
3. *For the sign.* The contact number must reverse with time (§7).

*Standard, from memory.* In lattice electrodynamics, point 1 is met by a separate field that
lives on the nodes and whose phase is the node's zero mark, and point 2 by taking the
measured mass as given.

**My reading** (a suggestion, not a ruling). Step by step this medium has become the standard
theory's field of light, set on the srs net. It gives what that field gives. It has not
given anything that the standard theory itself puts in by hand: $\hbar$, $\alpha$, the
electron, its mass. The one place left for the electron in this picture is on the spheres,
which is where *Grant's* ruling of 2026-12-21 put it: a "Pattern, which can only exists on
surfaces of voxels". On this branch the only variable that has ever lived on a sphere is its
rigid turn, from derivations 1 to 4. A caution from §7 applies to it: how far a sphere has
turned does not reverse with time, so the whole number that goes with it is an angular
momentum, which does reverse, and has the character of a magnetic quantity, as the table in
§1 of `research/2026-12-21_spoken-discussion-after-the-turning-lock-run_note.md` has it.

Debts carried forward, all *Grant's* to rule on: M2, and which of its two readings; P; Q;
what the number is, now with the condition of §7; what, if anything, lives on a sphere.

## 11. Checks, and departures from the frozen method

- **Two nets, one code.** The net of spheres and the net of cells were summed by the same
  routine. Both give $G(0) = 0.782198$ after extrapolation, as the two earlier results did
  by other routes.
- **H2 beyond the frozen directions.** The frozen method read the net of spheres along
  three directions. All pairs between 8 and 16 $d$ on both nets were added as an extra; the
  bounds quoted pair the lowest with the lowest and the highest with the highest.
- **The flux in W2.** One full turn of a ring sum is taken as a flux of $h/e$ (the unit that
  goes with a charge $e$), and a ring of ten contacts cannot span more than $7.96\,d^2$, the
  area of a circle of that length.
- **$T$.** The sum leaves out the zero wave vector, where the term is infinite but carries
  no weight; the two grids were extrapolated in the inverse square of the grid size and
  checked against grids that never touch that point.
- **The block.** $S$ on the $4^3$ block is within 0.12 per cent of the grid value; $T$ is 3.6
  per cent low, because so small a block has no long waves.
- **No frozen test was changed.** No frozen expectation was wrong.
- No engine code was run and nothing was stepped in time.

## 12. Sources

On this branch: the frozen note; the two previous results on this medium and their frozen
notes; the note that set the acceptance facts for item 10; the two-layer note; the
discussion record.

*Retrieved 2026-12-22, for the lock result, and used again here:* J. Jersák, T. Neuhaus and
H. Pfeiffer, arXiv:hep-lat/9909084 (the change-over at $1/g^2 = 0.643$ on cubic grids);
A. H. Guth, Phys. Rev. D 21, 2291 (1980); T. A. DeGrand and D. Toussaint, Phys. Rev. D 22,
2478 (1980).

*From memory, not retrieved today:* the quantum rule for an angle; Dirac's condition and the
value $e/2\alpha$; the bound on the rest energy of light; the neutrality of matter to one
part in $10^{21}$; $\alpha = 1/137.036$; $\hbar c = 1.97327\times10^{-16}$ GeV m;
$\alpha\hbar c = 1.43996$ MeV fm; $m_ec^2 = 0.51100$ MeV; that no magnetic charge has been
observed.

Scripts and outputs: appendix below; copies are kept with the project's working files.

---

## Appendix: script and output

Run with the corpus's source folder unchanged. Python 3.13, numpy 2.5. The script uses the
loader and the repeating-cell builder printed in the appendix of the first result on this
medium (corpus_loader.py, cp_bloch.py), and the oriented list of cells and rings from the
script of the lock result (lk_field.py).

### Script: wh_sums.py

```python
"""Whole turns and h on the one-number-per-contact medium: the sums behind H2 to H6.
Units d = kappa = rho = 1 for the sums; g^2 = hbar / sqrt(kappa rho) is put in at the end.
Static sums over wave vectors and one eigenvalue problem on the corpus's 4-cube block. No time step."""
import sys, json, math, collections
import numpy as np
from cp_bloch import Cell, PRIM, PINV
from lk_field import ENT as CELL_ENT, cell_ctr, C          # cells x rings, cells oriented alike
B = 2 * np.pi * PINV.T
ALPHA = 1 / 137.035999
out = {}

# ---------- the two nets as node x link lists: (node, link, shift, sign) ----------
SPH_ENT = []
for e, (a, b, T) in enumerate(C.edges):
    SPH_ENT.append((a, e, (0, 0, 0), -1.0)); SPH_ENT.append((b, e, tuple(-t for t in T), +1.0))
NETS = {"net_of_spheres": (SPH_ENT, C.bpos), "net_of_cells": (CELL_ENT, cell_ctr)}

def greens(N, ent):
    """G[c][n1,n2,n3,c2]: potential at node (c2, R) from one unit at node (c, 0); and the k-sum of G(0)"""
    idx = np.arange(N) / N
    n1, n2, n3 = np.meshgrid(idx, idx, idx, indexing="ij")
    k = np.stack([n1, n2, n3], axis=-1).reshape(-1, 3) @ B
    M = len(k)
    phase = {S: np.exp(1j * (k @ (np.array(S) @ PRIM))) for S in set(S for (_, _, S, _) in ent)}
    L = np.zeros((M, 4, 4), complex)
    for (c, g, S, s) in ent:
        for (c2, g2, S2, s2) in ent:
            if g2 == g: L[:, c, c2] += s * s2 * phase[S] * np.conj(phase[S2])
    L[0] = np.eye(4)
    Gk = np.linalg.inv(L); Gk[0] = 0.0
    return np.fft.ifftn(Gk.reshape(N, N, N, 4, 4), axes=(0, 1, 2)).real      # [R, c2, c]

N1, N2 = int(sys.argv[1]), int(sys.argv[2])
for name, (ent, pos) in NETS.items():
    Ga, Gb = greens(N1, ent), greens(N2, ent)
    rec = {"G0_grid_%d" % N1: float(Ga[0, 0, 0, 0, 0]), "G0_grid_%d" % N2: float(Gb[0, 0, 0, 0, 0])}
    rec["G0_extrapolated"] = float((N2 * Gb[0, 0, 0, 0, 0] - N1 * Ga[0, 0, 0, 0, 0]) / (N2 - N1))
    # all pairs from node (0,0) to (c2,R) with 8 <= distance <= 16
    rng = range(-9, 10); vals = []
    for i in rng:
        for j in rng:
            for l in rng:
                Rv = np.array([i, j, l]) @ PRIM
                for c2 in range(4):
                    r = np.linalg.norm(pos[c2] + Rv - pos[0])
                    if 8.0 <= r <= 16.0:
                        ga = Ga[i % N1, j % N1, l % N1, c2, 0]; gb = Gb[i % N2, j % N2, l % N2, c2, 0]
                        vals.append((r, (N2 * gb - N1 * ga) / (N2 - N1)))
    rg = np.array([r * g for r, g in vals]) * math.pi / math.sqrt(2)
    rec["pairs_between_8_and_16"] = len(vals)
    rec["R_times_G_times_pi_over_sqrt2_min_max_mean"] = [float(rg.min()), float(rg.max()), float(rg.mean())]
    # the three frozen directions, same kind of node
    a1, a2, a3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    dirs = {"[100]": (0, 1, 1), "[110]": (1, 1, 2), "[111]": (1, 1, 1)}
    rows = []
    for dn, v in dirs.items():
        for n in range(1, 9):
            R = tuple(n * x for x in v); r = float(np.linalg.norm(np.array(R) @ PRIM))
            if not (8.0 <= r <= 16.0): continue
            ga = Ga[R[0] % N1, R[1] % N1, R[2] % N1, 0, 0]; gb = Gb[R[0] % N2, R[1] % N2, R[2] % N2, 0, 0]
            g = (N2 * gb - N1 * ga) / (N2 - N1)
            rows.append({"direction": dn, "R": r, "R_times_G_times_pi_over_sqrt2": float(r * g * math.pi / math.sqrt(2))})
    rec["three_directions"] = rows
    rec["three_directions_min_max"] = [min(x["R_times_G_times_pi_over_sqrt2"] for x in rows), max(x["R_times_G_times_pi_over_sqrt2"] for x in rows)]
    out[name] = rec
    del Ga, Gb

# ---------- H2: the product of the two strengths ----------
# alpha_cell = (2 pi)^2 kappa (R G)_cells / (hbar c); alpha_sphere = hbar (R G)_spheres / (rho c); c^2 = 32 kappa d^2 / rho
def product(rgc, rgs): return (2 * math.pi) ** 2 * rgc * rgs / 32.0
s2p = math.sqrt(2) / math.pi
c_ = out["net_of_cells"]["R_times_G_times_pi_over_sqrt2_min_max_mean"]; s_ = out["net_of_spheres"]["R_times_G_times_pi_over_sqrt2_min_max_mean"]
out["H2_product_of_strengths"] = {"lowest": product(c_[0] * s2p, s_[0] * s2p), "highest": product(c_[1] * s2p, s_[1] * s2p),
                                  "from_means": product(c_[2] * s2p, s_[2] * s2p), "exact_long_distance_value": product(s2p, s2p)}
t_ = out["net_of_spheres"]["three_directions_min_max"]; u_ = out["net_of_cells"]["three_directions_min_max"]
out["H2_product_three_directions"] = {"lowest": product(u_[0] * s2p, t_[0] * s2p), "highest": product(u_[1] * s2p, t_[1] * s2p)}

# ---------- H3, H4, H5: averages of sqrt(lambda) and 1/sqrt(lambda) over the wave vectors ----------
def lam_closed(k):
    X, Y, Z = (math.sqrt(2) * k[:, i] for i in range(3))
    return 30 - 24 * np.cos(X) * np.cos(Y) * np.cos(Z) - 2 * (np.cos(2 * X) + np.cos(2 * Y) + np.cos(2 * Z))
def averages(N):
    idx = np.arange(N) / N
    n1, n2, n3 = np.meshgrid(idx, idx, idx, indexing="ij")
    k = np.stack([n1, n2, n3], axis=-1).reshape(-1, 3) @ B
    lam = np.clip(lam_closed(k), 0, None)
    S = (2 / 6) * np.sqrt(lam).mean()
    inv = np.zeros_like(lam); nz = lam > 1e-9; inv[nz] = lam[nz] ** -0.5
    T = (2 / 6) * inv.sum() / len(lam)
    return float(S), float(T), int((~nz).sum())
Sa, Ta, za = averages(N1); Sb, Tb, zb = averages(N2)
out["S_grids"] = [Sa, Sb]; out["T_grids"] = [Ta, Tb]; out["wave_vectors_with_lambda_zero"] = [za, zb]
out["T_extrapolated_in_1_over_N2"] = float((N2 ** 2 * Tb - N1 ** 2 * Ta) / (N2 ** 2 - N1 ** 2))
out["S"] = Sb; out["T"] = out["T_extrapolated_in_1_over_N2"]
# closed form against the matrices at random wave vectors
rng = np.random.default_rng(11); dev = 0.0
for _ in range(200):
    kk = rng.uniform(-3, 3, 3)
    d1 = C.d1(kk); w = np.sort(np.linalg.eigvalsh(d1.conj().T @ d1))[-2:]
    dev = max(dev, float(np.abs(w - lam_closed(kk[None, :])[0]).max()))
out["closed_form_vs_matrix_max_dev"] = dev
# midpoint grid, an independent estimate that never touches k = 0
def midpoint(N):
    x = (np.arange(N) + 0.5) * 2 * np.pi / N
    X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
    lam = 30 - 24 * np.cos(X) * np.cos(Y) * np.cos(Z) - 2 * (np.cos(2 * X) + np.cos(2 * Y) + np.cos(2 * Z))
    return float((2 / 6) * np.sqrt(lam).mean()), float((2 / 6) * (lam ** -0.5).mean())
out["S_T_midpoint_grid_160"] = midpoint(160); out["S_T_midpoint_grid_240"] = midpoint(240)

# cross-check on the corpus's 4-cube block
from corpus_loader import build_srs_dec
dec = build_srs_dec(L=4); D2 = dec.D2.toarray()
w = np.linalg.eigvalsh(D2.T @ D2); w = w[w > 1e-8]
out["block"] = {"rings": int(D2.shape[1]), "nonzero_modes": int(len(w)), "S": float(np.sqrt(w).sum() / D2.shape[1]), "T": float((w ** -0.5).sum() / D2.shape[1]),
                "largest_lambda": float(w.max())}
# shortest closed path of contacts on the block (for the opposite limit)
adj = collections.defaultdict(list)
for (i, j) in dec.edges: adj[i].append(j); adj[j].append(i)
def girth_from(src):
    best = 10 ** 9; dist = {src: 0}; par = {src: -1}; q = collections.deque([src])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in dist: dist[v] = dist[u] + 1; par[v] = u; q.append(v)
            elif par[u] != v: best = min(best, dist[u] + dist[v] + 1)
    return best
out["block"]["shortest_closed_path_of_contacts"] = int(min(girth_from(s) for s in range(0, 512, 37)))

# ---------- numbers for the two cases ----------
S, T, G0 = out["S"], out["T"], out["net_of_spheres"]["G0_extrapolated"]
def case(g2):
    sig2 = 0.5 * g2 * S; turn = math.sqrt(sig2) / (2 * math.pi)
    return {"g2": g2, "rms_swing_rad": math.sqrt(sig2), "rms_swing_turns": turn,
            "chance_beyond_half_turn": math.erfc(0.5 / (turn * math.sqrt(2))),
            "lowest_excitation_opposite_limit_in_hbar_c_over_d": 5 * g2 / (4 * math.sqrt(2)),
            "that_over_top_of_wave_band": (5 * g2 / (4 * math.sqrt(2))) / (4 * math.sqrt(3) / (4 * math.sqrt(2))),
            "opposite_limit_parameter_2_over_5g4": 2 / (5 * g2 ** 2),
            "cell_unit_passage_exponent": math.pi ** 2 * T / g2,
            "cell_unit_passage_factor": math.exp(-math.pi ** 2 * T / g2),
            "cell_unit_energy_in_hbar_c_over_d": math.pi ** 2 * G0 / (2 * math.sqrt(2) * g2),
            "sphere_unit_energy_in_hbar_c_over_d": G0 * g2 / (8 * math.sqrt(2))}
out["cell_unit_as_the_charge"] = case(math.pi / ALPHA)
out["sphere_unit_as_the_charge"] = case(4 * math.pi * ALPHA)
out["sphere_unit_energy_over_alpha_hbar_c_over_d"] = out["sphere_unit_as_the_charge"]["sphere_unit_energy_in_hbar_c_over_d"] / ALPHA
out["g2_at_which_swing_is_one_tenth_turn"] = 2 * (0.2 * math.pi) ** 2 / S
out["cubic_grid_change_over_swing_turns_by_equal_sharing"] = math.sqrt(1 / (2 * 0.643)) / (2 * math.pi)
json.dump(out, open("sums.json", "w"), indent=1)
print(json.dumps(out, indent=1))
```

### Output

Output file: sums.json

```text
net_of_spheres:
  G0_grid_48: 0.7701282172
  G0_grid_96: 0.7761632374
  G0_extrapolated: 0.7821982577
  pairs_between_8_and_16: 5288
  R_times_G_times_pi_over_sqrt2_min_max_mean: [0.9914433484, 1.008198533, 0.9971212341]
  three_directions:
    {direction: [100], R: 8.485281374, R_times_G_times_pi_over_sqrt2: 0.9962834292}
    {direction: [100], R: 11.3137085, R_times_G_times_pi_over_sqrt2: 0.9964168035}
    {direction: [100], R: 14.14213562, R_times_G_times_pi_over_sqrt2: 0.9953339713}
    {direction: [110], R: 8, R_times_G_times_pi_over_sqrt2: 0.9940533391}
    {direction: [110], R: 12, R_times_G_times_pi_over_sqrt2: 0.9955975794}
    {direction: [110], R: 16, R_times_G_times_pi_over_sqrt2: 0.9936428892}
    {direction: [111], R: 9.797958971, R_times_G_times_pi_over_sqrt2: 0.9927436472}
    {direction: [111], R: 12.24744871, R_times_G_times_pi_over_sqrt2: 0.9938248885}
    {direction: [111], R: 14.69693846, R_times_G_times_pi_over_sqrt2: 0.9933281356}
  three_directions_min_max: [0.9927436472, 0.9964168035]
net_of_cells:
  G0_grid_48: 0.7701282172
  G0_grid_96: 0.7761632374
  G0_extrapolated: 0.7821982577
  pairs_between_8_and_16: 5286
  R_times_G_times_pi_over_sqrt2_min_max_mean: [0.9914433484, 1.008198533, 0.9971209027]
  three_directions:
    {direction: [100], R: 8.485281374, R_times_G_times_pi_over_sqrt2: 0.9962834292}
    {direction: [100], R: 11.3137085, R_times_G_times_pi_over_sqrt2: 0.9964168035}
    {direction: [100], R: 14.14213562, R_times_G_times_pi_over_sqrt2: 0.9953339713}
    {direction: [110], R: 8, R_times_G_times_pi_over_sqrt2: 1.005366824}
    {direction: [110], R: 12, R_times_G_times_pi_over_sqrt2: 1.000721702}
    {direction: [110], R: 16, R_times_G_times_pi_over_sqrt2: 0.9965455748}
    {direction: [111], R: 9.797958971, R_times_G_times_pi_over_sqrt2: 1.004028328}
    {direction: [111], R: 12.24744871, R_times_G_times_pi_over_sqrt2: 1.000803444}
    {direction: [111], R: 14.69693846, R_times_G_times_pi_over_sqrt2: 0.9980975198}
  three_directions_min_max: [0.9953339713, 1.005366824]
H2_product_of_strengths:
  lowest: 0.2457399782
  highest: 0.2541160704
  from_means: 0.2485626063
  exact_long_distance_value: 0.25
H2_product_three_directions:
  lowest: 0.2470278692
  highest: 0.2504410994
S_grids: [1.798535164, 1.798535404]
T_grids: [0.06530861119, 0.06532840658]
wave_vectors_with_lambda_zero: [1, 1]
T_extrapolated_in_1_over_N2: 0.06533500504
S: 1.798535404
T: 0.06533500504
closed_form_vs_matrix_max_dev: 4.263256415e-14
S_T_midpoint_grid_160: [1.798535423, 0.065333343]
S_T_midpoint_grid_240: [1.79853542, 0.0653342662]
block:
  rings: 768
  nonzero_modes: 254
  S: 1.796352332
  T: 0.06296441303
  largest_lambda: 48
  shortest_closed_path_of_contacts: 10
cell_unit_as_the_charge:
  g2: 430.5112877
  rms_swing_rad: 19.67599798
  rms_swing_turns: 3.131532338
  chance_beyond_half_turn: 0.8731439947
  lowest_excitation_opposite_limit_in_hbar_c_over_d: 380.5218137
  that_over_top_of_wave_band: 310.6947598
  opposite_limit_parameter_2_over_5g4: 2.158196111e-06
  cell_unit_passage_exponent: 0.001497825195
  cell_unit_passage_factor: 0.998503296
  cell_unit_energy_in_hbar_c_over_d: 0.006339967816
  sphere_unit_energy_in_hbar_c_over_d: 29.76434997
sphere_unit_as_the_charge:
  g2: 0.09170123695
  rms_swing_rad: 0.287165389
  rms_swing_turns: 0.04570379114
  chance_beyond_half_turn: 7.41905087e-28
  lowest_excitation_opposite_limit_in_hbar_c_over_d: 0.08105320811
  that_over_top_of_wave_band: 0.06617966729
  opposite_limit_parameter_2_over_5g4: 47.56742079
  cell_unit_passage_exponent: 7.031864289
  cell_unit_passage_factor: 0.0008832835489
  cell_unit_energy_in_hbar_c_over_d: 29.76434997
  sphere_unit_energy_in_hbar_c_over_d: 0.006339967816
sphere_unit_energy_over_alpha_hbar_c_over_d: 0.8688038233
g2_at_which_swing_is_one_tenth_turn: 0.4390062883
cubic_grid_change_over_swing_turns_by_equal_sharing: 0.1403458733
```
