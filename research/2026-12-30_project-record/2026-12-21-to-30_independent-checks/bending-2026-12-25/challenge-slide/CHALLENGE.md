# Challenge to the check of the sliding half (own code: net.py, asfell*.py, even_floor.py, misc*.py, flips.py, slant.py)

## Order and base
- Own net code gives the note's own even-motion price on its own foams to four digits (3.9600/3.9598, 3.6934/3.6934, 3.4980/3.4979) and an easiest motion of 0.27 (checker 0.288: it corrects every wall, I cut at 0.2 as the note does). So the checker's arithmetic stands.

## The decisive point: the easiest motion is not open to a foam that flows
- The note fixes the words: a foam that flows "keeps no neighbors and lies as it would have fallen there anyway"; the test note adds "nothing of an old pattern is remembered".
- If the foam's statistics stay the same while space slides, then for ANY rule of motion the mean of (grad phi . v) is nought for every function phi of the places (phi continuous through changes of neighbors). Keep this for a finite list of phi only: the least cost under fewer conditions is a FLOOR for every motion that leaves the foam as it fell. floor = easiest + b S^-1 b, b = <grad phi . v_easiest>, S = <grad phi . M^-1 . grad phi>. No forces are needed for this.
- Tests: gradients against differences (2e-6); phi followed through 40 changes of contacts (miss falls 0.47 -> 0.08 with 5x finer steps, so sharp but no jump); plain-chance points, for which even motion must fulfil all conditions: 32 of 32 within 1.7 errors.
- Floor, thrown foams (0.8), 64 voxels, 300 foams, lambda fitted on one half and read on the other: 2.97 +- 0.03 (58 to 65 conditions; 40 conditions 2.80). It still climbs with more conditions. An earlier, shorter list gives 2.49 at 64 and 2.49 at 125 voxels: no box effect.
- Floor, liquid of balls 0.95 (120 foams): 3.70 +- 0.04 with 36 conditions, against 2.49 for even motion.
- So bending over sliding is at most 1.70/2.97 = 0.57 (0.74 with plain springs for bending), and at most 0.44 at 0.95. Bending never wins. Lag at least 6.8e-12 (2,270 times the allowed; 4.1e-12, 1,360 times, with plain springs), at least 7.8 (4.7) hours late.
- The easiest motion freezes the small walls and lets contacts turn with the slide: the drift of the walls' directions is 1.0 to 1.1 a voxel against 0.27 to 0.30 for even motion. It leaves the as-fell state about four times faster than even motion does. For a wave that takes some 1e35 beats a swing (100 Hz) it is not available without a memory of the pattern, i.e. a standing stiffness, which the note's liquid has not.
- Even motion is not the note's foam either (closing pairs, turning walls). So 3.34 is a stand-in. It is inside what is allowed, not shown to be exact. No ceiling is known.
- The checker's pair-by-pair flow leaves 22 to 40 per cent of the drift of pairs and 33 to 84 per cent of that of walls. Its factor 1.4 is no figure for a foam as it fell. That the price is above even motion is shown at 0.95 only.
- Not covered: the floor uses the model's own M (light's noise only), foams of 64 and 125, and that voxels in their lowest state lie as they fell (put in by the note).

## Ticks
- Flat counting with a cosine contact adds 2.60 at 1/4, 0.36 at 1 (checker 2.64, 0.37), but also 5.1 at 0.15, 8.6 at 0.1, 20 at 0.05, 62 at 0.02: it runs off as time gets smooth. Bending is then 4.05 against 1.30 at 1/4. The ratio stays near 3 or over at every tick tried: no match at any tick, not one at a shorter tick. The note's counting is the one that goes over into its own smooth-time row; that is a reason for it, but it is not stated.

## 1/137, cuts
- Sliding at 1/4..8 times 1/137: 7.6, 5.1, 3.36, 2.33, 1.58, 0.93; bending 1.89, 1.78, 1.63, 1.46, 1.26, 1.03; ratio 0.25, 0.35, 0.49, 0.63, 0.79, 1.11.
- With every other wall corrected one by one the sliding number is 3.355 to 3.368 for all cuts 0.05 to 0.4: a plateau, 4 per cent over the note's way at cut 0.2 on the same foams (3.22). So 3.34 -> about 3.5. The note prints its cuts in section 3.

## Swaps
- Five swaps on a foam of 64: whole-lines noise passes smoothly (1031.8513 -> 1031.8515 at 1e-7; the step shrinks with the distance), contacts change by one. Sliding jumps by 0.02 to 1.0 per cent (not at most 0.2). A price per contact is paid when a wall opens and given back when one closes.

## Friction
- 16 pi G eta/c^2 = 9.2e25 per second for eta = hbar/s^3: right. But eta is put in by hand; the note follows the lowest state, which has no such friction, and says in the ledger's last row and in section 11 that new places are not worked.

## Slanted waves, equal ticks
- Own code: 0.84 and 0.91 with rings averaged to the site (as the checker), but 1.155 and 1.08 with the two rings that share a link averaged at the link. So "no cure" holds; size and even sign hang on the rule for slanted stretches.

## Hold time
- N/2 is the inertia 1/(2t) of a coherent hop with t = 1/N. By head, and marked so in the note ("by head", "some N/2 or more").

## Sources
- gr-qc/0403053 (abstract): percent level unless finely tuned. 1710.05834 (abstract): -3e-15 to +7e-16. 1007.1246: abstract only; it does not itself state unequal coefficients for the two terms.
