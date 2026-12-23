# Both hands at one level — found on arrangements that are their own mirror image (simple cubic, diamond, face-centred; ths without one speed), with half a turn through their rings; not on our net, whose cells cannot carry that pattern and whose hand sets the two hands at different levels

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. A result note. Hypothesis
level. Nothing here is a ruling, and nothing here proposes a change of net. Paper only:
static geometry and the eigenvalues of small fixed matrices. No run, no engine, no time
stepping, no edit to any existing file.

Prereg-file: `research/2026-12-23_both-hands-at-one-level-a-search-of-the-nets-and-hop-rules-the-branch-has-for-two-part-waves-of-both-hands-above-a-filled-sea-the-list-and-tests_prereg.md`
Prereg-commit: `7142b28ac4b6234d71b2df129b51c8326d43acda` (the tests were committed before any was worked)

**Tags.** Kind: a search by the eigenvalues of fixed matrices, with the pass conditions
fixed first. Where: the bulk. How fast: at the moving unit's own levels, of the order of
the hop, the grain's own rate. How strong: small signal, one unit at a time; a filled sea
is assumed where said. Depends on our net: that is the result; every line names its net.

**Inputs, named as his ruling asks.** Planck's constant, in the hop and in every speed
(units of $t\,d/\hbar$). No measured number enters a test. The electron's weight, the
speed of light and the fine-structure constant enter only §7.

**Labels.** *Grant*: his words. *Carried*: from a finished note on this branch.
*Standard*: textbook. *From memory*: not retrieved today. *By head*: reasoned before the
tests were fixed. *Computed*: from the saved output. *Added after*: worked after the
fixed tests, and not a test. *Mine*: my reading, un-audited.

**FOUND, BUT NOT ON OUR NET.** Two-part waves of both hands at one level, as the only
states at the top of a filled sea, exist on simple cubic (half a turn through every
square), on diamond (half a turn through every six-ring) and on the face-centred net
(half a turn through the faces of every second tetrahedron), and on ths without one
speed. They do not exist on our net under any rule tried.

## 1. In short

1. **Four of the eight arrangements pass, and all four are their own mirror image.** In
   each the rule that passes is of one kind: a unit carried round a ring comes back with
   its sign reversed.

   | arrangement | rule that passes | sea filled to | hands at the meeting | one speed | nothing faster | light |
   |---|---|---|---|---|---|---|
   | simple cubic | half a turn through every square | one half | two of each | yes, $2$ | yes | two waves, one speed |
   | diamond | half a turn through every six-ring | a quarter or three quarters | two of each | yes, $2/\sqrt3$ | **no**, a wave at $\sqrt2$ times it | two waves, one speed |
   | face-centred | half a turn through the faces of every second tetrahedron | one half | two of each | yes, $2\sqrt2$ | yes | two waves, one speed, and three more at the grain's rate |
   | ths | half a turn through every ten-ring | 1, 3, 5 or 7 eighths | eight levels, turning number 0 | **no** | at two fillings of the four | two waves, **speed varies with direction** |

   Simple cubic was known beforehand. Diamond, face-centred and ths were not: I did not
   know how those lines would fall.
2. **Our net does not pass**, under the plain hop, under any ring pattern that repeats
   with the net, or under the turning two-state unit. The body-centred net does not pass
   either.
3. **Why our net cannot carry the pattern that works** (*mine*, seen after). On simple
   cubic, diamond and ths the pattern that passes is every shortest ring at half a turn.
   A pattern of hop signs always gives an even number of half-turn rings round any
   closed cell. Our net's rings close three to a cell (*carried*, Sources 5), so every
   ring at half a turn cannot be laid on it at all.
4. **A hand splits the two hands' levels.** On simple cubic, give the rule a hand by
   turning the unit's label through an angle other than half a turn. The eight points
   stay, and their levels move apart by hand: $2\cos(\varphi/2)\,(3-2m)$ hops, which is
   0.035 hops for each degree between neighbouring hands. On our own net, where the
   two-state unit comes nearest, eight points of one hand sit at one level and eight of
   the other hand sit 0.029 hops away. The electron's link is about $10^{-15}$
   of the hop. So a hand that the moving unit can feel must be absent to that fineness.
5. **What the pattern that works has going for it:** it has no dial. Half a turn is a
   sign, exact, and it is the one ring value besides rest that reads the same run
   backwards.
6. **What is still missing on the arrangements that pass:** the link itself; the unit's
   speed set equal to light's (one number, the hop); exclusion (assumed here); a fixed
   background of half a unit to a sphere; and every case holds **two** pairs, not one.
   None of the branch's other results has been redone on those arrangements.
7. **Three corrections to the branch's own earlier work** came out of this step (§8):
   two earlier steps used mirror-image copies of our net without saying so; one carried
   level was a grid figure; and one thing I reasoned by head was wrong.

## 2. The fixed lines and how each fell

- Frozen (H0): "H0 the new script against carried results (soundness, not a finding): (a) on the carried srs net the plain neighbour matrix has levels 3, -1, -1, -1 at the zone centre and plus and minus root-3, each twice, at P, to 1e-12; (b) the turning number of the upper branch is -1 at both P and -P at the level plus root-3 and +1 at both at minus root-3, and on the mirror net every sign is reversed; (c) of the sixty-four ways to give the six kinds of ten-ring a half turn or none, exactly eight can be laid by hop signs repeating with the doubled cell, and the largest level of the neighbour matrix is 3 for one of them, 2.7913 for four and 2.7979 for three, to 2e-4; (d) for the two-state unit at 120 degrees the fourth and fifth of the eight levels meet at sixteen points on the cube's body diagonals, eight at +0.01452 and eight at -0.01452, to 2e-5" **Holds in (a) and (b); fails in one clause of (c) and in (d), both traced (§8).** (a) To $6.7\times10^{-16}$. (b) $-1$, $-1$, $+1$, $+1$ on the carried net and the reverse on its mirror image. (c) Eight can be laid, one, four and three alike; the largest levels are 3.00000, 2.79156 and 2.79793. The second misses the fixed 2.7913 by $2.6\times10^{-4}$ where $2\times10^{-4}$ was allowed. (d) On the net this line names, the unit at $+120^\circ$ has no such points; the sixteen are at $-120^\circ$, at $\pm$0.01452.
- Frozen (H1): "H1 the plain hop (expected to hold; mostly known): on none of the eight arrangements does any whole number of filled levels pass P1 and P2; the three with one sphere to a cell have one level and no whole filling" **Holds.** No whole filling passes on any of the eight. srs, its mirror and the pair: a surface at every filling, least overlap 0.7321 hops. ths: surfaces, and along lines at half filling. Diamond: along lines.
- Frozen (H2): "H2 the two mirror forms in one cell (expected to hold): at every wave vector of the grid the pair's eight plain levels are the srs net's four, each twice, to 1e-10; at P the four levels at plus root-3 hold one two-part wave of each hand, one from each net (turning numbers -1 and +1), and the same at minus root-3; and the sea filled to either level fails P1, its filled levels standing above its empty ones by root-3 minus 1 hops, to 1e-6" **Holds.** The levels agree exactly; turning numbers $-1$ and $+1$; overlap 0.7320508 and 0.7320508 against $\sqrt3-1=0.7320508$. The two nets sit 1.2247 $d$ apart.
- Frozen (H3): "H3 simple cubic with half a turn through every square (expected to hold; known beforehand, can hardly fail): at half filling P1 to P4 pass; in the doubled cell all eight levels meet at one point with turning number 0, which by D5 is two two-part waves of each hand; P5 holds with every level leaving at 2 t d/hbar; and P6 holds" **Holds.** One meeting of all eight levels, turning number 0; every level leaves at 2.0000; largest slope 1.9996.
- Frozen (H4): "H4 simple cubic with half a turn through the squares of one kind only, or of two kinds only (expected to fail to find; by head): at least one whole filling passes P1 and P2" **Fails to find, as expected.** With one kind of square, and with two, the half-filled sea's levels meet along lines or a surface, and every other filling ends on a surface.
- Frozen (H5): "H5 diamond with ring patterns (open): for at least one pattern of Rule 1 on the diamond net, at least one whole filling passes P1 to P4" **Holds: found. Not expected.** One pattern of the eight, half a turn through every six-ring, at a quarter and at three quarters filling (§3). P5 holds; P6 fails.
- Frozen (H6): "H6 ths with ring patterns (open): for at least one pattern of Rule 1 on the ths net, at least one whole filling passes P1 to P4" **Holds: found, without one speed.** One pattern of the eight, half a turn through every ten-ring, at four fillings (§3). P5 fails.
- Frozen (H7): "H7 body-centred and face-centred with ring patterns (open): for at least one pattern of Rule 1 on the body-centred net or on the face-centred net, at least one whole filling passes P1 to P4" **Holds: found on the face-centred net; not on the body-centred.** Face-centred: 64 patterns can be laid and two pass, one the reverse of the other in the hop's sign (§3); P5 and P6 hold. Body-centred: 16 patterns, none passes.
- Frozen (H8): "H8 simple cubic with the two-state unit (expected to hold; by head, can hardly fail): (a) at 180 degrees P1 to P5 pass at half filling, with eight meeting points, at the wave vectors whose components are each 0 or pi/d, four of each hand, and speed 2 t d/hbar; (b) at every other angle on the list but 0 the two levels still meet at those eight points, where the eigenvalue of the neighbour matrix is 2 cos(phi/2) (3 - 2m) to 1e-9, m being the number of components equal to pi/d, with turning numbers of size 1, alike for m even, alike for m odd and opposite between the two, and P1 fails" **Holds.** (a) Eight points, turning number $+1$ at four and $-1$ at four, level 0, speed 2.0000; P5 and P6 hold. (b) At the 25 other angles the eigenvalue is the formula's to $3.6\times10^{-15}$ and the turning numbers are whole to $4.0\times10^{-15}$, alike for $m$ even, alike for $m$ odd, opposite between the two; P1 fails at every one.
- Frozen (H9): "H9 diamond, ths, body-centred and face-centred with the two-state unit (open): on at least one of the four, at at least one angle on the list and one whole filling, P1 to P4 pass" **Holds: found on diamond at $120^\circ$, and nowhere else on the list.** Eight points at each of two fillings, four of each hand, speed 1.1544 to 1.1550. It is H5's case seen again (§3). ths: no angle passes. Body-centred and face-centred: lines at $180^\circ$, surfaces elsewhere.
- Frozen (H10): "H10 our own net with the two-state unit at 120 degrees (expected to hold, by the count of hands, if the sixteen points are all there are): each of the sixteen carried meeting points has turning number +1 or -1, the eight at the upper level all of one sign and the eight at the lower level all of the other" **Fails as written; holds with the angle's sign set right (§8).** At $+120^\circ$ on the net H0 names there are no sixteen points. At $-120^\circ$ there are: eight at $-0.01452$ with turning number $+1$ and eight at $+0.01452$ with turning number $-1$ (*added after*).
- Frozen (H11): "H11 light on a net where a case is found: with one number on each contact and the oriented sum round each shortest ring as the ring's variable, exactly two waves have a frequency that goes to zero with the wave vector, in 21 directions, and their speed is the same in every direction and for both to 1e-6 at k d = 1e-3; for simple cubic there is no other wave at any wave vector tried and the squared frequency of both is kappa/rho times 4 [sin^2(kx d/2) + sin^2(ky d/2) + sin^2(kz d/2)] to 1e-10 (expected to hold for simple cubic; textbook)" **Holds for simple cubic, diamond and face-centred; fails for ths.** Two waves go to zero in all 21 directions on each. One speed to $2.8\times10^{-8}$ (simple cubic, $c^2=1.0000\,\kappa d^2/\rho$), $1.9\times10^{-8}$ (diamond, 5.3333) and $1.2\times10^{-8}$ (face-centred, 0.2500); on ths $c^2$ runs from 6.00 to 29.34 with direction. Simple cubic: the formula to $6.2\times10^{-15}$, no other wave. Diamond has no other wave; face-centred has three more.
- Frozen (R1): "R1 reported, not tests: for each case found, (a) the hop that makes its speed light's, in units of hbar c/d; (b) the share of a unit to a sphere that the filled sea holds, which a fixed background would have to cancel; (c) the number of contacts less the number of spheres in a cell, which is the number of light's waves at every wavelength; (d) the level a link of the electron's weight would have as a fraction of that hop, at d = 5e-28 m and at the Planck length; (e) for every arrangement and rule, the least overlap or the kind of meeting at each filling that comes nearest" Reported in §7.
- Frozen (S1): "S1 headline: FOUND ON OUR NET if any case on the srs net alone passes P1 to P4; FOUND, BUT NOT ON OUR NET if none on srs alone does and H3 or H8(a) holds or any of H5, H6, H7, H9 finds a case; NOT FOUND otherwise. The headline names the nets and rules that pass and says for each whether P5, P6 and H11 hold" **FOUND, BUT NOT ON OUR NET.** Simple cubic with half a turn through every square: P5, P6 and H11 hold. Diamond with half a turn through every six-ring: P5 and H11 hold, P6 fails. Face-centred with half a turn through the faces of every second tetrahedron: P5, P6 and H11 hold. ths with half a turn through every ten-ring: P5 and H11 fail.

Fourteen lines. H1, H2, H3, H8 hold as expected. H4 fails to find, as expected. H5, H6,
H7 and H9, the open lines, all find a case. H0 fails in one clause on a tolerance and in
one on the sign of an angle, both traced to earlier notes. H10 fails as written for the
same reason of sign and holds once it is set right. H11 holds on three of the four
arrangements that pass.

## 3. The cases that pass (*computed*)

All levels are eigenvalues of the neighbour matrix; the unit's energies are $-t$ times
them. Speeds in $t\,d/\hbar$. "Doubled cell" means two of the net's cells each way,
which is the cell the sign patterns repeat with.

| | simple cubic | diamond | face-centred | ths |
|---|---|---|---|---|
| kinds of shortest ring | 3 (squares) | 4 (six-rings) | 8 (triangles) | 4 (ten-rings) |
| patterns that can be laid | 8 | 8 | 64 | 8 |
| patterns that pass | 1 | 1 | 2 (one, and its reverse in the hop's sign) | 1 |
| levels in the doubled cell | 8 | 16 | 8 | 32 |
| filled levels at a pass | 4 | 4 or 12 | 4 | 4, 12, 20 or 28 |
| level of the meeting | 0.0000 | $\mp$2.0000 | 0.0000 | $\mp$2.2361, $\mp$1.0000 |
| levels meeting, turning number | 8, 0 | 8, 0 | 8, 0 | 8, 0 |
| speed, least to greatest | 2.0000 to 2.0000 | 1.1544 to 1.1550 | 2.8284 to 2.8284 | 0.612 to 0.670; 0.612 to 1.479 |
| largest slope of any level | 1.9996 | 1.6307 | 2.8279 | 1.4757 (grid) |
| largest level | 3.4641 | 2.8284 | 4.0000 | 2.7093 |

- **Eight levels with turning number 0** is, by the count fixed in the test note (D5),
  two two-part waves of each hand wherever all eight leave at one speed: simple cubic,
  diamond, face-centred. On ths the eight leave at different speeds and the count is
  not that simple; the turning number is still 0.
- **Simple cubic.** The largest slope found on 4,000 wave vectors is 1.9996 (*added
  after*; 1.9829 on the grid), below the cone's 2. With the hop set so that the cone's
  speed is light's, no wave of the unit outruns light. On our net the fastest wave went
  at twice light's speed (*carried*, Sources 1).
- **Diamond.** The cone's speed is $2/\sqrt3 = 1.1547$. A wave of the unit elsewhere in
  the zone has slope 1.6307 at the largest found, close under $2\sqrt{2/3}=1.6330$,
  which is $\sqrt2$ times the cone's. With the cone at light's speed that wave goes at
  1.41 times light's.
- **Face-centred.** The pattern, identified *after*: of the eight kinds of triangle, the
  four that are faces of the tetrahedra pointing one way carry half a turn and the four
  that are faces of the tetrahedra pointing the other way carry none. The square of the
  neighbour matrix is a multiple of the unit matrix to $3.6\times10^{-15}$, so the levels are
  $\pm X$, each four times. Half a turn through all eight kinds can also be laid, and is
  only the plain hop with $t$ reversed, because a triangle has three sides.
- **The two-state unit sees the same two cases again.** On simple cubic at half a turn
  (H8) and on diamond at a third of a turn (H9) the unit carried once round any shortest
  ring comes back as itself with a minus sign, to $5.0\times10^{-16}$ (*added after*). So these are
  two copies of the sign patterns, not new cases. A third of a turn about a contact is
  the diamond net's own symmetry about that contact; half a turn is simple cubic's.

## 4. Our net (*computed*; *carried*)

- **Plain hop.** A surface at every filling; nearest, the two-part level, where the
  filled levels stand 0.7321 hops above the empty ones ($\sqrt3-1$).
- **Ring patterns that repeat with the net.** Eight can be laid, as the earlier step
  found: rest, four with three kinds of ring at half a turn, three with four kinds.
  None has all six. In every one the half-filled sea's levels meet along lines or a
  surface; at every other filling the sea ends on a surface (least overlap 0.0159
  hops).
- **Two-state unit.** Not searched again over its 240 angles; the earlier step found
  points at 28 of them, at two levels (*carried*, Sources 3). At the angle that step
  looked at closely there are sixteen two-level points on the cube's body diagonals:
  eight at $-0.01452$ with turning number $+1$ and eight at $+0.01452$ with turning
  number $-1$ (*added after*). On the mirror-image net every turning number is
  reversed and the levels are the same. So on a net with a hand the two hands exist, in
  equal number, and sit at two different levels, 0.029 hops apart here.
- **The two mirror forms in one cell.** Both hands at one level and one wave vector, at
  P, one from each net. It is not the sea's top (overlap 0.7321 hops), nothing joins
  the two nets, and light is doubled (*carried*, Sources 4).

## 5. What a hand does (*computed*; the reading is *mine*)

Simple cubic with the two-state unit shows it in closed form. The neighbour matrix is
$2\cos(\varphi/2)\sum_i\cos k_id + 2\sin(\varphi/2)\sum_i\sigma_i\sin k_id$. The second
term makes eight two-part points, four of each hand, wherever every component of the
wave vector is 0 or $\pi/d$. The first term is the same for both parts and lifts each
point by $2\cos(\varphi/2)(3-2m)$, $m$ being the number of components at $\pi/d$; and
the hand of a point is set by whether $m$ is even or odd. At half a turn the first term
vanishes and all eight sit at one level. At any other angle the rule has a hand (its
mirror image is the opposite angle), and the two hands part.

| degrees off the angle that passes | simple cubic (off 180°) | diamond (off 120°) |
|---|---|---|
| 0 | $2.6\times10^{-16}$ | $4.4\times10^{-16}$ |
| 0.1 | 0.01047 | 0.00403 |
| 1 | 0.1047 | 0.0403 |
| 7.5 | 0.7848 | 0.3021 |

The table gives the overlap of the filled levels over the empty ones, in hops (*added
after*). It grows in proportion: 0.1047 and 0.0403 hops for each degree.

Set against the electron: the link that would give its rest rate is about
$2.6\times10^{-15}$ of the hop (§7). If the two partners' levels differ by more than the
link, the sea's top no longer sits at the points and the link no longer sets the rest
rate (*mine*; the textbook result for two levels joined by a link). So on these
arrangements the turning angle would have to sit within about $10^{-13}$ of a degree of
the angle that passes. A sign has no such dial.

*Mine*: this is the sharpest thing the step says about his question of a preferred
curl. A hand in the medium that the moving unit's hop can feel parts the two
hands by a share of the hop, where the electron needs them level to fifteen places. If
the medium has a hand, it has to be where the unit's levels do not feel it. In the
standard theory that is how it is: the two hands have one level, and the hand shows only
in which of them the weak force acts on (*standard*, *from memory*).

## 6. Why every ring at half a turn, and why not on our net (*mine*, seen after)

- A hop sign is a choice of plus or minus on each contact. The rings round any closed
  cell use each of its contacts twice, so the half-turn rings round a cell are even in
  number, whatever the signs.
- Simple cubic: a cube has six faces. Diamond: its cage has four six-rings. On ths the
  pattern can be laid, so its cells pass the count too. On all three, every ring at half
  a turn passes.
- Our net: a cell is bounded by exactly three ten-rings (*carried*, Sources 5). Three
  half turns do not close. The patterns that can be laid have none or two to a cell, and
  those are the eight the earlier step listed.
- Body-centred: its shortest rings are of twelve kinds; no pattern with all twelve can
  be laid (the sixteen that can have none, six or eight), and none passes.
- Face-centred: every triangle at half a turn can be laid and is the plain hop with
  the other sign. The pattern that passes is the alternating one of §3.

This is a pattern seen in six arrangements, not a theorem.

## 7. Reported, not tests (R1)

| | simple cubic | diamond | face-centred |
|---|---|---|---|
| (a) hop that makes the cone's speed light's, in $\hbar c/d$ | 0.5000 | 0.8660 | 0.3536 |
| (b) units to a sphere in the filled sea, one-state unit | 1/2 | 1/4 or 3/4 | 1/2 |
| (b) the same, two-state unit | 1 | 1/2 or 3/2 | not found |
| (c) contacts less spheres in a cell | 2 | 2 | 5 |
| (d) link of the electron's weight over that hop, $d=5\times10^{-28}$ m | $2.59\times10^{-15}$ | $1.50\times10^{-15}$ | $3.66\times10^{-15}$ |
| (d) the same at the Planck length | $8.37\times10^{-23}$ | $4.83\times10^{-23}$ | $1.18\times10^{-22}$ |

(e) The nearest miss for each arrangement and rule that does not pass:

| arrangement | plain hop | ring patterns | two-state unit |
|---|---|---|---|
| srs | surface; least overlap 0.7321 | lines or a surface at half filling; elsewhere least overlap 0.0159 | carried: points at two levels |
| ths | lines at half filling | passes (§3) | surface; least overlap 0.160, at 120° |
| diamond | lines at half filling | passes (§3) | passes at 120° only |
| simple cubic | one level | passes (§3) | passes at 180° only |
| body-centred | one level | lines or a surface at half filling in all 16 | lines at 180°; elsewhere least overlap 1.046 |
| face-centred | one level | passes (§3) | lines at 180°; elsewhere least overlap 1.046 |

On (b): a sea of charged units needs a fixed background of a whole number to a sphere
(*carried*, Sources 3). Only the two-state unit on simple cubic fills to a whole number.
Nothing here supplies a background.

## 8. Corrections to the branch's own earlier work

1. **Two earlier steps used mirror-image copies of our net.** The spin step built the
   net from the carried positions; the step on a spin on each sphere built its own, and
   it is the mirror image (*computed*: the one is a translate of the other reversed
   through a point, and not of the other). Nothing in either step is wrong by it. But an
   angle of the turning unit has a sense only against the net's hand, so that step's
   "$120^\circ$" and "$109.47^\circ$" are $-120^\circ$ and $-109.47^\circ$ on the spin
   step's net. Line H0(d) and line H10 were written on the wrong sense and fail as
   written. A dated line is added to that earlier result.
2. **One carried level was a grid figure.** The lowest level of a lone unit for the kind
   of ring pattern with four alike was carried as $-2.7913\,t$. That is the lowest on a
   grid (2.791288 on grids of 12 and of 24 each way). Between grid points it reaches
   $-$2.79156$\,t$. Line H0(c) fixed the carried figure to $2\times10^{-4}$ and
   misses by $2.6\times10^{-4}$. A dated line is added to that earlier result. No
   conclusion there turns on it.
3. **One thing reasoned by head was wrong.** The test note said that on the body-centred
   net the two-state unit at half a turn has straight meetings at the zone centre, H and
   N and a meeting that is not straight at P. In fact the two levels meet along whole
   lines there (89 distinct places from 120 starts; and along a line I then
   reasoned out, the gap is $1.6\times10^{-14}$). It was not in a fixed line.
4. **A check in the script was made exact during the work.** The test note fixes "the
   least gap" on a small sphere. The script's first pass only sampled 200 directions,
   which cannot see a line piercing the sphere between samples. It was stopped after
   40 seconds, before any case had passed, the least gap was made a search
   over the sphere, and the pass was begun again from the start. The stopped pass's log
   is kept beside the script. No fixed line was changed.

## 9. What this changes, and what would have to be true (*mine*)

- **The partner the last step found missing is not missing everywhere.** It is missing
  on our net, and present on arrangements with no hand. So the requirement "both hands
  at one level" can be met by hardware of the branch's own kind: spheres, contacts, a
  count that hops, and one sign.
- **It asks for a net that is its own mirror image**, or for something that hides our
  net's hand from the moving unit. Nothing tried hides it.
- **It asks for the sign.** Every shortest ring at half a turn is put in here by hand.
  The published model of the same kind has exclusion and this half turn arrive together,
  from one sign in the ring term (*carried*, Sources 1; *from memory*; not checked
  here). That is a lead and no more.
- **Two pairs, not one.** Every case that passes holds two two-part waves of each hand,
  which is two of the four-part waves the electron is one of. They are alike in level
  and speed. The standard lattice theory knows this as doubling (*from memory*). It
  gives no ratio and is not a value for the muon. Whether a second copy is a count
  against, or the place a heavier partner could sit, is not worked.
- **Speed.** The unit's speed and light's are still two numbers. On simple cubic and
  face-centred nothing of the unit outruns the cone; on diamond something does.
- **Not touched:** the link; the weight; the charge, the cells, the lock and whole turns
  on any arrangement but ours. On simple cubic the medium with one number on each
  contact is the textbook lattice form of electrodynamics (*standard*, *from memory*),
  and light there is checked in H11 only.

## 10. For Grant

- **Question 24.** The pattern that gives both hands at one level cannot be laid on our
  net, and can on arrangements that are their own mirror image. May the search move to
  such an arrangement, simple cubic or diamond, with our net kept as the record of what
  was tried? It would put back in question everything marked "depends on our net".
- **Question 25.** Every case that passes holds two pairs where the electron is one. Is
  a second copy a count against, or a lead to follow?
- His question 14, on a preferred curl, now has a sharper form (§5): a hand that the
  moving unit can feel parts the two hands' levels.

## 11. Limits

- Exclusion is assumed wherever a sea is filled; it was laid and checked on our net
  only.
- Ring patterns were tried only where every ring of a kind is alike and the hop signs
  repeat with the doubled cell. On our net the earlier step also tried patterns
  repeating with the cube, and found none.
- The two-state unit was tried on a grid of angles; diamond's pass is at exactly a third
  of a turn and would have been missed between grid angles.
- "Lines or a surface" is the script's verdict from the first place that is not alone;
  it does not say which.
- The reading in §6 is a pattern over six arrangements.
- Mine, un-audited.

## Added after the tests were worked

Not tests; each is marked where used. (X1) The largest level of the four-alike ring
pattern on our net on grids of 8, 12 and 24 each way. (X2) The two-state unit at
$\pm120^\circ$ on our net and its mirror image: the meeting places, their levels and
turning numbers. (X3) The overlap a little off the angle that passes, on diamond and
simple cubic. (X4) Which triangles carry the half turn in the face-centred pattern that
passes, and the square of its matrix. (X5) Body-centred and face-centred at half a turn:
the number of distinct meeting places, and the gap along a reasoned line. (X6) The
largest slope on 4,000 wave vectors for the three cases that pass with one speed. (X7)
The two-state unit carried round each kind of shortest ring.

## Sources

Sources 1:

- `research/2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md`:83: "W2 handed: the determinant of M is not zero"
- same file :87: "E2 both hands: two-part waves of opposite hand meet at one level and one wave vector"
- same file :88: "E3 speed: the two-part wave's speed v can be set equal to light's without any wave of the same unit going faster than light"
- same file :65: "into the ring term: Levin and Wen's rotor model (§5). It reports the same two limits found"

Sources 2:

- `research/2026-12-22_contact-pattern-medium-ring-signs-other-than-rest_result.md`:67: "F1 a sea with points only at its top: for at least one pattern on the list and one filling"
- same file :86: "| D | 4 | yes | one half | $-2.7913\,t$ | 4 | a surface |"
- same file :57: "L3 every pattern is a pattern of hop signs"

Sources 3:

- `research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_result.md`:104: "B5 a sea with points only at its top: for at least one turning angle on the list"
- same file :252: "threefold axes, the cube's body diagonals: eight at level $+0.01452$, at $0.3287$ of"
- same file :230: "empty one by $2\epsilon$, between $0.0006$ and $0.114$ at the 28 angles."
- same file :368: "Half filling of a two-state sphere is one unit on each sphere, a"

Sources 4:

- `research/2026-12-21_derivation-01-attempt-2-non-handed-nets_result.md`:128: "all sideways, all at $v^2 = 1/16$ at"

Sources 5:

- `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`:63: "K2 cells: the ten-rings close into cells, as many cells as spheres, each bounded by exactly three rings"
- same file :31: "medium carries exactly two waves at every wavelength and nothing else. Both are sideways,"

Sources 6:

- `research/2026-12-23_the-patterns-own-wave-and-its-rest-rate-a-spring-to-ground-or-a-link-between-two-partners-the-medium-lacks-the-partner-and-the-rate-is-put-in_result.md`:154: "Our net has one hand at each level (*carried*, Sources"
- same file :212: "- Whether any net or sign rule the branch allows has both hands at one level as its"

## Files

Scripts and saved output: `research/2026-12-23_spherical-voxel-working-scripts/hands/`.
The tests: the script named hands_tests, its output and its log (496 seconds), with
the log of the first pass that was stopped. The figures added after: the script named
hands_extra, its output and its log. The generator of this note and its template.
