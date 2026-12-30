# Challenge of M1 and P1 to P4: what could be refuted and what could not

Own code in `own/`: m1.py, m1b.py, m1net.py, m1big.py (M1); star.py, search.py, fast.py, conv.py, remix.py, q481defs.py (P1, P2); count.py (P3, P4). Logs beside them. Nothing of the saved scripts was run
(copies were not needed); saved .json files were read for comparison only. The mixture block of 9CG has no result note among the texts; I used the template of that note in the scripts folder.

## M1. "The medium keeps its kind as it grows": partly upheld, medium
**Is it there, and is it disclosed?** The words are in 9CG as quoted, with no block named. In the same section, "Against it" says that the medium would rather not turn (-9.38 t against -8 t, four charges on eight voxels) and that this
holds for room for one charge. Row 76 says "The limits come from blocks of eight", and the template of the result note, section 8, says so of Q460 too. So the limits are there, but not at the bullet.
**Recomputed** (half filled, room for one charge, plain hops, cost against all turning):
| net | first | second beside it | all |
|---|---|---|---|
| closed 8 | +0.5262 | +0.1628 | -1.3808 |
| closed 6 | +0.6374 | -0.2317 (joined by two contacts), +0.7550 (joined by one) | -0.5884 |
| closed 10 | +0.3229 | -0.1483 | -1.9264 |
| star of five | -0.4495 | | |
| eight, no rings | -0.2899 | -0.6433 | |
A whole unit costs the same 0.5262; one turning among turnless ones 0.9242. All of the checker's figures come out.
**Reading under which the bullet is right.** Voxels come one at a time, each picks the cheaper kind, and the medium starts all turning. Then only the first newcomer counts. That one costs more on every closed net I tried: 8, 6, 10, and also
16, 18 and 20 voxels (0.30, 0.56, 0.68; one label of two states for the turnless voxel, checked on 8 and 10 against brute force; best of eight ways to close the net only, so these three are not strict). So "holds on a closed block of eight" is too narrow, and in this reading the bullet stands on closed nets.
**What cannot be saved.** As a statement on the medium it fails. Strict for the endless net, one charge to two voxels: all turning is -<|f|>/2 = -0.8995 t a voxel with the rings at rest, and above -1 for any signs on the contacts (four contacts a voxel, so the mean square level is 4). None turning lies at -1 or lower (every voxel half full in step: -1/2 a contact).
So a large enough patch without turning always pays, by 0.10 t a voxel or more. "Keeps its kind" is a hill of one voxel's height, not a rule of growth.
**Severity.** Medium, not high: the opposite fact stands two bullets on, and section 9CH moves to room for more charges, where the checker finds the headline to hold.

## P1. "A voxel among its neighbors settles on the click by itself": upheld, high
**Is it there, and is it disclosed?** Title and "In short" of the result note ("let its pointer move in any loss-free way"), title and bullet 4 of 9CJ ("Out of all loss-free ways to move its pointer all 24 random starts end at charges that exclude, and none lower",
with "as far as I can search" and "if it holds as many charges as the vacuum at rest"). That a move may know the port and the number of charges only stands in section 3 of the test note ("a separate way for each number of charges on the voxel") and in one line of the
table in section 6 of the result note. Neither title, "In short" nor 9CJ says it. Yet Q481 of the same note moves the pointer by the place taken as well.
**Recomputed** (star of five, ten charges, store 4, swap 1.5; the routine gives exclusion -44.184169, no pointer -43.430244 and the click -44.184169 with the voxel's own rule, as the note has them):
- Note's own family, own rule off: see P2.
- *The fairest wider family I could think of.* Own rule on, four ways to stand, all four ports alike under all twelve turns (charge turned along), the charge itself left where it is, only the pointer moves; the move may know how the charge lies along the port crossed (its pattern,
  and its half unit along or against). The click is in this family. One random start ends at **-44.198735, 0.0146 below exclusion** (miss 8e-8, stopped by the clock while still falling). Moves loss-free to 2e-15, alike to 1e-14, move the charge by 2e-16.
- *Q481's own moves.* Middle voxel without its own rule, neighbors as they are (their pointers would do the same): exactly -44.184169. Push these moves off by a tenth and go downhill in their own family: **-44.224716, 0.0405 below**, still falling. So the note's own second construction is not even a resting place.
- Phases by port, count and place, own rule off: -44.643895 from two random starts, 0.4597 below. As the checker has it.
- Every own rule ON, pointer with four ways, move by port, count and place (Q481's place half on the pointer, a phase in place of its port half): **-44.242976, 0.0588 below**, miss 2e-8, loss-free to 7e-16. The checker's -44.244187 is of this kind.
- Exclusion with its contact remixed by any count-blind loss-free move of the place, 12 starts: always -44.184169. So the gain is not a better contact for charges that exclude.
**Tried to save it.** (a) "Moves of the pointer only": the first case moves nothing but the pointer. (b) "Ports alike and turns kept": also true of the first case. (c) "By the port and the count only": then it is right, but that has to be said, and P2 comes on top. (d) "Settles": the texts do say elsewhere that the way there is not shown
(9CI: "Lowest is not the same as reached"; result note, section 10: "Whether the endless vacuum settles on the click"). That part of the fault is mostly disclosed.
**Not verified by me:** -44.3102, -44.4059 and -45.9008. With the own rule off and "ports alike" my start ended lower still (-45.5432), but places are then named along one axis, so that case does not really treat the ports alike.
**Limits.** One star, ten charges. Nothing is shown for the endless net. High, because it is the title's claim.

## P2. The voxel's own rule is put in and carries the result: upheld, medium
**Is it there, and is it disclosed?** 9CJ, "Still put in: charges, that no two share a place, the two patterns, the balance, and that a crossing can move the pointer." The own rule is named nowhere in 9CJ. Section 9 of the result note leaves it out as well. The head of the result note has it, with
"(Q481 shows how to do without)". 9CH and 9CI name it as put in, and 9CI says that the two rules pay only together.
**Recomputed.** Same search, own rule off: with four ways -44.091791, with two ways -44.09164 (stopped by the clock); no pointer -44.091791. The click -43.475705, which is 0.616 above no pointer and 0.708 above exclusion. So without the rule the search in the note's family ends at no pointer.
The saved search always has the rule on (`Star` builds `Net(STAR, 5, n, True, ...)`), so the version without it was not searched. "Q481 shows how to do without" is true of the levels, and not of settling: from Q481's moves it goes down and away from exclusion (P1).
**Tried to save it.** With the rule off on all five voxels the neighbors have none either, and exclusion is then not in the family searched. With the neighbors' rule kept and place moves allowed exclusion is in the family, and it is not lowest.

## P3. The electron's own half unit: partly upheld, low
**Recomputed.** Own count of the twelve turns with signs at the ports: 16 ways, 4 different; acting half (even, odd count): half/half 8 ways, half/whole 4, whole/half 4. All 64 states are whole in two cases, and in both the pointer alone is whole at even and half at odd counts. (It has to be: a voxel with one charge of half a unit is whole only if the rest is a half.)
So "pointer whole at every count" and "all 64 states whole" exclude each other, as the checker says. The rules are the same in all readings.
**What falls away.** The note does not need both. In the reading with all 64 states whole no state of any voxel has half a unit, exclusion is there too because the levels are the same, and an electron that moves carries a half. That is all that "need not be put in" claims. Section 7 says that with one charge the left-over half and the electron's
half make the four again, and that this is "a count of what is possible ... not a mechanism". 9CJ marks it "at a price" and says that the voxel keeps the other half.
**What stands.** 9CJ and the title call the pointer a thing with "whole units only" without saying that in this second reading it is a half whenever the count is odd, and 9CJ does not say that it is a count and not a mechanism.

## P4. The half unit of the voxel is re-expressed: refuted as a fault, low
The facts are right: the clicks anticommute, their commutant on the eight states of pointer and parity has dimension 4, an idle half is left on each voxel, the levels are those of exclusion several times over. But the note says each of them, and at the same place: "Four places to stand are two halves times two halves. The click turns one of the two
halves and leaves the other alone. So half a unit does the work, though the voxel has whole units only, and another half is left over" (section 1); 9CJ bullet 3; "The half that is left over on every voxel is held by nothing yet" (9CJ); "each four times", "each 16 times" (Q479). The two parts of the click and its running backwards are given as
rules, and that a crossing moves the pointer is listed as put in. What is claimed, that nothing on the voxel at rest counts minus after one full turn, is true: four ports permuted are one still way and one whole unit. Only the claim that the click settles by itself is wrong in its reach, and that is P1 and P2.

## What all of this rests on
Levels are lowest levels of explicit fixed rules, taken by Lanczos; such a value can only lie above the true lowest level, so "below exclusion" is safe even where a run was stopped by the clock. My routine was held against an explicit matrix with four charges (5e-14), and gives exclusion, no pointer and the click as saved. The machine was
shared and slow, so the searches have one to three starts each, not twelve.
