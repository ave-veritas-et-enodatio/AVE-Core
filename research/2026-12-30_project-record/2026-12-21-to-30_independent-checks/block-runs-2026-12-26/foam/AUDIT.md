# Audit of "the same electron and light on voxels without a pattern" (Q2235 to Q2243)

Order kept: test note, own code and own verdict (own_verdict.md), saved scripts and outputs, result note, living document 9ZC and 9UB.
Nothing outside this folder was written. No cloud was stepped. The saved scripts were read, not rerun (they use foams of 60,000 bubbles, above my limit; another helper reruns them).

## The answer in short
The rule does carry an electron on random bubbles, and no direction stands out. That second part could hardly fail.
What it leaves for a real voxel is WRONG BY A FACTOR OF ABOUT 190 in the note. The note gives 4.0e-32 m, from the electron's pace alone. On this foam and with this rule the electron is also thrown off its way by the unevenness of the bubbles. To let a 2.3 PeV electron go straight for as long as it needs in the Crab nebula, the voxels must be under 2.1e-34 m (13 Planck lengths). Neat rows have no such limit. So giving up the pattern does cost something here, and it is not "the same as section 9UB".

## What I built and ran (folder own/)
- foam.py: own periodic foam (scipy Voronoi), own rule as operator and as matrix. 15.08 walls a voxel, room spread 14.5 per cent. Lossless to 2e-16; even wave turns by mu to 1e-15.
- t4.py: levels as eigenvalues, 4 throws of 125 bubbles. neat.py, same.py: four neat rows with the same rule.
- s0.py: long-wave unevenness of the walls' area, 6 throws of 17,576. tmat.py, pair.py: strength of a hit k -> k' from the one-tick matrix. fade.py: the note's own saved fading against my law.
- slide.py, berry.py, gfac.py: slide to the side and turning moment. dirac3.py: Dirac in the closed box. crab.py: Crab numbers. ledger.py: gap from the saved traces. swap.py: a foam that changes.

## Derived
1. Long-wave speed is exactly twice the room over the surface, the same in every direction, on ANY closed foam: the sum over walls of area x gap x direction x direction is the room times "one" (checked to 1e-12). Direction-freeness at long waves is an identity.
2. Rest rate and surface: a wave at rest weighs each voxel by its surface. A moving wave therefore feels every place where surface per room is higher or lower. For long waves nothing else is uneven (the two other parts I tested go to nought).
   Share thrown off per length = s0 k^4 d^3 / (2 pi), the same for a heavy and a weightless wave. s0 = strength of the long waves in surface per room = 0.0085 (+-0.001) for this kind of throw.
   Checked hit by hit: strength from the one-tick matrix over strength from the foam's own surface = 0.97 to 1.12 in 7 of 8 weightless cases (the eighth, the second weakest, 1.68), 0.74 to 1.09 at mu 0.125, over a range of 140 to 1.
   The note's own saved table "fade a tick" agrees with this law with nothing fitted: ratios 0.88 to 1.18 (foam), 0.94 to 1.43 (finer).
   The runs agree too: foreseen 0.20 to 0.23 per cent astray and 0.07 to 0.08 finer; found 0.16 to 0.19 and 0.06. Power of the voxel's size from the runs 2.8 (law 3).
3. Slowness: beta = 0.075 at a rest rate of nought (note 0.074), 0.087 finer, 0.090 coarse.
   Same room, waves far faster than rest: simple cubic 0.057, bcc with 14 walls 0.067, fcc 0.064, four contacts 0.036, foam 0.075.
   Same tick: 0.51, 0.47, 0.46, 0.44, foam 0.59. Same contacts to a length: 0.057, 0.052, 0.051, 0.049, foam 0.065.
   At the run's size (speed off Einstein's at 1.73 mc, single waves): four contacts -2.2 per cent on the mean, bcc -4.1, fcc -4.0, foam -4.2 to -4.6. So most of the step from 2 to 5 per cent comes from having 15 walls in place of four contacts, little from the lost pattern.
   Quarter turn the other way (+90): foam -1.5 to -2.3 per cent. In the fine limit both signs give the same beta. Off +-90 electron and antiparticle differ (at -95: 1.7 per cent in c), so no dial takes the slowness away.
4. Light's speed by hand: 1.03 x (rest rate per tick) above the rule's own; first power of the voxel, and in proportion to the particle's weight. Their grain.json shows it (1.0202 at 0.02, 1.0103 at 0.01).
   At 4.0e-32 m: 4e-20 for the electron (more than the 2.5e-20 the Crab allows, so it must be set by hand there too); a muon would outrun that light by 9e-18, a single particle of a proton's weight by 8e-17.
5. Slide: neat rows are as short as foam at the same tick (24 to 25 per cent at mu 0.125, 18.4 at 0.0875; the run 24 to 26 and 19). It goes with the first power (miss = 2.4 mu for small mu). Cause: the spin's coupling. The turning moment at rest is 0.72 of Dirac's (0.79 finer). It is not the place in the cell and not the disorder.
6. Crab (110 microgauss, 2.3 PeV, acceleration at 15 per cent of the limit, from the LHAASO papers' pages): cooling way 4.3e15 m, one round 4.4e15 m, way to gain the energy 4.6e15 m. All three ask d < 2.1e-34 m. One gyroradius (7.0e14 m): 3.9e-34 m.
   At 4.0e-32 m the electron is thrown off every 6e8 m, two light-seconds, some 7 million times in a round.
   Fair warning: a hit takes no energy. The shining itself needs a straight way of only 1.5e5 m (d < 6e-31 m). The limit is on the electron getting its energy and flying its round, which is the measure 9UB uses ("fly their round").

## Faults
F1 HIGH. Result note, section 1 (6th point) and section 5, and living 9ZC: "leave this rule voxels under about 4.0e-32 m on foam that stands still ... Section 9UB had found the same". The limit by fog was not worked for this rule. It is 2.1e-34 m. 9UB's thin fog (3.8e-29 m for bubbles) belongs to its tie, which weighs otherwise; it does not carry over. 9UB's cross-reference "giving up the pattern costs the electron nothing ... since, as a run: the same" is wrong for this rule.
F2 MEDIUM. "Foam is ... the worse one for the electron", and slowness told as what is left when the pattern goes. Compared only with four-contact rows. Neat rows of 14 walls lose 4.1, foam 4.4. And about half of it at this size goes with the sign of the quarter turn, which was picked for a cube axis of the first net; the result note does not even give the sign.
F3 MEDIUM. Light's speed set by hand is told as one number, calibrated once. It is a different number for each voxel size and each particle's weight and falls only with the first power. The note never says so, though its headline "it shrinks" (second power) is about the slowness.
F4 LOW. Q2236 is offered as a test with 0.5 per cent allowed. One throw should give 0.01 to 0.05 per cent; long-wave speed is alike by identity. It could not have failed. It is labelled as "the question of this run".
F5 LOW. The slide's shortfall is given without cause and without saying it falls with the first power, and the table sets 0.81 (neat, tick 0.1) beside 0.74 to 0.76 (foam, tick 0.127) as if foam were worse. At the same tick they are alike.
F6 LOW. 4.0e-32 (side of a cube) stands beside 3.3e-32 (length of a contact). As cube sides: 4.0 and 3.8.
F7 LOW. 5.7 per cent of the walls (5.4 finer) got more capacitor than area over gap, so that light's short steps stay stable. Neither note says so. Effect on the whole 0.035 per cent.

## Verified directly / inferred
Directly: rule, levels, beta, dial, isotropy, unevenness, hits, slide and moment on neat rows and the moment on foam, arithmetic of the runs from saved traces (nine verdicts as printed, gap, tie and motion).
Inferred: fog law carried from kd 0.3 to kd 5e-10 and less (rests on s0 staying level towards long waves; seen level from q 0.29 to 0.8, and expected for random throws); the Crab demand for a straight way; proton treated as one particle.
Ledger: the gap of 0.118 keV is the three-tick reading but for 0.015 keV (finer: 0.023 but for 0.006). Correct as told.
A foam that changes (warning only): the wave at rest is tied to the walls' areas. Middles moved by 0.02 of a spacing at one stroke throw 0.3 per cent of a resting electron off, by 0.05 1.7 per cent. A slow change was not worked.
Not checked: that each run was made once; the flash on neat rows; the purer cloud; light's own unevenness on foam.
