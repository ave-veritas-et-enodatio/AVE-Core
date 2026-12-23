# Ring signs other than rest: can a pattern of half-turn rings leave only two-part waves at the top of a filled sea — RESULT: NO PATTERN ON THE LIST LEAVES ONLY POINTS AT THE TOP OF A FILLED SEA

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Counting of patterns by exact arithmetic
on whole numbers, eigenvalues of fixed matrices for one unit's levels on closed blocks of the
net, and arithmetic. No engine code, nothing stepped in time, no relaxation by repeated
steps, no KB or manuscript edit, no claim minted, no matrix row, no status changed.

Prereg-file: research/2026-12-22_contact-pattern-medium-ring-signs-other-than-rest_prereg.md
Prereg-commit: 3deeb3d1bc1b68f54e5c150327d8ae379cc53685

**What this is.** The result of the step Grant chose. The claim, the changed assumption, the
method and ten pass tests were committed before anything was computed (commit `3deeb3d`).
Nothing in the frozen part was changed afterwards. Read-outs that the frozen part did not
list are marked "extra".

**Grant's choice.** *Grant* (decision card, 2026-12-22 20:30Z): "Ring signs other than
rest".

**This step changes an assumption, on top of the last one.** Chosen rings rest at half a
turn, which is the same as a fixed pattern of signs on the hops. Nothing found here is
carried into the other notes of this branch unless Grant rules on it.

**Labels and tags.** *Grant*, *Mine*, *Standard*, *Corpus*: as in the other notes on this
branch. Kind: levels of one unit, and which of them a sea of units fills. Where: a property
of the bulk medium, over the whole zone of wave vectors; patterns that repeat with the cube
of eight spheres at most. How fast: static levels; nothing moves. How strong: whole units of
the count, every ring at its rest value.

---

## 0. One screen

- **The claim fails, as I leaned to expect.** The seven tests of the list and of the levels
  hold. The first test of the claim fails, so the other two are not reached. The frozen
  summary line that applies is the title.
- **The list.** Thirty-two patterns, as counted by pencil, of six kinds. Each is a fixed
  pattern of plus and minus signs on the hops. A third, a half or two thirds of the rings
  rest at half a turn.
- **Every filling but one half ends on a surface,** for every one of the thirty-two.
- **At one half the filled and the empty levels meet,** as they must on a net whose spheres
  are of two colours with every contact joining unlike colours. Where they meet is a
  surface in three kinds and a set of lines in the other three (extra). In no kind is it a
  set of points.
- **A lone unit** has its lowest level raised from $-3t$ to between $-2.85t$ and $-2.75t$,
  and that level is shared by two or four states. It is not a two-part point.
- **What it means (mine).** Letting rings rest at half a turn, in any pattern up to the
  cube, does not make the two-part waves the low states. On this road the first thing
  after exclusion that the spin step said has to be true is still not met.

## 1. The frozen tests and their outcomes

- Frozen (L1): "L1 signs that repeat with the net do nothing: every ring crosses each of the six kinds of contact an even number of times, so hop signs that repeat with the net leave every ring at rest"
  - Outcome: HOLDS. Every one of the 384 rings of the block crosses five of the six kinds of contact twice each and the sixth not at all. Signs that repeat with the net move no ring.
- Frozen (L2): "L2 the list: the ring patterns that leave every cell with none or two of its three rings at half a turn number eight when they repeat with the net and thirty-two when they repeat with the cube of eight spheres"
  - Outcome: HOLDS. Eight and thirty-two. The cell conditions have rank 3 and 7, as the pencil count said.
- Frozen (L3): "L3 every pattern is a pattern of hop signs: each of the thirty-two is given by hop signs that repeat with the block of 256 spheres, and each of the eight by hop signs that repeat with the block of 32"
  - Outcome: HOLDS. Hop signs were found for all thirty-two on the block of 256, and for the eight on the block of 32. Extra: all thirty-two can be given by signs that repeat with the block of 32.
- Frozen (L4): "L4 kinds: by their levels the eight fall into three kinds, the pattern of rest alone, three alike and four alike"
  - Outcome: HOLDS. One, three and four. Sorted levels agree within a kind to $2\times10^{-14}\,t$ and differ between kinds by at least $0.11\,t$.
- Frozen (C1): "C1 rest gives the plain bands: for the pattern of rest the lowest level is -3t and the levels over the grid are those of the plain hop to 1e-10 t"
  - Outcome: HOLDS. Lowest level $-3t$; largest difference from the plain bands $2.4\times10^{-14}\,t$.
- Frozen (C2): "C2 the choice of signs does not matter: for one pattern of every kind, a second set of hop signs giving the same rings gives the same levels over the grid to 1e-10 t"
  - Outcome: HOLDS. For one pattern of each of the six kinds, two further sets of signs were tried: the set that repeats with the block of 32, and the first set with spheres and three sheets flipped at random (different on 177 to 205 of the 384 contacts). The levels agree to $1.8\times10^{-14}\,t$.
- Frozen (C3): "C3 sums: for every pattern the levels over the grid add to zero and their squares add to 3 t^2 for each sphere, to one part in 1e10"
  - Outcome: HOLDS. Over the 55,296 levels of each pattern the sum is below $10^{-12}\,t$ and the squares come to $3t^2$ for each sphere to rounding.
- Frozen (F1): "F1 a sea with points only at its top: for at least one pattern on the list and one filling, the filled levels are nowhere above the empty ones and the two meet at isolated points only"
  - Outcome: FAILS, as I leaned to expect. For all thirty-two patterns, at every filling but one half the filled levels are above the empty ones somewhere (by at least $0.007\,t$): a surface. At one half the two meet, and in none of the six kinds at isolated points: round every one of the twenty meeting points examined in each kind, the difference between the two levels falls to nothing on both small spheres (largest value found, divided by the radius, $1.4\times10^{-11}\,td/\hbar$, against the frozen 0.02).
- Frozen (F2): "F2 two-part waves at those points: at every such point two levels or four meet, and they leave it in straight lines in every direction"
  - Outcome: NOT REACHED. There is no such point.
- Frozen (F3): "F3 one speed: at every such point the levels leave at a speed that is the same in every direction and for both levels to within one part in a hundred"
  - Outcome: NOT REACHED. There is no such point.

The frozen summary line that applies: "NO PATTERN ON THE LIST LEAVES ONLY POINTS AT THE TOP
OF A FILLED SEA".

## 2. The list and its kinds

A kind is a set of patterns whose levels over the grid, sorted, are the same.

| kind | patterns | among the eight | rings at half a turn | lone unit's lowest level | states sharing it | the half-filled sea ends on (extra) |
|---|---|---|---|---|---|---|
| rest | 1 | yes | none | $-3.0000\,t$ | 1 | a surface |
| B | 6 | no | one third | $-2.8478\,t$ | 2 | lines |
| C | 12 | no | one half | $-2.8051\,t$ | 2 | lines |
| D | 4 | yes | one half | $-2.7913\,t$ | 4 | a surface |
| E | 6 | no | two thirds | $-2.7491\,t$ | 2 | a surface |
| F | 3 | yes | two thirds | $-2.7979\,t$ | 2 | lines |

- "States sharing it" is counted in a closed block of 24 repeats a side.
- By the pencil argument of the frozen note, D is a half turn threading the net along a
  body diagonal of the cube and F along an edge. The counts of four and three agree. Which
  is which was not checked separately.
- *Extra.* Every pattern needs signs that repeat with a block of only 32 spheres, so the
  largest problem is 32-by-32. The 256-by-256 levels of the frozen method and the 32-by-32
  ones agree to $2\times10^{-14}\,t$ for every kind.
- *Mine.* The lowest level cannot be a two-part point: at such a point one of the two
  levels goes down on leaving it.

## 3. The sea

### 3.1 Every filling but one half

For each of the thirty-two patterns and each of the 254 other fillings, on the grid the
highest filled level is above the lowest empty one. The least amount, by kind:

| kind | rest | B | C | D | E | F |
|---|---|---|---|---|---|---|
| least overlap ($t$) | 0.033 | 0.013 | 0.021 | 0.045 | 0.007 | 0.027 |

A value found on the grid is a floor for the true overlap, so each of these is a surface.

### 3.2 One half

On the grid the highest filled and the lowest empty level are both zero to $10^{-15}\,t$ in
every kind. The frozen search, from the twenty grid points where the two are closest, ended
on a meeting point from every start. Round each, on spheres of radius $0.01/d$ and $0.02/d$:

| kind | grid points where the two meet, of 216 | largest of the least differences over radius ($td/\hbar$) | isolated points |
|---|---|---|---|
| rest | 20 | $5\times10^{-14}$ | 0 of 20 |
| B | 4 | $1.2\times10^{-11}$ | 0 of 20 |
| C | 4 | $1.1\times10^{-11}$ | 0 of 20 |
| D | 14 | $4\times10^{-15}$ | 0 of 20 |
| E | 32 | $9\times10^{-15}$ | 0 of 20 |
| F | 22 | $1.4\times10^{-11}$ | 0 of 20 |

The frozen threshold for an isolated point is 0.02. Every sphere round every meeting point
is crossed by the set where the two levels meet.

### 3.3 What the meeting set is (extra)

Counted on 27,000 wave vectors in the zone of the block of 32, moved off the special
points: the share that has a level within a width $w$ of zero. Doubling $w$ doubles the
share for a surface, multiplies it by four for lines and by eight for points.

| kind | share at $w = 0.02\,t$ | at $0.04\,t$ | at $0.08\,t$ | factor per doubling | reading |
|---|---|---|---|---|---|
| rest | 0.0567 | 0.1128 | 0.2243 | 2.0, 2.0 | surface |
| B | 0.0020 | 0.0084 | 0.0374 | 4.2, 4.4 | lines |
| C | 0.0031 | 0.0137 | 0.0544 | 4.4, 4.0 | lines |
| D | 0.0610 | 0.1289 | 0.2678 | 2.1, 2.1 | surface |
| E | 0.1289 | 0.2424 | 0.4498 | 1.9, 1.9 | surface |
| F | 0.0037 | 0.0141 | 0.0515 | 3.8, 3.7 | lines |

## 4. What I expected and what came out

- The tests of the list and the checks hold, as expected.
- F1 fails, as I leaned to expect, and for the reasons written down: no filling away from
  one half escapes a surface, and at one half the meeting set is lines.
- Not foreseen: in two kinds besides rest (D and E) the half-filled sea still ends on a
  surface, not on lines. And every pattern can be written with signs that repeat with the
  block of 32.

## 5. What it means (mine)

- **This road is closed for the list.** Rings resting at half a turn, in any pattern that
  repeats with the cube, do not leave only two-part waves at the top of a sea of units.
- **Why lines and surfaces, and not points (pencil; standard reasoning, from memory).** The
  net's spheres are of two colours and every hop joins unlike colours. With signs only, the
  levels then come in pairs, one above zero for each one below. A level sits at zero where
  one complex number vanishes. That is two conditions on a wave vector with three
  components, which leaves a line. Where the two colours are tied to a shift of the wave
  vector instead of fitting the pattern's repeat, it is one condition, which leaves a
  surface. Points need three. For rest the second case is the known one; that it is also
  the case for D and E is my reading and was not checked.
- **What would have to be true for points (not proposed, not tested).** Something that
  breaks the pairing of levels or adds a condition: a hop between spheres of the same
  colour, or a phase on the hops that is neither nothing nor half a turn. Each is a further
  change of assumption. I name them only to say what the failure rules out and what it does
  not.
- **Lines are not the electron's low states.** Near a line of zero levels the waves are
  two-part across the line and do not move along it.
- **The cost stands.** Every pattern but rest puts a third or more of the rings at half a
  turn, and nothing in the medium picks one.
- **A sea needs a background.** Stated in the frozen note: a sea of charged units needs a
  fixed background count for its field to stay finite, and M2 as it stands has none. That
  applies to this step and to the two sea tests of the last one.

## 6. Limits

- The list is cut at the cube of eight spheres. Patterns with longer repeats were not
  examined, and there is no end to them.
- Only half a turn was allowed.
- Kinds are told apart by their levels on the grid. The searches off the grid were made for
  one pattern of each kind.
- "Surface" and "lines" in §2 and §3.3 come from counting, which is extra. The frozen test
  says only that no meeting point examined is isolated. Twenty meeting points were examined
  in each kind.
- The sea is treated as a filling of one unit's levels. The push energy between its units
  and the background are left out.
- The pencil reason of §5 is from memory and was not looked up today.

## 7. What follows

The spin step's list stands as it was after the last step: exclusion has a known way to be
met; two-part lowest states, a speed equal to light's and the small weight do not. The
paper steps open from here are each a further change of assumption with its own frozen
note. The choice is Grant's and none is started:

1. **A spin on each sphere.** Two states on every sphere changes the count of levels and is
   where the published relative on this net gets its sign pattern. What it would take to
   keep the light and the charge.
2. **What law gives the big ratio.** The weight and the second length, with spin set aside.
3. **A pause to take stock** of where the electron stands after today's steps.

## 8. Checks

- Every frozen line of §1 is copied from the frozen note by a script, not retyped.
- Every figure in §1 to §3 was read from the stored output after the note was drafted.
- The pattern of rest reproduces the last step's bands (C1), and its half-filled sea ends
  on a surface, as the last step found.
- The counts on the block agree with the pencil structure: sign patterns that change no
  ring number $2^{258}$ (255 from flipping spheres, 3 from sheets), and allowed ring
  patterns $2^{129}$ (126 from signs, 3 threadings).
- Scripts and outputs are kept with the project's files (four scripts and five output
  files for this step); they are not part of the repository.
- Sources are those listed in the frozen note. Nothing further was retrieved for the
  result.

## Added 2026-12-23: one level here is a grid figure

Found in the search for both hands at one level
(`research/2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md`,
its §8). The lowest level of a lone unit for the pattern kind D, given in this note as
$-2.7913\,t$, is the lowest on the grid of wave vectors used (2.791288 on grids of 12
and of 24 each way). Between grid points it reaches $-2.79156\,t$. No conclusion in
this note turns on the difference.
