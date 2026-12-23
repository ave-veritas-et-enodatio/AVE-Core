# What picks one pattern on the cage: whole turns, the sign, and other candidate rules

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Program step chosen by Grant on
a card (§0). This note is committed before its tests are run. The order of commits can show
only that order; what was worked or known beforehand is declared in §5, and it is a good
deal: two of the tests are algebra worked by head, one fact was read off the stored list of
the last result, and one test is bookkeeping. Hypothesis level. Nothing here is a ruling.
Paper only: counts, sums over fixed frames, first and second differences of a fixed energy,
and static searches for points where first differences vanish or an energy is least (the
path a search takes means nothing). Nothing is stepped in time and no engine code is used.

**Tags.** Kind: rules of choice among the static patterns of a defined object, and counts
of what each leaves. Where: one cage of eight spheres (local, three grains). How fast:
static. How strong: large signal (half turns and whole turns). Depends on our net: not on
the net; §5 item 2 holds for any closed chain on any net.

**Labels.** *Grant*: his words. *Standard*: textbook. *Exact*: algebra or a count. *Mine*:
my argument, unaudited.

## 0. What was asked

*Grant* (card, 2026-12-23 15:04Z): chose "What picks one pattern" on "Choose the next
paper step now that the cage holds, weighs and picks nothing". The option read: "I look on
paper for a rule that singles out one kept pattern from the long list, starting with whole
turns and the exclusion sign."

His choice covers this paper step. It is not a ruling that any rule below is the medium's,
nor that the cage is the electron.

## 1. Assumptions, frozen

- **B1. The object.** The cage of seven round one of the last three tests, each sphere
  carrying a full frame which is its own orientation, the frame law F on all fourteen
  contacts with $J = 1$, $E = J\sum(1 - \cos\Delta)$, and exact rolling at every contact
  (Sources). Under exact rolling the cage cannot turn at all, so every pattern is kept and
  "kept" chooses nothing (§5 item 1).
- **B2. The same pattern.** Two patterns are counted as one when they differ by one common
  turn of all eight frames in space, by one common re-marking of all eight spheres, or by
  stepping or reversing the order of the seven round the chain (fourteen ways). The frame
  law cannot tell such patterns apart.
- **B3. The rules, each a candidate and none of them Grant's.**
  - *No load.* Every first difference of the agreement energy is below $10^{-9}J$:
    the pattern leans on no contact (the long list of the last result).
  - *Each contact at rest.* Stronger: every one of the fourteen turns is nothing or a half
    turn, to $10^{-4}$ of a degree, so that no contact carries a moment even before the
    moments on a sphere are added.
  - *Lightest.* Of the patterns left, the one of least agreement energy, the state in
    which all eight agree being set aside as no pattern at all. Under exact rolling nothing
    can shed weight, so this is a rule about what is cheapest to make, not a thing the
    cage does.
  - *Single.* The pattern is not one of a continuous family: the number of its second
    differences within $10^{-7}J$ of zero equals the number of independent common turns
    of B2 at that pattern (the rank of the six, to $10^{-8}$).
  - *Sign reversed.* Every turn between neighbours of the chain is short of a half turn,
    and the two-valued form of the frames, followed by its nearest step once round the
    seven, comes back reversed. By §5 item 2 this is the same as an odd number of whole
    turns round the chain, so on this object "whole turns" and "the sign" are one rule.
  - *Even.* The pattern looks the same from every place on the chain: stepping one place
    round, followed by one common turn in space and one common re-marking, gives the same
    pattern back, the trapped sphere's frame included.
- **B4. Which rules use only what the two laws supply.** No load, each contact at rest,
  single and lightest use the agreement energy and nothing else. Sign reversed is a label
  asked of the pattern from outside: it is what the electron-object step found a (2,3) to
  carry (Sources), it is not the exchange sign of the earlier exclusion step, which lives
  on the hops of the contact-number medium (Sources), and it is not shown to be the sign
  under a turn in space. Even is a symmetry that agreement has and that, by V3, no
  arrangement of seven in space can have. These two are **put in by hand**.
- **B5. A kind.** With every contact short of a half turn, the seven signs of V1.
- **B6. The list.** The no-load patterns found by the searches of V5, each with its
  frames. The stored list of the last result has no frames and is used only to compare
  energy levels. A **level** is an energy to $10^{-6}J$.
- **B7. The even patterns expected by head** (§5 item 4), the trapped sphere's frame being
  the reference and $j = 0,\dots,6$ counting round the chain:
  (a) all eight agree, $0$;
  (b) every chain frame the same half turn, $14J$;
  (c) the wound patterns of the last note, chain frame $j$ a half turn about
  $(\cos j\gamma, \sin j\gamma, 0)$ with $\gamma = \pi m/7$, $m = 1, 2, 3$,
  $14J + 7J(1 - \cos(2\pi m/7))$;
  (d) chain frame $j$ a turn of $\theta_0 = \arccos u$ about
  $(\cos 6\pi j/7, \sin 6\pi j/7, 0)$, with $g = -1/(2(1 + \cos(\pi/7)))$ and
  $u = (2g - 1 + \cos(\pi/7))/(1 + \cos(\pi/7))$, energy
  $7J[(1 - u) + 2(1 - g^2)] \approx 22.3332J$ and $\theta_0 \approx 109.2^\circ$;
  (e) chain frame $j$ a half turn about the axis at the angle $\beta$ from the third axis
  and at azimuth $j\varphi$, with $\tan^2\beta = -1/\cos\varphi$ and $\varphi = 4\pi/7$
  or $6\pi/7$, every one of the fourteen contacts then at a half turn, $28J$.

## 2. The tests, frozen

V1 is bookkeeping and can hardly fail. V3 and V4 are algebra worked by head and fail only
if that algebra is wrong. V2 is expected from an earlier result and could fail. V5 and V6
are reports; apart from §5 item 3 their figures are not known to me.

- V1: "V1 whole turns sort, bookkeeping that can hardly fail: with every contact short of a half turn a pattern has seven signs, one for each triangle made by the trapped sphere and two neighbours of the chain, and the sign round the chain is their product; along 200 random paths of 2000 small steps on which every contact stays short of a half turn no sign changes; there are 128 sets of seven signs, 18 up to stepping or reversing the chain, and 9 of the 18 have the chain's sign reversed"
- V2: "V2 the floor for a reversed sign: the least agreement energy over all patterns whose sign round the chain is reversed, border included, found by a static search from 200 random starts, is reached on the border, at least one contact of the chain being at a half turn to within 1e-5 in cos(turn/2); the figure, the turns there and the greatest first difference there are reported"
- V3: "V3 no evenness in space for seven, by head: no turn or mirror turn of space about the trapped sphere carries an arrangement of seven round one into itself stepping the chain one place; checked as the root-mean-square misfit of the best such motion, which is above 1e-6 d in every one of the 201 arrangements, while for the regular zigzag of eight built from its formula it is below 1e-9 d; the least and greatest misfit for seven are reported"
- V4: "V4 the even no-load patterns, by head: every no-load pattern found by a static search inside the even patterns (2000 random starts) has, to 1e-6 J, one of the energies 0, 14, 14 + 7(1 - cos(2 pi m/7)) for m = 1, 2, 3, 28, or 7((1 - u) + 2(1 - g^2)) with g = -1/(2(1 + cos(pi/7))) and u = (2g - 1 + cos(pi/7))/(1 + cos(pi/7)); and each of the eight patterns of B7, built from its formula, is even and is a no-load pattern of the whole cage with first differences below 1e-9 J"
- V5: "V5 report, the list and how far it reaches: four static searches of 3000 random starts each for no-load patterns of the whole cage, as in the last result with new seeds; the levels found, how many of the 84 levels of the stored list are found again, how many new levels each further search adds, and which of the patterns of B7 are found"
- V6: "V6 report, what each rule leaves: in the list of V5, for no load alone and with each-contact-at-rest, sign-reversed and even added singly and together, the number of levels left, the lightest level other than all-agree with whether it holds one single pattern, several, or a family, and the lightest single pattern with whether it is alone at its level"
- S1: "S1 verdict: if in V6 the lightest no-load level with the sign reversed holds one single pattern and nothing else, the verdict is THE SIGN AND LEAST WEIGHT PICK ONE, ON AN INCOMPLETE LIST, and the pattern is named; if not, and V4 holds, the verdict is ONE IS PICKED ONLY WITH EVENNESS ADDED BY HAND, the pattern being the one wound once at 14 J + 7 J (1 - cos(2 pi/7)); if neither, NOT PICKED; and in each case WITHOUT THE SIGN THE LIGHTEST IS ONE SPHERE TURNED HALF ROUND is added if V6 finds that pattern single and alone at 6 J with no lighter level but all-agree"

## 3. Method

- Frames as unit four-vectors (the two-valued form); the turn across a contact has
  $\cos(\Delta/2) = |q_i\cdot q_j|$, and the nearest step keeps the sign of $q_i\cdot q_j$
  positive. First and second differences of F in closed form (the code of the
  cage-of-seven test, checked there against central differences).
- V1. A triangle's sign is the product of the signs of $q_i\cdot q_j$ on its three
  contacts. A path: every frame is given a small random turn (0.02 radian) at each step,
  and a step is refused if it brings any contact within 0.05 radian of a half turn. The
  counts are by listing all 128 sets.
- V2. The energy is made least over eight unit four-vectors with the product of each
  chain neighbour pair kept at or above zero, one pair having its sign reversed, by a
  standard constrained minimiser. This reaches every pattern whose sign is reversed and
  the border of that set.
- V3. The best motion is the orthogonal matrix, of either hand, that makes
  $\sum_k |Qc_k - c_{k+1}|^2$ least over the seven centres. The regular zigzag of eight:
  centres at azimuths $45^\circ k$ and heights alternately $\pm\sin\lambda$, with
  $\cos^2\lambda\,(1 + \cos 45^\circ) = 3/2$.
- V4. Inside the even patterns: the trapped frame is the reference, chain frame $k$ is
  $A^kR_0A^{-k}$, and the unknowns are the two turns $A$ and $R_0$. A least-squares search
  on the 24 first differences of the whole cage together with the misfit on closing
  ($A^7R_0A^{-7}$ against $R_0$); a point is kept when all are below $10^{-9}$.
  Evenness of a given pattern is tested by bringing the trapped frame to the reference
  and fitting one turn that carries each chain frame's axis to the next (axes without
  heads where the turn is a half turn), with equal turns to the trapped sphere; misfit
  below $10^{-6}$.
- V5, V6. The search of the last result (least squares on the first differences from
  random frames; a point is kept if every first difference is below $10^{-9}J$), points
  grouped by energy to $10^{-6}J$ and by their fourteen turns as before, one set of frames
  stored for each group. Within a level, patterns are told apart by their fourteen turns
  to $10^{-3}$ of a degree, taken up to the fourteen orderings of B2. Finding a list does
  not prove it complete.

## 4. What would change the picture

- If V2 fails, a pattern with the sign reversed rests under agreement alone, with no
  rolling at all, against the earlier result; it would be named and checked first.
- If the lightest no-load pattern with the sign reversed is single and is not the one
  wound once, there is a candidate object that no note has built; it would be named.
- If V4 fails, my sorting of the even patterns is wrong and the second branch of S1
  cannot be awarded.
- If the searches of V5 keep adding levels at the same rate, any statement about "the
  lightest" in the list is weak, and the note will say so.

## 5. Declared: worked or known before this note was committed

1. **Kept chooses nothing.** Under exact rolling the cage of seven cannot turn (the
   rolling result), so every pattern stays as put. A pick has to come from a further rule.
2. **Whole turns of a frame count only as odd or even** (*standard*). A closed path of
   frames that turns twice about an axis can be shrunk to nothing; one that turns once
   cannot; so the only count kept round a closed chain is odd or even, and odd is the
   two-valued form coming back reversed. Whole numbers that are kept one by one need a
   quantity that lives on a circle, as the contact number of the earlier medium does. So
   a chain of frames cannot keep a 2 and a 3 apart; it keeps whether they add to an odd
   number, which is what the electron-object step found (Sources).
3. **Read off the stored list before this note** (its first entry and its summary).
   The lightest no-load pattern stored is one sphere of the chain turned half round,
   $6J$, with one second difference below zero and five within $10^{-7}$ of zero. By
   head, five is the number of its independent common turns (a common turn about the
   half turn's own axis leaves it unchanged), so it is a single pattern in the sense of
   B3; which axis the half turn is about is a matter of common turns. So the rules that
   use only the two laws already pick something: the least defect, not a wound pattern.
   Also from the stored summary: only 64 of its 1,256 groups have every chain turn short
   of a half turn, 17 with the sign reversed and 47 unchanged. I have not looked at which
   they are, nor at their energies.
4. **V4 by head.** Bring the trapped frame to the reference. An even pattern then has
   chain frames $A^kR_0A^{-k}$: all at the same turn $\theta_0$ from the trapped frame,
   about axes $n_k = A^kn_0$, and closing needs $A^7$ to leave $R_0$ unchanged. The moment
   on the trapped sphere is $\sin\theta_0\sum_k n_k$. So either $\theta_0$ is nothing
   (all agree), or it is a half turn, or the axes add to nothing, which needs $n_0$ square
   to the axis of $A$ and $A$ a turn of $2\pi j/7$. *Half turn:* the moment on a chain
   sphere is $\sin 2\gamma$ times $n_k\times(n_{k-1} + n_{k+1})$, $\gamma$ the angle
   between neighbouring axes; it vanishes when the axes are all one (b), lie on a great
   circle (c, where closing allows steps of $\pi m/7$ because a half turn's axis has no
   head), or have $\gamma$ a right angle (e). *Other turns:* by the symmetry of the
   arrangement the moment on a chain sphere lies along its own axis and is the slope of
   $E(\theta_0) = 7[(1 - \cos\theta_0) + 2(1 - g^2)]$, with
   $g = \cos^2(\theta_0/2) + \sin^2(\theta_0/2)\cos(2\pi j/7)$; the slope vanishes
   inside the range only for $j = 3$, at (d). Pattern (d) is the top of the hill on the
   even path from the pattern wound once down to all agreeing: along that path the
   wound-once pattern can be unwound without leaving the even patterns, over a rise of
   about $5.70J$.
5. **Which even patterns carry the sign, by head.** Reversed: the wound patterns with
   $m = 1$ and $3$, and (d). Unchanged: (a), (b), and $m = 2$. Not defined: (e). Pattern
   (b) is single by the count of item 3. So I expect even with lightest to give (b), the
   trapped sphere turned half round against all seven at $14J$, and even with the sign
   and lightest to give the pattern wound once at $16.6356J$.
6. **V3 by head.** A motion that steps the chain one place returns every centre after
   seven steps, and the seven centres do not lie in one plane through the middle (seven
   steps of sixty degrees along a great circle cannot close), so its seventh power is no
   motion at all. A mirror turn has no odd power equal to no motion, so the motion is a
   turn of $2\pi j/7$ about an axis and the centres lie evenly on a circle about it.
   Neighbours touching needs $\sin\rho\,\sin(\pi j/7) = \tfrac12$ for the circle's
   angular radius $\rho$: impossible for $j = 1$; for $j = 2$ and $3$ the centres next to
   each other on the circle are then $32.2^\circ$ and $25.7^\circ$ apart, less than the
   sixty degrees of touching, so the spheres would overlap.
7. **V2, expected from the earlier result:** under F alone the only resting state found
   on the cage was all eight agreeing, in 600 of 600 searches (Sources), so the floor
   should lie on the border. By head the figure lies between about $3.6J$ (the bare chain
   needs $2.6356J$, Sources, and some turn to the trapped sphere must reach a right
   angle) and $6J$.
8. Nothing was computed for this note before it was committed. Apart from item 3 the
   figures of V2, V5 and V6 are not known to me. No published result was looked up for it.

## 6. Expected

V1, V3 hold. V4 holds if the algebra of §5 item 4 is right. V2 holds. V5: most stored
levels found again and new ones added. V6: no load alone gives the one sphere turned half
round; even gives (b); even with the sign gives the pattern wound once; what the sign
alone gives I do not know. Verdict: the first or the second branch of S1, I cannot say
which, with the added line.

## 7. Not attempted here

No figure is aimed at, and the muon's ratio is not tested here. Not attempted: how a
pattern comes to be there, which is where "lightest" would have to act; the two-valued
laws T+ and T−; rolling contacts that re-seat; the cage inside a medium; eight round one
and other cages; the least weight of each of the eighteen kinds.

## 8. Asked while this note was being written

*Grant* (spoken, machine-transcribed, may be misheard; 2026-12-23 15:13Z): "In the concept
of why a 2-3 face space could be required for a lock, is that the minimum toroidal to
poloidal spin required to create self-intersecting flux lines where you could have a
nonlinear divergence in inductance or capacitance?" ("face space" is probably "phase
space".)

He was answered, with the warning that it was unchecked: that 2 and 3 is the smallest
winding that is knotted and not one that meets itself; that a tight knot forces its
strands together at three places, where a coupling between strands could stop being
linear; and that the corpus keeps the (2,3) in phase space with a plain loop in real space.

Checked (*mine* unless labelled):

- *Standard.* A line that winds $p$ times one way and $q$ times the other on a ring
  surface never meets itself when $p$ and $q$ share no factor. It is knotted only when
  both are at least 2, and 2 and 3 is the least such pair (the trefoil). So "smallest
  knotted" is right, and meeting itself is not what 2 and 3 buys.
- *Exact.* Lines on a ring surface all pass through one point only when the ring has no
  hole left, the tube as wide as the ring, which is the toroid of his question of 12-21.
  Then every line that goes through the hole at all passes through the centre, a winding
  of 1 and 1 as much as one of 2 and 3. Meeting at a centre belongs to the ring's
  proportions and not to the two counts.
- *Standard.* The lines of a field can meet only where the field is zero, or at a source.
  Where his toroid's lines met, the field cancelled, as he said then. So a meeting point
  is where the stores are least loaded. A store fills or gives way where lines are
  crowded, not where they cross.
- The three places. A trefoil's flat picture has three crossings (*standard*). A rope
  trefoil pulled tight touches itself along much of its length and not at three points
  (from memory, not retrieved today). A coupling between strands that stops being linear
  there is in no law on this branch and is not tested; it is the answer's suggestion, not
  his and not mine.
- The corpus line is as he was told (Sources).
- On this branch: the lock of seven holds every pattern (§5 item 1), so no winding is
  required for the lock itself; a chain of frames keeps only whether the two counts add
  to an odd number (§5 item 2), which is the rule "sign reversed" of B3, so that rule is
  the part of his (2,3) that this step can test; and the (2,3) as built in the earlier
  notes leans on its contacts (the last result).
- One thing on this branch does stop being linear. The agreement law is a cosine: it
  levels off at a half turn, where a contact carries no moment. Most of the no-load
  patterns in the stored list have at least one contact sitting exactly there (all but at
  most 64 of the 1,256 groups, §5 item 3). Whether that is the bend he means is his to
  say.

No test above is changed by this.

## Sources

- `research/2026-12-23_roll-and-agree-together-on-the-cage-kept-by-rolling-weighed-by-agreement-and-nothing-picked_result.md`:46: "A search found 1,256 groups of no-load"
- same file :49: "lightest found is one sphere turned half round, at 6.00 $J$."
- same file :133: "**The list is known to be incomplete.** The search did not reach the state in which all"
- `research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_result.md`:100: "| F | 1 | 0.0000 | 600 of 600 | 3 | all 0° | all 0° |"
- same file :50: "seven under F also rests with one whole turn shared evenly round it (2.6356 $J$),"
- `research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_result.md`:143: "| Seven round one | centres held | 24 | 28 | 24 | 4 | 0 |"
- `research/2026-12-23_the-electrons-object-defined-from-first-principles_result.md`:30: "chain, the two-valued form of the frames comes back reversed whenever the two counts add"
- `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md`:69: "two dressed hops anticommute exactly when their contacts share a sphere. Every pair was checked."
- `manuscript/ave-kb/common/electron-plumbing-primer.md`:56: "**In real space** it is the $0_1$ **unknot**"
