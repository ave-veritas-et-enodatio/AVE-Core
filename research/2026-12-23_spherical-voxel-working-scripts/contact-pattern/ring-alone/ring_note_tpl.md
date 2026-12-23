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
($\kappa = {{kap}}\ \hbar c/d$). The exponent $S$ is the one in $e^{-S}$; the number to
reach is $S_{min} = {{S_min}}$, and the words are those of the frozen rule S2.

| Candidate | Does the ring slip alone at no cost? | Does the slip join two different states? | Exponent and its word | Outcome |
|---|---|---|---|---|
| A, B. The medium as it stands | no: ${{a0}}\,\kappa$ alone, more with up to three neighbours | there is no second state at rest | none | nothing to leak between |
| C. Up to eight of the nine other rings through one contact made dead | no: at least ${{c8min}}\,\kappa$ | not reached | none | not freed |
| C. All nine dead | yes | no: the slip is a whole turn of the freed contact | {{c3lo}} to {{c3hi}}, CLEAR | free, and joins a state to itself |
| D. All fifty neighbours dead | yes | no | {{S10}}, AT THE BOUND | free, and joins a state to itself |
| E. A missing contact | no: the cheapest ring at the rim costs ${{e_least}}\,\kappa$ | no second state | none | a hole frees nothing |
| F. A missing sphere | no: the cheapest ring at the rim costs ${{f_least}}\,\kappa$ | no second state | none | a hole frees nothing |
| G. A half-turn bias on the ring (the flywheel reading) | yes: its two senses have equal energy | **yes** | {{g256}} to {{g864}}, OVER | **two states in form; fails in size** |
| I. A pole stepping between the ring's two cells | not tested as a cost | two places, not two senses | {{g256}}, OVER | a move, not a pair |

**Four things worth Grant's attention.**

1. **Free and two-state pull against each other, and now there are numbers on it.** What
   makes a state different after a slip is the grip of the neighbouring rings, and that
   grip is the cost of the slip. Killing the neighbours one at a time lowers the cost from
   ${{a0}}\,\kappa$ only to ${{c8min}}\,\kappa$ at eight of nine, and to zero at nine. At
   nine the ring is free and its two states have become one. No cut on the list gives both.
2. **The flywheel reading works in form and fails in size, three ways.** A ring given a
   built-in half turn does hold a current one way or the other, the two senses have equal
   energy by symmetry, and a slip of that ring alone joins them. But (a) the leak between
   them has exponent {{g256}} to {{g864}} where {{S_min}} is needed, so the energy it sets
   is about $10^{12}$ times too large; (b) each of the two states stands ${{gE}}\,\kappa =
   {{gEh}}\ \hbar c/d$ above the medium at rest, about ${{gEe}}$ electron rest energies at
   the largest grain allowed; (c) nothing in the medium supplies the half turn. It is half
   a unit of cell count in each of two cells, put in by hand, and it does not move.
3. **Nothing in the family lands near the number.** With the bias on and the neighbours
   through one contact killed in every combination ({{fam_n}} cases over the ring's ten
   contacts), the exponent runs from {{g256}} up to {{fam_lo}}, then jumps to {{fam_hi}}
   when the last one dies. No case lies in the band {{S_over}} to {{S_clear}}. I had
   expected one to pass through it. The only exponent on the list near $S_{min}$ is the
   ring fully alone, which has one state.
4. **All eleven frozen tests hold, and three of my advance figures were wrong.** The tests
   are mostly of the form "the medium does not have this", so holding means the thing
   sought is absent. My estimate by head of the exponent with nine dead rings was about
   108; it is {{c3lo}} to {{c3hi}}. My estimate for the biased ring was about 8; it is
   {{g256}} to {{g864}}. And the band, as in point 3. All three are set out in §4.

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
| 1. Cost of one ring slipping alone, 256 spheres | $13.262\,\kappa$ | ${{c256}}\,\kappa$ (the same for every ring to ${{c_spread}}\,\kappa$) |
| 1. The same, 500 spheres | $13.212\,\kappa$ | ${{c500}}\,\kappa$ |
| 1. Without bound | $(2\pi)^2\kappa/3 = 13.159\,\kappa$ | 864 spheres give ${{c864}}\,\kappa$ |
| 2. A whole turn of one contact is free | cost zero | greatest cost over every contact ${{ctl2}}\,\kappa$; it is ten rings in every case |
| 2. Its exponent | 193.5 | {{Sc256}}, {{Sc500}}, {{Sc864}} on 256, 500, 864 spheres (the earlier figure was on 864) |
| 3. A ring of ten alone | $S = 34.0349$; hop $3.0461\times10^{-15}\ \hbar c/d$, 2.35 times $R_{max}$ | $S = {{S10}}$; hop ${{hope}}$, {{hopR}} times $R_{max}$ |
| 4. Rank of the ring table | 126 and 248 | {{rank256}} and {{rank500}} (and {{rank864}} on 864) |

On control 3: the earlier figure is the exact one-angle hop. The one-angle formula gives
${{hopf}}$, which is ${{hopdiff}}\%$ lower. Both are reproduced. Items 5 and 6 of the
prereg's §6 were also checked: the rank of the table counted in halves (modulo 2) is
{{rank2}} on 256 spheres, equal to its rank, and the fifty neighbours of a ring share
contacts with it as {{nb5}}, {{nb3}}, {{nb2}} and {{nb1}} (five, three, two, one). The
earlier "cheapest two rings, $19.83\,\kappa$" was on 864 spheres, where this script gives
${{two864}}\,\kappa$; on 256 spheres it is ${{two256}}\,\kappa$.

## 2. Each frozen line and its outcome

### A. The medium as it stands, one ring and a few neighbours

[[FROZEN:A2]]

**Holds.** Every choice of up to three of the fifty neighbours with every choice of signs
was costed ({{a_npat}} patterns), at three rings of the block. The costs agree across the
three rings to thirteen digits.

[[FROZEN:A3]]

| Pattern | Least static cost |
|---|---|
| $r_0$ alone | ${{a0}}\,\kappa$ |
| $r_0$ and one neighbour | ${{a1}}\,\kappa$ (a neighbour that shares five contacts) |
| $r_0$ and two neighbours | ${{a2}}\,\kappa$ (both share five contacts) |
| $r_0$ and three neighbours | ${{a3}}\,\kappa$ (one shares five; the others share five or two, several shapes tie) |

The least is $r_0$ alone. Adding neighbours raises the cost. The free slip of ten rings
together (control 2) is not approached by small groups: the cost climbs first.

### B. Is there a second state at rest?

[[FROZEN:B1]]

**Holds**, by the frozen rule, in two different ways on the two blocks.

- On 500 spheres the greatest common divisor of the determinants reached 1 after
  {{b500n}} minors of size {{rank500}}.
- On 256 spheres all {{b256n}} minors sampled had even determinants, with greatest common
  divisor {{b256g}}. The frozen rule for that case is to compare the rank of the table
  modulo each prime dividing it with its rank over the fractions. Modulo 2 the rank is
  {{rank2}}, the same as over the fractions, so there is no drop and no second state.
- *Extra.* To have the direct form on 256 spheres as well, one further minor was chosen by
  elimination modulo 2 and not at random. Its determinant is {{oddd}}. With it the greatest
  common divisor is 1.

That the random sample on 256 spheres was all even while the true answer is 1 is a fact
about that way of sampling on a block of even side. It did not change the outcome, and the
fallback was frozen for this case.

### C. Dead rings round one contact

[[FROZEN:C1]]

**Holds**, for each of the ten contacts of $r_0$ and every choice of dead rings (512
choices at each contact).

[[FROZEN:C2]]

**Holds**: greatest common divisor 1 after {{c2n}} minors. *Extra:* the same test at each
of the ten contacts of $r_0$ gives 1 every time, and in every one the column of the freed
contact in the cut table is $r_0$ alone. So the slip of $r_0$ is a whole turn of that
contact, and the state after it is the state before it.

[[FROZEN:C3]]

| Contacts of $r_0$ | Exponent $S$ at $k = 9$ | Word |
|---|---|---|
{{c3_rows}}

The ten contacts fall into three classes by the ring's own symmetry. All are
CLEAR: the leak would be about $e^{-22}$ of what is needed, were there two states for it to
join.

The cost of $r_0$ slipping alone, and (for G4 below) the biased ring's figures, for the
contact $c_0$ and every choice of $k$ dead rings among the nine:

| $k$ | Choices | Cost of $r_0$ slipping alone, least to greatest ($\kappa$) | Exponent $S$, least to greatest | Biased ring: static energy of each state ($\kappa$) | Word |
|---|---|---|---|---|---|
{{fam_rows}}

*Extra.* Over all ten contacts of $r_0$ the ranges are a little wider: at $k = 8$ the cost
runs from {{c8min}} to ${{c8max}}\,\kappa$ and the exponent from {{fam8lo}} to {{fam_lo}}.

### D. A ring fully alone

[[FROZEN:D1]]

**Holds**: greatest common divisor 1 after {{d1n}} minors of size {{d_rank}}.

[[FROZEN:D2]]

With all {{d_nb}} neighbours dead, no contact of $r_0$ lies in another live ring, and
$r_0$ slips at a cost of ${{d_cost}}\,\kappa$. Its exponent is {{S10}}, the lone ring's
figure exactly, AT THE BOUND. The hop from the one-angle formula is ${{hopf}}\ \hbar c/d$
(exact one-angle value ${{hope}}$), {{hopR}} times $R_{max}$. The cut leaves {{d_free}}
further motions of the contacts with no restoring force. As declared before freezing, the
slip returns the ring to the same state. A ring alone has one well in each turn. Its leak moves
its lowest level and makes no pair.

### E. A missing contact

[[FROZEN:E1]]

**Holds.** Removing $c_0$ removes its {{e_dead}} rings. Of the remaining rings, {{e_rim}}
share a contact with a removed ring. None slips alone below ${{e_least}}\,\kappa$.

[[FROZEN:E2]]

**Holds**: greatest common divisor 1 after {{e2n}} minors of size {{e_rank}}.

[[FROZEN:E3]]

The least is ${{e_least}}\,\kappa$, at {{e_least_n}} rings. Each passes through one of the
two spheres that the missing contact joined, by that sphere's other two contacts, and
touches all ten removed rings. That is {{e_drop}}% below the cost in the whole medium. The
greatest among the rim rings is ${{e_most}}\,\kappa$.

### F. A missing sphere

[[FROZEN:F1]]

**Holds.** Removing one sphere removes its {{f_deadc}} contacts and the {{f_dead}} rings
through it. {{f_rim}} remaining rings share a contact with a removed ring. None slips alone
below ${{f_least}}\,\kappa$.

[[FROZEN:F2]]

**Holds**: greatest common divisor 1 after {{f2n}} minors of size {{f_rank}}.

[[FROZEN:F3]]

The least is ${{f_least}}\,\kappa$, at {{f_least_n}} rings. Each passes through one of the
three spheres next to the missing one and touches ten of the fifteen removed rings. That is
{{f_drop}}% below the cost in the whole medium.

So a hole in the net, of one contact or one sphere, lowers the cost of a slip at its rim by
about 18% and frees nothing.

### G. A ring biased at half a turn (the flywheel reading)

[[FROZEN:G1]]

**Holds.** The two states cost ${{g1a}}\,\kappa$ and ${{g1b}}\,\kappa$, equal to the last
digit. With neighbours slipped as well the least are ${{g1n1}}\,\kappa$ (one neighbour),
${{g1n2}}\,\kappa$ (two) and ${{g1n3}}\,\kappa$ (three), all higher. So no slip of up to
three neighbours relieves the bias. I had only leaned towards this.

[[FROZEN:G2]]

**Holds.** Along the straight line between the two settled states no other ring moves more
than {{g2exc}} of a turn from its whole number, so the nearest any comes to half a turn is
{{g2near}} of a turn. The exponent formula applies.

[[FROZEN:G3]]

| Block | Static energy of each state | Exponent $S$ | $e^{-S}$ | $e^{-S}/R_{max}$ | Word |
|---|---|---|---|---|---|
{{g3_rows}}

Without bound the static energy is $\pi^2\kappa/3 = {{gEinf}}\,\kappa$. *Extra, a fit of
mine:* the three exponents follow a correction that falls as one over the square of the
block's side (fixed from 500 and 864 spheres, it returns the 256 figure as {{g_fit4}}
against {{g256l}}), and on that fit the exponent without bound is {{g_inf}}. Still OVER.

If the electron's rest energy were this leak, the grain would be of order
${{g_grain}}$ m (front factor not computed), against the bound of ${{d_max}}$ m.

[[FROZEN:G4]]

The table under C3 above holds these figures for $c_0$: the static energy of each state is
a quarter of the cost of the slip in the cut medium, and the exponent is the same as the
slip's. With no ring dead the energy is ${{g1a}}\,\kappa$ and the exponent {{g256}}. With
eight dead the energy is {{g8Elo}} to ${{g8Ehi}}\,\kappa$ and the exponent {{g8Slo}} to
{{g8Shi}}. With nine dead the energy is zero and the exponent {{g9Slo}}; there the bias
means nothing, because the freed contact absorbs it, and the two states are one. *Not
tested for the members with dead rings:* the second half of G1 and the path test G2.

### I. A pole that moves

[[FROZEN:I1]]

{{g256l}}, the same as G3 on that block, as declared: both are a slip of $r_0$ alone. It
is the exponent for a unit of cell count to step from one cell to the next, so it joins
two places and is a move, not a pair of senses. Its word is OVER. The pole's static weight
(${{pole_w}}\ \hbar c/d$, from the lock step) is the obstacle there, as before. *Not
tested:* the path test for a ring already strained by the pole's own field.

## 3. The rules for the whole step

[[FROZEN:S1]]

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

[[FROZEN:S2]]

| Candidate | Exponent | Word |
|---|---|---|
| G, I | {{g256}} to {{g864}} | OVER |
| D | {{S10}} | AT THE BOUND |
| C at nine | {{c3lo}} to {{c3hi}} | CLEAR |
| G4, any eight or fewer dead | {{g256}} to {{fam_lo}} | OVER |

The words are a factor of 100 either side of $R_{max}$: OVER at or below {{S_over}}, CLEAR
at or above {{S_clear}}.

## 4. Against what I wrote before computing

| Line | Expected | Found |
|---|---|---|
| A2 | holds | holds |
| B1 | holds | holds; on 256 spheres by the frozen fallback, on 500 directly |
| C1 | holds | holds |
| C2, D1, E2, F2 | hold | hold |
| C3 | CLEAR, near 108 | CLEAR, but {{c3lo}} to {{c3hi}}: **the figure was wrong by a factor of {{c3fac}}** |
| E1, F1 | hold; a hole lowers the rim cost and does not remove it | hold; lowered by {{e_drop}}% and {{f_drop}}% |
| G1 | leans to hold | holds |
| G2 | holds | holds |
| G3 | OVER, near 8, about $10^{11}$ times too strong | OVER, {{g256}} to {{g864}}: about $10^{12}$ times |
| G4 | rises from near 8 to near 108; some member passes through the band | rises from {{g256}} to {{fam_lo}}, then jumps to {{fam_hi}}; **no member is in the band** |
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
changes the state and costs between ${{c8min}}$ and ${{a0}}\,\kappa$, which is {{c8minh}}
to {{a0h}} $\hbar c/d$.

**A bias splits the two jobs, at a price.** With half a turn built into one ring, its two
senses are different states of equal energy however strong the neighbours' grip. But the
grip that keeps them different also holds the two states close together in the contacts'
angles, so the barrier between them is thin: exponent 7, not 34. Loosening the grip
thickens the barrier only up to 25, and the next step dissolves the pair.

**What would have to be true for a leak at one ring to give the electron's weight.** All
of these at once, and no candidate on the list has more than two:

1. two states equal by symmetry (here: only the bias gives it);
2. an exponent near {{S_min}} (here: only the ring fully alone has it);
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

- Blocks of {{N4}}, {{N5}} and {{N6}} spheres, closed on themselves, from the ring table of
  the big-ratio step.
- Projectors and exponents from the eigenvalues of the fixed symmetric tables, eigenvalues
  below $10^{-9}$ counted as zero. The two forms of the exponent at nine dead rings (by
  rings and by contacts) agree: {{sc_ring}} and {{sc_contact}}.
- Determinants in whole-number arithmetic with no rounding (fraction-free elimination).
- Nothing was stepped in time and no engine code was used.
- Every figure above is filled from the stored output by script. The scripts and outputs
  are kept with the project's working files, outside the repository.
- Un-audited: the scripts and this note are mine and have had no second reader.
