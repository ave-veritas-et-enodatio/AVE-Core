# Own verdict, written before any note, script or output was opened (only QUESTION.md read)

## Main question
"Voxels hold whole units only, an end is a loose half" does NOT by itself give "a crossed wall holds a tied pair", and so does not by itself
give "the electron keeps half a unit". It gives a count, nothing else:

    (ends on v) + (lit walls round v) = even, for every voxel v.          (1)

From (1): lit walls form lines, a line can only stop at an end (or at an odd number of ends), a closed surface with an odd number of ends inside is
crossed by an odd number of lit walls. That is the same content as "no line without an end" and it is the usual constraint of a line that counts odd/even.
It is a definition of what an end is: with (1) "an end sits on v" and "an odd number of lit walls meets at v" are two names for one thing.

What (1) does not say, and the table puts in:
 1. that the missing half sits AT the crossed wall. Any set of walls that runs from i to j does it (for a triangle the two other walls).
 2. that a lit wall holds just one half on each side (Hilbert space of 5 states: chosen).
 3. that these two are tied. A step may leave wall and end in 3 independent ways that respect turning about n; the table takes 1.
 4. that they are tied half-turned (T, not the singlet): chosen.
 5. that the end keeps its OWN half: it can as well leave its half behind on the near side and be tied to the new half in the voxel it enters
    (overlap of the two outcomes 1/2). This obeys the rule, and the turning energy even prefers it: that voxel then has L=0.
 6. that a second crossing takes the pair away (X^2=1 on dark/tied): chosen; three untied states have X=0 there.
A foam where halves are tied inside each voxel (every L_v=0, "whole units" kept perfectly) has ends WITHOUT a half. So the rule allows a vacuum in which
the claim is false. What decides between the two is an energy: the tie against A.

With the table (X = tied pair only) and a vacuum full of rings the electron does keep half a unit; two states exactly alike follow from a film run
backwards for an ODD number of ends, with the other end of the line outside. Checked on one uneven seam, whole table, own code: doublets equal to all digits at
A = 0, 0.7, 7/3. In a closed box the rule itself forbids an odd number of ends; for two ends in a box nothing is exact, the split only dies out with distance.
So answer: "yes, given the table"; "no, not from the rule".

## Numbers (24 kinds, light point, own code)
- cost of having no tied pair on one wall (X -> 0), walls alike, Kelvin: 7.0 (square) and 7.9 (six-sided) steps = 3.0 to 3.4 hops. Foam without order: mean 6.7 (2.7 hops).
  By area: mean 9.4, but 28 to 38 % of the walls lie below one hop and the smallest have none (0.000 to 0.005).
  Against "some 17 hops" the tie is about five to six times weaker. Even one wall's sign turned over costs W = 7.2 to 9.0 steps (Kelvin), 6.9 (foam, alike).
- share of walls with an untied pair: 2nd order 3 % of all walls = some 10 % of the lit ones (foam alike), 1.3 % by area mean; one voxel with 14 walls exactly: 0.95 % of walls, 2.8 % of
  lit ones from ONE side, so about twice that. An end keeps 0.89 of its own half in its doublet (the rest sits on halves at walls), overlap with a bare end 0.96.
  For few kinds (1 to 4) that is 0.60 to 0.67.
- light point: end lowered by 1.1 (exact star) to 2.1 (2nd order) steps, spread 0.25 to 0.35 from voxel to voxel on foam. So E must be set anew; the spread is on foam a static unevenness.
- turns: 2nd order: none in the plain step (contraction is symmetric, A^2/4 times 1). 3rd order: yes, about the normal of the triangle; one uneven triangle, both walls lit: 0.045 of the step;
  with lit share about 0.3 each some 0.005: turns of the order 0.01 rad a step on a foam without order; none on Kelvin by mirror symmetry.
  Allowed by the film run backwards; it does not split the two states at rest.
- magnet: near rest set by the shape of the light level (2 for a Dirac level); corrections go as electron mass over a step; not touched, but argued, not computed.
- long wrong ring: 9.5 steps a voxel distance d (2.5 steps a seam), i.e. 5e31 J/m, G mu/c^4 = 4e-13. Smallest wrong ring 7 to 9 steps = 1.4 to 1.8 kJ (about 1e13 GeV) walls alike; by area near nothing at tiny walls.

## Commuting halves
- "Alike from both sides": T is odd when the sides are swapped if halves commute; then plain steps are forbidden, only steps i(ji - ij). A film run backwards then turns every sign X: a ring over
  THREE walls gets nothing, exactly, any number of kinds (vacuum energy equal for X and -X to 1e-13).
- But rings over FOUR walls are not nought: signs still matter, hold a wall 0.006 to 0.018 steps a kind against 0.08 to 0.27 for plain rings. With enough kinds a vacuum that picks a hand.
- And with an arrow on each wall (a mere sign in the name of T; turning it over changes no level, since (-1)^lit turns X over) commuting ends make plain rings as strong as the others.
  So "commuting halves make no ring" is true only for walls without arrow and for three-walled rings.
- Converse: with the minus, all 5 foams tried (alike and by area): every single wall turned over costs, no lower pattern with a wrong ring found (30 searches). In lowest order it must be so: the coefficient is
  the sum of the cosines of a triangle's angles, 1 to 1.5, always positive.

## Strands
If ends also end a second line, that line needs its own vacuum full of rings, or there is a leash. Two independent odd/even lines give two sorts of wrong ring and each turns the electron's sign.
If instead strand parity is bound to footprint parity on every wall, there is one line. This has to be said; the rule does not say it.
## The half in the wake of a wrong ring
Going round one gives a minus, no loss of the half: odd number of ends = odd crossing of a closed surface = half, as long as pairs are tied and rings plain far away.
