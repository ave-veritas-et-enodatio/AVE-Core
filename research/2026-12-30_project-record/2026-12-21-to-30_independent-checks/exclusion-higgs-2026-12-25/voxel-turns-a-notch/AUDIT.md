# Check of the step "a voxel that turns a notch" (Q453 to Q461, living document section 9CG)

Order kept: test note, own code and own_verdict.md, saved script and outputs, result note, section 9CG. Own code in own/, copies of the saved script in rerun/.
One correction to own_verdict.md: it was written before I saw which six-voxel block the script uses. It is the one that can tell exclusion from plain (see 3).

## 1. What it is in standard words, and is the map exact
Site = hard-core boson b times a spin one-half. G_c = b^dag q_c + b q_c^dag, with q_c the 120 degree rotation about port c, are four anticommuting Dirac matrices.
The hop is -(t/2) sum (G_c G_c + iG_c g5 iG_c g5), which is Ryu's H (his eq. 19, -J s^m s^m (tx tx + tz tz), read through a page summary). Six Majoranas and one constraint per site:
free fermions with static signs on the contacts. Fermion parity = (sign of the block) x product of all contact signs. For each number of charges exactly half of the
2^(N+1) sign patterns occur, each once. Checked to 5e-14 for every charge number on all closed blocks of 4 and 6.
- Operators on different voxels commute (tensor product). Nothing nonlocal is hidden. "Right in, left out" is forced by the hop back being the inverse, so with
  at most one charge on a voxel the odd/even wording hides no sign. The sign is the seat's own half unit, as the note says.
- The minus for a swap is an operator identity at one voxel. It holds with any flux and at any filling. What depends on filling is only which flux lies lowest.
- Four ports: swap = (q2*q3)(q1*q2)(q3*q1) = -1 exactly when the three unit quaternions are mutually at right angles (derived; checked on random triples). So four is the
  limit for any shape and any angles, for one seat and plain turning. A seat with more states moved by more than turning could serve 5 or 6.

## 2. Lines
Q453 holds, Q454 holds, Q455 holds, Q456 holds, Q457 fails in the first figure only (0.1973 t by own scattering sum), Q458 holds on the block used, Q459 fails, Q460 holds, Q461 holds.
All saved figures I recomputed with own code agree. Own figures: 9CD medium +0.029..0.069 (+1/2) and +0.067..0.137 (-1/2) per grain, smallest string 0.124 and 0.297;
random signs 1024 voxels -0.874..-0.870 against -0.8995 (endless net); six-rings all half-turned -0.849; straight string 0.063; share 0.264/0.612/0.874/0.914/0.741 at 60/90/100/140/150;
J: 0.42 at -0.1, 0.70 at 0.1, 0.23 at -0.4, 0.46 at 0.4; still voxel +0.526; one turnstile among still +0.924.

## 3. Faults
F1 (high) "The medium keeps its kind as it grows" / "either medium goes on growing as it began". True for the first newcomer only. Energy above all-turning with m
   turnless voxels side by side: block of 6: +0.64, -0.23, ...; block of 8: +0.53, +0.16, +0.41, +0.13, +0.24, -0.19, -0.46, -1.38; block of 10: +0.32, -0.15, +0.17, -0.23, -0.13, -0.46, ... -1.93.
   A second turnless voxel beside the first gains 0.36 to 0.87 t, and two together already lie lower than none on 6 and on 10 voxels. The 0.53 itself runs 0.64, 0.53, 0.32 with block size.
   For the section: a single newcomer that picks the lowest level does turn, and the section also says that the medium would rather not turn.
F2 (medium) "It is not the limit of one charge to a voxel that does the work" is wrong. Without the limit (saved many_4.json): 3 charges -7.58 against -4.00, 4 charges -11.31 against 0. Own: 6 voxels,
   6 charges -14.65 against 0; 8 voxels, 5 charges -10.30 against -6.83. Only the mildest case (8 voxels, 2 and 4 charges) is quoted. Two charges can enter by the same port. So "at most one on a voxel" is a
   needed input and is itself half of exclusion; the note lists it as put in, but also says no rule about exclusion is put in, and "Exclusion is no longer put in by hand". 9CG's first bullet leaves the limit out.
F3 (medium) Charges with a half unit of their own, two to a voxel (Q455, second part): the script puts a minus on the order in which up and down sit on one voxel (own_rate: down[1,3] = -1, "up down - down up") and forbids
   the other three pair states. That is an exclusion-and-order rule on the voxel. Without the minus levels are off by 1.1 to 1.9 t (two, three, four charges). Neither note says it (section 9CH and question 123 do later).
F4 (medium) "The notch needs no trimming ... 85 to 165 degrees". True of that one block. The other closed block of 8 gives about 88 to 158; at 10 voxels the share is 0.45 at 90 and 0.44 at 150, so there the fixed line itself
   would fail. Two of the six "exact" lowest states on the block of 8 have half a turn through EVERY six-ring, so the share cannot say that the endless rest state survives. An overlap shrinks with size and is no test
   of exclusion. In favour of the claim: on the endless net the exact-notch state has lower energy than the best one-shared-wave product state from about 74 degrees up (own estimate, two trial states only).
F5 (medium) The blocks of four are rings with doubled contacts. There plain charges (at most one per voxel) with the same signs have exactly the same levels as excluding ones, for every number. So the four-voxel half of Q455 with
   spinless charges, and the added checks made only there (mixed hands, 3/2 units, twelve seats), cannot show exclusion. The six-voxel block used, the ring with a branch and the own-half-unit block can. The claims themselves
   hold: I repeated mixed hands (all levels) and 3/2 units (lowest) on the six-voxel block; the twelve seats follow from group theory.
F6 (low) Other fillings: the note gives half turns lower "by 0.02 and 0.03" at two and three in ten. The worst place, one in four, was not looked at: 0.053 t a voxel, as much as rest wins by at half filling; the smallest string there
   gains about 0.1 t. 9CG does not mention filling at all.
F7 (low) The rule which half of the patterns counts (charges and half the voxels both odd or both even) is not general: on the other block of four (contacts 3,3,1,1) it is the other half.
F8 (low) The limit 1e-10 comes from a paper whose point is that it can weaken, in some cases to near 1e-7 from the microwave background. Then the shortest contact is about 1.2e-32 m, not 3.8e-31.

## 4. Only from the saved script
Saved medium_16/24 finer numbers, holding values between J = -0.1 and -0.05 and 0.3 and 0.35 (agree with my curve), "twelve ways to sit" energies, the claim that all 61 outputs were run twice.
## 5. By head, checked by hand
Phase shifter 60 degrees, window 42 to 83, tan(phi/2) = sqrt3 (r-l)/(2n+r+l) with 0.45 and 0.31, 2^n seats = 2^n patterns, 4/sqrt3 top speed: right.
## 6. Not checked
Larger nets for F1 and F4 beyond 10 voxels; a flux gap on the endless net away from 120 degrees; "new voxels one at a time" (an argument); neutrons and neutrinos having to turn voxels; the living document sections 9CH, 9CI, 9HE beyond where they
touch this step. Papers were seen as page summaries only.
