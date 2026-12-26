# Why a third of a turn? Four windings at right angles at a foam's corner, and does it hold for many kinds on an endless net? Definitions and tests

**Date:** 2026-12-26, 17:21Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, written before any run for it. Paper sums only. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

**Tags.** *Kind:* one dial of the hardware, and why the vacuum's energy is lowest where it is. *Where:* the dial is local, one corner; the energy is a matter of the bulk. *How fast:* at rest. *How strong:* in full for one kind on small pieces; for very many kinds on large boxes. *Depends on the net:* four seams at every corner at 109.47 degrees; Kelvin's foam, the net of four ports, the smallest whole foam.

## 1. What is asked

Question 157 (test note `d41d4dcb`) leaves the angle open by which a crossing turns the half unit at a foam's corner. Its runs so far, one kind of particle on the smallest whole foam, find the vacuum lowest at a third of a turn if one corner keeps Pauli's rule. *Two things are missing: a reason, and a large net with the 24 known kinds.* **Question 157, second part (157b):** *what is it about a third of a turn, and does it stay the lowest place for many kinds on an endless net?* My pick, not Grant's and not the coordinator's.

## 2. By hand, before any run

**Four windings.** Take the half unit at a corner together with the one bit that says whether the corner has an even or an odd number of ends. That makes four states, and in them there are exactly four things $\eta_0, \eta_1, \eta_2, \eta_3$ that square to one and count a minus for their order. A crossing of seam $e$ at this corner by the angle $\varphi$ is then, exactly, one end that goes or comes times

$$W_e = \cos\tfrac{\varphi}{2}\;\eta_0 + \sin\tfrac{\varphi}{2}\;(n_e\cdot\eta), \qquad n_e = \text{the way of the seam as seen from the corner.}$$

So each seam has *a direction in a space of four*, the four numbers of a turn, which is a quaternion. Two seams of one corner overlap by

$$W_e\cdot W_f = \cos^2\tfrac{\varphi}{2} - \tfrac13\sin^2\tfrac{\varphi}{2} = \tfrac13\,(1 + 2\cos\varphi).$$

- *At nought* the overlap is 1: all four seams use one and the same direction. *At a third of a turn* it is 0: **the four seams stand at right angles, one direction for each.** *At half a turn* it is $-\frac13$.
- *As a circuit:* four windings on one core. The overlap is their coupling: full at nought, none at a third, a little and reversed at half a turn. *With no coupling what goes through one winding does not disturb the three others.* A space of four has room for four, and a foam's corner has four seams.
- The signs on all seams can then be had at full strength at once. At any other angle they can't: at nought the squares of what the seams of one corner get add up to one at most.

**One kind is the hardest case.** With $N$ kinds alike the energy is a sum of $N$ parts, each of which knows only one kind and the corners. The lowest level of a sum is never under the sum of the lowest levels. So the level for each kind can only rise with $N$, at any angle. At a third of a turn it does not move. *So where one kind is lowest at a third of a turn, any number of kinds is, on the same piece,* and the lead grows at least with $N$. One proviso: a kind by itself may see single corners mirrored, forward for back, so these have to be looked at, too.

**Very many kinds.** Then each kind feels the corners only through their mean, and the energy for each kind is that of free ends whose crossings on seam $e$ are weakened by a number $\chi_e$ between $-1$ and $1$. That energy bends down as a function of the $\chi_e$ (it is a least value of straight lines), so it is lowest where all are $\pm1$. **Whatever sits at a corner, however it is built, nothing can lie lower than ends that exclude each other everywhere, with the best ring signs.** The four directions at right angles reach that. *This holds if different ends at one corner count a minus. It is the rule put in, and it is not made here.*

*By hand for the size of it:* at nought, Kelvin's foam, step 0.75, price 3, I expect about $-0.3$ pairs for one corner and kind, against $-1.33$ at a third.

## 3. What I had seen

All that is in the test notes of questions 157 to 159, and of question 157's own runs: smallest whole foam, one kind, minus at one corner, class 0 all but 180 degrees, class 2 in full, class 1 at nought, 30 and 60; plus at one corner, classes 0 and 2. *Not seen:* any level for very many kinds, any mirrored corner, two kinds.

## 4. Words and what is put in

*Very many kinds:* the limit of ever more kinds alike, for each kind; worked by going to and fro between the ends and the corners until nothing moves, from several starts. *Mirrored corner:* its half unit turns back where the others turn forward. *Unit:* a pair, $\frac34\hbar c$ over a seam; energies for one corner and one kind. Step 0.75, price 3 (the light price), unless drawn. **Put in,** as in question 157: half units and footprints, the half unit at each corner, never two alike at one corner whatever the mix (Pauli's rule for one place, for all kinds).

## 5. The lines, fixed before the run

*Which decides:* **Q1996.** *Which can hardly fail:* Q1995 and Q1997, they test the by-hand steps and the scripts.

- **Q1995.** One wall with three corners, one kind, uneven seams: the level with four windings at each corner is that with the half unit, to $10^{-6}$, at 0, 40, 80, 120 and 160 degrees.
- **Q1996, it decides.** Very many kinds, a box of Kelvin's foam with 96 corners and one of the net of four ports with at least 54: of 0, 15, 30 and so on to 180 degrees the lowest is 120 on both nets, and nought lies at least 0.8 pairs higher.
- **Q1997.** Four corners and the smallest whole foam: at every angle run for one kind, the level for very many kinds is at or over it, and at 120 degrees they agree to $10^{-6}$.
- **Q1998.** One kind, four corners, the best class of footprint signs: with any choice of mirrored corners no level at 0, 30, 60, 90, 150 or 180 degrees is under that at 120.
- **Q1999.** Two kinds on one wall, from question 157's queue: for each kind the level lies at or over that of one kind and at or under that of very many, at every angle run.

**What would change.** *If Q1996 holds:* the third of a turn has a plain reason, and it holds for one kind on small foams and for very many on endless ones, so for 24 in between. What is put in for exclusion is then a half unit at each corner that crossings turn, and Pauli's rule for one place. *If it misses:* the vacuum of many kinds sits elsewhere, and the third of a turn is a rule of the hardware. *Either way it is no support for voxels,* and a second reader goes over it before Grant hears of it.

*Not asked here:* what makes the rule for one place; what it costs to turn the half unit; kinds that differ in step or price.
