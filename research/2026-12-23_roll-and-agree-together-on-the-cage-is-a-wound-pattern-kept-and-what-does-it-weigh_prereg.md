# Roll and agree together on the cage: is a wound pattern kept, and what does it weigh

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Program step chosen by Grant on
a card (§0). This note is committed before its tests are run. The order of commits can show
only that order; what was worked or known beforehand is declared in §5, and it is a great
deal: the first test is a construction worked by head, and under exact rolling the bare
question "is it kept" has a trivial answer, which §5 states. Hypothesis level. Nothing here
is a ruling. Paper only: sums over fixed frames, first and second differences of a fixed
energy, the least values of fixed tables, and a static search for the points where the
first differences vanish (the path a search takes means nothing). Nothing is stepped in
time and no engine code is used.

**Tags.** Kind: which patterns of frames a defined object keeps, with their energies.
Where: one cage of eight or nine spheres (local, three grains). How fast: static. How
strong: large signal for the patterns (whole turns); small signal for whether they stay.
Depends on our net: not on the net, except §5 item 6, which holds on any net.

**Labels.** *Grant*: his words. *Standard*: textbook. *Exact*: algebra or a count. *Mine*:
my argument, unaudited.

## 0. What was asked

*Grant* (card, 2026-12-23 14:00Z): chose "Roll and agree together" on "Choose the next
paper step now that a locked cage stores nothing alone". The option read: "I put both
rules on the cage at once, rolling to hold and agreement to give energy, and test on paper
whether a wound pattern is then kept and what it weighs." A minute earlier he had typed
"Let’s proceed".

His choice covers this paper test. It is not a ruling that touching voxels roll and agree,
nor that the cage is the electron.

## 1. Assumptions, frozen

- **B1. The cages.** Seven round one and eight round one as in the two tests before: the
  stored arrangement of seven, the zigzag of eight, and the same 200 more of each. Six
  round one in two triangles for the report T7.
- **B2. What a sphere carries, and the reading that joins the two rules (mine).** Each
  sphere carries a full frame, and **the frame is the sphere's own orientation**: a
  pattern on the surface turns with the sphere. So one turning of the sphere is felt by
  both rules. The other reading, a frame that can turn while the sphere does not, leaves
  the two rules blind to each other and gives back the two earlier results unchanged; it
  is not tested.
- **B3. Agreement.** The frame law F of the cage-of-seven test on every contact
  (Sources): $E = 2J\sum(1 - c^2) = J\sum(1 - \cos\Delta)$, with $\Delta$ the turn from
  one frame to the other and $J = 1$. It sees frames only. Where a sign is reported it is
  that of the two-valued form followed by its nearest step round the chain.
- **B4. Rolling.** The rule of the rolling-contact test (Sources): no slide at a contact.
  *Exact rolling:* the only small motions allowed are that test's free motions, none for
  seven and one for eight with centres held. *Rolling as a spring:* slide stiffness
  $k_t$, each contact seated where the pattern is, so that the pattern itself stretches
  no spring; the two energies are then added, and what matters is $k_t d^2/J$.
- **B5. A no-load pattern.** A pattern at which every first difference of the agreement
  energy is below $10^{-9}J$. Agreement then puts no turning moment on any sphere, so no
  contact carries any force and nothing presses on any hold. A **resting state** has, in
  addition, no second difference below $-10^{-7}J$ among the small turns allowed.
- **B6. The wound patterns of T1.** The seven frames of the chain wind $m$ whole turns
  about one axis in equal steps, and the trapped sphere's frame is a half turn from each
  of them: with $\gamma = \pi m/7$, chain frame $j$ is a half turn about the axis
  $(\cos j\gamma, \sin j\gamma, 0)$ and the trapped sphere's frame is the reference. On
  eight, $\gamma = \pi m/8$.
- **B7. The (2,3) of the earlier notes** (Sources): reading E, direction 2 and twist 3,
  evenly spaced on the seven at the middle tilt.
- **B8. Setting in space.** Rolling knows where the contacts are and agreement does not,
  so how the pattern's axes lie against the cage matters wherever both enter. Twenty
  random settings (one common turn of all frames) are used, and the range is reported.

## 2. The tests, frozen

T1 is a construction worked by head and can fail only if that algebra is wrong. T2 is
expected from the earlier result. T3 can hardly fail for seven; its figure is not known.
T4 to T7 are reports; their figures are not known to me.

- T1: "T1 wound patterns that load no contact: on the cage of seven round one under the frame law F, the pattern of B6 is a no-load pattern (every first difference below 1e-9 J) with energy 14 J + 7 J (1 - cos(2 pi m/7)) to 1e-9 J, for m = 1, 2 and 3, and the two-valued form followed round the chain comes back reversed for m = 1 and 3 and unchanged for m = 2"
- T2: "T2 agreement alone lets them go: with no rolling rule, each of the three patterns of T1 has a second difference of the agreement energy below -1e-6 J, so it is not a resting state"
- T3: "T3 rolling keeps them: with the rolling contacts as springs seated where the pattern is and centres held, each of the three patterns of T1 is a resting state of the two energies together once k_t d^2/J is above a finite figure, in every one of the 201 arrangements of seven round one and 20 settings in space; the least and greatest such figure are reported for each m"
- T4: "T4 report, the (2,3) of the earlier notes under exact rolling: with the trapped sphere at the frame that leaves the least first difference, its agreement energy, the largest turning moment agreement puts on a sphere, the least slide forces that hold it with centres held and the greatest force they put on a centre, and for the cage alone the contact forces that hold it, their greatest push and pull and the sum of the pushes, over the 201 arrangements and 20 settings"
- T5: "T5 report, the list of no-load patterns: every point found from 3000 random starts of a static search for vanishing first differences of F on the cage of seven, grouped by energy to 1e-6 J and by its turns, with the turns round the chain and to the trapped sphere, whether every turn is nothing or a half turn, the sign round the chain where no turn is a half turn, and the number of second differences below -1e-7 J"
- T6: "T6 report, eight round one: for the all-agree state and for the patterns of B6 with m = 1 to 4 on eight (energy 16 J + 8 J (1 - cos(2 pi m/8))), whether each is a no-load pattern, and the second difference of the agreement energy along the one motion that rolling leaves, over the 201 arrangements and 20 settings, and so whether the two rules together keep it"
- T7: "T7 report, small turns of everything: at the all-agree state with centres held and k_t d^2 = J, the least second difference of the two energies together over all small turns, and the number of motions that cost nothing, for seven round one, eight round one and the two triangles"
- S1: "S1 verdict: if T1 and T3 hold the verdict is KEPT BY ROLLING, WEIGHED BY AGREEMENT, meaning that with both rules on the cage of seven there are wound patterns with definite energies that load no contact and stay where they are put once rolling is stiff enough, and it adds WHICH AGREEMENT ALONE LETS GO if T2 holds; if T1 fails the verdict is NO SUCH PATTERN AS CONSTRUCTED; if T1 holds and T3 fails the verdict is NOT KEPT, with the case named"

## 3. Method

- First and second differences of F in closed form (the code of the cage-of-seven test,
  already checked there against central differences), turned into the frame of space so
  that they meet the rolling table's turns.
- T3. With centres held the slide energy of small turns $\theta$ from the seats is
  $\tfrac12 k_t|A\theta|^2$, $A$ the table of the rolling test with $d = 1$. The figure is
  the largest value of $-v^{\mathsf T}H v / v^{\mathsf T}A^{\mathsf T}A v$ over turns $v$,
  with $H$ the second differences of F.
- T4. Centres held: slide forces $f$ with $A^{\mathsf T}f$ equal and opposite to the first
  differences, the least such set. Alone: the same with pushes, from the alone table of
  the cage-store test; it has full rank, so the set is unique.
- T5. A least-squares search on the first differences from random frames; a point is
  kept if every first difference is below $10^{-9}J$. Finding a list does not prove it
  complete.
- T6. The one motion is the null vector of $A$ for eight.

## 4. What would change the picture

- If T1 fails, my construction is wrong and no wound no-load pattern is known.
- If the list of T5 holds a pattern with unequal turns that are not half turns, a pattern
  with two counts might be kept without load; the note would say which.
- If on eight no wound pattern is kept (T6), the even cage's free motion undoes them.

## 5. Declared: worked or known before this note was committed

1. **Under exact rolling the bare question is trivial.** The cage of seven cannot turn
   at all (the rolling result), so every pattern of frames whatever stays as it is put,
   and its energy is whatever agreement gives it, anywhere from nothing to $28J$. So
   "kept" alone picks nothing out. What can pick something out is B5: the patterns that
   are kept without any force in any contact.
2. **T1 by head.** A half turn is where $J(1 - \cos\Delta)$ is flat, so the seven
   contacts to the trapped sphere put no moment on anything. Chain frame $j$ is then a
   turn of $2j\gamma$ about the third axis applied to one fixed half turn, so each sphere
   of the chain sees its two neighbours at equal and opposite turns of $2\gamma$ and
   their moments cancel. Closing the chain needs $14\gamma$ to be whole turns, which is
   $\gamma = \pi m/7$. Energy: $7\times 2J$ and $7J(1 - \cos 2\gamma)$. The two-valued
   form advances by $\gamma$ a step and so by $\pi m$ round the chain: reversed for odd
   $m$. These are plain windings about one axis with one count. They are not a (2,3).
3. **Other no-load patterns known by head.** Any pattern in which every pair in contact
   differs by nothing or by a half turn about one of three fixed square axes: energy
   $2J$ times the number of contacts that differ, which is 0 or lies from 3 to 14. One
   sphere of the chain turned half a turn about any axis: $6J$.
4. **T2, from the earlier result:** under F alone the only resting state found on the
   cage was all eight agreeing, in 600 of 600 searches (Sources).
5. **T3 for seven:** the slide energy is positive for every small turn (the rolling
   result's rates are all above zero), so some finite stiffness always suffices.
6. **Both rules cannot be the law of the whole medium's turning** (*exact*, by head, and
   already on this branch). Agreement between touching spheres is a grip on twist and
   roll. On a net with only even closed chains, rolling alone leaves free the turn in
   which neighbours go opposite ways; agreement alone leaves free the turn in which all
   go the same way; the two together leave none. The first derivation's result has it for waves: any such grip gives light
   a rest frequency, bounded by measurement to $10^{-49}$ of the slide grip (Sources).
   So this test is about the cage only. If both rules hold there, agreement has to be
   something the cage has and the open medium does not.
7. **By head, for the cage alone:** contact forces that balance among themselves have
   pushes that add to nothing, because slide forces are across their contacts. So unless
   every push is zero, a pattern that loads the contacts needs some contact to pull, or
   pressure from outside. I expect T4 to show pushes of both signs.
8. **T6, all agreeing:** the one motion of eight turns each chain sphere against the
   still trapped sphere, which agreement resists; so I expect that state to be kept.
9. Nothing was computed for this note before it was committed. The figures of T3 to T7
   are not known to me. No published result was looked up for it.

## 6. Expected

T1, T2, T3 hold. T4: not at rest, moments of order $J$, pushes of both signs. T5: the
levels of §5 items 2 and 3, and others I cannot predict. T6: all agreeing is kept; the
wound patterns I do not know. T7: no motion left that costs nothing. Verdict expected:
KEPT BY ROLLING, WEIGHED BY AGREEMENT, WHICH AGREEMENT ALONE LETS GO.

## 7. Not attempted here

No figure is aimed at, and the muon's ratio is not tested here. Not attempted: how a
wound pattern comes to be there; rolling contacts that re-seat; the two-valued laws T+
and T−; motion of a cage that carries a pattern; the cage inside a medium.

## Sources

- `research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_prereg.md`:42: "**F**, the frame law, $E = 2J\sum(1 - c^2)$, which sees frames only;"
- `research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_result.md`:100: "| F | 1 | 0.0000 | 600 of 600 | 3 | all 0° | all 0° |"
- `research/2026-12-23_the-electrons-object-defined-from-first-principles_prereg.md`:101: "reading E has frames $F_j = R_z(a x_j)\,R_y(\theta)\,R_z(b x_j)$;"
- `research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_result.md`:143: "| Seven round one | centres held | 24 | 28 | 24 | 4 | 0 |"
- same file :145: "| Eight round one | centres held | 27 | 32 | 26 | 6 | 1 |"
- `research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`:41: "- Any grip at all on twist or roll gives the wave a rest frequency, which for light is a"
- same file :42: "mass. The measured limit on the photon mass needs that grip to be below $10^{-49}$ of the"
