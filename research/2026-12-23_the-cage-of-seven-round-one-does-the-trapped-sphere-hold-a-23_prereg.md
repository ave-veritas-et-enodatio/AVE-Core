# The cage of seven round one: does the trapped sphere hold a (2,3) or break it, and what resting states does the cage have

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Program step chosen by Grant on
a card (§0). This note is committed before its tests are run. The order of commits can show
only that order; what was worked or known beforehand is declared in §5. Hypothesis level.
Nothing here is a ruling. Paper only: sums over fixed frames, the least values of fixed
tables, and static searches for the resting states of a fixed energy of eight frames.
Nothing is stepped in time and no engine code is used.

**Tags.** Kind: a test of a defined object. Where: one cage of eight spheres (local, three
grains). How fast: static. How strong: whole turns, a large signal. Depends on our net:
not on the net. The srs net does not contain this cage, and the laws used see only which
spheres touch.

**Labels.** *Grant*: his words. *Standard*: textbook. *Exact*: algebra or a count. *Mine*:
my argument, unaudited.

## 0. What was asked

*Grant* (card, 2026-12-23 03:13Z): chose "Test the cage of seven round one" on "Choose the
next paper step now that the electron's object is defined". The option read: "I put the
same neighbour rule on every contact of the cage, the trapped sphere included, and test on
paper whether the trapped sphere holds the (2,3) or breaks it."

His choice covers this paper test. It is not a ruling that the cage is the electron, nor
that the medium contains cages.

The object and its terms are those of
`research/2026-12-23_the-electrons-object-defined-from-first-principles_prereg.md` and its
result: a closed chain of seven touching spheres is the fewest that can carry a (2,3), and
the fewest that locks an equal sphere inside it.

## 1. Assumptions, frozen

- **G1. The cage.** Seven equal spheres in one closed chain, each touching its two
  neighbours and one equal sphere inside. Fourteen contacts: seven round the chain and
  seven to the trapped sphere. No others.
- **G2. What each sphere carries.** A full frame, written as its two-valued form, a unit
  set of four numbers $q$; $q$ and $-q$ are the same frame. For two spheres
  $c = q_i\cdot q_j = \cos(\Delta/2)$, with $\Delta$ the turn from one frame to the other.
- **G3. One law on all fourteen contacts, one stiffness $J$.** Three energies:
  **F**, the frame law, $E = 2J\sum(1 - c^2)$, which sees frames only;
  **T+**, the two-valued law, $E = J\sum(1 - c)$;
  **T−**, the two-valued law with $c \to -c$ on one contact of the chain. T− is what the
  pattern of reading E needs, because its form comes back reversed once round the chain.
  These laws see only which spheres touch. The cage's four free bends do not enter. A law
  that knew the direction of each contact, such as rolling, could differ and is not tested.
- **G4. The pattern.** The evenly spaced (2,3) on the chain as in A2 of the earlier note,
  at tilt $\theta$, in reading E (direction 2, twist 3) and in reading K (two phases, 2 and
  3). The trapped sphere's frame is free. Four cases: E under F, E under T−, K under F,
  K under T+.
- **G5. Resting state.** Every first difference of the energy below $10^{-7}J$ and no
  second difference below $-10^{-7}J$, in small turns of all the frames that are free.
- **G6. Two counts.** With every frame free, a state whose turns from each sphere of the
  chain to the next are all the same turn is a plain winding about one axis and carries
  one count. Two counts need unequal turns. With the tilt held at the middle about a fixed
  axis, the two counts are read directly by following each angle round the chain.

## 2. The tests, frozen

K1, K2, K3 and K5 can fail. K4, K6 and K7 are reports with no pass mark.

- K1: "K1 what the trapped sphere feels: with the evenly spaced (2,3) on the chain at the middle tilt, the energy of the seven contacts to the trapped sphere is the same for every frame of the trapped sphere (spread over 2000 random frames below 1e-9 J) in the cases E under F, K under F and K under T+, where it equals 10.5 J, 10.5 J and 7 J; in the case E under T- it is not the same (spread above 1e-3 J)"
- K2: "K2 never at rest: in each of the four cases the evenly spaced (2,3) at the middle tilt is not a resting state of the cage for any frame of the trapped sphere tried: over 2000 random frames and 200 searches for the frame that makes it least, the largest first difference stays above 1e-6 J, both when every turn of the eight is allowed and when the seven keep the middle tilt and only their two angles are free"
- K3: "K3 the tilt is pushed away from the middle: under F, with the trapped sphere at its best frame, the energy of the seven contacts to it at tilt t equals 14 J (1 - max(cos^2(t/2), sin^2(t/2))/2) to 1e-9 J for t = 10, 20, ..., 170 degrees in both readings, which is highest at the middle tilt; under T+ in reading K it is 7 J at every one of those tilts for every one of 200 random frames of the trapped sphere, to 1e-9 J"
- K4: "K4 report, the cage's resting states with every frame free: for each of F, T+ and T-, every resting state found by a standard minimiser from 600 random starts, grouped by energy to 1e-6 J, with its energy, the size of the turn between neighbours round the chain and between each of the seven and the trapped sphere, the number of motions that cost nothing, and how many starts ended there"
- K5: "K5 no resting state carries two counts: in every resting state found in K4 the turns from each sphere of the chain to the next are all the same turn, to 1e-6"
- K6: "K6 report, tilt held at the middle: for each of F, T+ and T-, with the seven confined to their two angles and the trapped sphere free, every resting state found from 600 random starts and from 100 starts at and near the evenly spaced (2,3) of the matching reading (kicks up to 0.05 radian), with its energy and its two counts in both readings; and whether any has the counts of a (2,3)"
- K7: "K7 report, larger cages: the search of K4 with 300 starts on eight round one in a zigzag chain (8 contacts round the chain, 8 to the trapped sphere) under F, T+ and T-, and on the shell of twelve round one (24 contacts among the twelve, 12 to the trapped sphere) under F and T+; whether any resting state other than the lowest exists, and whether any has unequal turns round a chain"
- S1: "S1 verdict: if K2 and K5 hold and no resting state in K6 has the counts of a (2,3), the verdict is BROKEN, meaning the trapped sphere does not hold a (2,3) under these laws and the cage of seven has no resting state that carries one; if K2 and K5 hold and such a state is found in K6 only, the verdict is HELD ONLY IF THE TILT IS HELD BY SOMETHING ELSE; if K2 or K5 fails, the verdict is HELD IN THAT CASE, with the case named; K1 and K3 say how the trapped sphere acts on the pattern and K7 says whether a larger cage differs"

## 3. Method

- K1, K3. The sum over the seven contacts is a fixed table of four by four numbers built
  from the pattern. Its largest value gives the trapped sphere's best frame exactly.
- K2. First differences in closed form, checked once against central differences. The
  search over the trapped sphere's frame minimises the sum of their squares.
- K4, K7. A standard minimiser (BFGS) on the energy from random frames, then first and
  second differences in closed form at the end point, the second differences checked once
  against central differences. Motions that cost nothing are counted as second
  differences within $10^{-7}J$ of zero.
- K5. For each resting state the turn $q_j^{-1}q_{j+1}$ is formed for each contact of the
  chain, the sign of T− allowed for, and the seven are compared up to sign.
- K6. The same minimiser on the two angles of each of the seven and the trapped sphere's
  frame. Counts are read by following each angle round the chain by its nearest step.
- A search of this kind finds resting states of a fixed function. The path it takes means
  nothing, and finding only one state does not prove there is no other.

## 4. What would change the picture

A resting state with unequal turns (K5 failing), or one with the counts of a (2,3) in K6.
Either would mean a cage can hold the pattern under the plainest law, and the note would
say in which case.

## 5. Declared: worked or known before this note was committed

1. By head: at the middle tilt the pulls of the seven on the trapped sphere cancel, because
   seven divides none of the rates involved. So under F and under T+ its energy cannot
   depend on its frame, and the values are 10.5 and 7. Under T− the half-rates do not
   cancel.
2. By head, from the same sums: the formula of K3.
3. By head: the evenly spaced pattern is unchanged by one step along the chain taken
   together with a turn of 2/7 in space and 3/7 about each frame's own axis. No frame of
   the trapped sphere is unchanged by that (it would need seven to divide 5 or 1). So
   nothing makes the pulls on the seven balance, and I expect K2 to hold.
4. By head, for one triangle of three frames under F: a triangle carrying an odd sign has
   no resting state inside it; its even state is a top along one path. So a sign is not
   trapped in one triangle.
5. *Standard:* sets of four numbers that prefer to agree, on a ring, unwind through the
   extra directions; only odd or even is kept for frames.
6. From the earlier result: on a chain of seven with no trapped sphere the evenly spaced
   (2,3) has a negative second difference even with the tilt held, in all four cases.
7. Nothing was computed for the cage before this note was committed.

## 6. Expected

K1, K2, K3 hold. K4: one resting state under F and under T+, all eight frames agreeing,
energy 0; under T− one state with the half turn shared out, energy above 0, details not
known. K5 holds. K6: no state with the counts of a (2,3); whether small counts such as
(1,0) rest with the trapped sphere present, I do not know. K7: nothing other than the
lowest under T+; under F on the shell of twelve I do not know. Verdict expected: BROKEN.

## 7. Not attempted here

Laws that know the direction of a contact. A trapped sphere of another size. Cages of nine
to eleven. Motion in time. What would hold the tilt.
