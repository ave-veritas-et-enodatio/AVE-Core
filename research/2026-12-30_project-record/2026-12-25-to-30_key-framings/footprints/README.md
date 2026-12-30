# The simple numbers of the footprint, worked again

December 26, 2026, by the thread "Document the key vacuum framings": first at 02:38 Pacific, once more at 04:12 after the independent check. Paper only. It belongs to framing 34 of the framings doc and goes over section 9PM (question 259, second part). It isn't the independent check. That one is in `../../independent-audit/footprints-2026-12-26/CHECK.md`, points F1 to F20. Foam swaps has redone the balance since with the right price (section 9PN, 05:16 Pacific) and the right law for a voxel's turning (section 9PO, 06:45), and its numbers beat the ones here.

**Where it stands (07:03 Pacific):** yes on paper for Kelvin's foam, if nothing outruns light, however short its wave, AND a voxel carries two beats of weight or more at its rim, 1,800 J at the widest voxel. The first is a rule put in. The second is a number that nobody has measured. Foam swaps settled it at 06:45 (section 9PO, row 259f, branch `f50142903b`), and the independent check's thread had worked it before it saw those numbers and agrees (06:38, `../../independent-audit/footprints-2026-12-26/light-ring/CHECK.md`). With no weight at all the lead is too close to call with walls alike, and leans to yes by area.
**Light's speed sets no least inertia, only a cap:** the first whole unit costs at most 2.8 beats, each one after it about 2, whatever the voxel weighs, if it turns as one and its neighbors keep it at its size. `limit_turning.py` and `few_kinds.py` here used the energy of a slow rotor, J(J+1)/2I, right up to light's speed. The right one, for a ring of weight m (in beats) with its rim half a width from the middle, is root(m^2 + 4J(J+1)) - m. From some 8 beats at the rim up the two give nearly the same.

## Read this first
- Lesson of 05:36: check that a formula holds in the range where it's used. The slow rotor's energy was used right up to light's speed, by three threads.
- **Don't carry on 14 to 20 kinds, 15.6, 14.3, or 548 / 550 / 684 J a voxel.** At the numbers guessed first (steps as strong as pairs, inertia 1) it takes about 16 to 18 kinds, give or take 3, where 24 are known, and that is not decided (F2, F3).
- My first recount agreed with every sum of the note and still missed the main point. The electron's own half unit leans on the half units already on its voxel, so the electron gets a gain that had been booked for the vacuum only. Its price has to go up, and that eats half of the lead.
- Lesson: **whatever lowers the vacuum's level may also lower the lone electron's. Give every gain to every side.**

## What holds, at the widest voxel (3.5e-29 m, one step is 194 J)
`fp_quick.py` and `fp_voxel.py` (under two seconds, output in `out.txt`):
- A half unit on a voxel takes 1.75 steps (339 J), a lit wall 3.5, and with every second wall lit it's 12.25 steps a voxel.
- The round trips of 24 kinds give back 32.96 steps (the note has 33.01). The flicker of a dark vacuum gives 22.09 in second order (the note has 22.81 with the rest).
- Half units on one voxel that turn against each other give back 1.97 (the note has 1.79).
- In the plainest trial state, with nothing turned against each other, the vacuum full of footprints lies 0.9 step *over* the dark sum at 24 kinds. So the whole lead is a row of corrections, each as big as the lead itself. The check says the same (F4).

`fp_price.py`, after the check:
- One voxel with its 14 walls in full: an electron that stands still on it is pulled down by **1.06 steps**, the same as the check's figure. A moving one gets 0.5 to 0.7 (F2). I didn't work that one.
- The table behind it was tested on voxels with 2, 3 and 4 walls against a count of every state. They agree to six figures.
- With the full 1.06 the lead at 24 kinds is gone (0.4 step under nought), before what the half units at the ends add, some 1.5. So a small lead, inside the doubt.

## The speed limit, worked ahead (04:31 Pacific, on trial at foam swaps, Q2133 to Q2139)
Foam swaps puts in one rule more: nothing outruns light, however short its wave. *It's a rule and no measurement.* The fastest electrons seen, 2.3 PeV, have waves some 15 million voxels long. What comes out here, with scripts of my own (`limit_steps.py`, `limit_turning.py`, `limit_ends.py`, ten seconds, output in `out_limits.txt`; Kelvin's foam, a neat one):
- **Steps:** no electron wave outruns light as long as a step is under 0.855 of a pair with walls alike, or 0.853 with walls by area. Foam swaps has 0.85. At 1.0 the fastest wave runs at 1.16 times light's pace, and at 1.5 at 1.90 times. That agrees, too.
- **Turning (void, see the top):** with a slow rotor's energy, a voxel's rim, half a width from its middle, keeps under light's pace from an inertia of 0.84 hbar d/c on, if only the half units at its walls turn it. With the half units of the ends on it, at random, it's 1.17. Foam swaps has 1.03 to 1.05, in between, as it should be. At any moment some 3 ends sit on each voxel with 24 kinds.
- **The lead:** in my plain trial state it grows by 0.9 step from the old settings (steps as strong as pairs, inertia 1) to the two limits. That's before what the half units at the ends add, so it isn't the lead itself.
- Not worked here: foams without order, a true upper limit, and whether two ways of adding up agree.

## The right law, worked ahead (05:50 Pacific, held back until the independent check had reported)
`fast_law.py` (5 s, output `out_fast_law.txt`), `kinds_needed.py` (40 s, `out_kinds_needed.txt`) and `stiff.py` (10 s, `out_stiff.txt`, added 07:04). They need `fp_quick.py` beside them. Rough: a plain state for walls and ends, one voxel with its 14 walls in full, walls alike, steps 0.85 of a pair. The scripts print two columns, one for a footprint whose two halves cancel ("triplet") and one for halves that are half-turned about the wall's line ("singlet"). The second is the one that's meant (settled between foam swaps and the check at 07:02 Pacific), so the table has only that.

| weight at the rim, beats | lead here, pairs a voxel | the check | foam swaps, before the check's point | kinds needed here, easiest to stiffest rim | foam swaps, easiest rim |
|---|---|---|---|---|---|
| 0 | -0.2 | 0.4 +- 1 | 0.6 | 24 | 22.7 |
| 1 | 1.7 | 1.8 +- 0.8 | 2.0 | 21 to 22 | |
| 2 | 2.7 | 2.7 +- 0.7 | 2.9 | 18 to 20 | 16.4 |
| 4 | 3.9 | 3.8 +- 0.6 | 4.0 | 14 | |
| 8 | 5.0 | 5.0 +- 0.5 | 5.1 | 10 | |

The leads are for the easiest rim. The stiffest takes 0.9 off at two beats. The check's point: in a dark vacuum a second unit on a voxel is cheaper than the first, which takes 0.1 to 0.6 off foam swaps' leads and makes it about one kind more. So "15 or 16 kinds at two beats" is for the easiest rim and before that point. Say 15 to 20. With the slow law put back in, the first script gives section 9PN's own numbers to 0.8 of a pair. Not worked here: walls by area, foams without order.

## Energy
Joules at the widest voxel, walls alike (by area). From section 9PO, sums closed again here.
- **The vacuum:** a figure a voxel only compares two states of one vacuum, and nobody goes from one to the other. So nothing is paid, and nothing is missing. With two beats at the stiffest rim: 2,840 J (2,850) in for the half units, 650 (660) back, 2,600 (2,830) more out from the flicker of all 24 kinds, 410 (640) less stored, give or take 210 (240). The check's point takes 55 (70) off that. With no weight 120 (430) less, give or take 280 (320). With the known waves' weight, some 8 beats at the rim, 980 (1,100) less. The voxel's own weight is the same in both and drops out.
- **The trail:** costs the electron nothing for its length, if the vacuum is full of footprints.
- **An electron at rest:** 2,350 J (2,430) in at most, if nothing outruns light. Its moves give back all but 8.2e-14 J, and that's what stays stored as its weight. The match to 1 part in 3 x 10^16 is the measured number, set by hand.
- **Void:** 590 and 710 J (05:16 Pacific, slow rotor's energy), 550 J, 87,000 J.

## How many kinds, if a voxel is harder to turn (26 December 2026, 13:19Z and 13:33Z)
`few_kinds.py` (70 s) with `out_few_kinds.txt`. It needs `limit_turning.py` beside it. Plain trial state, walls alike, Kelvin's foam, steps 0.85 of the pairs, the half units at the ends left out, so the numbers are on the high side: some 22 kinds at an inertia of 1 hbar d/c, where "Get electron spin from voxel bonds" has 15 with a better sum (both with the slow rotor's energy, see the top). The harder a voxel is to turn, the fewer kinds it takes: 13 at 2 hbar d/c, 6 at 5, 3 at 10, 1.5 at 20. That thread found the same at 13:29Z with its own sums (8 to 9, 4, 2, and the electron alone from 21 up, or 20 to 22 since 14:45Z, over 80 beats at the rim). So the footprints do not decide whether the vacuum flows.
By head, at the end of the output: light's own noise, if it turns along with a voxel, gives an inertia of 3 to 5 hbar d/c, and less with two kinds of particle beside it. That is short of the 10 that two kinds would ask for. Nobody has checked any of this.
