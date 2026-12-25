# Can voxels make the vacuum's coat by themselves? Loads that turn a voxel as they cross, loads that do not, and turns without a load, on one kind of voxel. Definitions and tests

**Date:** 2026-12-25, 06:17Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Nine lines, Q763 to Q771. **None is worked by script at this commit. Seven of them I have by head, and section 7 says how firmly; two are exact workings whose outcome I only guess: Q765 and Q770.** Paper only: exact levels of small closed blocks, and averages on the endless net. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the voxels, loads that hop between them, and the voxels' own turns. *Where:* the bulk, at the scale of single voxels. *How fast:* at rest, lowest state. *How strong:* large signal; the coat is not small. *Depends on our net:* the numbers do (four ports, rings at rest); the counting of halves does not.
**Inputs, named as Grant's ruling asks.** Planck's constant, through whole loads and half units of turning. Three strengths, $t$, $p$ and $s$ (section 3); only their ratios matter.
**Put in by hand:** that a voxel has half a unit of turning, that it can turn without a load, and that a load can cross without turning it. *We do not know what is inside a voxel.* These are assumptions about it, and the second and third are new here.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*, *counting*: could hardly fail.

---

## 1. Why this step, and by whose choice

*I picked it. Neither Grant nor the coordinator has chosen it,* and Grant can redirect it. Sections 9GE to 9GG of the living document say what an electron is in this picture: a load on one of several wires, with a twist, one whole step below the ground that the vacuum's coat holds. The coat is made of the same loads without a twist. It was put in. So was the pull that would make it: "nothing in the medium gives it so far."

Section 9CG has since found a voxel that makes loads exclude each other: it turns a notch each time a load crosses. That is a twist with hardware behind it. So the question can now be put to one voxel. **If a load can also cross without turning the voxel, does the coat come by itself, and is there still an electron next to it?**

*Grant's* question of 2026-12-25, 01:48Z, is the guide: "What does standard physics say that we aren’t looking at through a physical vacuum lens?"

## 2. The idea, by head

**Three things can cross a contact.**

- A load that turns both voxels by a notch. It excludes others of its kind. This is the stuff of electrons and quarks. Strength $t$.
- A load that turns nothing. Such loads do not exclude each other beyond one place each. They like to run in step. This would be the coat. Strength $p$.
- A turn without a load. This is a bare twist: no charge, no strand. Strength $s$.

**The first is the other two together.** So a load that crosses without a turn acts as a *pull* between a turning load and a bare twist. That is the pull that was missing, and the bare twist is the neutral partner of section 9GE, one to a voxel.

**One twist can take hold of one kind only.** If all kinds of load share the voxel's one turn, the coat that comes holds one kind of load, whichever it happens to be. The others find no partner and stay electrons and quarks. The kind that is held is the ground.

**What works against it.** The bare twist also runs, and every kind of load helps it to run. The more kinds share it, the less it cares to sit still with one. *By averages* on the endless four-port net with rings at rest, and $N$ kinds, each half filled, the coat sets in at

$$\frac{p_c}{t}=\frac{1}{8\,\langle 1/|g|\rangle-(2N+1)F},\qquad F=\tfrac14\langle|g|\rangle=0.450,\qquad \langle1/|g|\rangle=0.903 .$$

Here $|g|$ is how far one gets in a plane with four steps of length one, each in a direction by chance. With eight kinds the lower line is below nought, by a little, and no coat comes.

## 3. The voxel, and words

- **The voxel.** Four ports at fixed places. *A place for each kind of load,* for one load or none. *A seat* with half a unit of turning. *A latch* that is in or out. When the voxel turns, it turns by a third about the contact, to the right if the latch goes in and to the left if it goes out, like the button of a ballpoint pen. In section 9CG the count of loads was the latch. Here the latch is its own, so that a voxel can turn without a load.
- **Several loads on one voxel** need a rule. *The simple rule:* they count minus if they change places there. *The mixed rule:* the same, except between one that turns the voxel and one that does not; those count plus. That is how an electron and a plain load pass each other anywhere else. *Own turns:* a second half unit on the voxel that turns about an axis that belongs to the kind of load; then nothing else has to be put in.
- **Half-waves.** A load that turns has two halves of the kind that a bare twist has one of (*standard:* Majorana halves).
- **The coat,** its strength: how much of the ground kind runs in one common wave, against the most there can be, from 0 to 1.
- **By averages:** the best state in which halves either run or sit in pairs, each feeling the others' mean (*standard:* mean field, here also an upper bound for the lowest level).
- **Rings at rest:** no half turn through any ring of contacts. Patterns with half turns are tried on the blocks.

## 4. How each is worked

- **Q763.** The voxels' own rule as a matrix, levels one by one, against loads next to bare twists for all 32 ring patterns. One load of each kind, and two and one.
- **Q764, Q766 to Q768, Q771.** Averages, on a grid of the endless net's waves. The state is found as the lowest over all strengths of the coat, not only near nought.
- **Q765.** Lowest level of the closed block of 16 voxels, two by two by two cells of the net, half filled. 12,870 ways to place the loads, 256 states of the bare twists.
- **Q769.** The voxels' own rule on the closed block of four.
- **Q770.** Lowest levels of the closed block of eight, half filled for each kind.

"Half-way" means: the loads' common wave (all plain hops between any two voxels, added up) is half-way from its value without plain crossing to its value without turning.

## 5. The lines, fixed before any is worked

*One kind of load.*

- Q763: "one voxel rule worked in two ways: on a closed block of four voxels with two kinds of load, one of each and two and one, all 4,096 and 6,144 levels worked from the turning voxels themselves are those of loads that exclude each other next to bare twists, each twice, to 1e-9, under the simple and the mixed rule, at three uneven settings of t, p and s"
- Q764: "one kind of load on the endless four-port net, by averages: no coat as long as crossing without a turn is less than 0.17 of crossing with one; from there it grows from nothing, without a jump, and at p = t/2 it has more than half of its full strength"
- Q765: "the same, exactly, on a closed block of 16 voxels: the coat comes gradually, half-way at a p/t between 0.3 and 0.8, no step of 0.05 in p/t makes more than a quarter of the way, and the lowest level lies within 8 per cent of the averages' for p up to t/2"
- Q766: "a turn without a load does it as well: with p = 0 the coat sets in at s/t = 0.176, within 20 per cent of p_c/t"

*Several kinds.*

- Q767: "several kinds that share one turn, the mixed rule, by averages: one kind goes into the coat and the others stay out of it; it sets in at p/t = 0.17, 0.20, 0.25, 0.32, 0.44, 0.73 and 2.1 for one to seven kinds, and for eight it never does"
- Q768: "the simple rule: 0.17, 0.27, 0.78 and 2.8 for one to four kinds; and with two kinds the second follows the first into the coat before p = t, so that nothing is left outside it"
- Q769: "a turn of its own for each kind: the kinds then do not know of each other, the lowest level of the closed block of four with two kinds is the sum of two single-kind levels to 1e-9 in the same ring pattern, and all kinds go into the coat at the same p, so that no electron is left"
- Q770: "exactly, on a closed block of eight voxels: the more kinds, the later; with three kinds half-way takes at least 1.5 times the p/t that it takes with one, under the simple and under the mixed rule"

*What is left.*

- Q771: "two kinds, the mixed rule, p = 0.35 t, by averages: the kind outside the coat keeps waves without weight, to 1e-9; of the ground kind's two halves and the bare twist just one stays without weight, and the other two weigh between 0.3 and 2 t"

## 6. What would count

- **If Q764 and Q765 hold,** the coat need not be put in. A voxel that sometimes lets a load by without a turn makes it out of the same loads that make electrons. What is put in instead is that it does so, and how often: one dial.
- **Q767 to Q770 say what the voxel has to be like.** All kinds must share one turn, and not too many may. In the four-strand picture each hand has eight kinds, four strands with two labels. *If Q767 holds as written, this voxel cannot make the coat for a whole family.* That would be a mark against the picture, and I would say so.
- **If Q769 holds,** the minus between loads on one voxel should not come from a second half unit that belongs to the load's kind, at least not where a coat is wanted. That bears on section 9CH.
- **If Q764 fails by a jump,** coat and electrons would exclude each other in one medium, and the idea falls.

**To be reported and not tested.** What this makes of the neutrino's right half. At what scale such a coat sits. What keeps the thing with an electron's charge and no twist out of reach. And whether light still runs.

## 7. Known or expected by head before this note was fixed

*Known, or arithmetic:* Q763, Q766, Q769 and the thresholds of Q764, Q767, Q768; I have the formulas and have put in numbers by hand. *Expected from published work:* that the coat comes gradually. A flat cousin of this medium, with three ports, is known (section 8). There such an order comes on gradually, two of three halves get a weight and one does not. There averages put the threshold at 0.6 and a better method at 0.9, so mine may be too low by a third. *Guessed:* the range in Q765 and the factor in Q770.

**What it cannot show.** Why a load would ever cross without a turn. Left and right: on this block every kind has both hands, and the coat holds both. The electron's weight, which needs the second coat. Why four strands and labels. And averages can be wrong about what wins.

## 8. Sources

From the branch:

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:36: "What does standard physics say that we aren’t looking at through a physical vacuum lens?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3747: "Charges on such voxels have exactly the levels of charges that exclude each other."
- `research/2026-12-25_an-electrons-charge-is-a-voltage-above-the-vacuums-own-ground-and-that-ground-sets-an-electron-free-the-mediums-own-ends-hold-all-four-strands-equally-and-cannot-make-the-ground-by-themselves_result.md`:25: "One partner can hold only one kind of end out of sixteen."
- `research/2026-12-25_an-electrons-charge-is-a-voltage-above-the-vacuums-own-ground-and-that-ground-sets-an-electron-free-the-mediums-own-ends-hold-all-four-strands-equally-and-cannot-make-the-ground-by-themselves_result.md`:120: "nothing in the medium gives it so far."
- `research/2026-12-25_line-ends-without-a-twist-can-hold-the-ground-that-an-electrons-charge-is-measured-from-and-an-electron-is-then-a-twist-on-the-grounded-wire-but-which-wire-they-gather-on-hangs-on-very-little_result.md`:18: "a twist on the wire that the vacuum has grounded, one whole step below ground."
- `research/2026-12-25_half-of-an-electrons-charge-sits-on-the-twisted-end-itself-and-half-lies-in-the-vacuums-coat-around-it-and-it-stays-with-the-twist-because-nothing-light-can-carry-it-without-one_result.md`:104: "loads that turn a voxel as they cross, loads that do not, and turns without a load."

Published, looked up for this note:

- The flat cousin, 2020: "the third Majorana mode remains gapless in the ordered phase"; thresholds 0.6 by averages, 0.9 by a better method: <https://arxiv.org/abs/2009.05051>
- The same with an axis singled out, 2025: "one of the three Majorana excitations remains gapless, while the other two acquire a band gap": <https://arxiv.org/abs/2505.01493>
- Matter that takes its twist from a yes-or-no field on the contacts, and bosons next to it, 2019: <https://arxiv.org/abs/1904.12872>
- A neutrino's right half held by a neutral partner through a field with the numbers of a plain end, 2020: "the scalar fields" that do it are the four strands times the right hand's label: <https://arxiv.org/abs/2012.10492>
