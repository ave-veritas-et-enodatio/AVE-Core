# Before any sum, 2026-12-27 00:04Z. Half a unit at each corner (questions 157g, 157h). Section 9CY, its result note, test notes and picture NOT opened
SEEN BY ACCIDENT, said openly: a commit title on the branch, 22:32Z ("section 2 was too wide; two unlike ends at one corner need their minus once many kinds flicker"). It gives away one answer of part 2. And from the check before this one: two blind readers' numbers on a click with a share of the wrong way round.
Part 1 by hand. Trade by way of the empty corner O: e1 A->O->C, e2 B->O->A, e1 C->O->B. In is forward, out is back, so O sees X = Ub^-1 Uc . Ua^-1 Ub . Uc^-1 Ua. At A, B, C one goes out and one comes in by the
same seam: back then forward = nothing. Each of the three seams is crossed twice. With g = (1+2cos phi)/3 the scalar part of X should be -1+6g^2-4g^3 (from the last check; to be proved). Clean minus only at g=0: 120, 240.
Any minus (scalar part < 0): (2g-1)(2g^2-2g-1) > 0 ... roots g = 1/2, so phi between 75.5 and 284.5 degrees. Off 120 it is a turn, so it hangs on the half unit's state. Hand of the corner doesn't matter (conjugate).
What two at one corner do can't matter: never two there.
Part 2. One kind: exclusion at a distance needs no rule for one corner. Two alike allowed at one corner: that state is fed by c_O times the sum of c over the four neighbors, which goes as the second power of the wave number: shift
~1/L^5 in a box, against 1/L^3 for a contact. Two unlike with a plus: the tied pair can't meet at one corner: a hard core of a fraction of a seam, 1/L^3; and a direction is singled out. Room for one: exact, free ends with a hard
core for unlike ones; alike ones exactly free. Many kinds: crossings of two kinds on two seams of one corner turn it by turns that anticommute, so without a minus between unlike ends at one corner the two orders cancel, and
the flicker loses a lot. So a mere cost can't stand in for the minus there (this is also what the commit title says).
Part 3a. Very many kinds: four vectors with overlap g. "Exclusion" keeps strength alpha^2, alpha = (3 sqrt(1-g)+sqrt(1+3g))/4 on every seam; "all along one direction" keeps (1+3g)/4. Equal at g = 0.665, phi = 60 degrees. The change of sort
then at or below that, some 30 to 60 degrees. On the far side, 120 to 240, none.
Part 3b guess: same lowest state for phi from about 80-90 to 160 or more.
Part 4. At exactly 120 each corner may have its own hand, by lot. Two states and a mirror image: only 0 or 180, not clean. Four states (two half units, one round and one pointing, level): clean.
Part 5b. Four alike triangles, flux total whole: 0, +-90, 180 degrees each. Twofold lowest only at +-90 (levels +-sqrt3 of a hop, each twofold), which has a hand and a direction of time. 5c: three quarter turns in pairs = i, j, k of the
quaternions if the signs go together: they anticommute, so the trade is a clean minus. Count: 4 voxels, 6 walls, 4 seams, all even: nothing odd left by counting, except the corner itself.
Fair? It trades one input for another, and does not take away the minus between unlike ends at one corner.

# Added 2026-12-27 00:07Z after my first own sums (trade.py, many.py), still before any answer of the author or a reader
1. The formula of the trade is proved: scalar part -1+6g^2-4g^3 for every three seams, every order and both hands. Any minus: 75.5 to 284.5 degrees.
2. My guess on part 3a (change of sort at 30 to 60 degrees) is WRONG for fixed ring signs. With very many kinds (a minus between all unlike ends at a corner) the half units obey a sum of pairs i G G, G_a = v_a.gamma, so the whole
table is V^T K V with K^2 = -1: no level at nought as long as the four vectors v_a are independent, that is for every angle but 0, 180, 360. So on ANY net with four seams a corner the sort can't change between 0 and 180 at given ring
signs; what can happen is a jump to other ring signs. On the net of four ports the half units' own gap is 0.33 of its best at 60 degrees, 0.67 at 90, 1 at 120, 0.27 at 150.
3. What follows, and what the sheet's part 1 doesn't say: with a flicker that holds the half units (a gap), a SLOW trade counts exactly -1 at every angle inside that range, also below 75.5. The formula of part 1 is for a half unit that
nothing holds (a trade in a dark vacuum). To be tried on a small piece.

# 2026-12-27 00:14Z: seen by accident, said openly
Looking up what Grant had been told about the flip rule, I was shown the author's checklist. It has its answers on this question in short: two electrons alike, yes; unlike ones at one corner still need the rule once 24 kinds flicker; how sloppy: 30 degrees either way, tilted by up to 25, hands by lot; 5 of 21 lines miss, some 45 degrees off. Everything above this line was written before. The blind readers haven't seen it.

# Added 2026-12-27 00:26Z, own sums, before any answer of the author or a reader has been compared
4. sort.py: very many kinds, net of four ports, 27 cells closed on themselves, random starts: "all seams alike" stays the lowest from about 25 degrees up to 165 (and by mirror from 195 to 335), for a costly electron and for the light one. Below about 25 the seams pair off (one strong, three weak). At exactly 180 one of the four parts at each corner hangs loose.
5. By hand: the crossing at a corner is (an end that excludes) times G_a, G_a = v_a.gamma. The hand of a corner only says which sign of gamma1 gamma2 gamma3 gamma4 goes with an even number of ends. At 120 (reader "trade" has it, too, in its notes) all hands and all seam signs of a closed foam come to ONE sign. My addition: with very many kinds a hand costs next to nothing at ANY angle, since the mean state has both signs of that product in it alike; with one kind it should cost something off 120. To be tried on the box of four corners.
