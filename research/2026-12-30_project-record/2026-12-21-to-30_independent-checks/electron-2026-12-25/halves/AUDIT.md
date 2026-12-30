# Check of "halves" (lines Q800 to Q815)

Order kept: test note, own work and own_verdict.md first, then the saved scripts, then the result note, then the page.

## What I ran
Own code (folder own/): net4.py (diamond net, two voxels a cell, 16 amplitudes), a805, a806, a811, b811, c811, a812, d812, a809, b809, a810, b810, aline, a804, a808, d807, a813, a814, b814, e_savedlib.
Saved scripts (copies in rerun/halves): ha_line, ha_ports, ha_hand (126 s), ha_six, ha_speeds, ha_quat, ha_weak, ha_more strip, ha_more four. All nine saved json files come back the same (to 1e-6 of each number). ha_picture and ha_mknote were read, not run.

## What holds, by my own work
- Four-port matched net: 4 weightless waves at the electron's level, 2 of each hand, speed 1/3 in 500 directions, for 5 values of delta_3. Every contact carries a half with its own hand (1.000).
- First-order form: projected on the four waves, the first-order matrix is X(sigma.k)/3 (error of order k only) and the miss is Z mu. X sigma_a and Z anticommute and square to one. That is Dirac's equation, with the same speed in every direction. It is a long-wave statement: at kd = 1 the speed varies by up to 6 % with direction; at the electron kd is about 1e-15.
- Smallest hand flip 1/3, 1/2, 0, 0 (free minimum over all lossless answers that respect the turns; three, four, six and eight ports). With mirrors asked for too, four ports still give 1/2.
- Six ports, hand kept, plus and minus alike: two levels at the electron's level all along (pi, pi, q), four at the corner. Other choices: whole surfaces. The by-head theorem is right: U = (diagonal phases) x (fixed matrix), and the winding density Tr (U^-1 dU)^3 is nought at every wave number because the diagonal parts commute.
- Nothing nearer than 0.068 to 0.0996 beyond kd 0.3.
- Speeds 1/3 and 1/2, exact at first order on 6, 8, 12 ports; also light-like waves on FOUR ports at 1/2 (0.49994 to 0.50006), which the saved scripts did not work.
- Push on the hands: 0.116 to 0.124 hbar/tau a voxel, own sum over the levels f + 2 pi m, checked against the integral over imaginary frequency. Six ports: a pure shift of k, exactly free.
- Line: all exact. Random signs 0.0022 at most, 0.0003 in the middle.
- Plain wave: two ports each only along the cube axes. Proof: "no port both ways" asks k.n_j = phi +- w for each j; with sum n_j = 0 and cos w = |gamma| only two plus and two minus is left.
- Arithmetic of Q802 and Q815 and of the lengths in section 3.4 and 3.7: right.

## Faults
**H1 (medium) "Two ports each, 79 per cent" is a cube-axis figure said as if it were general.** Share at port j = (1 - n_j.k)/4, nothing else: the overlap of a spin along the travel with a spin along the contact, cos^2(54.7 deg / 2) = 0.789. No property of the voxel enters. Along a contact it comes in by THREE ports at 1/3 each; the other way round by one at 1/2 and three at 1/6. Two ports lie behind in only 65 per cent of directions, and give 70 to 79 per cent there. Best pair over all directions: 67 to 79, mean 74. Section 2 of the result names the axis (it repeats the frozen line) and the three thirds. Title, section 1, section 3.3 and the page do not. True for all directions: "mostly by two or three ports, 67 to 79 per cent by the best pair".

**H2 (medium) "The rest rate is second order in the mismatch" (Q807, called "holds", and section 3.5) is not so.** The same note says in 3.4 "goes by the square root of the mismatch". Both cannot be. Worked: for the coil the rest rate goes as the square root of its susceptance, and counted by the phase miss at its own frequency it is exactly mu/tau (ratio 1.000000). A plain wave with a constant miss (common -mu, the rest pi+mu) has rest levels +mu and -mu, first order, and half distance sqrt(mu^2 + (kd)^2/3) to 2.5e-5. So first order in the miss is NOT what sets the two-part wave apart. The hand, the pairs and the equal numbers are. Count: Q807 holds but for its last clause.

**H3 (medium) "The weak force takes hold of the left half only", "the right half carries none".** True of the kind that turns electron into neutrino (W). The neutral kind (Z) takes hold of both halves with nearly like strength: -0.27 left, +0.23 right. The page has the right words in "What is measured" ("the kind that turns an electron into a neutrino"). The argument that a plain link of the halves is forbidden survives, since the two halves carry different weak charges.

**H4 (medium) "One electron and no more", "no twins" is true at the electron's own level only, and the note does not say so.** The net has two kinds of voxel and one hop time, so every level has a double at + pi/tau. There is a second set of four weightless waves there with the same speed, hands and shares, and with a miss the same weight. The saved script uses this doubling ("levels come in pairs (x, x + pi)"), the note does not name it. Besides, at the three zone-face points X all sixteen levels are four-fold with straight slopes (0.20 to 0.43): 12 more weightless crossings in one period, which a miss does not open (checked at mu 0.01 and 0.05). At such frequencies (some 1e15 times the electron's) this harms nothing at low energy, but it must be said.

**H5 (low) One per cent in Q806 depends on delta_3.** Tried at 0.25, 0.5, 0.75 pi only: 0.73 % at most. With the saved library at 0.1 and 0.9 pi: 1.7 %; at 0.05 pi: 3.6 %. Q805 and Q811 use 0.1 to 0.9 pi. Cause: a k^2 term that links the hands, of size about k^2/sin(delta_3). First order itself is untouched.

**H6 (low) The turning rate.** mc^2/hbar = 7.763e20 is the rate of the link. A wave begun in one hand swings over and back at twice that, 1.55e21. In an electron at rest nothing changes in time: the two parts are equal and steady. "Keeps turning" is a picture of the link, not something that goes on. Fair as a picture, and true of every particle of this kind, not only the electron.

**H7 (low) Q814 rests on a rule of summing the note does not name.** With the levels f + 2 pi m of a delay-line net I get the same 0.12. If only the lower half of one period is filled, the cost is exactly nought, because of the double in H4. The chosen rule is the natural one. It should be named. Reach also rests on 0.326 put in.

**H8 (low) Q815, pion.** The turning alone gives 1.283e-4 against 1.2327e-4: 4.1 % off, not one per cent. One per cent is met only with light's part (1.2352e-4, 0.2 %). The note shows both figures but says "holds".

**H9 (low) Q808** is worked only for tanks tuned to where a contact is a whole number of turns. With the contact 0.3 rad off that, the formula misses by up to 3.2 %. The script's tank is a phase 2 atan((w-w0)T/2), not a coil and capacitor.

**H10 (low) Section 1 "Quaternions are needed"** against section 3.5, "the one other way on this branch is a plain number at each voxel with half a turn through every ring".

Score: with H2 the last clause of Q807 fails too, and the last part of Q810 has no figure. "Fifteen of sixteen" is one clause too good.

## Q802 as physics
Sound for what it says. A rule in which the two halves turn each other by meeting would make the weight go by the density. C5+ (0.9e-11 m) and HD+ (1e-10 m) give the same weight within the errors (4e-11). Limits: "1/N" in the script is put in (th = g/N), not found; the masses rest on bound-state theory; linear quantum mechanics excludes such self-meeting from the start; and it says nothing against a filled vacuum that supplies the partner, which the note itself says.

## Page, sentences that rest on this step
- "two weightless waves ... the vacuum keeps turning each into the other. How fast ... is the weight": fair, see H6.
- "With the same spin they run opposite ways ...": right.
- Grating filter, stop band, electron at rest at its edge: right (coupled-mode theory; w^2 = m^2 + k^2).
- "Weak force: the kind that turns an electron into a neutrino grips the left half only": right.
- "Two ports each ... 79 per cent": needs "along a cube axis" (H1).
- "Interference makes the pattern. The turning makes the weight": right (identity).
- "A mismatch of voxel and gap is not the weight by itself. It leaves the tag on": right as standard reasoning (a plain link of the halves is forbidden); not worked on the net.
- "Grant's coat ... could do the turning, if ...": by head; it is the Higgs mechanism in other words. Nothing here shows a coat can do it.
- 245 times: sqrt(3.0e-4/5e-9) = 245, right.
- "That light and the electron share one top speed" put in by hand: right, and Q812 shows why it must be.

## Verified directly / inferred / not checked
Directly: all of Q800 to Q814 as above, arithmetic of Q802 and Q815. Only by the saved script: the strips' twists (48 of 48; the sign side, 24 of 48 minus, is mine; the tie is the standard belt theorem). Inferred: reach of 9 contacts (coupling put in). Not checked: outside sources (another checker), the by-head links to the shaking, the coat's 1.3e13 electrons, superconductor picture, twelve ports in the free minimum.
