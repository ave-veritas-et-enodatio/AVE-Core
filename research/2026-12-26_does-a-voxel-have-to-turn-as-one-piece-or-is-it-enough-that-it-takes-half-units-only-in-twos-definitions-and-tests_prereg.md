# Does a voxel have to turn as one piece, like a flywheel? Or is it enough that it takes half units only in twos? Definitions and tests

**Date:** 2026-12-26, 15:08Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine* and un-audited. Five lines, Q2145 to Q2149. **None is worked by script at this commit;** section 3 says which numbers I knew. Paper only: all levels of small pieces, levels of waves on a foam, sums over a foam. No engine, nothing followed in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* a voxel that only counts, odd or even. *Where:* the rule is local, one voxel; that the vacuum is full of footprints is a matter of the bulk. *How fast:* at rest. *How strong:* in full on small pieces, sums with named errors for what a pair may cost. *Depends on our net:* the identity does not; the numbers do (Kelvin's foam, three foams without order).
**Inputs, named as Grant's ruling asks.** Planck's constant. The electron's weight, a measured number. Light's speed.
**Put in by hand:** an end keeps its own half when it steps; a step and the making of a pair leave the same tied pair on a wall; no two ends in one state; the electron's price; and, *new,* the rule of section 2 in the place of a voxel that turns.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *By hand*: worked on paper before this commit. *By head*: an estimate. Energies are in *pairs* on the mean wall (194 J with walls alike, 199 J by area, at $3.5\times10^{-29}$ m) or in *beats* $\hbar c/d$, 903 J, 4.67 and 4.53 pairs.

## 1. What is asked, and why now

Sections 9PM to 9PO took a voxel for a flywheel: all half units on it add up to one turning, and that costs. From it came all that is still open there. The vacuum has to be full of footprints for the electron to run free. That is clear only if a voxel's rim has 1,800 J of weight or more, which nobody has measured, and only with the 24 known kinds of particle together (*Grant* was told so at 14:45Z). **But the footprint itself needs only one thing from a voxel: that it holds half units in twos.** So does a voxel have to be a flywheel at all? *Whose choice:* mine, told to the coordinator at 14:53Z.

## 2. Words, defined

- **Half unit, end, kind, step, pair, price, tied pair, footprint, dark vacuum, vacuum full of footprints, cap:** as in sections 9PL to 9PO. *Lit wall:* one with two halves on it, one on each side.
- **A voxel that only counts:** the half units on it, its walls' and its ends' together, are even in number. Which way they point is all the same to it. *For an electrical engineer:* a parity check over its walls, and an end is a check that fails.
- **What a pair costs, *c*:** two more halves on a voxel. *A fixed price:* each half costs $c/2$, so each lit wall costs *c*. *A flywheel* of inertia *m* (in $\hbar d/c$, slow): two halves that know nothing of each other cost $c=\frac34\cdot\frac1m$ beats on the mean, since they make a whole unit three times in four.
- **Seam, right and wrong:** give each wall a sign. A seam is right if the signs of its three walls multiply to +1. *Pattern:* signs for all walls, where only the seams count.
- **Along the seams:** the same with corners for voxels, seams for walls and walls for seams (section 9CW, another lane's, read by nobody else yet).

## 3. What is known already, and which numbers I had seen

- *Section 9PM:* turning one wall over costs one kind 0.33 to 0.40 of a pair with walls alike, 0.22 to 0.51 by area. With all signs at random it loses some 0.4 pairs a voxel (steps as strong as pairs). *Nobody has looked for the cheapest pattern.*
- *Section 9PO:* with a flywheel the electron alone is level at an inertia of 21.9 (by area 20.2), that is $c=\frac1{29}$ ($\frac1{27}$) beat; 24 kinds are at 1.8 (2.1) beats for the first unit, that is $c=1.35$ (1.6). With a fixed price and 24 kinds the two vacua are about level at $c=0.75$ beat with walls alike, *by an older sum and by the second lane's.*
- *Section 9PM's exact piece* of four voxels, 250,000 states: with units that cost nothing its lowest level is that of free ends.
- *Section 9CW* (Q1872): the same along the seams, on one voxel with four corners.
- *Drafted, not run:* a script for two voxels and for three round a seam.

## 4. By hand, before the lines were fixed

1. *It is an identity.* If the halves cost nothing whichever way they point, then nothing but steps and pairs acts on a wall. These only switch its tied pair on or off, all of them the same switch. So every wall's switch stays as it is for good: +1 or −1, or stuck, if the wall holds two halves that are not tied. **The levels are those of free ends with each wall open, turned over or shut,** on any net, for any number of kinds. *Standard:* a lattice of plus and minus signs in which only the electric part's gradients cost anything maps onto free fermions (Prosko, Lee and Maciejko).
2. *Every wall is lit exactly half of the time,* since a switch that stands at +1 is both at once. The one exception is a wall that is the only link between two parts.
3. *Shutting a wall never pays.* The level of the sea bends down as a wall goes from −1 over 0 to +1, so at 0 it lies at least halfway between the two ends. **So all depends on which signs lie lowest.** If it is the pattern without a wrong seam, the electron runs just as free as with no footprints at all, and by itself: no other kind, no rule about light, no weight at the rim, no good order of the foam is needed for it.
4. *That is no formality.* On a square net a sea of fermions picks the *wrong* sign for every ring, if it is half full (*standard,* Lieb 1994), and in a published model of just this sort it does so by itself (Gazit, Randeria and Vishwanath). A foam's rings are threes and not fours, and the electron has a price and pairs. *By hand,* where pairs are weak, right seams lie lower, since the two walls where a pair is made and taken back lie at 60 degrees. For steps and pairs as strong as each other I don't know.
5. *The same limit is an infinitely heavy flywheel.* So whatever holds at $c=0$ is the far end of section 9PO, and the two vacua have to cross somewhere above.

## 5. The lines, fixed before any of it is worked by script

- Q2145: "on two voxels all levels, on three round a seam the lowest 40 and on four round a corner the lowest 6 are those of free ends with walls open, turned over or shut, to $10^{-8}$ of a pair; in the lowest state of the seam and of the corner each wall is lit half of the time to $10^{-6}$"
- **Q2146, it decides:** "with the electron alone at the price at which it is light, and steps at light's cap, no pattern with wrong seams lies lower than the one without: none that repeats after one or two voxels of Kelvin's foam, and none that a search from at least 200 chance starts finds on 16 voxels, on Kelvin's foam and on three foams without order, with walls alike and by area". *If it fails, the electron runs through a vacuum of wrong seams, and nothing of point 3 is left*
- Q2147: "the same on Kelvin's foam with steps of 0.5, 0.7, 1 and 1.5 of a pair"
- Q2148: "the same along the seams, for the half unit alone and for the electron whose charge goes along with it, with steps of 0.75, on Kelvin's foam and on two foams without order", where the rings are walls
- Q2149: "with the electron alone the two vacua are level at a cost of a pair between $\frac1{60}$ and $\frac1{15}$ beat, by a fixed price and with a flywheel, on Kelvin's foam and on three foams without order, walls alike and by area; and on the four voxels round a corner the sum with a fixed price misses the exact level by less than 5 in 100 of what the lit walls cost"

*Could hardly fail:* Q2145, and Q2149 on Kelvin's foam with a flywheel. *Open to me:* Q2146, Q2147, Q2148, the second half of Q2149. *Order:* Q2145 first, then Q2146.
**Q2146 goes to a second reader, who gets the question and not my numbers.** Nothing goes to *Grant* before that. Beside the lines, for the picture: what a pair may cost with 2, 4, 8 and 24 kinds, by both rules.

## 6. What it can not show

That a voxel counts so, or why halves should cost it nothing. What makes a step leave a tied pair, and what makes the minus (question 154, section 9CW). A proof that no pattern lies lower on a large foam: a search is no proof. Whether the footprints lie on the walls or along the seams.

## 7. Sources

- Sections 9PL to 9PO, 9CR and 9CW of `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`, question 259.
- Prosko, Lee and Maciejko, "Simple Z2 lattice gauge theories at finite fermion density", <https://arxiv.org/abs/1708.08507> (*opened*).
- Gazit, Randeria and Vishwanath, "Charged fermions coupled to Z2 gauge fields", <https://arxiv.org/abs/1607.03892> (*opened, read by a helper's answers*). Lieb, "The flux phase of the half-filled band", <https://arxiv.org/abs/cond-mat/9410025> (*abstract*).
