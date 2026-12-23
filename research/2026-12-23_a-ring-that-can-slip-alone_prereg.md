# A ring that can slip alone: what must be cut or added, and whether its leak joins two states — PREREG

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Exact static energies, counts and
eigenvalues of fixed tables on blocks of the net, and whole-number determinants. No engine
code, nothing stepped in time, no relaxation by repeated steps, no KB or manuscript edit, no
claim minted, no matrix row, no status changed.

**What this is.** The frozen part of the step Grant chose. The list of cuts and additions,
the method and the tests are committed before anything new is computed. The result goes in
a separate note in a later commit.

**Grant's choice.** *Grant* (decision card, 2026-12-23 00:08Z): "A ring that can slip
alone", on the card "Choose the next paper step now that the kinds of law are sorted". The
card described the step as: a paper test of what must be cut or added for one ring of ten
to slip without cost, and whether its leak joins two states; and it said the step changes
the medium. The card covered this step on paper. It is not a ruling that the medium has
any of the cuts or additions below, and nothing from this step is carried into other notes
unless he rules.

**Why this step.** The big-ratio result of 12-22 found one kind of law that reaches the
needed smallness on the fine-structure constant alone: a leak through a barrier. A ring of
ten taken alone leaks at about the right rate. Inside the medium it cannot slip alone, and
the one slip that costs nothing joins a state to itself. A leak gives a small energy only
when it joins two different states of equal energy. This step asks what change to the
medium would give that, at one ring.

**The flywheel reading.** On 2026-12-23 (00:09Z) *Grant* asked about an inductive flywheel.
Its counterpart on the net, a ring holding a current one way or the other, is candidate G
below. It is on the list as one candidate with the same tests as the rest.

**Labels and tags.** *Grant*, *Mine*, *Standard*, *Exact*: as in the other notes on this
branch. Names follow §9 of the equations note of today: a store that gives way, not the
bare word. Kind: static energies of patterns of whole numbers; the exponent of one
tunnelling rate; whole-number determinants. Where: one ring and its fifty neighbours, in a
closed block of the medium at rest. How fast: static; a rate is named only by its exponent,
nothing moves. How strong: slips of a whole turn, the point at which a ring gives way.

---

## 1. Claim

*Mine.* That some change on the list of §3 gives, at one ring $r_0$ of ten: two different
states of equal energy, at one place, exchanged by reversing the sense round the ring, and
joined by a slip of that ring alone, with an exponent that holds no number beyond the
fine-structure constant. Whether the exponent is also of the needed size is reported
separately and is never a pass.

## 2. Model (frozen)

**The medium.** Layer 2 of the equations note of today: the srs net; one angle $a$ on each
contact with push $p$; M2; the ring energy P; the quantum rule Q. No angle on the spheres,
no sign rule, no spin, no background. With $K$ the table of rings against contacts and
$\Phi = Ka$:

$$H = \sum_{\text{contacts}}\frac{p^2}{2\rho} + \frac\kappa2\sum_{\text{rings}}(\Phi - 2\pi f - 2\pi j)^2, \qquad \sqrt{\kappa\rho} = \frac{\hbar}{4\pi\alpha},$$

with $j$ a whole number on each ring and $f$ a fixed bias on each ring, in turns. In the
medium as it stands $f = 0$ on every ring.

**A change to the medium** is one of two things. A *cut* removes the ring energy of chosen
rings, or removes chosen contacts together with every ring through them. An *addition* sets
the bias $f$ of chosen rings to one half. After a change the table is $K'$ (the remaining
rings against the remaining contacts).

**Static energy of a pattern.** *Exact.* With every contact free to settle, the least
energy at fixed whole numbers $j$ and bias $f$ is

$$E(j) = 2\pi^2\kappa\,(j + f)^T(1 - P')(j + f),$$

where $P'$ projects onto the range of $K'$. A slip from $j$ to $j'$ is **free** if $E(j') =
E(j)$.

**Two different states.** *Exact.* Two patterns $j$ and $j'$ of equal static energy are the
**same state** if $j' - j = K'n$ for a whole-number pattern $n$ of turns on the contacts:
then the contacts have only been turned through whole turns. Otherwise they are **two
different states**.

**The exponent.** *Standard; the application is mine.* For two states that differ by the
slips $\Delta j$, each settled in its own parabolic well, the amplitude to pass from one to
the other falls as $e^{-S}$ with

$$S = \frac{\pi}{4\alpha}\;\Delta j^T\bigl[(K'K'^T)^{+}\bigr]^{1/2}\Delta j ,$$

where $^+$ is the inverse on the range. It is the overlap of the two settled states, and it
is the many-angle form of the one-angle formula checked exactly in the big-ratio step. It
applies when the straight line between the two states crosses no other ring's half turn
(test G2). It holds $\alpha$ and the table, and nothing else.

**The number to reach.** From the big-ratio step: $R_{max} = 1.2961\times10^{-15}$,
$S_{min} = 34.2794$.

## 3. The candidates (frozen)

$r_0$ is one ring of ten; all rings are alike. $c_0$ is one of its ten contacts. The
**neighbours** of $r_0$ are the fifty rings that share a contact with it.

| | Candidate | The change |
|---|---|---|
| A | the medium as it stands | none; $r_0$ slips by one, alone or with a few neighbours |
| B | the medium as it stands | none; any two different states of zero energy anywhere |
| C | nine dead rings round one contact | cut: the ring energy is removed from $k$ of the nine other rings through $c_0$, for $k = 0$ to 9 and every choice of the $k$ |
| D | a ring fully alone | cut: the ring energy is removed from all fifty neighbours |
| E | a missing contact | cut: $c_0$ is removed, with the ten rings through it |
| F | a missing sphere | cut: one sphere of $r_0$ is removed, with its three contacts and every ring through them |
| G | a ring biased at half a turn (the flywheel reading) | addition: $f = \tfrac12$ on $r_0$; its two states are $j = 0$ and $j = -1$ on $r_0$ |
| I | a pole that moves | none; one unit of cell count passes between the two cells that share $r_0$ |

## 4. Tests (frozen)

A line that can hold or fail:

- A2: "A2 no small free pattern: in the medium as it stands no pattern in which r0 slips by one and at most three of its fifty neighbours slip by plus or minus one has static cost below 1e-9 kappa, on the block of 256 spheres"
- B1: "B1 no second state at rest: in the medium as it stands every whole-number pattern on the rings that can be reached by turning contacts through fractions of a turn can also be reached by whole turns; shown on the blocks of 256 and 500 spheres by rank-sized minors of the ring table whose determinants have greatest common divisor 1"
- C1: "C1 nine dead rings: the least static cost of r0 slipping alone is above 1e-9 kappa for every choice of k = 0 to 8 dead rings and below 1e-9 kappa at k = 9, for each of the ten contacts of r0, on the block of 256 spheres"
- C2: "C2 the medium cut at k = 9 has no second state, by the test of B1 on the block of 256 spheres"
- D1: "D1 the medium with r0 fully alone has no second state, by the test of B1 on the block of 256 spheres"
- E1: "E1 a missing contact frees no ring: with c0 and its ten rings removed, no remaining ring that shares a contact with a removed ring slips alone at a static cost below 1e-9 kappa, on the block of 256 spheres"
- E2: "E2 the medium with a missing contact has no second state, by the test of B1 on the block of 256 spheres"
- F1: "F1 a missing sphere frees no ring: with one sphere of r0, its three contacts and every ring through them removed, no remaining ring that shares a contact with a removed ring slips alone at a static cost below 1e-9 kappa, on the block of 256 spheres"
- F2: "F2 the medium with a missing sphere has no second state, by the test of B1 on the block of 256 spheres"
- G1: "G1 two lowest states: with f = 1/2 on r0, the patterns j = 0 and j = -1 on r0 with every other ring at zero have equal static energy within 1e-9 kappa, and no pattern with r0 at 0 or -1 and at most three of its fifty neighbours at plus or minus one has lower static energy, on the block of 256 spheres"
- G2: "G2 the straight path: on the straight line in the contact angles between those two settled states, no ring other than r0 comes within 1e-6 of a turn of half a turn from its whole number, on the block of 256 spheres"

A line that is reported, with no pass or fail:

- A3: "A3 report: the least static cost among the patterns of A2 and the pattern that has it"
- C3: "C3 report: at k = 9 the exponent S = (pi/(4 alpha)) [sqrt(K'^T K')] at c0, for each of the ten contacts of r0, and the word of S2"
- D2: "D2 report: the exponent of r0 fully alone, the hop from the one-angle formula, and the number of motions of the contacts left with no restoring force by the cut"
- E3: "E3 report: with a missing contact, the least static cost of one remaining ring slipping alone and where that ring lies"
- F3: "F3 report: with a missing sphere, the least static cost of one remaining ring slipping alone and where that ring lies"
- G3: "G3 report: for the biased ring, the static energy of each of the two states, the exponent S on blocks of 256, 500 and 864 spheres, and the word of S2"
- G4: "G4 report: for the biased ring with k of the nine other rings through c0 dead, k = 0 to 9 and every choice, the least and greatest static energy and exponent on the block of 256 spheres"
- I1: "I1 report: the exponent for one unit of cell count to pass between the two cells that share r0, on the block of 256 spheres"

The rule for the whole step:

- S1: "S1 FOUND IN FORM if some candidate on the list gives two different states of equal static energy by a symmetry and not by a chosen value, at one place, exchanged by reversing the sense round r0, joined by a slip of r0 alone, with an exponent that holds no number beyond alpha; otherwise NOT FOUND, with what each candidate lacks"
- S2: "S2 reach, a word and never a pass: for an exponent S the word is OVER if S is at or below 29.674, AT THE BOUND if S lies between 29.674 and 38.885, and CLEAR if S is at or above 38.885; these are a factor of 100 either side of R_max, because the factor in front of the exponential is not computed for many angles"

## 5. What the result is held against

- The electron's rest energy over the grain's level, $R_{max}$, and $S_{min}$, from the
  big-ratio result.
- The four requirements of S1. A candidate that meets them is a two-state object in form.
  It is not thereby the electron: nothing here tests charge, motion, spin, speed or
  exclusion, and the big-ratio result's first finding stands (every kind of law needs a
  state of no weight to act on).
- **Reach is not a test.** A family with a whole number in it (C and G4 run over $k$ and
  over choices of rings) will land somewhere. If a member lands near $S_{min}$ that is
  recorded as arithmetic and logged in the charter's register only if a number for the muon
  is produced by a rule written here. No such rule is written here.

## 6. What I already know or have noticed (declared before freezing)

*Exact, from earlier results of this branch.*

1. In the medium as it stands the static cost of one ring slipping alone is
   $2\pi^2\kappa\,(1 - \text{rank}\,K/\text{rings})$: $13.262\,\kappa$ on 256 spheres,
   $13.212\,\kappa$ on 500, and $(2\pi)^2\kappa/3 = 13.159\,\kappa$ without bound. So A has
   no test of that figure; it is a control the script must reproduce.
2. The one free slip known is a whole turn of one contact, which is its ten rings together,
   and it joins a state to itself. Its exponent is 193.5.
3. A ring of ten taken alone has $S = \pi/(4\alpha\sqrt{10}) = 34.0349$ and, by the
   one-angle formula, a hop of $3.0461\times10^{-15}\,\hbar c/d$, 2.35 times $R_{max}$. So
   D2's exponent is known.
4. The rank of $K$ is 126 on 256 spheres and 248 on 500 (today's equations note).
5. The ring-sign step counted $2^{126}$ patterns of ring signs reachable by signs on the
   contacts of the block of 256. That suggests the rank of $K$ modulo 2 is also 126, which
   would mean no second state from half turns. I have not checked it as a statement about
   B1.
6. Of the fifty neighbours of a ring, 4 share five contacts with it, 4 share three, 16
   share two and 26 share one. The cheapest pattern of two rings slipping found in the
   big-ratio step cost $19.83\,\kappa$.

*By pencil, before any new computation.*

7. In D the slip of $r_0$ returns it to the same state. A ring taken alone has one well in
   each turn, so its leak joins the well to itself. That moves its lowest level by an
   amount that depends on a push offset round the ring, and makes no pair of states. So D
   cannot meet S1, whatever its exponent.
8. In C at $k = 9$ the contact $c_0$ lies in no live ring but $r_0$. A whole turn of $c_0$
   then slips $r_0$ alone. So the slip is free and joins a state to itself, by
   construction. C cannot meet S1 unless C2 fails.
9. So in this medium "slips alone at no cost" and "joins two different states" pull against
   each other: what makes a state different after a slip is the grip of the neighbours,
   and that grip is the cost. A bias is the way to have both, and G is that.
10. In G the two states have equal static energy by the symmetry that reverses every angle,
    which sends a bias of one half to itself. Each costs $2\pi^2\kappa\cdot\tfrac14(1 -
    \text{rank}\,K/\text{rings})$, about $3.3\,\kappa$. The first half of G1 is therefore
    known. Its second half is not.
11. A ring biased at half a turn is the same thing as half a unit of cell count in each of
    its two cells, of opposite sign. Whole numbers do not allow that; it is hardware put in
    by hand, and it does not move.
12. I1's exponent has the same formula as G3's, since both are a slip of $r_0$ alone.

*Estimates made before freezing, by head, with no script and no record of the working.*

13. The exponent of C at $k = 9$: about 108.
14. The exponent of G and of I: about 8.

## 7. What I expect, written before computing (*Mine*)

| Line | Expectation |
|---|---|
| A2 | holds; the least cost stays well above zero |
| B1 | holds |
| C1 | holds |
| C2, D1, E2, F2 | hold |
| C3 | CLEAR, near 108, with some spread over the ten contacts |
| E1, F1 | hold: a hole lowers the cost of a slip at its rim and does not remove it |
| G1 | leans to hold; I am not sure that no neighbour's slip relieves the bias |
| G2 | holds |
| G3 | OVER: an exponent near 8, so a leak about $10^{11}$ times too strong |
| G4 | the exponent rises with $k$ from near 8 to near 108 while the static energy falls to zero; some member will pass through the band of S2, which by §5 is arithmetic |
| I1 | the same exponent as G3; two places, not two hands |
| S1 | FOUND IN FORM, by G alone, and only as immobile hardware put in by hand |

## 8. Method (frozen)

- Blocks: closed blocks of 256, 500 and 864 spheres, built by the script used in the
  big-ratio step, with its ring table.
- $P'$ and the exponent's matrix by the eigenvalues of the fixed symmetric tables
  $K'K'^T$ or $K'^TK'$, eigenvalues below $10^{-9}$ counted as zero.
- Patterns in A2 and G1: every choice of up to three neighbours and every choice of signs.
- Second states (B1 and its uses): determinants of rank-sized minors in whole-number
  arithmetic with no rounding, the rows and columns chosen at random among those of full
  rank, up to forty minors; the greatest common divisor of the determinants. If it is 1 the
  line holds. If it stays above 1, the rank of the table modulo each prime that divides it
  is compared with its rank over the fractions; a drop means a second state and the line
  fails.
- The controls of §6 items 1 to 4 are reproduced first. If one is not reproduced the script
  is wrong and nothing is reported from it until it is right.
- Every figure in the result note is filled from stored output by script.

## 9. What this does not attempt

- A sphere added inside a cell (his cage round a trapped sphere). It needs a rule for the
  energy of the new short loops, and that rule is his to choose.
- A ring whose energy is weakened by a chosen factor. That is a free number.
- The angles of layer 3 on a ring. The big-ratio step tested it (its line K3f) and it
  needed a free number 220 times past the edge for free light.
- Any motion in time, the factor in front of the exponential for many angles, and any
  number for the muon.
