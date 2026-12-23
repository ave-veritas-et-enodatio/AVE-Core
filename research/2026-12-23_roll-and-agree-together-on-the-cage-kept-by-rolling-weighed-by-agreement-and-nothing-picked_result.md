# Roll and agree together on the cage: wound patterns that press on nothing are kept by rolling and weighed by agreement, and so is every pattern on a long list; nothing picks one, and the weights stand within a factor of five

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Closed-form first and second
differences of a fixed energy at fixed patterns, the rolling tables of the earlier cage
steps, eigenvalues of fixed matrices, least-squares solutions, and static searches. No
engine code, nothing stepped in time, no KB or manuscript edit, no claim minted, no
matrix row, no status changed.

Prereg-file: research/2026-12-23_roll-and-agree-together-on-the-cage-is-a-wound-pattern-kept-and-what-does-it-weigh_prereg.md
Prereg-commit: 34ada648178ac6d7c1acea580c930fbe83df349f

**What this is.** The result of the paper step Grant chose by decision card on
2026-12-23 14:00Z, "Roll and agree together". The earlier note fixed the two rules, the
reading that joins them, the patterns, the tests and the verdict rule, and was committed
before its tests were run. It declares that T1 was worked by head and that under exact
rolling every pattern is kept, so the holding of T1 and T3 confirms that reasoning and
is not a discovery. What was not known beforehand: the figures of T3, all of T4, the
list of T5, which wound patterns eight keeps (T6), and the figures of T7. Every figure
below is filled by script from stored output.

**Tags.** Kind: energies and stability of defined patterns under two rules at once.
Where: one cage of seven to nine spheres (local, three grains across). How fast: static.
How strong: the patterns are large (half turns); the tests of keeping are small signal
about them. Depends on our net: not on the net; the srs net has no trapped sphere and
only even closed chains.

**Labels.** *Grant*, *Mine*, *Standard*, *Exact*: as in the other notes on this branch.
$J$ is the strength of agreement at one contact and is the unit of energy here; $d$ is
the diameter; $k_t$ is the stiffness of a rolling contact against slide. A **no-load**
pattern is one on which agreement puts no turning moment on any sphere. A **resting
state** is a no-load pattern that no small turn lowers.

## 0. Verdict

By the rule fixed beforehand: **KEPT BY ROLLING, WEIGHED BY AGREEMENT, WHICH AGREEMENT ALONE LETS GO.**

In plain words:

1. With both rules on the cage of seven there are wound patterns that press on no
   contact, each with one definite energy: 16.64, 22.56 and 27.31 $J$ for one, two and three
   turns round the chain.
2. Agreement alone lets every one of them go. Rolling holds them, once its grip
   $k_t d^2/J$ is above a figure between 7.03 and 122.07, depending on the pattern, the
   arrangement and how the pattern lies in the cage.
3. **Nothing picks the wound patterns out.** A search found 1,256 groups of no-load
   patterns (two of the wound ones among them) at 84 distinct energies from 6.00 to 28.00 $J$, many of them in
   continuous families, and under exact rolling every pattern at all is kept. The
   lightest found is one sphere turned half round, at 6.00 $J$.
4. The weights stand close: the three wound patterns as 1 : 1.36 : 1.64, and the whole
   list within a factor of 4.7.
5. The (2,3) of the earlier notes is not a no-load pattern. Rolling holds it by force,
   and a cage taken alone can do so only if some of its contacts pull.

## 1. The tests, one by one

- Frozen (T1): "T1 wound patterns that load no contact: on the cage of seven round one under the frame law F, the pattern of B6 is a no-load pattern (every first difference below 1e-9 J) with energy 14 J + 7 J (1 - cos(2 pi m/7)) to 1e-9 J, for m = 1, 2 and 3, and the two-valued form followed round the chain comes back reversed for m = 1 and 3 and unchanged for m = 2"

- Frozen (T2): "T2 agreement alone lets them go: with no rolling rule, each of the three patterns of T1 has a second difference of the agreement energy below -1e-6 J, so it is not a resting state"

- Frozen (T3): "T3 rolling keeps them: with the rolling contacts as springs seated where the pattern is and centres held, each of the three patterns of T1 is a resting state of the two energies together once k_t d^2/J is above a finite figure, in every one of the 201 arrangements of seven round one and 20 settings in space; the least and greatest such figure are reported for each m"

**All three hold.**

| Turns $m$ | Energy, $J$ | Greatest first difference, $J$ | Two-valued form round the chain | Least second difference under agreement alone, $J$ | Number of lowering turns | Grip $k_t d^2/J$ needed: least | middle | greatest |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.6356 | 2.2e-16 | reversed | -4.50 | 2 | 7.03 | 12.39 | 26.54 |
| 2 | 22.5576 | 2.2e-16 | unchanged | -4.50 | 10 | 8.81 | 23.53 | 59.76 |
| 3 | 27.3068 | 7.8e-16 | reversed | -4.50 | 15 | 24.87 | 83.04 | 122.07 |

The energies are $14J + 7J(1-\cos(2\pi m/7))$ exactly: 14 from the seven contacts with
the trapped sphere, each a half turn, and the rest from the winding. The grip is over
4020 cases for each $m$ (201 arrangements, 20 settings in space); just above the figure
no small turn lowers the pattern and just below it one does (checked on the stored
arrangement).

- Frozen (T4): "T4 report, the (2,3) of the earlier notes under exact rolling: with the trapped sphere at the frame that leaves the least first difference, its agreement energy, the largest turning moment agreement puts on a sphere, the least slide forces that hold it with centres held and the greatest force they put on a centre, and for the cage alone the contact forces that hold it, their greatest push and pull and the sum of the pushes, over the 201 arrangements and 20 settings"

The measure, which I had not fixed: the trapped sphere's frame was chosen to make the root of the sum of squares of all first differences least.
It hardly matters: the least is 1.3484 $J$ against 1.3488 to 2.93 over random frames
of the trapped sphere, and the moment on the trapped sphere itself is 2.5e-16 $J$.

| The (2,3) of the earlier notes on seven round one | |
|---|---|
| Agreement energy | 24.2305 $J$ |
| Largest turning moment agreement puts on a sphere | 0.741 $J$ |
| Least second difference under agreement alone | -3.09 $J$ |
| Centres held: greatest slide force at a contact | 1.04 to 3.75 $J/d$ |
| Centres held: greatest force put on a centre | 0.84 to 5.72 $J/d$ |
| Alone: greatest push at a contact | 0.82 to 32,778 $J/d$ |
| Alone: greatest pull at a contact | 0.76 to 32,906 $J/d$ |
| Alone: sum of the pushes | within 1.5e-11 of nothing |
| Alone: contacts that must pull, of 14 | 2 to 12 |

Over 4020 cases. So a cage of spheres that only touch cannot hold this pattern alone:
at least 2 contacts would have to pull, as the sum of the pushes being nothing
requires (declared beforehand). The largest forces, in the tens of thousands, I take to
come from arrangements near special positions; that was not checked.

- Frozen (T5): "T5 report, the list of no-load patterns: every point found from 3000 random starts of a static search for vanishing first differences of F on the cage of seven, grouped by energy to 1e-6 J and by its turns, with the turns round the chain and to the trapped sphere, whether every turn is nothing or a half turn, the sign round the chain where no turn is a half turn, and the number of second differences below -1e-7 J"

2920 of 3000 starts reached a no-load pattern; 80 did not. They fall into 1256 groups
at 84 distinct energies. The whole list is stored with the scripts.

*Groups in which every turn is nothing or a half turn* (27 groups):

| Energy, $J$ | Contacts that differ | Groups | Times found | Lowering turns under agreement alone |
|---|---|---|---|---|
| 6 | 3 | 1 | 1 | 1 to 1 |
| 8 | 4 | 1 | 1 | 2 to 2 |
| 10 | 5 | 1 | 1 | 2 to 2 |
| 12 | 6 | 2 | 4 | 2 to 2 |
| 14 | 7 | 3 | 15 | 3 to 4 |
| 16 | 8 | 2 | 17 | 4 to 4 |
| 18 | 9 | 4 | 43 | 5 to 6 |
| 20 | 10 | 4 | 140 | 5 to 7 |
| 22 | 11 | 3 | 106 | 8 to 9 |
| 24 | 12 | 3 | 103 | 9 to 10 |
| 26 | 13 | 2 | 42 | 11 to 12 |
| 28 | 14 | 1 | 2 | 14 to 14 |

These are the patterns foreseen by head: energy $2J$ for each contact that differs.

*Groups with other turns:* 1229, at 78 distinct energies from 12.1473 to 27.3068 $J$. In 1173 of
the 1256 groups there are more than the six flat directions that the two common turns
give, so the pattern can be changed continuously at no cost in agreement: these are
families, and the grouping by turns cuts one family into many groups. The two-valued
form round the chain is reversed in 17 groups and unchanged in 47, where it is defined.

**Every pattern found has at least 1 turn that lowers it under agreement alone.** That
agrees with the earlier result that all eight agreeing is the only resting state of F.

**The list is known to be incomplete.** The search did not reach the state in which all
agree (0 $J$) nor the wound pattern with one turn (16.6356 $J$), both of which are
no-load patterns; it did reach the wound patterns with two and three turns
(no, yes, yes for $m$ = 1, 2, 3).

- Frozen (T6): "T6 report, eight round one: for the all-agree state and for the patterns of B6 with m = 1 to 4 on eight (energy 16 J + 8 J (1 - cos(2 pi m/8))), whether each is a no-load pattern, and the second difference of the agreement energy along the one motion that rolling leaves, over the 201 arrangements and 20 settings, and so whether the two rules together keep it"

| Pattern on eight round one | Energy, $J$ | No-load | Least second difference under agreement alone, $J$ | Second difference along the one motion rolling leaves, $J$ | Cases in which that motion lowers it | With both rules |
|---|---|---|---|---|---|---|
| All agree | 0.0000 | yes | 0.00 | 4.00 to 4.00 | 0 of 4020 | kept |
| Wound, m = 1 | 18.3431 | yes | -5.00 | 1.64 to 2.65 | 0 of 4020 | kept |
| Wound, m = 2 | 24.0000 | yes | -5.00 | 0.15 to 1.91 | 0 of 4020 | kept |
| Wound, m = 3 | 29.6569 | yes | -5.00 | -1.36 to 0.29 | 3935 of 4020 | not kept |
| Wound, m = 4 | 32.0000 | yes | -5.00 | -1.98 to -0.49 | 4020 of 4020 | not kept |

So the one motion that rolling leaves free on eight does not let everything go. It
costs agreement energy at the all-agree state and at the patterns with one and two
turns, which eight therefore keeps; it lowers the patterns with three and four turns.

- Frozen (T7): "T7 report, small turns of everything: at the all-agree state with centres held and k_t d^2 = J, the least second difference of the two energies together over all small turns, and the number of motions that cost nothing, for seven round one, eight round one and the two triangles"

| Cage | Arrangements | Least second difference of the two energies together, $J$ | Motions that cost nothing | Motions rolling alone leaves | Motions agreement alone leaves |
|---|---|---|---|---|---|
| Seven round one | 201 | 0.91 to 1.01 | 0 in 201 of 201 | 0 | 3 |
| Eight round one | 201 | 0.90 to 1.13 | 0 in 201 of 201 | 1 | 3 |
| Two triangles | 1 | 1.06 to 1.06 | 0 in 1 of 1 | 0 | 3 |

With both rules every small turn costs, on all three cages. The three motions agreement
leaves (all turning together) are stopped by rolling, and the one motion rolling leaves
on eight is stopped by agreement.

- Frozen (S1): "S1 verdict: if T1 and T3 hold the verdict is KEPT BY ROLLING, WEIGHED BY AGREEMENT, meaning that with both rules on the cage of seven there are wound patterns with definite energies that load no contact and stay where they are put once rolling is stiff enough, and it adds WHICH AGREEMENT ALONE LETS GO if T2 holds; if T1 fails the verdict is NO SUCH PATTERN AS CONSTRUCTED; if T1 holds and T3 fails the verdict is NOT KEPT, with the case named"

## 2. What it means (mine; his to rule)

- **The two halves fit, as hoped.** The earlier steps found a weight without a hold
  (agreement) and a hold without a weight (rolling). Put together under the reading
  that the frame is the sphere's own orientation, a pattern has both.
- **But the hold is indiscriminate.** Rolling keeps whatever is put on the cage, and
  agreement gives each thing a weight. The wound patterns are a few members of a long
  list. There is no smallest wound object here and no reason for one count of turns
  over another. If this were the electron's lock, the lightest thing it kept would be
  one sphere turned half round.
- **No large ratio.** The no-load energies found lie between 6.00 and 28.00 $J$. Nothing
  like the muon's ratio is on offer, and it was not tested.
- **The (2,3) of the earlier notes is not among the no-load patterns.** It can be held
  by rolling, by force at the contacts, and then it presses on whatever holds the
  centres.
- **Eight behaves better than expected.** Its one free motion does not undo the lighter
  wound patterns.
- **Both rules cannot be the medium's law for light.** T7 is the cage's version of what
  the first derivation found for the medium: with any grip on rolling as well as on
  agreement, every small turn costs, so a wave of turning has a rest frequency
  (Sources). This step is about what a cage would do if it had both; it does not make
  that medium.

## 3. Asked while this was being written

*Grant* (typed, 2026-12-23 14:55Z): "What’s the value of strain from the engine mode, or
how hard it’s pushed in supported, actually just the locking energy versus the actual
rest mass being separate intuitively from first principles, what does the energy making
the lock make sense for it to come from and represent"

He was answered, with the warning that it had not been checked on this branch: keep the
two separate; the lock is a hold and not a store; the rest mass is the trapped wave; the
energy of closing a cavity comes from the bulk, as pressure times volume, and is the
stress that holds the thing together; and the ratio of the two is fixed by the balance.

Checked against this branch (*mine*):

- **The lock is a hold and not a store: agrees with three results.** Rolling holds any
  pattern and gives it no energy (the rolling-contact result). The locked seven keeps no
  strain alone (the cage-store result). And here the springs of rolling are seated at
  the pattern and carry nothing; all the weight is agreement's.
- **The bulk's share is fixed by the balance: agrees with the algebra of the
  trapped-wave step** (its test P7, which held): at the balance the bulk's share is one
  third of the wave's energy under a steady pressure, one half under a skin tension,
  and nothing if the size cannot give. Which of these the bulk does is not derived.
- **Where the energy of making a lock comes from: not worked on this branch.** No step
  here forms a lock; every step starts with the pattern in place. Two things should be
  kept apart: the energy *in* the lock, which is none for a rolling lock, and the work
  of *making* it, which is unknown.
- The engine's stored strain value was not looked up.

## 4. Limits

One law of agreement (F) and one reading of how the rules join. Centres held for the
tests of keeping; a hold is assumed and not supplied. The search of T5 is incomplete.
The grip figures depend on the arrangement and on how the pattern lies in the cage.
Nothing here was audited by anyone but me.

## 5. For Grant

1. Whether touching voxels roll, agree, or both, is still his to rule. This step shows
   what both together would do on a cage.
2. If both: what picks one pattern from the list.
3. Whether the frame is the sphere's own orientation, the reading used here.

## Sources

- `research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_result.md`:100: "| F | 1 | 0.0000 | 600 of 600 | 3 | all 0° | all 0° |"
- `research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_result.md`:143: "| Seven round one | centres held | 24 | 28 | 24 | 4 | 0 |"
- `research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`:41: "- Any grip at all on twist or roll gives the wave a rest frequency, which for light is a"
