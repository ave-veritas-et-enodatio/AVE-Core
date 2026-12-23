# A phase in the link — on simple cubic and on diamond: can a link that tells forwards from backwards in time give the two copies different rest rates? Definitions, what was reasoned beforehand, and the tests, fixed before any is worked

Date: 2026-12-23, 23:37Z by the clock as read. Branch `analysis/voxel-pitch-kill-tests`. A
test note. Hypothesis level. Nothing here is a ruling. Paper only: the eigenvalues of
small fixed matrices, null spaces, and searches for least values of fixed functions. No
run, no engine, no time stepping, no edit to any existing file. Simple cubic and diamond
only, as the card he chose says; our own net is not worked in this step.

**Tags.** Kind: a search of stated families of link against definitions fixed first.
Where: the bulk. How fast: at the moving unit's own levels, of the order of the hop; the
electron's link is about $10^{-15}$ of that. How strong: small signal, one unit at a
time, the link taken to first order and checked against the full matrix in lines N6 and
N7. Depends on our net: no line here is on our net. Simple cubic and diamond with half a
turn through their rings are the two arrangements where both hands were found at one
level; our net has one pair and no second copy.

**Inputs, named as his ruling asks.** Planck's constant, in the hop and in every speed
(the unit of speed is $t\,d/\hbar$). The measured ratio of the muon's weight to the
electron's, 206.768 2827, enters the reported line R2 only and is not a test.

**Labels.** *Grant*: his words. *Given*: what he was told, unchecked when given.
*Carried*: from a finished note on this branch, in Sources. *Standard*: textbook. *From
memory*: not retrieved today. *By head*: reasoned before this note was fixed, not
computed. *Mine*: my reading, un-audited.

## 1. His words (*Grant*)

By a tap on a card, 2026-12-23, 23:28Z, to "Choose the next paper step now that the link
is found and the two copies weigh the same", he chose:

> "Let a phase into the link"

The card said of it: "On simple cubic and diamond I test whether a link that tells
forwards from backwards in time, such as a steady flux, gives the two copies different
rest rates. Paper only."

Typed, 23:28Z, eleven seconds before the tap, on the result of the last step:

> "So what you’re saying is that a differentially coupled phase offset is what we need
> to look for, maybe a conjugate polar pair or something like that, or did I take it too
> far? Regardless, I think phase differences make sense"

A question and a view. Not a ruling, and not a GO for a run, an edit to an existing
file, a PR or a merge.

## 2. What he was told in answer (*mine*, by head, given 23:29Z; each point is tested or marked below)

| # | What he was told | Where it is tested |
|---|---|---|
| A1 | Not too far: a phase is the right thing to look for | lines N3, N4, N9 |
| A2 | A phase that can be relabelled away does nothing. What counts is the phase added up round a closed loop when it is neither nought nor half a turn, because then one way round differs from the other | definition E2; line N2 |
| A3 | Every link tried so far was of the reciprocal kind (coil, capacitor, transformer); the untried kind is the gyrator or circulator kind | a borrowed picture; standard; not tested |
| A4 | If the medium lets the second kind act on the rest rate at all, one copy sees the sum of the two kinds and the other their difference; for 206.77 the two would have to match to about 1 per cent; matched exactly, one copy has no weight | lines N5, N7; reported line R2 |
| A5 | A circuit of real parts keeps a conjugate pair at one frequency, and only a bias that tells clockwise from anticlockwise splits it; it is not shown that the two copies are each other's conjugates | line N1 reports how running time backwards acts on the meeting |

## 3. Carried

All from the result of the last step (Sources 1) and the search before it (Sources 2).

- Simple cubic with half a turn through every square: doubled cell of 8 spheres and 24
  contacts; all eight levels meet at $k_0=(\pi/2,\pi/2,\pi/2)/d$; speed $v=2$. Diamond
  with half a turn through every six-ring: doubled cell of 16 spheres and 32 contacts;
  the lowest eight levels meet at $k_0=(\pi/2a)(1,1,1)$, $a=4d/\sqrt3$; $v=2/\sqrt3$. On
  each the space of rest-rate parts has 8 dimensions and the space of level parts 8.
- On each, real links (a level on each sphere, a real change to each contact's hop, a
  real hop between second neighbours) reach 4 of those 8 dimensions of rest rate. The
  four clean links anticommute in pairs, so every mixture gives both copies one rest
  rate. The step's question 30 asked whether to test a link with a phase.
- Definitions D1 to D7 of the last test note (Sources 3) are used unchanged: the meeting
  space, the slopes $G_i$, the hand $X$, a link and its first-order action $W$, the
  rest-rate part, the level part and the remainder, a clean link, and the test of
  whether the copies differ.

## 4. Said beforehand

**Counted by script before fixing the families** (static geometry, no line worked). In
the doubled cell of simple cubic: 24 joins at $1\,d$ (unlike colours), 48 at $1.4142\,d$
(like colours), 32 at $1.7321\,d$ (unlike). In diamond's: 32 at $1\,d$ (unlike), 96 at
$1.6330\,d$ (like), 96 at $1.9149\,d$ (unlike).

**Reasoned by head before fixing, declared so that it can be discounted.** None of it is
computed. Standard algebra of two-part waves (*from memory*), applied by me.

1. With eight levels at a sound meeting the matrices can be written with three sets of
   two-by-two matrices: $\sigma$ for the two parts, $\tau$ for the two hands and $\rho$
   for the two copies. The slopes are $v\,\sigma_i\tau_z$. The rest-rate space is then
   $\tau_x$ or $\tau_y$ times one of $1,\rho_x,\rho_y,\rho_z$: eight, as found.
2. The four real clean links found anticommute in pairs. That fits one set of four,
   which I expect to be the whole of what reads the same backwards in time. I expect the
   other four to be exactly what reverses. If so, a link with no phase is a quaternion:
   four real numbers and one size, the same for both copies.
3. A link with a phase can reach only the part that reverses. Those four also
   anticommute in pairs. So a link made of phase alone would hold the copies equal as
   well. Only the two kinds together can part them.
4. For a clean mixture with part $A$ that reads the same backwards and part $B$ that
   reverses, the two squared rest rates would be $|A|^2+|B|^2\pm2|A||B|\sin\Theta$,
   $\Theta$ being the angle between $A$ and $B$ turned back by a quarter turn of phase
   (definition E5). At $\Theta$ a right angle and equal sizes one copy has no rest rate.
   The link is then a quaternion with complex numbers in it: eight real numbers and two
   sizes.
5. On simple cubic the level alternating between the two colours anticommutes with every
   change to a join of unlike colours and commutes with every change to a join of like
   colours. So of the four parts that reverse, three can be reached only on joins of
   like colours (second neighbours), and one only on joins of unlike colours (contacts
   or third neighbours). I suspect that last one needs third neighbours, from what I
   remember of how such terms are built on this net. That is why third neighbours are
   in the families.
6. At the meeting alone, a wave cannot tell a link with a phase from two copies with
   different real links: any such link can be brought to two real sizes by turning the
   two hands' labels separately (the singular values of a two-by-two matrix). So a
   phase in the link does not by itself mean that the charge's wave, seen at low
   energy, tells forwards from backwards.

**Given by the parallel step on a second state** (its notes carry "a-second-state" in
their names), by head, 23:32Z, after items 1 to 3 above were written to it and before
this note was fixed: the copies get the two counter-turning parts of a turning ripple,
with squared rates $(a^2+b^2\pm2ab\sin\psi)/4$; the measured ratio needs sizes equal to
0.96 per cent at quadrature, or equal sizes 0.554 degrees short of it; and no symmetry
of the arrangement can hold the one-sided case in place. The first agrees with item 4.
The third is not tested here.

**Not looked up before fixing.** Published work on such terms on these nets (the
staggered form of the two-part wave; a known model with a phase on second-neighbour
hops on the two-dimensional honeycomb net, Haldane 1988, *from memory*: there the two
meeting places get the sum and the difference of the two kinds of term).

## 5. Definitions added to D1 to D7

- **E1. A change with a phase.** A join from sphere $s$ to sphere $b$ is listed once, in
  the order the script lists it. A *real change* of size $c$ adds $c$ to the hop each
  way. A *change with a phase* of size $c$ adds $i\,c$ to the hop from $s$ to $b$ and
  $-i\,c$ to the return. The matrix stays Hermitian: the count is kept and the levels are
  real numbers. On a contact, whose own hop is $\pm1$, a small change with a phase turns
  the hop's phase by $\pm c$ radians and leaves its size alone. On a join with no hop of
  its own it is a new hop a quarter turn out of step with a real one.
- **E2. What is physical in a set of phases** is the sum of the phases round each closed
  loop, in turns: the flux through the loop. A set whose sums vanish round every loop is
  a relabelling of the spheres' own phases. Nought and half a turn read the same both
  ways round a loop; any other value tells one way round from the other. A small change
  that repeats with the cell has no net flux through any whole plane of cells (an
  identity), so it is a ripple of flux and not a steady flux.
- **E3. Even and odd in time.** In the labelling where the base hops are real, running
  time backwards replaces each matrix by its complex conjugate and the wave vector by
  its negative. Where $-k_0$ and $k_0$ are the same place for the doubled cell (line
  N1), this acts inside the meeting space: $W\to Q^{T}\,\overline{W}\,\overline{Q}$ with
  $Q=P^{\dagger}\overline{P}$, $P$ holding the meeting's states. *Even*: unchanged.
  *Odd*: reversed. Real changes are even and changes with a phase are odd, by
  construction. The slopes are odd and the hand $X$ is even (algebra).
- **E4. Parted, held equal, one-sided.** For a clean action $W$ the eigenvalues of $W^2$
  are the squared rest rates; the script takes the mean of the upper four and of the
  lower four as $m_1^2\ge m_2^2$ and reports the spread inside each four. The *contrast*
  is $(m_1-m_2)/(m_1+m_2)$. For a set of clean actions: HELD EQUAL if every two have an
  anticommutator within $10^{-9}$ of a multiple of the unit matrix; PARTED if some
  anticommutator misses by more than $10^{-6}$ and the largest contrast found by search
  (40 starts) is above $10^{-6}$; ONE-SIDED if that largest contrast is above
  $1-10^{-6}$.
- **E5. The quarter turn of phase.** $J(W)=i\,W\,X$. It keeps the rest-rate space,
  $J(J(W))=-W$, and it exchanges even with odd (algebra, from E3). The size of a clean
  action is $|W|=\sqrt{\mathrm{tr}\,W^2/8}$ and the product of two is
  $\langle U,V\rangle=\mathrm{tr}(UV)/8$. For a clean action with even part $A$ and odd
  part $B$, $\cos\Theta=\langle A,J^{-1}(B)\rangle/(|A||B|)$.

## 6. The families

On each net, in the doubled cell. The real families of the last step: L, a level on each
sphere; C, a real change to each contact's hop; S, a real hop on each join of the second
separation; and, new, T, a real hop on each join of the third separation. The families
with a phase: PC on each contact, PS on each join of the second separation, PT on each
join of the third separation. Numbers: simple cubic L 8, C 24, S 48, T 32, PC 24, PS 48,
PT 32; diamond L 16, C 32, S 96, T 96, PC 32, PS 96, PT 96. Levels cannot carry a phase.

Not tried: joins beyond the third separation; changes that do not repeat with the
doubled cell; a steady flux (it does not repeat with any cell; line J11 of the last step
worked it on a plain wave); the two-state unit on simple cubic and its threefold axis,
which the parallel step takes.

## 7. The lines, fixed

- N0: "N0 soundness (carried results worked again by a new script; can hardly fail): on simple cubic and on diamond the script rebuilds the meeting with 8 levels, the slopes satisfy the relation of D2 to 1e-10, the rest-rate space has 8 dimensions and the level space 8, and the real families L, C and S together hold 4 clean links whose anticommutators are multiples of the unit matrix to 1e-9."
- N1: "N1 running time backwards at the meeting (expected to hold; (a) is geometry and (b) follows from the construction): on each net (a) the imaginary part of the neighbour matrix at k0 is below 1e-10 in every entry, so that -k0 and k0 are one place for the doubled cell; (b) every member of L, C, S and T acts evenly and every member of PC, PS and PT acts oddly, to 1e-9 of its action; (c) reported, with my expectation by head of 4 and 4 for the rest-rate space: the dimensions of the even and odd parts of the rest-rate space and of the level space, and whether the real families with T let in still reach 4 dimensions of rest rate and no more."
- N2: "N2 a relabelling does nothing (an identity; can hardly fail): on each net, for each sphere of the doubled cell, the change that turns that sphere's own phase by a small angle (each hop from s to b multiplied by i times the difference of the two spheres' angles) has a first-order action below 1e-9 of its size at the meeting."
- N3: "N3 simple cubic, where a phase reaches (open: I do not know which way it falls): for PC, PS and PT each alone and all three together, the number of independent first-order actions, of rest-rate parts, of level parts, whether any has a part along X, and the number of independent clean links. A CLEAN LINK WITH A PHASE EXISTS ON SIMPLE CUBIC if the three families together hold at least 1 clean link; NO CLEAN LINK WITH A PHASE WITHIN THE THIRD SEPARATION if they hold none."
- N4: "N4 simple cubic, the question he chose (open; by head I expect PARTED and ONE-SIDED if N3 finds a clean link with a phase, and say so): take all clean links of the real families L, C, S, T together with all clean links of PC, PS, PT. By definition E4 the copies are HELD EQUAL, PARTED, or PARTED AND ONE-SIDED. Also reported: the same for the clean links with a phase taken alone, which by head hold the copies equal."
- N5: "N5 the rule of sum and difference (by head; expected to hold if N3 finds a clean link with a phase; not worked otherwise): on each net, for 200 mixtures drawn at random from the clean links of N4, with even part A and odd part B, the two squared rest rates are |A|^2 + |B|^2 plus and minus 2 |A| |B| sin(Theta), with Theta as in definition E5, to 1e-9 of |A|^2 + |B|^2, and the spread inside each four is below 1e-9 of the same."
- N6: "N6 the first-order reading against the full matrix (a check of method; expected to hold; not worked if N4 does not part the copies): on each net, for the pair of one real clean link and one clean link with a phase with the largest sin(Theta) found, mixed so that the first-order rest rates are 1.3e-3 and 0.7e-3 of the hop, the full matrix's eight levels at the meeting lie at plus and minus those rates, four at each rate, within 2 per cent of 1e-3; and a distance 1e-3/v away along three directions they follow plus and minus the root of (v q)^2 + m^2 within 2 per cent."
- N7: "N7 the one-sided case on the full matrix (open; not worked if N4 finds no one-sided mixture): on each net, with the pair of N6 at sin(Theta) above 1 - 1e-6, the heavier copy's first-order rate set to 0.02 of the hop and the ratio x of the part with a phase to the real part set to 0.5, 0.8, 0.9, 0.95, 0.98, 1, 1.02, 1.05, 1.1, 1.2 and 1.5 in turn, reported: the least gap between the fourth and fifth levels over the whole zone (grid, then refined from the six least grid values), beside the first-order value 0.04 |1 - x| / (1 + x). Then a search over x between 0.5 and 1.5 for the least such gap. THE LIGHTER COPY CAN BE MADE WEIGHTLESS if that least gap is below 1e-7; WEIGHTLESS OVER A RANGE OF THE DIAL if the gap is below 1e-7 at two or more of the listed x; NOT WEIGHTLESS AT ANY SETTING TRIED otherwise."
- N8: "N8 his words, a ripple of contacts carrying a phase offset (open; simple cubic): for each axis, the clean real ripple of the last step (the contacts along that axis made strong and weak by turns along it, the change being the hop's own sign times the alternation) is given a phase offset phi: the change on the hop that runs in the positive sense of the axis is multiplied by exp(i phi) and the return hop by its conjugate, for phi = 0, 15, 30, 45, 60, 75 and 90 degrees. Reported for each: the rest-rate part, the level part and the remainder of its action, and the two rest rates. A RIPPLE OF CONTACTS WITH A PHASE OFFSET PARTS THE COPIES if at some listed angle the contrast of its rest-rate part is above 1e-6; IT DOES NOT otherwise."
- N9: "N9 diamond (open): the statements of N3, N4, N5, N6 and N7 worked on diamond with its families PC, PS and PT and its real families L, C, S and T, with the same thresholds, and the headline of N3 and N4 given for diamond."
- R2: "R2 reported, not tests: (a) a description of the clean links with a phase by scanning plain patterns: on simple cubic, a change with a phase on every join of one direction (3 directions of contact, 6 of the second separation, 4 of the third), with or without the contact's own sign, alternating in one of the 8 ways the doubled cell allows, and which of these are clean; on diamond the same scan over its directions of join and the 8 alternations by cell, if the output allows a plain description; (b) arithmetic: with R = 206.7682827, the ratio of the two kinds at a right angle that gives m1/m2 = R is (R - 1)/(R + 1), and the angle at equal sizes is given by sin(Theta) = (R^2 - 1)/(R^2 + 1); neither is a prediction, since both are dials; (c) whether the real family T adds any clean link to the four of the last step."
- S2: "S2 the headline, net by net: A PHASE DOES NOT REACH THE REST RATE if N3 (or its like in N9) finds no clean link with a phase; A PHASE REACHES THE REST RATE AND THE COPIES ARE STILL HELD EQUAL if one exists and N4 gives HELD EQUAL; A PHASE WITH A REAL LINK PARTS THE COPIES if N4 gives PARTED; with AND CAN LEAVE ONE WITH NO REST RATE added if N4 gives ONE-SIDED and N7 gives WEIGHTLESS. In no case is the measured ratio derived."

## 8. What the outcomes would and would not show

- **If a phase does not reach the rest rate** within the third separation, the second
  copy stays a second electron of equal weight on these nets, for every link out to
  that separation, and the two nets count against the search for the muon.
- **If a phase with a real link parts the copies**, the nets hold two states of
  different weight with one kept number each, which is the kind of thing an electron
  and a muon are. It is a dial and not a value: the ratio 206.768 would be put in as
  the ratio of two kinds of link, or as an angle. Two copies give two states and not
  three, so nothing here bears on the third.
- **What a phase needs from the medium.** Something that tells forwards from backwards
  in time: a steady circulation or a ripple of flux. A hand is not that. Our net's hand
  is the difference between an arrangement and its mirror image, and it reads the same
  forwards and backwards. Nothing in this step says the medium has such a circulation.
- **What it would not show.** That light is blind to that circulation. A medium that
  tells forwards from backwards generally turns the plane of light passing through it,
  and the measured limits on that are tight (*from memory*; not retrieved; no line
  here tests it). Nor which copy is the electron, nor why either link is $10^{-15}$ of
  the hop.
- **Reach.** No number is aimed at. R2(b) is arithmetic on the definition of a ratio.

## 9. Not asked, and not done

No run. No engine. No edit to an existing file of the corpus. No PR. Our own net is not
worked. Nothing here is carried into another note as settled unless he rules.

## Sources

Sources 1:

- `research/2026-12-23_linking-the-two-hands-a-ripple-gives-a-rest-rate-on-simple-cubic-and-diamond-and-holds-the-two-copies-equal-on-our-two-nets-only-an-uneven-link-does_result.md`:28: "SIMPLE CUBIC: LINK FOUND AND THE COPIES ARE HELD EQUAL. DIAMOND: LINK FOUND AND THE"
- same file :123: "The four clean links (*added after*, as a description). The level alternating between"
- same file :137: "The copies (J2, J3). The largest miss of an anticommutator from a multiple of the"
- same file :165: "Clean links exist (J4b, open beforehand). Each family alone holds four. The clean"
- same file :385: "30. The second copy weighs the same under every real link. A count against those nets,"

Sources 2:

- `research/2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md`:77: "H3 simple cubic with half a turn through every square (expected to hold; known beforehand, can hardly fail)"

Sources 3:

- `research/2026-12-23_linking-the-two-hands-on-simple-cubic-diamond-and-our-own-two-nets-what-counts-as-a-link-and-as-a-rest-rate-and-the-tests_prereg.md`:235: "- D5. Three parts of $W$, each found by projection in the space of matrices of that"
- same file :246: "- D7. The copies differ if $m_1\ne m_2$. For a family of clean links this is"
