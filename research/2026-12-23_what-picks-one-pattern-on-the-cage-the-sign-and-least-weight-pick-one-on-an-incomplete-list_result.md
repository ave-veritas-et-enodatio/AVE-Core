# What picks one pattern on the cage: the sign and least weight pick one, on an incomplete list, and it is not a wound one; without the sign the lightest is one sphere turned half round

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Counts, closed-form first and second
differences of a fixed energy at fixed patterns, eigenvalues of fixed matrices, and static
searches. No engine code, nothing stepped in time, no KB or manuscript edit, no claim
minted, no matrix row, no status changed.

Prereg-file: research/2026-12-23_what-picks-one-pattern-on-the-cage-whole-turns-the-sign-and-other-candidate-rules_prereg.md
Prereg-commit: 4888d887e07d845fe4395194d8cef49da2d4cf1b

**What this is.** The result of the paper step Grant chose by decision card on
2026-12-23 15:04Z, "What picks one pattern". The earlier note fixed the candidate rules,
the tests and the verdict rule, and was committed before its tests were run. It declares
that V1 is bookkeeping, that V3 and V4 were worked by head, and that the lightest stored
no-load pattern was already known. What was not known beforehand: the floor of V2, how
far the list reaches (V5), and what the sign leaves (V6). Every figure below is filled by
script from stored output.

**Tags.** Kind: rules of choice among the static patterns of a defined object, and counts
of what each leaves. Where: one cage of eight spheres (local, three grains). How fast:
static. How strong: large signal (half turns and whole turns). Depends on our net: not on
the net; that whole turns of a frame count only as odd or even holds on any net.

**Labels.** *Grant*, *Mine*, *Standard*, *Exact*: as in the other notes on this branch.
$J$ is the strength of agreement at one contact and the unit of energy; $d$ is the
diameter. A **no-load** pattern leans on no contact. A **single** pattern is not one of a
continuous family. **Sign reversed**: the two-valued form of the frames comes back
reversed once round the chain of seven, which on frames is the same as an odd number of
whole turns. **Even**: the pattern looks the same from every place on the chain. These
are the candidate rules of the earlier note; none is Grant's.

## 0. Verdict

By the rule fixed beforehand (S1): **THE SIGN AND LEAST WEIGHT PICK ONE, ON AN INCOMPLETE LIST; WITHOUT THE SIGN THE LIGHTEST IS ONE SPHERE TURNED HALF ROUND.**

1. **The sign cuts the long list to a short one.** Of 4,517 groups of no-load
   patterns at 85 levels, 18 have the sign reversed. Every one
   of the 18 is a single pattern with a level of its own, from
   14.3368 to 27.3068 $J$. The lightest, at 14.3368 $J$,
   is alone at its level, so the sign with least weight picks it.
2. **What is picked is not a wound pattern.** It is uneven (§1, V6): three spheres of the
   chain close to the trapped sphere's frame, the next one on each side turned
   160.2° from it, and the last two at 92.0° from it and 177.3° from
   each other. It is lighter than the pattern wound once (16.6356 $J$) by
   2.30 $J$. Nothing in it looks like two counts.
3. **The list is incomplete in a way that matters.** In 12,000 starts the search
   never reached 2 of the single no-load patterns that are known by
   construction: the state in which all agree, and the pattern wound once. So "lightest"
   stands only among what this search can reach. A floor is known: no pattern with the
   sign reversed can weigh less than 5.4491 $J$ (V2). Between that and
   14.3368 $J$ nothing is excluded.
4. **Without the sign, least weight picks the least defect:** one sphere of the chain
   turned half round, 6.00 $J$, single, alone at its level. The search
   reached it 1 time in 12,000 starts.
5. **Evenness picks the wound pattern, and is put in by hand.** With the sign reversed and
   even, the lightest is the pattern wound once. But no arrangement of seven round one
   can be even in space: the best motion that steps the chain one place misses by
   0.198 to 0.770 $d$ (V3). Even alone picks
   the trapped sphere turned half round against all seven, 14.00 $J$.

Nothing here is carried into the other notes as settled.

## 1. The tests, one by one

- Frozen (V1): "V1 whole turns sort, bookkeeping that can hardly fail: with every contact short of a half turn a pattern has seven signs, one for each triangle made by the trapped sphere and two neighbours of the chain, and the sign round the chain is their product; along 200 random paths of 2000 small steps on which every contact stays short of a half turn no sign changes; there are 128 sets of seven signs, 18 up to stepping or reversing the chain, and 9 of the 18 have the chain's sign reversed"
  - Outcome: HOLDS (bookkeeping). 376,649 steps taken on 200 paths
    (23,351 refused for coming near a half turn): 0 changes
    of any sign, 0 cases where the chain's sign was not the product of
    the seven. 128 sets of signs, 18 up to
    stepping or reversing the chain, 9 of them with
    the chain's sign reversed. The paths started in 83 different
    sets.

- Frozen (V2): "V2 the floor for a reversed sign: the least agreement energy over all patterns whose sign round the chain is reversed, border included, found by a static search from 200 random starts, is reached on the border, at least one contact of the chain being at a half turn to within 1e-5 in cos(turn/2); the figure, the turns there and the greatest first difference there are reported"
  - Outcome: HOLDS. Least energy 5.4491 $J$, reached from
    186 of 200 starts. 1
    contact of the chain is at a half turn there. Turns round the chain:
    20.5°, 59.4°, 180.0°, 59.4°, 20.5°, 10.1°, 10.1°; to the trapped sphere:
    10.1°, 30.6°, 90.0°, 90.0°, 30.6°, 10.1°, 0.0°. All these turns are about one axis:
    the chain is spread over one whole turn, with the half turn between the two spheres
    that stand at a right angle to the trapped one. It is not a no-load pattern (greatest
    first difference 1.69 $J$): left to agreement alone it
    slides through the half turn and loses the sign. So no pattern with the sign reversed
    rests under agreement alone, as the earlier result had it (Sources).

- Frozen (V3): "V3 no evenness in space for seven, by head: no turn or mirror turn of space about the trapped sphere carries an arrangement of seven round one into itself stepping the chain one place; checked as the root-mean-square misfit of the best such motion, which is above 1e-6 d in every one of the 201 arrangements, while for the regular zigzag of eight built from its formula it is below 1e-9 d; the least and greatest misfit for seven are reported"
  - Outcome: HOLDS. Seven: misfit of the best motion from 0.198 to
    0.770 $d$ over the 201 arrangements, median
    0.642 $d$. The regular zigzag of eight: 3.8e-16 $d$,
    with its neighbours touching and its nearest others 83.0°
    apart. The figures of the argument by head: $\sin\rho$ = 1.152,
    0.640, 0.513 for steps of one, two and
    three sevenths of a turn, and centres next to each other on the circle
    32.2° and
    25.7° apart for the last two.

- Frozen (V4): "V4 the even no-load patterns, by head: every no-load pattern found by a static search inside the even patterns (2000 random starts) has, to 1e-6 J, one of the energies 0, 14, 14 + 7(1 - cos(2 pi m/7)) for m = 1, 2, 3, 28, or 7((1 - u) + 2(1 - g^2)) with g = -1/(2(1 + cos(pi/7))) and u = (2g - 1 + cos(pi/7))/(1 + cos(pi/7)); and each of the eight patterns of B7, built from its formula, is even and is a no-load pattern of the whole cage with first differences below 1e-9 J"
  - Outcome: HOLDS. The search inside the even patterns found 1,927 no-load
    points from 2,000 starts, every one even by the test and every one at an
    expected energy (0 off). The eight built patterns:

    | Pattern of B7 | Energy ($J$) | Greatest first difference | Even | Single | Sign round the chain | Second differences below zero | Times found inside the even patterns (its level) | Found by the searches of V5 |
    |---|---|---|---|---|---|---|---|---|
    | (a) all agree | 0.0000 | 0 | yes | single | unchanged | 0 | 878 | no |
    | (b) every chain frame the same half turn | 14.0000 | 0 | yes | single | unchanged | 3 | 205 | yes |
    | (c) wound, m = 1 | 16.6356 | 2.2e-16 | yes | single | reversed | 2 | 98 | no |
    | (c) wound, m = 2 | 22.5576 | 2.2e-16 | yes | single | unchanged | 10 | 281 | yes |
    | (c) wound, m = 3 | 27.3068 | 3.2e-15 | yes | single | reversed | 15 | 180 | yes |
    | (d) the hill | 22.3332 | 1.8e-15 | yes | single | reversed | 7 | 142 | yes |
    | (e) all fourteen at a half turn, step 4 pi/7 | 28.0000 | 6.6e-16 | yes | one of a family | not defined | 14 | 143 | no |
    | (e) all fourteen at a half turn, step 6 pi/7 | 28.0000 | 2.5e-16 | yes | one of a family | not defined | 14 | 143 | no |

    The turn of (d) is 109.20°. Pattern (d) stands 5.70 $J$ above
    the pattern wound once, on the even path from it down to all agreeing. The two
    patterns (e) are members of a family, as the count by head said (four more flat
    directions than common turns).

- Frozen (V5): "V5 report, the list and how far it reaches: four static searches of 3000 random starts each for no-load patterns of the whole cage, as in the last result with new seeds; the levels found, how many of the 84 levels of the stored list are found again, how many new levels each further search adds, and which of the patterns of B7 are found"
  - Outcome: reported.

    | Search | Points | Starts that reached none | Levels | Levels new to these searches | Levels not in the stored list |
    |---|---|---|---|---|---|
    | 1 | 2,919 | 81 | 78 | 78 | 1 |
    | 2 | 2,895 | 105 | 81 | 3 | 0 |
    | 3 | 2,913 | 87 | 80 | 1 | 0 |
    | 4 | 2,926 | 74 | 83 | 3 | 0 |

    In all 11,653 points in 4,517 groups (4,432
    by the grouping of the last result) at 85 levels from 6.00
    to 28.00 $J$. All 84 of the 84
    stored levels were found again, and 1 new one. 93
    groups are single patterns; 4,424 are members of families, so the
    number of groups mostly counts how often families were sampled. The levels have nearly
    stopped growing, **and yet the search does not reach everything**: of the patterns of
    B7 it found (b), the wound patterns with $m = 2$ and $3$, and (d); it did not find all
    agreeing nor the pattern wound once. (The two patterns (e) lie in a family whose level
    was found; those two members were not.) A search of this kind looks for points where
    the first differences vanish and has no leaning toward light ones.

- Frozen (V6): "V6 report, what each rule leaves: in the list of V5, for no load alone and with each-contact-at-rest, sign-reversed and even added singly and together, the number of levels left, the lightest level other than all-agree with whether it holds one single pattern, several, or a family, and the lightest single pattern with whether it is alone at its level"
  - Outcome: reported, in the list of V5.

    | Rules | Levels left | Groups left | Single patterns left | Lightest level ($J$) | It holds | Lightest single pattern ($J$) |
    |---|---|---|---|---|---|---|
    | No load alone | 85 | 4,517 | 93 | 6.0000 | one single pattern | 6.0000 (alone at its level) |
    | with each contact at rest | 12 | 66 | 15 | 6.0000 | one single pattern | 6.0000 (alone at its level) |
    | with the sign reversed | 18 | 18 | 18 | 14.3368 | one single pattern | 14.3368 (alone at its level) |
    | with even | 4 | 4 | 4 | 14.0000 | one single pattern | 14.0000 (alone at its level) |
    | with each contact at rest and the sign reversed | 0 | 0 | 0 | none | | |
    | with each contact at rest and even | 1 | 1 | 1 | 14.0000 | one single pattern | 14.0000 (alone at its level) |
    | with the sign reversed and even | 2 | 2 | 2 | 22.3332 | one single pattern | 22.3332 (alone at its level) |
    | with all three | 0 | 0 | 0 | none | | |

    Of all groups: sign reversed 18, unchanged 119, not
    defined (a contact of the chain at a half turn) 4,380; each contact
    at rest 66; even 4; with no contact at all at a half
    turn 25, in 11 of the 18 kinds.

    **The pattern the sign and least weight pick**, 14.3368 $J$, found
    14 times, 5 second differences below zero, not even,
    not every contact at rest. Counting round the chain from the sphere nearest the
    trapped sphere's frame (it is its own mirror image about that sphere):

    | Sphere | Turn from the trapped sphere | Turn to the next sphere |
    |---|---|---|
    | 0 | 1.94° | 17.76° |
    | 1 | 17.97° | 142.22° |
    | 2 | 160.16° | 107.82° |
    | 3 | 92.02° | 177.25° |
    | 4 | 92.02° | 107.82° |
    | 5 | 160.16° | 142.22° |
    | 6 | 17.97° | 17.76° |

    **Every level with the sign reversed:**

    | Level ($J$) | Groups | Single | Every turn to the trapped sphere a half turn |
    |---|---|---|---|
    | 14.3368 | 1 | 1 | no |
    | 16.8226 | 1 | 1 | no |
    | 16.8283 | 1 | 1 | no |
    | 16.9549 | 1 | 1 | yes |
    | 16.9559 | 1 | 1 | no |
    | 17.1024 | 1 | 1 | no |
    | 17.1595 | 1 | 1 | no |
    | 17.4097 | 1 | 1 | no |
    | 17.4129 | 1 | 1 | no |
    | 17.4131 | 1 | 1 | no |
    | 18.6198 | 1 | 1 | no |
    | 19.1928 | 1 | 1 | no |
    | 20.6650 | 1 | 1 | no |
    | 20.8542 | 1 | 1 | no |
    | 22.3332 | 1 | 1 | no |
    | 22.4789 | 1 | 1 | no |
    | 22.6248 | 1 | 1 | no |
    | 27.3068 | 1 | 1 | yes |

    Added after the tests were fixed, and outside V6 as worded: with the patterns of B7
    that the searches missed put into the list (4 of them), the sign with
    least weight still gives 14.3368 $J$, and the
    sign with even gives the pattern wound once, 16.6356 $J$, where the
    list of V5 alone gives (d) at 22.3332 $J$.

- Frozen (S1): "S1 verdict: if in V6 the lightest no-load level with the sign reversed holds one single pattern and nothing else, the verdict is THE SIGN AND LEAST WEIGHT PICK ONE, ON AN INCOMPLETE LIST, and the pattern is named; if not, and V4 holds, the verdict is ONE IS PICKED ONLY WITH EVENNESS ADDED BY HAND, the pattern being the one wound once at 14 J + 7 J (1 - cos(2 pi/7)); if neither, NOT PICKED; and in each case WITHOUT THE SIGN THE LIGHTEST IS ONE SPHERE TURNED HALF ROUND is added if V6 finds that pattern single and alone at 6 J with no lighter level but all-agree"
  - Outcome: **THE SIGN AND LEAST WEIGHT PICK ONE, ON AN INCOMPLETE LIST; WITHOUT THE SIGN THE LIGHTEST IS ONE SPHERE TURNED HALF ROUND.** First branch: the lightest no-load level with the sign reversed
    holds one single pattern and nothing else. Added line: one sphere turned half round is
    single and alone at 6.00 $J$, and no lighter level was found.

## 2. What it means (mine; his to rule)

1. **On frames, whole turns and the sign are one rule, and it does real work.** It is the
   only label a closed chain of frames can keep, it is the part of a (2,3) that such a
   chain can carry, and it cuts 4,517 groups to 18 separate
   patterns with separate weights. That is the first rule on this branch that turns the
   long list into a short ladder.
2. **The ladder's bottom rung is not the picture anyone had.** The lightest pattern with
   the sign is lopsided: 5 of its fourteen contacts are turned more than 140° and
   carry 9.46 of its 14.34 $J$. One pattern on the ladder, at
   16.9549 $J$, is built like the wound ones (every
   chain frame a half turn from the trapped one) but with unequal steps. The even wound
   patterns are further up. If the electron's pattern is asked to carry
   the sign and nothing else, this object is the candidate, and it should be looked at
   before any more is built on the wound ones.
3. **"Lightest" is not something the cage does.** Under exact rolling nothing sheds
   weight, so the lightest is picked only by whatever makes the pattern. No step on this
   branch makes one.
4. **The sign is kept by the hold and not by agreement.** The floor of V2 is not at rest;
   every pattern with the sign has second differences below zero. Take the rolling away
   and the sign goes.
5. **None of the 18 has every contact at rest.** A reversed sign needs
   turns that are neither nothing nor a half turn, so its moments cancel sphere by sphere
   and not contact by contact.
6. **Evenness would give the wound pattern, and the cage of seven cannot be even.** A cage
   that can be even in space exists at eight. That is one reason to look at eight again,
   noted and not followed here.
7. **The ratios stay small.** The levels with the sign run from 14.34 to
   27.31 $J$, a factor of 1.90. No large number
   appears. The muon's ratio is not tested here.

## 3. Limits

One law of agreement (F), one cage, exact rolling. The list is incomplete, and V5 shows
that the search misses single patterns that exist, so every "lightest" above is among the
patterns reached. Single is judged from second differences within $10^{-7}J$ of zero.
Patterns are told apart by their fourteen turns, which could count two different patterns
with equal turns as one. The picked pattern has one contact 2.75° short of
a half turn, where the sign stops being defined; it is defined there, with that margin.
Nothing is said about how a pattern comes to be, about the two-valued laws, or about
other cages.

## 4. For Grant

1. Is the reversed sign round the chain what you ask of the electron's pattern? It is the
   part of the (2,3) that a chain of frames can keep.
2. May "lightest" be used as a rule? It needs a making process that no step has supplied.
3. Must the pattern look the same from every place on the chain? If so the answer is the
   pattern wound once, and the cage has to be one that can be even in space, which seven
   is not.

The next step is the one you named at 15:22Z and 15:27Z (which packing and contact
stiffness give the bulk twice the shear), so no card follows this note.

## Sources

- `research/2026-12-23_roll-and-agree-together-on-the-cage-kept-by-rolling-weighed-by-agreement-and-nothing-picked_result.md`:133: "**The list is known to be incomplete.** The search did not reach the state in which all"
- `research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_result.md`:100: "| F | 1 | 0.0000 | 600 of 600 | 3 | all 0° | all 0° |"
