# Challenge of the check of the row of waves (result note, 9UC)

Everything of mine is in /home/user/audit14/run/challenge-row/own, reruns of copied scripts in /home/user/audit14/run/challenge-row/rerun. Nothing else was written. No published figure was needed.

## What I ran
- a_row: bare row with 50 digits, noughts, floors, dB budgets. b_joint, j_small: 14 + 14 places with a joint of 174 GeV, partner waves in or out.
- c_shift sign: the saved 24 draws again, sign kept. c_shift size: shift on boxes of 27 to 343 bubbles (512 was stopped by me).
- d_big: one bubble of 10 times the room in boxes of 125 to 512 corners, noise on, 11 boxes a tie. e_direct, e_direct2: plain sparse eigensolver on the whole row, nothing folded (residuals under 1e-10). e_long is my folded solver; its results for 56 and 112 places are spoiled by rounding and are not used, 14 and 28 agree with e_direct.
- f_loop: second-order shift on the cubic net, still, moving, charge on charge. g_load: static load of the row on light's line at three wave numbers.
- h_hole: chance of large bubbles. i_uneven: least distance 0.8, 0.5, 0.3 and one long cell.

## Main results
1. dB budget. 0.511 MeV is 319.6 dB under one beat, 174 GeV is 209.0, the difference 110.64. "174", "GeV" and "coat" do not occur in the result note, the test note or 9UC. 9DP's own note says it: "317 dB under one hop, of which 206 are the coat's own smallness: the barrier explains the last 110.6 dB, not the rest". 125 / 138.9 dB under a beat are 2.8e15 / 5.5e14 eV.
   Reading that would save the note: the row's attenuation is a ratio, the joint supplies the rest. It saves the kind of design, not the figures. With the joint in, partners taken out, 14 + 14 places give 0 at rest, 109.6 dB (0.58 MeV) at shift 0.0427, 102.7 at the worst up to 0.13. So there is no surplus of 14 to 28 dB. With partners left in: 60.0 dB, 4.86e18 eV.
2. Swing. Noughts at 0.0438 (28) and 0.0845 (14). Floors 59.0 and 112.7 dB up to 0.8. The note tells of the turning phase (sections 5, 8) and of draws 40 dB apart (section 10), not that the leak passes nought. With the joint in, 1 % on the shift gives 1.6 %, 1 % on the step ratio 11 %. So no fine trim, but the shift enters the weight by order one. The 20 % for 1 % is a property of the even 28 without a joint.
   The checker's formula is the corner element, right for small shifts; at 0.8 it is 15 dB off the row's level (which stays at 59.0).
3. Sign. 4 of 24 and 23 of 24 draws turned over. Signed mean 138.5 and 123.8 dB, so the printed 138.9 and 125.0 hardly move. Spread of the shift 0.0054, 0.0030, 0.0023, 0.0018, 0.0014 for 27 to 343 bubbles, as one over the root: an electron has one shift. No shift up to 0.2 can give over 0.2 dB less than still, so "good side" could not fail.
4. Uneven nets. Area over gap: least distance 0.5 and 0.3 start at 1.67 and 1.58 on my ten nets each (checker 1.38, 1.45), all over 0.89. So it does not rest on the 0.8. Clearing all corners along +-2.5 spacings round one cell: 1.47 at the least. The cubic net with long cells is a net in order (1.41 and 2.46 by formula, confirmed) and speaks for the note's title.
   The note names the big bubble in section 5 and in 9UC, and the least distance in Words.
5. Big bubbles. In the note's own throw there were 13.55 throws per unit of room. A ball of radius 2.1 round a corner stays free of others only if no throw falls deeper than 0.8 inside it and off the corner itself: chance at most e^-96 (3e-42), and by extrapolation of the counted small balls about e^-270 (inferred). So that rule itself, not the search, keeps them out, by the extrapolation even at 1e48 (the bound alone would allow 3e6). Without a least distance: 1.5e-13 per voxel at 7.65 times.
   Leak through one: 0.001 to 0.033 beat over the number of voxels it is shared by. At the search's bound of 3.9e-6 that is 138 dB under a beat or better. 110.6 dB needs a share of 9e-5, 90 times the note's mark of one in a million. So 4e42 under one electron is right and harmless for this.
   The checker's evidence (one such bubble in 80 cells) is 3,000 times as crowded as that bound.
6. Second wave. Trial's own row, area over gap, 28 places: 7.4 to 7.9 times the room 0.067 to 0.115 beat, spread along the row; 13 times 0.004 to 0.047; 15 to 16 times 0.0008 to 0.0065 beat, half of it on the one bubble and over 0.8 at the row's ends, not falling from 28 to 42 places. So it is there, but at 15 times, not 8, and it weighs 4e18 eV or more. The checker's 0.08 to 0.8 beat come from another row's formula (one reach, no two steps).
7. Missing noise. I get the same numbers: shifts 0.0251 still, 0.0212 moving, 0.0282 with charge on charge; leak 0.55, 0.69, 0.48. Load 0.0415 per place at long waves, 0.0311 at the shortest: 9.3 and 7.0 of 10.9. So light's line at a voxel is some 21 % softer and its noise some 27 % stronger than 1/137 says (static estimate). The shift stays far under 0.8.
8. Harsher: in shift yes (19 %), in dB at 1/137 no.
9. Rule for the verdict: section 4 says "neither yes nor no" by the letter, 9UC does not.

## Not checked
The push (Q1438 to Q1440), whether partner waves can be hidden, the load on uneven nets and in motion, bubbles of large room with other shapes of surroundings than one cleared ball.
