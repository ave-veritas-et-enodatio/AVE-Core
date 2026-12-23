# A trapped wave on the inner voxel's surface: each kind of wave gets a lowest whole number from the cage and no scale; the cage of seven alone does not push back; neighbouring patterns weigh nearly alike

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Ranks and null vectors of fixed tables
of surface harmonics at fixed contact points, exact rational algebra, quadrature, and
static searches for a direction or a least value. No engine code, nothing stepped in
time, no KB or manuscript edit, no claim minted, no matrix row, no status changed.

Prereg-file: research/2026-12-23_a-trapped-wave-on-the-inner-voxels-surface-the-object-defined-before-any-test_prereg.md
Prereg-commit: e9033f02309e3369aa0ad346987c2c815b05ab4d

**What this is.** The result of the paper step Grant asked for in typed words on
2026-12-23 ("Yes let’s pursue this next, Les define") and widened three times in spoken
words the same hour. The definition fixed tests P1 to P10 in commit `91c7395`, and
Q1 to Q3 in a dated section added before any test was worked (the commit named above).
The definition declares that P1, P2, P3, P6, P7 and P9 were expected by head, so their
holding confirms that reasoning and is not a discovery. What was not known beforehand:
the figures of P4 and P5, what eight round one does in P6, the size of the moves in P6,
the figures of Q3, and that Q2 would fail. Every figure below is filled by script from
stored output.

**Tags.** Kind: counts and rates of the wave patterns of a defined object. Where: the
surface of one sphere inside a cage of seven to nine spheres (local, three grains
across). How fast: rates in units of the surface speed over the radius, which is not
derived; at rest. How strong: small signal; the balance of pushes is second order in the
wave's strength. Depends on our net: not on the net; the srs net has no trapped sphere.

**Labels.** *Grant*, *Mine*, *Standard*, *Exact*: as in the other notes on this branch.
An **untouched** pattern has no motion at any contact. **Twisting**, **mixed** and **one
number** are the kinds of wave of the definition's section 9. The **antiprism** is six
round one in two triangles on opposite sides, the smallest full lock found so far.

## 0. Verdict

By the rule fixed beforehand: **THE CAGE PICKS A WHOLE NUMBER AND NO SCALE, AND THE CAGE ALONE DOES NOT PUSH BACK.**

The second verdict line, on the kinds, is **not awarded by its letter**: Q2 fails in one
arrangement of 201. The cause was found afterwards and is in §4. The table of kinds is
given in §3, as that line's rule asks when Q2 fails.

In plain words:

1. Each kind of wave has patterns the cage does not touch. The cage decides the lowest
   whole number at which they begin, by how many contacts it has and whether they sit
   opposite one another, and it decides nothing else.
2. No scale comes out. Every rate is a pure number times the surface speed over the
   radius.
3. The cage of seven taken alone takes up a swelling of the trapped sphere with no force
   at any contact, in 201 of 201 arrangements. Eight round one, which
   is not locked, does push back, in 201 of 201.
4. Neighbouring patterns weigh nearly alike: ratios of 1.1 to 1.4 between next levels,
   whatever the bulk pushes with. Nothing here is near the muon's 206.77.
5. The moving-pattern test P10 is not yet applicable, and is not counted as passed.

## 1. Asked while this was being worked

*Grant* (typed, 2026-12-23 14:34Z): "That last major sentence, rolling grips squeezing as
much as twisting… Is that not how inductance and capacitance scales relatively linear
together?"

Answered (*mine*): not the same fact, though a true one sits beside it. That rolling
holds squeezing as much as twisting is a statement about the contact: a spot of the
surface that cannot slide cannot move along the surface in any direction, so the contact
ends both kinds of wave alike. How inductance and capacitance grow with size is a
statement about the cavity: for any one kind, their product grows as the size squared,
so the rate falls as one over the size (in a line or a cell each grows with the length,
as $\mu_0\ell$ and $\epsilon_0\ell$ do in the corpus). That is the rule the balance of
pushes uses, and it holds for every kind. Where the two kinds differ, in those terms:
they move one surface, so they share one inertia, one inductance; twisting leans on the
shear stiffness and squeezing on the area stiffness, two capacitances. Their ratio is
the pure number $\kappa$ of §3. **Open: what, if anything, fixes $\kappa$.**

*Grant* (spoken, machine-transcribed; may be misheard; 14:44Z to 14:45Z): "With the wave
pattern of the 7, not including the inner voxel, right, only on the outside of the
spheres, not on the total surfaces of them."; "Or would it encapsulate all of them except
where the contact points are made?"; "And that's if it was the exclusion of the inner
voxels -1 coefficient of reflection, right? Like, I don't know if there's some boundary
conditions where, because we have to have lossless propagation, right? So if our outer
surfaces don't make contact with any of the other spheres that it's gliding through, then
there would have to be some sort of repelling force. Or basically what we're saying is
the -1 coefficient of reflection of Pauli exclusion. What would that imply for the inner
voxel versus the outer voxels of our hypothetical electron here?" He was answered: the
whole surface of each sphere, with the contacts as pins; that $-1$ means a node at the
wall, which for the inner voxel fixes its patterns; that the bulk-facing sides of the
outer seven would be mirrors off which the bulk's waves bounce and press inward; and
that Pauli's sign comes from swapping two electrons, so that tying it to a reflection is
a hypothesis. He said: "Fair enough. Let's also make sure we've been documenting
appropriately."

Those answers, checked (*mine*). None of this is tested in this note.

- **The whole surface: right.** A closed surface has no edge between an outward side and
  an inward side, so nothing keeps a wave to one of them; the contacts are spots that
  are held. In the definition the cage spheres are rigid and carry no wave; a wave on
  them is a variant that is not defined. By head only: an outer sphere of seven round
  one has three contacts inside the cage, so by the counts of §2 its lowest untouched
  patterns would be at level 3 (twisting) and level 2 (one number) if those three were
  all that touched it. It also touches the bulk, which is not defined, so no count can
  be given.
- **$-1$ and a node: right, and already in the definition** (its O4 puts his "short" at
  each contact). The untouched patterns of this result are exactly the patterns with a
  node at every contact. They pass nothing through a contact, so in the small-signal
  model they lose nothing.
- **Mirrors pressed inward by the bulk's waves: not to be assumed.** A wave thrown back
  by a wall does press on it (*standard*). Which way the sum presses depends on what
  waves there are inside and outside. The nearest published case is a warning:
  Casimir's model of the electron as a conducting shell held together by the pressure of
  the vacuum's own waves, and Boyer's calculation of it (Phys. Rev. 174, 1764 (1968); a
  lecture page retrieved 2026-12-23), which gave the coefficient 0.09235 with the sign
  opposite to the one presumed; I recall that as the shell being pushed outward. So this
  is one candidate for what the bulk pushes with, and it has to be derived.
- **Exclusion as a reflection of $-1$: a hypothesis, with one exact case behind it.**
  Pauli's sign is the sign under the exchange of two like particles (*standard*). In one
  dimension the two are the same thing: particles that throw one another back with $-1$
  behave exactly as excluded ones (*standard*, from memory: Girardeau 1960). In three
  dimensions they are not, since two particles can pass round one another. On this
  branch the sign that gives exclusion was put in by hand (the result of 2026-12-22).
- **Gliding without loss** is the moving pattern, which is not defined: test P10.

## 2. The tests, one by one

- Frozen (P1): "P1 seven round one, the count: with the trapped sphere's seven contacts held as points, the number of untouched patterns at level l is max(0, 2l + 1 - 14) in reading V and max(0, 2l + 1 - 7) in reading S, for l = 1 to 12 and every one of the 201 arrangements; so the lowest untouched pattern is single and at l = 7 in reading V, and in reading S there are two at l = 4"

**Holds.** Untouched patterns at levels 1 to 12, twisting: 0, 0, 0, 0, 0, 0, 1, 3, 5, 7, 9, 11; one number:
0, 0, 0, 2, 4, 6, 8, 10, 12, 14, 16, 18; the same in 201 of 201 and 201 of 201 arrangements.

- Frozen (P2): "P2 two triangles, the count: for the antiprism, whose six contacts are three opposite pairs, the number of untouched patterns at level l is max(0, 2l + 1 - 6) in reading V and max(0, 2l + 1 - 3) in reading S, for l = 1 to 12; so the lowest is single and at l = 3 in reading V, and in reading S there are two at l = 2; for the prism, whose contacts are not opposite, the counts found are reported"

**Holds.** Antiprism, twisting: 0, 0, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19; one number: 0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22.
The prism, whose contacts are not opposite, has twisting: 0, 0, 0, 0, 0, 1, 3, 5, 7, 9, 11, 13; one number:
0, 0, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19; so its lowest are level 6 and level 3. (Whether the prism locks was not
tested; it is here only to show what opposite contacts do.) Eight round one, for
comparison: twisting 0, 0, 0, 0, 0, 0, 0, 1, 3, 5, 7, 9; one number 0, 0, 0, 1, 3, 5, 7, 9, 11, 13, 15, 17; the same in all 201.

- Frozen (P3): "P3 the lock again: at l = 1 in reading V, which is the sphere turning as a whole, no pattern is untouched in any of these cages, as the rolling result found"

**Holds.** No untouched pattern at level 1 in 201 of 201 sevens, 201 of 201 eights, the
antiprism or the prism. (For eight this is no lock: its one free motion turns the
outer spheres and leaves the trapped one still.)

- Frozen (P4): "P4 report, the lowest untouched patterns: for seven round one (stored arrangement) and for the antiprism, in each reading, the rate in units of v/R, the pattern's share in each m about the axis that concentrates it most, and the lowest level at which two or more untouched patterns exist, so that one can travel round"

| Cage | Kind | Lowest untouched level | Patterns there | Rate in $v/R$ | Shares by waves round the best axis | Two or more from level |
|---|---|---|---|---|---|---|
| Seven round one (stored) | twisting | 7 | 1 | $\sqrt{54}$ = 7.348 | m = 0: 0.4%, m = 1: 7.6%, m = 2: 0.1%, m = 3: 76.3%, m = 4: 0.1%, m = 5: 3.2%, m = 6: 8.1%, m = 7: 4.2% | 8 (3 patterns) |
| Seven round one (stored) | one number | 4 | 2 | $\sqrt{20}$ = 4.472 | m = 0: 0.2%, m = 1: 67.7%, m = 2: 5.8%, m = 3: 10.5%, m = 4: 15.8% | 4 (2) |
| Antiprism | twisting | 3 | 1 | $\sqrt{10}$ = 3.162 | m = 0: 9.3%, m = 3: 90.7% | 4 (3) |
| Antiprism | one number | 2 | 2 | $\sqrt{6}$ = 2.449 | m = 1: 11.1%, m = 2: 88.9% | 2 (2) |

On the antiprism the best axis is its threefold axis (cosine 1.000 and 1.000). On
seven round one no axis gathers the pattern into one count of waves: the best holds
76.3% (twisting) and 67.7% (one number).

- Frozen (P5): "P5 report, how nearly the lower patterns fit: in reading V on seven round one (stored arrangement), for each level below the lowest untouched one, the least over the patterns of that level of the greatest motion at any contact, as a share of the root-mean-square motion over the surface"

| Level | Patterns | Least greatest motion at a contact, over the surface's root-mean-square motion | Least root-mean-square motion at the seven contacts, over the same |
|---|---|---|---|
| 1 | 3 | 1.11 | 0.89 |
| 2 | 5 | 0.82 | 0.74 |
| 3 | 7 | 0.40 | 0.35 |
| 4 | 9 | 0.14 | 0.12 |
| 5 | 11 | 0.12 | 0.11 |
| 6 | 13 | 0.06 | 0.04 |

So below the first untouched level there are patterns that nearly miss the contacts: at
level 6 one moves at the worst contact only 5.9% of its typical motion. The first column
comes from a static search and may not be the least there is.

- Frozen (P6): "P6 what pushes back: for seven round one taken alone, with a push and a rolling condition at every contact and the trapped sphere held still, a small swelling of the trapped sphere is taken up by the outer spheres moving and turning, with every condition met and so no force at any contact, in every one of the 201 arrangements, and the same for the antiprism; reported: the greatest move of an outer sphere for a unit of swelling, least and greatest over the arrangements, and what eight round one does, which keeps one strain alone"

**Holds, and eight does the opposite.**

| Cage, alone, trapped sphere held still | Taken up with no force | Kept strains | Greatest move of an outer sphere per unit of swelling |
|---|---|---|---|
| Seven round one (201 arrangements) | 201 of 201 (greatest remainder 2.4e-11) | 0 | 2.51 to 6566; stored arrangement 11.85 |
| Antiprism | yes (remainder 1.7e-14) | 0 | 1.225 |
| Eight round one (201 arrangements) | 0 of 201 (remainder 0.017 to 1.22 of a demand of size 2.83) | 1 | not taken up; the share of the demand that falls on its one kept strain is 0.6% to 43.2% |

- Frozen (P7): "P7 bookkeeping, the balance: with the amount of wave kept, the least energy over the size gives weights that stand as x to the power 3/4 under a steady pressure and 2/3 under a steady skin tension, and as x itself when the size cannot give; an identity, checked by exact algebra"

**Holds** (200 exact cases, 0 failures). Bookkeeping: an identity.

- Frozen (P8): "P8 report, the ratios on offer: the weights of the five lowest untouched levels over the weight of the lowest, in each of the three cases of the balance, for seven round one and for the antiprism, in each reading"

| Cage and kind | Levels | What the bulk pushes with | Weights over the lowest |
|---|---|---|---|
| Seven round one, twisting | 7, 8, 9, 10, 11 | size cannot give | 1.00 : 1.14 : 1.28 : 1.41 : 1.55 |
| Seven round one, twisting | 7, 8, 9, 10, 11 | steady pressure | 1.00 : 1.10 : 1.20 : 1.30 : 1.39 |
| Seven round one, twisting | 7, 8, 9, 10, 11 | skin tension | 1.00 : 1.09 : 1.18 : 1.26 : 1.34 |
| Seven round one, one number | 4, 5, 6, 7, 8 | size cannot give | 1.00 : 1.22 : 1.45 : 1.67 : 1.90 |
| Seven round one, one number | 4, 5, 6, 7, 8 | steady pressure | 1.00 : 1.16 : 1.32 : 1.47 : 1.62 |
| Seven round one, one number | 4, 5, 6, 7, 8 | skin tension | 1.00 : 1.14 : 1.28 : 1.41 : 1.53 |
| Antiprism, twisting | 3, 4, 5, 6, 7 | size cannot give | 1.00 : 1.34 : 1.67 : 2.00 : 2.32 |
| Antiprism, twisting | 3, 4, 5, 6, 7 | steady pressure | 1.00 : 1.25 : 1.47 : 1.68 : 1.88 |
| Antiprism, twisting | 3, 4, 5, 6, 7 | skin tension | 1.00 : 1.22 : 1.41 : 1.59 : 1.75 |
| Antiprism, one number | 2, 3, 4, 5, 6 | size cannot give | 1.00 : 1.41 : 1.83 : 2.24 : 2.65 |
| Antiprism, one number | 2, 3, 4, 5, 6 | steady pressure | 1.00 : 1.30 : 1.57 : 1.83 : 2.07 |
| Antiprism, one number | 2, 3, 4, 5, 6 | skin tension | 1.00 : 1.26 : 1.49 : 1.71 : 1.91 |

For the muon's ratio the pure number would have to be 207, 1,223 or 2,973 times
the lowest, in the three cases.

- Frozen (P9): "P9 bookkeeping, the moving box: in a world with one wave speed c, a box moving at speed u and shortened by the factor gamma along its motion has a there-and-back time gamma times its rest value both along and across the motion, so its ring slows by gamma; the wave alone, averaged over directions, has energy gamma (1 + u^2/3c^2) E_w and momentum (4/3) gamma E_w u/c^2; and with the holder of case (b) or of case (c) counted at the balance the whole has energy gamma E and momentum gamma E u/c^2, E being the whole rest energy; identities of standard relativity, checked by exact algebra"

**Holds** (20 speeds, exact; 0 failures). Bookkeeping: identities of standard relativity.

- Frozen (P10): "P10 the test a moving pattern must pass, in any step that gives it a way to move: at speed u, with gamma built from the speed of light in the bulk, its own ring timed in the frame of the medium is 1/gamma of its rest rate, and its energy is gamma times and its momentum gamma u/c^2 times its rest energy, so that its wave rate rises by gamma, each to one part in a thousand at gamma = 2 and at gamma = 30; as defined in this note the pattern has no way to move, so P10 is recorded NOT YET APPLICABLE, and is not counted as passed"

**Not yet applicable.** The pattern as defined has no way to move. Not counted as passed.

- Frozen (S1): "S1 verdict: if P1, P2 and P3 hold the verdict is THE CAGE PICKS A WHOLE NUMBER AND NO SCALE, meaning that a wave on the trapped sphere's surface has patterns the cage does not touch, the lowest of them fixed by the number and placing of the contacts, while its rate hangs on a surface speed that is not derived; if P6 also holds the verdict adds AND THE CAGE ALONE DOES NOT PUSH BACK; if P1 or P2 fails the counts found are reported first and the verdict is COUNT NOT AS EXPECTED"

- Frozen (Q1): "Q1 the rates of each kind: for a thin skin on a sphere with shear and area stiffness and no bending stiffness, the squared rates of level l in units of (v/R)^2 are (l-1)(l+2) for twisting and, for the mixed kind, the two roots of y^2 - y[(kappa+1) l(l+1) + 4 kappa - 2] + 4 kappa (l-1)(l+2) = 0, with 4 kappa alone at l = 0; checked against the skin's energy built from its strain and summed over the sphere by quadrature, for kappa = 1/2, 1 and 3 and l = 0 to 8, to one part in 10^9"

**Holds.** Worst difference 4.9e-14 over 27 cases. So the by-head rates stand.

- Frozen (Q2): "Q2 the mixed kind, the count: with a contact holding all three parts of the surface's motion, the number of untouched patterns of level l in each family is max(0, 2l + 1 - 21) on seven round one, in every one of the 201 arrangements, and max(0, 2l + 1 - 9) on the antiprism, for l = 1 to 14; so the lowest are two at l = 11 and two at l = 5"

**Fails by its letter.** As expected in 200 of 201 arrangements of seven and on the
antiprism (0, 0, 0, 0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20 at levels 1 to 14). In one arrangement the count is one
higher from level 10 on: 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 5, 7, 9. See §4.

- Frozen (Q3): "Q3 report, the ratios each kind offers: for each kind and family, the rates of the five lowest untouched levels over the lowest, on seven round one and on the antiprism, for kappa = 1/2, 1 and 3 where the kind has it; and for the lower mixed family its lowest untouched rate as a share of its ceiling"

| Cage | Kind | $\kappa$ | Five lowest untouched levels | Rates over the lowest | |
|---|---|---|---|---|---|
| Seven round one | twisting | none | 7, 8, 9, 10, 11 | 1.00 : 1.14 : 1.28 : 1.41 : 1.55 | |
| Seven round one | one number | none | 4, 5, 6, 7, 8 | 1.00 : 1.22 : 1.45 : 1.67 : 1.90 | |
| Seven round one | mixed, lower family | 0.5 | 11, 12, 13, 14 | 1.0000 : 1.0007 : 1.0012 : 1.0016 | lowest is 99.6% of its ceiling |
| Seven round one | mixed, upper family | 0.5 | 11, 12, 13, 14 | 1.00 : 1.09 : 1.18 : 1.26 | lowest upper is 12.20 times lowest lower |
| Seven round one | mixed, lower family | 1.0 | 11, 12, 13, 14 | 1.0000 : 1.0012 : 1.0021 : 1.0029 | lowest is 99.2% of its ceiling |
| Seven round one | mixed, upper family | 1.0 | 11, 12, 13, 14 | 1.00 : 1.09 : 1.17 : 1.26 | lowest upper is 11.58 times lowest lower |
| Seven round one | mixed, lower family | 3.0 | 11, 12, 13, 14 | 1.0000 : 1.0022 : 1.0040 : 1.0053 | lowest is 98.6% of its ceiling |
| Seven round one | mixed, upper family | 3.0 | 11, 12, 13, 14 | 1.00 : 1.09 : 1.17 : 1.26 | lowest upper is 13.55 times lowest lower |
| Antiprism | twisting | none | 3, 4, 5, 6, 7 | 1.00 : 1.34 : 1.67 : 2.00 : 2.32 | |
| Antiprism | one number | none | 2, 3, 4, 5, 6 | 1.00 : 1.41 : 1.83 : 2.24 : 2.65 | |
| Antiprism | mixed, lower family | 0.5 | 5, 6, 7, 8, 9 | 1.0000 : 1.0061 : 1.0098 : 1.0122 : 1.0138 | lowest is 98.0% of its ceiling |
| Antiprism | mixed, upper family | 0.5 | 5, 6, 7, 8, 9 | 1.00 : 1.19 : 1.38 : 1.56 : 1.75 | lowest upper is 5.84 times lowest lower |
| Antiprism | mixed, lower family | 1.0 | 5, 6, 7, 8, 9 | 1.0000 : 1.0107 : 1.0173 : 1.0216 : 1.0246 | lowest is 96.5% of its ceiling |
| Antiprism | mixed, upper family | 1.0 | 5, 6, 7, 8, 9 | 1.00 : 1.18 : 1.37 : 1.55 : 1.73 | lowest upper is 5.68 times lowest lower |
| Antiprism | mixed, lower family | 3.0 | 5, 6, 7, 8, 9 | 1.0000 : 1.0189 : 1.0307 : 1.0386 : 1.0442 | lowest is 93.8% of its ceiling |
| Antiprism | mixed, upper family | 3.0 | 5, 6, 7, 8, 9 | 1.00 : 1.17 : 1.35 : 1.52 : 1.70 | lowest upper is 6.95 times lowest lower |

For the mixed kind on seven round one only four levels are given, not five: its tables
were built to level 14 and its untouched patterns begin at 11.

- Frozen (S2): "S2 verdict on the kinds: if Q1 and Q2 hold the verdict is EACH KIND HAS ITS OWN LOWEST WHOLE NUMBER AND ITS OWN RATIOS, AND NONE IS CHOSEN HERE, and the kinds are set side by side in one table for him, or a later test of the contact, to choose from; if Q1 fails the rates found by quadrature are reported and used in place of mine; if Q2 fails the counts found are reported"

## 3. The kinds side by side, as found

| Kind | Squared rate at level $l$, in $(v/R)^2$ | Free pure number | Lowest untouched: seven round one | antiprism | Spread of rates over its lowest untouched levels (seven; five levels, four for the mixed kind) | In-surface speeds |
|---|---|---|---|---|---|---|
| Twisting | $(l-1)(l+2)$ (Q1) | none | 1 at $l$ = 7 | 1 at $l$ = 3 | 1 to 1.55 | one |
| Mixed, lower family | lesser root of the equation of Q1 | $\kappa$ | 2 at $l$ = 11 | 2 at $l$ = 5 | 1 to 1.0029 at $\kappa = 1$ | none at high $l$: it levels off |
| Mixed, upper family | greater root | $\kappa$ | the same | the same | 1 to 1.26 at $\kappa = 1$ | one, $\sqrt{\kappa+1}$ times the twisting speed |
| One number | $l(l+1)$ | none | 2 at $l$ = 4 | 2 at $l$ = 2 | 1 to 1.90 | one |

## 4. Added after the tests were worked

1. **Why Q2 failed in one arrangement.** In arrangement 124 two of the seven contacts are
   0.042 of a degree short of opposite. Exactly opposite contacts repeat one another's
   conditions (that is the antiprism's count). This near, one condition is left with
   1.1e-10 to 6.1e-10 of the strength of the strongest, below the $10^{-9}$ I had fixed
   as zero, so it was counted as gone; the next weakest there is 3.9e-5. With the zero
   set at $10^{-12}$ all 201 of 201 come out as expected. The next nearest arrangement is
   0.26 of a degree short and counted as expected. So the count of Q2 is right for
   contacts in general position, and my line was wrong to say "every": a nearly opposite
   pair leaves a pattern that is all but untouched one level lower. *Lesson:* a count
   over "every arrangement" has to say what happens near the special positions, and fix
   its zero with that in mind.
2. **How far the cage of seven moves when the trapped sphere swells.** Per unit of
   swelling the farthest outer sphere moves 2.51 at the least, 9.99 in the middle
   arrangement, 23.13 at the three-quarter mark, and more than 100 in 20 of 201
   (greatest 6566). So the cage gives way to a swelling with no force but with large
   moves, and "first order" here means swellings small against a tenth of the diameter
   at best.
3. **The rates against a published table.** 20 entries of a published membrane-theory
   table for a thin spherical shell (§5), scaled to its breathing rate: 19 agree with
   the formula of Q1 to within 4.8e-4; one, the lower rate at $n = 5$, is printed as
   239.56 where the formula gives 243.38 and the printed column itself is not smooth
   (236.56, 239.56, 247.37). I take that entry for a misprint; that is my reading.

## 5. Published, retrieved after the tests were worked

- **Thin spherical shells.** A structural benchmark page (retrieved 2026-12-23) tabulates
  membrane-theory rates for a thin spherical shell and cites Lamb, Proc. London Math.
  Soc. 14 (1882) 50; Baker, J. Acoust. Soc. Am. 33 (1961) 1749; Silbiger, the same
  journal 34 (1962) 862; and Kalnins, the same journal 36 (1964) 74, on the effect of
  bending. Its table is the one used in §4 item 3: two families at each level, the lower
  approaching a limit, a rate of zero at $n = 1$ in the lower family. The papers
  themselves were not read.
- **Dirac's 1962 model.** An encyclopedia page on the Dirac membrane (retrieved
  2026-12-23): a charged membrane whose electric repulsion is balanced by its tension,
  meant "to explain the mass of the muon as an excitation of the ground state
  corresponding to an electron", the first excitation coming out at "about a quarter of
  the observed muon mass". That agrees with the 53 I recalled. So the nearest published
  attempt at his thought, a ratio of weights from the patterns of one balanced cavity,
  missed by a factor of four. The paper itself was not read.
- **The muon does not drop to the electron by giving off light.** MEG II (arXiv
  2504.15711, 2025; abstract retrieved): the share of muons decaying to an electron and
  a photon is below $1.5\times10^{-13}$ at 90% confidence.
- **From memory, not retrieved today:** the bag model's weights as the pure number to
  the power 3/4; Poincaré's stresses and the 4/3; the slowing of fast muons' decay to
  about a part in a thousand; that a point does not hold a wave in two dimensions.

## 6. What it means (mine; his to rule)

- **The cage counts and does nothing else.** It sets the lowest untouched level by the
  number of its contacts and by whether they are opposite: 7 and 4 on seven round one, 8
  and 4 on eight, 6 and 3 on the prism, 3 and 2 on the antiprism (twisting and one
  number), 11 and 5 for the mixed kind.
- **The three and the two on the antiprism.** On the smallest lock the lowest untouched
  twisting pattern is at level 3 and is 90.7% three waves round the threefold axis; the
  lowest of the one-number kind are at level 2 and are 88.9% two waves round it. This was
  seen by head and declared before the tests, and it is **not leaned on**: the two
  belong to different kinds of wave, they are the least whole numbers whose patterns
  outnumber the conditions, and seven round one gives 7 and 4 by the same count.
- **The locked cage does not push back and the unlocked one does.** With the result on
  what a cage can store this is one fact seen twice: seven round one keeps no strain
  alone, so it meets any demand by moving; eight keeps one strain, and a swelling loads
  it. So a wave pushing outward inside the locked seven is resisted by the bulk and by
  nothing nearer, which is the picture in his spoken words, and the cage is the
  go-between that fixes the count.
- **Ratios.** Every kind puts its neighbouring untouched patterns within a factor of
  about 1.1 to 1.4 of each other, and the balance brings them nearer still. The lower
  family of the mixed kind is the extreme: its untouched patterns lie within
  0.8% of one ceiling at $\kappa = 1$. A ratio like the muon's does not come from two
  neighbouring patterns of one such cavity. What could still give a large ratio, none of
  it worked here: two cavities or two sizes; touched patterns, whose rates hang on the
  contact's size; a ladder of whole numbers of quanta, which can meet any figure and so
  means nothing.
- **The moving test would choose between the kinds.** A skin that can both shear and
  squeeze has two speeds in its surface, the squeezing one $\sqrt{\kappa+1}$ times the
  other, and they cannot be equal in a skin that holds its shape. If everything in the
  object must run at the speed of light (P10, first condition), at most one of them
  can. Twisting and the one-number kind have one speed each.
- **Still true from the definition:** if the wave runs at the speed of light the cavity
  is the electron's size and not the grain's; a grain-sized cavity needs a surface speed
  of about $10^{-16}c$.

## 7. Limits

Untouched patterns only: the touched ones need a contact size and were not worked.
Contacts are points. The cage spheres are rigid and do not carry the wave. P6 is first
order in the swelling. The arrangements are the same 201 and 201 as in the earlier cage
steps. One threshold for zero, $10^{-9}$, was fixed beforehand and is what failed Q2.
The mixed kind has no stiffness against bending. Nothing here was audited by anyone but
me.

## 8. For Grant

1. Which kind the entrained wave is, or whether that is to be left to the contact test.
2. What the bulk pushes with, and so whether a sphere may change size.
3. Whether the wave runs at the speed of light. If so the cavity is the electron's size.
4. Whether a pair of levels on one sphere is what (2,3) means. Two windings it cannot be.
5. What fixes $\kappa$, if the mixed kind is kept.

## Sources

- `research/2026-12-23_what-a-locked-cage-can-store-a-contact-that-re-seats-and-what-is-kept_result.md`:94: "| Seven round one (201 arrangements) | 14 | 4 in 201 of 201 | 0 in 201 of 201 | 0 | 0 |"
- same file :95: "| Eight round one (201 arrangements) | 16 | 6 in 201 of 201 | 1 in 201 of 201 | 1 | 1 |"
