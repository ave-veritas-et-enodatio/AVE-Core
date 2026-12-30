# Audit: is an electron held at a wall in space the same thing as one half of an electron?

Order kept: test note, own work, own_verdict.md, then scripts and outputs, result note, living document. Nothing outside this folder was touched. Rerunning the saved scripts as they stand is another helper's job; here only copies with CHANGED settings were run (rerun/probe.py).

## Short answer
No, it is not the same thing, for any tie. The verdict of the note stands for our electron. The reason it gives is one case, not the general one.

**The general rule.** For a light electron, speed across a wall = hand x spin across x charge sign (+1 electron, -1 missing electron). A held wave has no mean speed across. So the product must average to nought, and something is always half and half. Which one depends on the tie:

| Tie that changes sign at the wall | Closes the gap in all directions | Holds a wave | Hand | Charge |
|---|---|---|---|---|
| mass, scalar or pseudoscalar (left with right; the Higgs coat) | yes | yes | half/half | whole |
| tensor along the wall's normal | no | yes | half/half | whole |
| **pairs (electron with its own missing electron; the junction itself)** | yes | yes | **whole, +1 or -1** | **nought** |
| field-like ties in the wall's plane (vector, axial) | no | yes, for slow motion along one axis | whole | whole; spin across is nought |
| the other 8 of 16 | - | no | - | - |

Checked on own net (out_ties.txt) and on 20 random walls (out_final.txt): pairs give hand 1 and charge 0 to ten digits, the mass tie gives hand 0 and charge 1.
In an ordinary contact (own net, out_hand_contact.txt) the hand of the trapped electron is t cos(phi/2)/E: 0.9986 to 1.0000 at T = 1 for turns of 0.3 to 0.9 of a half turn, and its charge is nought at every turn.

**Why no wall can hold one of our halves, whatever the tie.** One half of a light electron has to run in all three directions. For every tie that holds a wave, the motion across the wall throws the wave out of the trap (alpha_z anticommutes with i alpha_z M). Along an extra direction all three motions leave the trap alone, and their product fixes the hand. That is the sound form of "it has to be held along something that is not a direction in space".

**Right dictionary.** Electron and missing electron in the junction correspond to left and right in the vacuum. Each coat makes half/half just what it joins. The note never says this.

## Lines
- **Q2244 holds.** Own net: off by 0.006 Delta at most; two one-electron states. Charge nought at every turn, not only at a half. Textbook; only the net's coarseness could have failed.
- **Q2245 holds as run, but the first part rests on the chosen coat.** Saved code, coat doubled from 0.005 to 0.01 hops: 0.0343 Delta at 70 degrees, over the limit of 0.02. At 0.02 hops 0.0681. The law is Delta over speed-across squared. Fine for aluminium, not for a coat that is strong beside the electrons' own energy. The second and third parts are exact textbook results.
- **Q2246 arithmetic right, wording too wide.** Only the scalar mass tie was tried (`hands` uses TIE alone). It is algebra and could not have failed. For the junction's own tie the line is false.
- **Q2247 holds,** to 1e-15 by own transfer table. Across the walls only: E^2 = along^2 + (x/sinh x)^2 across^2; along the walls full speed. The hand of the running wave is x/sinh x in every direction. The note found and corrected its own wrong clause on this (section 8), and the correction is right. Could not have failed.
  - Walls in all three directions (checkerboard, own net): speed 1 - 0.0134 x^2, alike in all directions, no weight; hand falls three times as fast (0.962 at x = 1, speed 0.987). So "hand and speed are one number" is for walls in one direction.
  - Width: 3.7e-20 gives over 2.1 billion walls (one direction), 0.56 billion (checkerboard). 174.1 GeV at 3.5e-29 m gives 32 billion, a slowing of 1.6e-22: allowed.
- **Q2248 holds** for walls that send back in step: r Delta coth x; 110.65 and 320.85 dB. With no coat and no flips at all the need is the same r hbar c/d, so the 321 dB is not about flips. "In turn no weight" fails once r exceeds about 1/cosh x: x = 6, r = 0.01 gives 0.504 r Delta, by my net and by the note's own function. For thin voxels it holds.
- **Q2254 arithmetic right** (8.01e-19 m; 498 GeV would pass). As a reason it is weak, see F4.
- **Q2256 levels hold** (0.671, 0.870, nought at 2.13). The charge of one is a whole number by construction, and only for one line with one spin.

## Faults
- **F1, high.** "Held means nought for both ... whatever holds a half has to hold it along something that is not a direction in space" (result, In short), and in the living document "nothing can be both held there and purely left or right" (4A, row 273). False as a general law. The junction's own trapped electron is held at a place in space and has one hand; what it lacks is charge. The verdict on our electron survives by the general reason above.
- **F2, medium.** Q2256 "one whole charge near it" without its condition. On a flat wall in space the two spins cancel: 0.0000. In a coat of pairs the two directions of travel cancel: 0.0000. So a full twist of a long junction, the thing that was asked about, carries none.
- **F3, medium.** Q2245 "stand still, 0.003 to 0.017 up to 70 degrees" without saying that the coat was set to 0.005 hops.
- **F4, medium.** The size mark. The measured 2.8e-19 m is a form-factor radius of electrons that fly freely (F = 1 + Q^2 r^2/6). A wave 8e-19 m wide exists only at a lone wall, where nothing flies across anyway. At 3.5e-29 m the note's own table says that no wall holds the wave. And 174 GeV as the tie is an assumption: the electron's own tie to the coat is 0.511 MeV, which gives 2.7e-13 m.
- **F5, medium.** "Each wall may send back 9 parts in 10^17 and no more." Only the mean over the walls, with its sign, is limited. The same line shows that parts in turn give no weight.
- **F6, medium.** Living document 4A: the junction's electron "is the same thing as each half of ours, but only inside a port". The note itself says that it is half a hole. Same arithmetic, not the same thing.
- **F7, low.** "In turn no weight" lacks its condition r < 1/cosh x; the runs stopped at x = 4.
- **F8, low.** Speed law given without "across the walls", and "one number" without "walls in one direction".
- **F9, low.** Second way for Q2248: the electrons' level was shifted, the best of eleven shifts taken. Unshifted the net gives 0.027, 0.051, 0.084 and not 0.228, 0.139, 0.111. Good physics (a bump shifts the level), but the note does not say it. The third value is 1.6 per cent off, the line allows 1.
- **F10, low.** tj_spread's search skips the lowest level at width 20: saved 0.952 and 0.878, true 0.929 and 0.852. Not quoted in the note.

## Could it have failed?
Not: Q2246, Q2247, Q2254, the charge in Q2256, the second and third parts of Q2245. Only through the net or the setting: Q2244, first part of Q2245, Q2248. By guess of a number: the level ranges in Q2256. The note says openly that most lines are identities.

## Checked directly, inferred, not checked
Direct: everything with a number above, on own code. The 2.8e-19 m and its definition were read through a page-reading tool.
Inferred: the general reason (algebra, plus the table of 16 ties); that aluminium is far inside the still-standing limit.
Not checked: the source of 3.7e-20 (a 2026 paper names a 95 per cent photon cutoff of 3.05 PeV, which by my arithmetic would give 5.6e-20 and 1.7 billion walls); direction-dependent speed limits; Q2249 to Q2253, Q2255; the row's steps; most cited lab papers.
