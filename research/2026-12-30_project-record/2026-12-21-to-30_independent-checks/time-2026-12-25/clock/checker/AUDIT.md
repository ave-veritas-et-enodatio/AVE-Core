# Audit "clock": the definition of time, Q2039 to Q2043, sections 1 to 4, 7 (a) to (d), 8, 9, 10 of results/time.md

Order kept: test note, own work (own_verdict.md), saved scripts and outputs, result note, living document (9PC, 9DI). Own code in own/. Saved outputs of be_rates.py and be_foam.py were rerun by the other helper; I compared its files with the saved ones: identical.

## 1. The main question
**One top speed is derived, but not from the definition. It is derived from Einstein's starting point, which was added to the definition under the name "no clock outside, taken at its word".**

Four different statements are run together:
- S1. One order for the whole world may be relabelled (global reparametrization; Barbour's particle models, Jacobi's action).
- S2. Beats that do not feed each other have no order (partial order, self-timed logic).
- S3. Any voxel may be run ahead by any amount, N(x) free, and the results differ only by a shift along the room common to everything: [H[N],H[M]] = i c^2 P[N dM - M dN], P the total push (Dirac, Schwinger, Teitelboim).
- S4. A shift common to everything can not be told.

Grant's words ("time ... is just our way to fix rates of exchange across voxels") contain S1 and at most a rate for each voxel, set by us. They do not contain S3 or S4. S3 + S4 on flat room, with N = 1 and N = b.x, is word for word "nobody can tell which of two far-apart events came first, and all uniform places are alike": relativity of simultaneity plus sameness of places. What follows from it is a real theorem (one invariant speed for all; Ignatowsky's old argument), but not its value, nor that it is finite, nor that a net obeys.

**The literal sentence does not do it.** "Nobody can tell which of two neighbors beat first" is already exactly true on the net of Q2039: beats of equal number at two neighbors act on different pulses and commute (own q2039.py: commutator 0.0). That same net has two speeds, 0.577 and 0.500.

**Derivation, checked.** Scalar: {H[N],H[M]} = c^2 P[N dM - M dN]. Dirac with mass, three dimensions (own weyl3d.py, symbolic): [h_N,h_M] = -i c^2 (xi.p + 1/4 Sigma.curl xi), xi = N grad M - M grad N; the mass drops out. Two fields: c1^2 P1 + c2^2 P2 is a multiple of P1 + P2 only for c1 = c2.

**What has to be assumed, and what happens without it**
| Assumed | Dropped |
|---|---|
| unequal beats allowed at each place (S3) | Jacobi action sqrt(T) sqrt(E - V), V = 1/2 sum c_i^2 (d phi_i)^2: no clock outside, two speeds |
| one common beat for light and electron | N2 = lambda N1: c2 is absorbed, two speeds |
| the common shift can not be told, and no other shift is free | each field's shift free by itself: two worlds, two speeds |
| **the beat rule does not know its tilt against a rest frame** | own aether.py: with the rest frame carried inside, waves of speed 0.3, 0.6, 1.4 all come out with the SAME shift 1.000 (blind rule: 0.09, 0.36, 1.96). Order can not be told, speeds differ. Same in print: Einstein-aether, E. Anderson arXiv 0711.0285: "Hence relationalism alone does not locally imply the special relativity principle", "more than one distinct finite fundamental propagation speed" |
| local, two derivatives, no grain | any grain spoils it: own row, equal speeds, waves of k = 1: shift 0.84 (plain) against 0.45 (electron half) |
| speed neither nought nor boundless | commutator nought for all: Carroll and Galilei. Anderson and Mercati 1311.6541: four outcomes, not one |
| the lengths of the walls go along with the shift | at the same (second) order the walls' lengths must change by 2(N1 ddN2 - N2 ddN1); on a net with fixed, countable walls a local shift can be told |
The fourth row is the one that matters: a net IS a rest frame inside. For a net the strong way does not force one speed.

**"Two top speeds would be a clock from outside" is wrong.** Their ratio is a pure count, read off inside by a race. They show a rest frame inside, not a clock outside.

**Published.** Barbour, Foster and O Murchadha put in a moving 3-geometry and a root taken at each point (= S3), and say themselves that until fermions are included they can not claim this to be the origin of the universal light cone. The note quotes only the favourable half and has no word of Anderson's rebuttal. Girotti: the algebra "guarantees" the charges' Poincare algebra; one direction, one speed. Quote right.

## 2. Can a net obey the strong way?
Not exactly (grain, fixed walls). For slow waves before noise: yes if speeds are matched. With noise: a match put in before noise is lost. Own one-loop work (loop1.py; light plus Wilson electron, equal speeds before noise): c_electron - c_light in units of e^2 = -0.077, 0.000, +0.149 for beats of 0.5, 1, 2 spacings; for 1.01 it is 1.3e-4 at 1/137. The note's 1.5 in 10,000 from section 9PC is of that size. What protects is an exact move of the sum, swapping a beat for a step, on the cubic net with equal grips only. It is an exact symmetry there, a setting everywhere else. "Noise can not spoil it, for it is asked of all the energy" says: what obeys, obeys.

## 3. Lines
- Q2039 holds (0.57735; 0.50000, 200 directions). Known since Johns. Says nothing on the electron.
- Q2040 numbers hold (own 0.9999 and 0.992 at k = 0.1; 1.99). 1.99 = 1 - 0.99^2, it could not fail. The clause "nobody can tell only if" is not tested. The saved script measures the shift against the row's own difference, which makes light come out 1.00000 at every length. And its row with waves of 20 voxels shows 5 in 100 between light and electron at EQUAL top speeds: the order can be told there.
- Q2041 holds on the foams used, own foams (90 cells) 0.999996, 0.999997, 1.000003. But all of them are nearest-point cells (Voronoi), where each wall stands square to the step across it. The two sums quoted hold for any shape; the conclusion for the plain wave and light does not. Leaning boxes at 60 degrees: plain wave and light 0.76 to 1.31 by direction, electron exactly 1. Voronoi cells with the middle of mass as the voxel's place: plain wave 0.995 to 1.004, electron 1. A soap foam's walls are not square to the steps. "Nothing set": the same coefficient one for every field in walls against beats is the match itself; and the electron carries a Wilson term.
- Q2042 holds (78.7; three). It is the step limit of a film that follows neighbors only (Courant). The sign was not varied by the line: with equal size and the right sign it fails, with the size at three it runs. The film that belongs to the sum has real levels at equal grips; sections 6 of the note and 9PC of the living document say so. Capacitor against coil is L = T - V, right, and a restatement.
- Q2043 holds for the electron chosen: 1.2257 (own). With others: Wilson strength 0.5: 1.53, 2: 1.07; mass one: 0.98; four-fold staggered: 0.50, so light WINS; bare: 2.0 (16 copies); the electron on light's own parts that section 4 recommends: 8 (4 copies); one overlap form: -0.07, pulls with light. Held fixed: size of a cell. With the spacing held there is no resting place at one. Also free waves only (the note says that).

## 4. The table
354 days: right (353.8, c/g, a beat being a spacing over c). 207 billionths: right (207.4). Phase and flux: right. Tides: right for the time part, silent on bent room. Growing space: right, and it contradicts the headline: there no single number for each voxel makes all rates ratios. The same is true of any vacuum that changes in time.

## 5. Energy table (a) to (d)
(a) right. (d) 2.0 beats: right (own 1.9997). (c) right for the neighbor-only film. **(b) wrong:** the two orders do differ in energy where the shift changes from place to place, which between two neighbors it always does: own row, 5e-5 of the wave's energy, equal to the slope of the area; and beating one side ahead alone changes it by 4 to 5 in 1,000 in first order.

## 6. Verified directly / only inferred / not checked
Directly: everything with a number and "own" above. Only by argument: the Jacobi and two-worlds cases, S3+S4 = Einstein, the walls' lengths. Published pages were read through a fetch tool that shows parts; Anderson's sentence is from his section 1.6, the action behind it I did not see. Not checked: sections 5 and 6, Q2029 to Q2038, Q2044, the 5,500 J, Barbour 2009 beyond its abstract, Dirac, Schwinger, Teitelboim, Johns, Becher and Joos in the original.

## 7. Faults: see the list returned (C1 to C10).
