# A ring that can slip alone: what must be cut or added, and whether its leak joins two states — RESULT: NO CUT GIVES TWO STATES; A HALF-TURN BIAS GIVES THEM IN FORM, PUT IN BY HAND, WITH A LEAK ABOUT $10^{12}$ TIMES TOO STRONG

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Exact static energies, counts and
eigenvalues of fixed tables on blocks of the net, and whole-number determinants. No engine
code, nothing stepped in time, no relaxation by repeated steps, no KB or manuscript edit, no
claim minted, no matrix row, no status changed.

Prereg-file: research/2026-12-23_a-ring-that-can-slip-alone_prereg.md
Prereg-commit: 262e501ed361102c85d7afa83e81ebb07158011d

**What this is.** The result of the step Grant chose. The list of cuts and additions, the
method, eleven tests, eight reports and two rules were committed before anything new was
computed (commit `262e501`). Nothing in the frozen part was changed afterwards. Read-outs
that the frozen part did not list are marked "extra".

**Grant's choice.** *Grant* (decision card, 2026-12-23 00:08Z): "A ring that can slip
alone", on the card "Choose the next paper step now that the kinds of law are sorted". The
card covered this step on paper. It is not a ruling that the medium has any of the cuts or
additions below.

**This step changed the medium, on paper only.** Each candidate is a changed medium. None
is adopted, and nothing from this step is carried into the other notes unless he rules.

**Labels and tags.** *Grant*, *Mine*, *Standard*, *Exact*: as in the other notes on this
branch. Names follow §9 of the equations note of today: a ring is a store that gives way at
half a turn. Kind: static energies of patterns of whole numbers; the exponent of one
tunnelling rate; whole-number determinants. Where: one ring of ten and its fifty
neighbours, in a closed block of the medium at rest. How fast: static; a rate is named only
by its exponent, nothing moves. How strong: slips of a whole turn, the point at which a
ring gives way.

---

## 0. One screen

**The question.** The big-ratio result of 12-22 found that a leak through a barrier is the
one kind of law that reaches the needed smallness on the fine-structure constant alone, and
that it gives a small energy only if it joins two different states of equal energy. What
change at one ring of ten gives that?

**The answer in one table.** Costs are static, in units of the ring stiffness $\kappa$
($\kappa = 1.9277\ \hbar c/d$). The exponent $S$ is the one in $e^{-S}$; the number to
reach is $S_{min} = 34.2794$, and the words are those of the frozen rule S2.

| Candidate | Does the ring slip alone at no cost? | Does the slip join two different states? | Exponent and its word | Outcome |
|---|---|---|---|---|
| A, B. The medium as it stands | no: $13.26\,\kappa$ alone, more with up to three neighbours | there is no second state at rest | none | nothing to leak between |
| C. Up to eight of the nine other rings through one contact made dead | no: at least $6.22\,\kappa$ | not reached | none | not freed |
| C. All nine dead | yes | no: the slip is a whole turn of the freed contact | 56.4 to 56.6, CLEAR | free, and joins a state to itself |
| D. All fifty neighbours dead | yes | no | 34.0349, AT THE BOUND | free, and joins a state to itself |
| E. A missing contact | no: the cheapest ring at the rim costs $10.93\,\kappa$ | no second state | none | a hole frees nothing |
| F. A missing sphere | no: the cheapest ring at the rim costs $10.87\,\kappa$ | no second state | none | a hole frees nothing |
| G. A half-turn bias on the ring (the flywheel reading) | yes: its two senses have equal energy | **yes** | 6.62 to 6.85, OVER | **two states in form; fails in size** |
| I. A pole stepping between the ring's two cells | not tested as a cost | two places, not two senses | 6.62, OVER | a move, not a pair |

**Four things worth Grant's attention.**

1. **Free and two-state pull against each other, and now there are numbers on it.** What
   makes a state different after a slip is the grip of the neighbouring rings, and that
   grip is the cost of the slip. Killing the neighbours one at a time lowers the cost from
   $13.26\,\kappa$ only to $6.22\,\kappa$ at eight of nine, and to zero at nine. At
   nine the ring is free and its two states have become one. No cut on the list gives both.
2. **The flywheel reading works in form and fails in size, three ways.** A ring given a
   built-in half turn does hold a current one way or the other, the two senses have equal
   energy by symmetry, and a slip of that ring alone joins them. But (a) the leak between
   them has exponent 6.62 to 6.85 where 34.2794 is needed, so the energy it sets
   is about $10^{12}$ times too large; (b) each of the two states stands $3.32\,\kappa =
   6.39\ \hbar c/d$ above the medium at rest, about $4.9\times10^{15}$ electron rest energies at
   the largest grain allowed; (c) nothing in the medium supplies the half turn. It is half
   a unit of cell count in each of two cells, put in by hand, and it does not move.
3. **Nothing in the family lands near the number.** With the bias on and the neighbours
   through one contact killed in every combination (5,120 cases over the ring's ten
   contacts), the exponent runs from 6.62 up to 25.2, then jumps to 56.4
   when the last one dies. No case lies in the band 29.674 to 38.885. I had
   expected one to pass through it. The only exponent on the list near $S_{min}$ is the
   ring fully alone, which has one state.
4. **All eleven frozen tests hold, and three of my advance figures were wrong.** The tests
   are mostly of the form "the medium does not have this", so holding means the thing
   sought is absent. My estimate by head of the exponent with nine dead rings was about
   108; it is 56.4 to 56.6. My estimate for the biased ring was about 8; it is
   6.62 to 6.85. And the band, as in point 3. All three are set out in §4.

**What this does not show.** It does not show that no two-state object exists in any
medium. It tests one ring of ten in the medium of layer 2 under a fixed list of changes.
It does not test a sphere added inside a cell, a weakened ring, the angles of layer 3, or
anything that moves. The factor in front of $e^{-S}$ is not computed for many angles, so
the words of S2 carry a margin of 100 either way and no more is claimed.

---

## 1. Controls reproduced first

The frozen method required the earlier figures to be reproduced before anything was
reported. All four were.

| Control (prereg §6) | Earlier figure | This script |
|---|---|---|
| 1. Cost of one ring slipping alone, 256 spheres | $13.262\,\kappa$ | $13.262\,\kappa$ (the same for every ring to $2\times10^{-14}\,\kappa$) |
| 1. The same, 500 spheres | $13.212\,\kappa$ | $13.212\,\kappa$ |
| 1. Without bound | $(2\pi)^2\kappa/3 = 13.159\,\kappa$ | 864 spheres give $13.190\,\kappa$ |
| 2. A whole turn of one contact is free | cost zero | greatest cost over every contact $1\times10^{-13}\,\kappa$; it is ten rings in every case |
| 2. Its exponent | 193.5 | 192.99, 193.34, 193.46 on 256, 500, 864 spheres (the earlier figure was on 864) |
| 3. A ring of ten alone | $S = 34.0349$; hop $3.0461\times10^{-15}\ \hbar c/d$, 2.35 times $R_{max}$ | $S = 34.0349$; hop $3.0461\times10^{-15}$, 2.35 times $R_{max}$ |
| 4. Rank of the ring table | 126 and 248 | 126 and 248 (and 430 on 864) |

On control 3: the earlier figure is the exact one-angle hop. The one-angle formula gives
$3.0454\times10^{-15}$, which is $0.02\%$ lower. Both are reproduced. Items 5 and 6 of the
prereg's §6 were also checked: the rank of the table counted in halves (modulo 2) is
126 on 256 spheres, equal to its rank, and the fifty neighbours of a ring share
contacts with it as 4, 4, 16 and 26 (five, three, two, one). The
earlier "cheapest two rings, $19.83\,\kappa$" was on 864 spheres, where this script gives
$19.83\,\kappa$; on 256 spheres it is $20.05\,\kappa$.

## 2. Each frozen line and its outcome

### A. The medium as it stands, one ring and a few neighbours

- Frozen (A2): "A2 no small free pattern: in the medium as it stands no pattern in which r0 slips by one and at most three of its fifty neighbours slip by plus or minus one has static cost below 1e-9 kappa, on the block of 256 spheres"

**Holds.** Every choice of up to three of the fifty neighbours with every choice of signs
was costed (161,801 patterns), at three rings of the block. The costs agree across the
three rings to thirteen digits.

- Frozen (A3): "A3 report: the least static cost among the patterns of A2 and the pattern that has it"

| Pattern | Least static cost |
|---|---|
| $r_0$ alone | $13.26\,\kappa$ |
| $r_0$ and one neighbour | $20.05\,\kappa$ (a neighbour that shares five contacts) |
| $r_0$ and two neighbours | $23.48\,\kappa$ (both share five contacts) |
| $r_0$ and three neighbours | $25.17\,\kappa$ (one shares five; the others share five or two, several shapes tie) |

The least is $r_0$ alone. Adding neighbours raises the cost. The free slip of ten rings
together (control 2) is not approached by small groups: the cost climbs first.

### B. Is there a second state at rest?

- Frozen (B1): "B1 no second state at rest: in the medium as it stands every whole-number pattern on the rings that can be reached by turning contacts through fractions of a turn can also be reached by whole turns; shown on the blocks of 256 and 500 spheres by rank-sized minors of the ring table whose determinants have greatest common divisor 1"

**Holds**, by the frozen rule, in two different ways on the two blocks.

- On 500 spheres the greatest common divisor of the determinants reached 1 after
  7 minors of size 248.
- On 256 spheres all 40 minors sampled had even determinants, with greatest common
  divisor 2. The frozen rule for that case is to compare the rank of the table
  modulo each prime dividing it with its rank over the fractions. Modulo 2 the rank is
  126, the same as over the fractions, so there is no drop and no second state.
- *Extra.* To have the direct form on 256 spheres as well, one further minor was chosen by
  elimination modulo 2 and not at random. Its determinant is 1. With it the greatest
  common divisor is 1.

That the random sample on 256 spheres was all even while the true answer is 1 is a fact
about that way of sampling on a block of even side. It did not change the outcome, and the
fallback was frozen for this case.

### C. Dead rings round one contact

- Frozen (C1): "C1 nine dead rings: the least static cost of r0 slipping alone is above 1e-9 kappa for every choice of k = 0 to 8 dead rings and below 1e-9 kappa at k = 9, for each of the ten contacts of r0, on the block of 256 spheres"

**Holds**, for each of the ten contacts of $r_0$ and every choice of dead rings (512
choices at each contact).

- Frozen (C2): "C2 the medium cut at k = 9 has no second state, by the test of B1 on the block of 256 spheres"

**Holds**: greatest common divisor 1 after 7 minors. *Extra:* the same test at each
of the ten contacts of $r_0$ gives 1 every time, and in every one the column of the freed
contact in the cut table is $r_0$ alone. So the slip of $r_0$ is a whole turn of that
contact, and the state after it is the state before it.

- Frozen (C3): "C3 report: at k = 9 the exponent S = (pi/(4 alpha)) [sqrt(K'^T K')] at c0, for each of the ten contacts of r0, and the word of S2"

| Contacts of $r_0$ | Exponent $S$ at $k = 9$ | Word |
|---|---|---|
| 2 of the ten | 56.612 | CLEAR |
| 4 of the ten | 56.453 | CLEAR |
| 4 of the ten | 56.448 | CLEAR |

The ten contacts fall into three classes by the ring's own symmetry. All are
CLEAR: the leak would be about $e^{-22}$ of what is needed, were there two states for it to
join.

The cost of $r_0$ slipping alone, and (for G4 below) the biased ring's figures, for the
contact $c_0$ and every choice of $k$ dead rings among the nine:

| $k$ | Choices | Cost of $r_0$ slipping alone, least to greatest ($\kappa$) | Exponent $S$, least to greatest | Biased ring: static energy of each state ($\kappa$) | Word |
|---|---|---|---|---|---|
| 0 | 1 | 13.26 | 6.62 | 3.32 | OVER |
| 1 | 9 | 12.47 to 13.24 | 6.66 to 7.98 | 3.12 to 3.31 | OVER |
| 2 | 36 | 11.45 to 13.21 | 6.71 to 9.85 | 2.86 to 3.30 | OVER |
| 3 | 84 | 10.84 to 13.14 | 6.84 to 11.24 | 2.71 to 3.28 | OVER |
| 4 | 126 | 10.12 to 12.97 | 7.15 to 12.96 | 2.53 to 3.24 | OVER |
| 5 | 126 | 9.47 to 12.75 | 7.71 to 14.64 | 2.37 to 3.19 | OVER |
| 6 | 84 | 8.67 to 12.15 | 9.19 to 16.83 | 2.17 to 3.04 | OVER |
| 7 | 36 | 7.84 to 11.30 | 11.88 to 19.51 | 1.96 to 2.82 | OVER |
| 8 | 9 | 6.30 to 8.11 | 21.92 to 25.13 | 1.57 to 2.03 | OVER |
| 9 | 1 | 0.00 | 56.61 | 0.00 | CLEAR |

*Extra.* Over all ten contacts of $r_0$ the ranges are a little wider: at $k = 8$ the cost
runs from 6.22 to $8.12\,\kappa$ and the exponent from 21.6 to 25.2.

### D. A ring fully alone

- Frozen (D1): "D1 the medium with r0 fully alone has no second state, by the test of B1 on the block of 256 spheres"

**Holds**: greatest common divisor 1 after 11 minors of size 117.

- Frozen (D2): "D2 report: the exponent of r0 fully alone, the hop from the one-angle formula, and the number of motions of the contacts left with no restoring force by the cut"

With all 50 neighbours dead, no contact of $r_0$ lies in another live ring, and
$r_0$ slips at a cost of $0\,\kappa$. Its exponent is 34.0349, the lone ring's
figure exactly, AT THE BOUND. The hop from the one-angle formula is $3.0454\times10^{-15}\ \hbar c/d$
(exact one-angle value $3.0461\times10^{-15}$), 2.35 times $R_{max}$. The cut leaves 9
further motions of the contacts with no restoring force. As declared before freezing, the
slip returns the ring to the same state. A ring alone has one well in each turn. Its leak moves
its lowest level and makes no pair.

### E. A missing contact

- Frozen (E1): "E1 a missing contact frees no ring: with c0 and its ten rings removed, no remaining ring that shares a contact with a removed ring slips alone at a static cost below 1e-9 kappa, on the block of 256 spheres"

**Holds.** Removing $c_0$ removes its 10 rings. Of the remaining rings, 130
share a contact with a removed ring. None slips alone below $10.93\,\kappa$.

- Frozen (E2): "E2 the medium with a missing contact has no second state, by the test of B1 on the block of 256 spheres"

**Holds**: greatest common divisor 1 after 6 minors of size 125.

- Frozen (E3): "E3 report: with a missing contact, the least static cost of one remaining ring slipping alone and where that ring lies"

The least is $10.93\,\kappa$, at 4 rings. Each passes through one of the
two spheres that the missing contact joined, by that sphere's other two contacts, and
touches all ten removed rings. That is 18% below the cost in the whole medium. The
greatest among the rim rings is $13.24\,\kappa$.

### F. A missing sphere

- Frozen (F1): "F1 a missing sphere frees no ring: with one sphere of r0, its three contacts and every ring through them removed, no remaining ring that shares a contact with a removed ring slips alone at a static cost below 1e-9 kappa, on the block of 256 spheres"

**Holds.** Removing one sphere removes its 3 contacts and the 15 rings
through it. 147 remaining rings share a contact with a removed ring. None slips alone
below $10.87\,\kappa$.

- Frozen (F2): "F2 the medium with a missing sphere has no second state, by the test of B1 on the block of 256 spheres"

**Holds**: greatest common divisor 1 after 2 minors of size 124.

- Frozen (F3): "F3 report: with a missing sphere, the least static cost of one remaining ring slipping alone and where that ring lies"

The least is $10.87\,\kappa$, at 6 rings. Each passes through one of the
three spheres next to the missing one and touches ten of the fifteen removed rings. That is
18% below the cost in the whole medium.

So a hole in the net, of one contact or one sphere, lowers the cost of a slip at its rim by
about 18% and frees nothing.

### G. A ring biased at half a turn (the flywheel reading)

- Frozen (G1): "G1 two lowest states: with f = 1/2 on r0, the patterns j = 0 and j = -1 on r0 with every other ring at zero have equal static energy within 1e-9 kappa, and no pattern with r0 at 0 or -1 and at most three of its fifty neighbours at plus or minus one has lower static energy, on the block of 256 spheres"

**Holds.** The two states cost $3.3156\,\kappa$ and $3.3156\,\kappa$, equal to the last
digit. With neighbours slipped as well the least are $13.34\,\kappa$ (one neighbour),
$18.45\,\kappa$ (two) and $21.01\,\kappa$ (three), all higher. So no slip of up to
three neighbours relieves the bias. I had only leaned towards this.

- Frozen (G2): "G2 the straight path: on the straight line in the contact angles between those two settled states, no ring other than r0 comes within 1e-6 of a turn of half a turn from its whole number, on the block of 256 spheres"

**Holds.** Along the straight line between the two settled states no other ring moves more
than 0.082 of a turn from its whole number, so the nearest any comes to half a turn is
0.418 of a turn. The exponent formula applies.

- Frozen (G3): "G3 report: for the biased ring, the static energy of each of the two states, the exponent S on blocks of 256, 500 and 864 spheres, and the word of S2"

| Block | Static energy of each state | Exponent $S$ | $e^{-S}$ | $e^{-S}/R_{max}$ | Word |
|---|---|---|---|---|---|
| 256 spheres | $3.3156\,\kappa = 6.392\ \hbar c/d$ | 6.6215 | $1.33\times10^{-3}$ | $1.03\times10^{12}$ | OVER |
| 500 spheres | $3.3030\,\kappa = 6.367\ \hbar c/d$ | 6.7694 | $1.15\times10^{-3}$ | $8.86\times10^{11}$ | OVER |
| 864 spheres | $3.2975\,\kappa = 6.357\ \hbar c/d$ | 6.8497 | $1.06\times10^{-3}$ | $8.18\times10^{11}$ | OVER |

Without bound the static energy is $\pi^2\kappa/3 = 3.2899\,\kappa$. *Extra, a fit of
mine:* the three exponents follow a correction that falls as one over the square of the
block's side (fixed from 500 and 864 spheres, it returns the 256 figure as 6.6215
against 6.6215), and on that fit the exponent without bound is 7.03. Still OVER.

If the electron's rest energy were this leak, the grain would be of order
$5\times10^{-16}$ m (front factor not computed), against the bound of $5.005\times10^{-28}$ m.

- Frozen (G4): "G4 report: for the biased ring with k of the nine other rings through c0 dead, k = 0 to 9 and every choice, the least and greatest static energy and exponent on the block of 256 spheres"

The table under C3 above holds these figures for $c_0$: the static energy of each state is
a quarter of the cost of the slip in the cut medium, and the exponent is the same as the
slip's. With no ring dead the energy is $3.3156\,\kappa$ and the exponent 6.62. With
eight dead the energy is 1.57 to $2.03\,\kappa$ and the exponent 21.9 to
25.1. With nine dead the energy is zero and the exponent 56.6; there the bias
means nothing, because the freed contact absorbs it, and the two states are one. *Not
tested for the members with dead rings:* the second half of G1 and the path test G2.

### I. A pole that moves

- Frozen (I1): "I1 report: the exponent for one unit of cell count to pass between the two cells that share r0, on the block of 256 spheres"

6.6215, the same as G3 on that block, as declared: both are a slip of $r_0$ alone. It
is the exponent for a unit of cell count to step from one cell to the next, so it joins
two places and is a move, not a pair of senses. Its word is OVER. The pole's static weight
($29.8\ \hbar c/d$, from the lock step) is the obstacle there, as before. *Not
tested:* the path test for a ring already strained by the pole's own field.

## 3. The rules for the whole step

- Frozen (S1): "S1 FOUND IN FORM if some candidate on the list gives two different states of equal static energy by a symmetry and not by a chosen value, at one place, exchanged by reversing the sense round r0, joined by a slip of r0 alone, with an exponent that holds no number beyond alpha; otherwise NOT FOUND, with what each candidate lacks"

**FOUND IN FORM, by G alone.** Against the five requirements:

| Requirement | A, B | C at nine | D | E, F | G | I |
|---|---|---|---|---|---|---|
| two different states | no | no | no | no | yes | yes |
| equal by a symmetry, not a chosen value | n/a | n/a | n/a | n/a | yes: reversing every angle sends a half-turn bias to itself | yes: the net's own shift, in the medium without bound |
| at one place | n/a | n/a | n/a | n/a | yes | no |
| exchanged by reversing the sense round $r_0$ | n/a | n/a | n/a | n/a | yes | no |
| joined by a slip of $r_0$ alone | no slip is free | the slip is free | the slip is free | no slip is free | yes | yes |
| exponent holds nothing beyond $\alpha$ | n/a | yes | yes | n/a | yes | yes |

G meets the letter of S1. It does so only as a half-turn bias, which the medium does not
supply.

- Frozen (S2): "S2 reach, a word and never a pass: for an exponent S the word is OVER if S is at or below 29.674, AT THE BOUND if S lies between 29.674 and 38.885, and CLEAR if S is at or above 38.885; these are a factor of 100 either side of R_max, because the factor in front of the exponential is not computed for many angles"

| Candidate | Exponent | Word |
|---|---|---|
| G, I | 6.62 to 6.85 | OVER |
| D | 34.0349 | AT THE BOUND |
| C at nine | 56.4 to 56.6 | CLEAR |
| G4, any eight or fewer dead | 6.62 to 25.2 | OVER |

The words are a factor of 100 either side of $R_{max}$: OVER at or below 29.674, CLEAR
at or above 38.885.

## 4. Against what I wrote before computing

| Line | Expected | Found |
|---|---|---|
| A2 | holds | holds |
| B1 | holds | holds; on 256 spheres by the frozen fallback, on 500 directly |
| C1 | holds | holds |
| C2, D1, E2, F2 | hold | hold |
| C3 | CLEAR, near 108 | CLEAR, but 56.4 to 56.6: **the figure was wrong by a factor of 1.9** |
| E1, F1 | hold; a hole lowers the rim cost and does not remove it | hold; lowered by 18% and 18% |
| G1 | leans to hold | holds |
| G2 | holds | holds |
| G3 | OVER, near 8, about $10^{11}$ times too strong | OVER, 6.62 to 6.85: about $10^{12}$ times |
| G4 | rises from near 8 to near 108; some member passes through the band | rises from 6.62 to 25.2, then jumps to 56.4; **no member is in the band** |
| I1 | same exponent as G3 | the same |
| S1 | FOUND IN FORM, by G alone, as hardware put in by hand | the same |

Why the head estimate for C3 was wrong. With nine rings dead, the freed contact lies in one
live ring, and I took the square root of that one. The exponent is an entry of the square
root of the whole table, which is never more than the square root of the entry and here is
about half of it: the ring's other nine contacts move too, and share the motion. The
lesson is the one already on this branch's list: a remembered or head figure is checked
against the exact answer before it is leaned on. The band expectation followed from that
wrong figure.

## 5. What it means (*Mine*; hypotheses, not rulings)

**The trade is structural.** In this medium the ring energy does two jobs at once. It is
what makes one ring's whole number a fact about the state, and it is what a slip must pay.
Remove it round a ring and the slip is free and changes nothing. Keep it and the slip
changes the state and costs between $6.22$ and $13.26\,\kappa$, which is 12
to 26 $\hbar c/d$.

**A bias splits the two jobs, at a price.** With half a turn built into one ring, its two
senses are different states of equal energy however strong the neighbours' grip. But the
grip that keeps them different also holds the two states close together in the contacts'
angles, so the barrier between them is thin: exponent 7, not 34. Loosening the grip
thickens the barrier only up to 25, and the next step dissolves the pair.

**What would have to be true for a leak at one ring to give the electron's weight.** All
of these at once, and no candidate on the list has more than two:

1. two states equal by symmetry (here: only the bias gives it);
2. an exponent near 34.2794 (here: only the ring fully alone has it);
3. no static energy standing above the medium at rest (here: only the freed rings have it);
4. a source for whatever is added that is not put in by hand.

**Where this leaves the leak route.** The big-ratio note listed three things a leak law
could need: a ring that can slip alone, a sea that ends on a surface, or a coupling that
grows with distance. The first is now worked at one ring of this medium, and it is not
there without hardware put in by hand. The other two are untested.

**On the flywheel.** The result agrees with the check of 12-23 from a different side. A
ring holding a current either way is a real two-state object on this net once it has a
half turn built in, as a superconducting ring is at half a flux quantum (*Standard*, from
memory, not retrieved today). What it cannot do here is weigh little: its two senses are
joined too easily, and the bias itself stores energy at the grain's full level.

## 6. What is open with Grant after this step

Nothing here asks for a ruling by itself. The standing list is unchanged (it is in §11 of
the equations note of today). Two things this step adds to it:

- whether a built-in half turn on a ring is something he wants considered as hardware at
  all. It is the only candidate that gave two states, and it is put in by hand.
- his cage round a trapped sphere was left off this step's list because the energy of the
  new short loops needs a rule, and that rule is his to choose.

## 7. Method notes

- Blocks of 256, 500 and 864 spheres, closed on themselves, from the ring table of
  the big-ratio step.
- Projectors and exponents from the eigenvalues of the fixed symmetric tables, eigenvalues
  below $10^{-9}$ counted as zero. The two forms of the exponent at nine dead rings (by
  rings and by contacts) agree: 56.612037 and 56.612037.
- Determinants in whole-number arithmetic with no rounding (fraction-free elimination).
- Nothing was stepped in time and no engine code was used.
- Every figure above is filled from the stored output by script. The scripts and outputs
  are kept with the project's working files, outside the repository.
- Un-audited: the scripts and this note are mine and have had no second reader.
