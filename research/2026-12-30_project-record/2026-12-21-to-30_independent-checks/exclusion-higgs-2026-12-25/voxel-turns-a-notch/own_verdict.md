# Own verdicts, written from the test note alone (before opening saved scripts, saved outputs, result note, or sections 9CG and later)

Own code: WORK/own/*.py. Standard translation: site = hard-core boson b tensor a spin-1/2 seat; hop along port c is
b_A^dag N_A(c) (N_B(c) b_B^dag)^dag. With q_c = N(c) four orthonormal unit quaternions, G_c = b^dag q_c + b q_c^dag are four anticommuting
Dirac matrices; H = -(t/2) sum_c (G_c G_c + i G_c g5 . i G_c g5) = Ryu's H = -J sum s^m s^m (tx tx + tz tz). Six Majoranas per site, one
constraint -> free fermions, hop -t u_AB, static u_AB = +-1, fermion parity = eta_block x product of ALL contact signs.
Each gauge-inequivalent sign pattern with the right product occurs exactly once per charge number: 2^N of 2^(N+1).

- Q453 HOLDS (could not fail). 24 orders, both hands, open/shut start: -1 for j=1/2,3/2,5/2; +1 for 0,1,2; 60/90/180 deg give a matrix that is no multiple of one.
- Q454 HOLDS, and general: swap = (q2*q3)(q1*q2)(q3*q1) = -1 iff the three quaternions are mutually orthogonal (own proof: with q1=1 it reads ab=-ba,
  only possible for a0=b0=0, a.b=0). R^4 has room for 4, so any port geometry, any angles. 2 of 81 choices for the tetrahedron. Limits: one seat, plain turning
  only. A seat with more states than turning reaches (4x4 Dirac matrices, or two seats) can serve 5 or 6. Skewed 4-port and 3-port shapes work too with other angles.
- Q455 HOLDS to 1e-13 on all blocks of 4 and 6 (all sublattices of index 2 and 3), so could hardly fail. BUT POWER: every block of 4 and two of the three
  blocks of 6 are plain RINGS with doubled/tripled contacts. There hard-core bosons with the same static signs, gathered over half the patterns, give EXACTLY
  the same levels. Only the block of 6 with contact multiplicities (1x6, 2x3) can tell exclusion from plain. Must check which one the script used.
  Own half unit on the charge: with at most one charge per voxel holds, but on a block of 4 again blind to statistics (plain gives the same). With two charges
  allowed on a voxel it needs TWO more local rules: the open/shut rule AND an on-site minus between the up and the down charge of one voxel (without it: levels
  off by >1 t at n=2..6). If the script uses that on-site minus it has to be said. Ring with branch and light's lines: holds, x16, and there plain is off by 0.2-0.4 t.
- Q456 HOLDS: -3.64575,-5.65685,-8 ; -4,-6.9282,-9.38083 ; whole unit: -4,-6.9282,-8.7446,-9.38083.
- Q457 first part: smallest string on the endless net costs 0.1973 t (exact scattering formula) - just UNDER the 0.2 of the line; on finite nets 0.18-0.23 by closing.
  Straight string (along a zigzag row) 0.063 t per contact length: in. 100 random patterns on 1024: -0.874..-0.870 per voxel against -0.8995: in.
  half a turn through every six-ring: -0.849: in. AT OTHER FILLINGS IT IS WRONG: at one charge per four voxels pi through every ring is LOWER
  (-0.680 vs -0.627 t per voxel) and the smallest string costs -0.107 t (fixed mu -2). So "at rest by themselves" is a half-filling statement only.
  The minus for a swap is an operator identity and survives any flux and any filling.
  9CD medium: 7 patterns all higher (+0.029..0.069 per grain at +1/2; +0.067..0.137 at -1/2); smallest string 0.124 and 0.297 hbar v/a: HOLDS, could have failed.
- Q458 HOLDS as a number: 60: 0.264; 90: 0.612; 100: 0.874; 140: 0.914; 150: 0.741; crossing 85 and 165. As evidence it is weak: overlap on 8 voxels shrinks
  with size. Better own argument: on the endless net the exact-notch state beats the best product state of one shared wave from ~74 deg upward (-0.839 vs -0.667 at 90).
- Q459 FAILS both ways with J sigma.sigma: share 0.42 at J=-0.1 (needs >0.5), 0.70 at +0.1; 0.46 at +0.4 and 0.23 at -0.4 (needs <0.1).
- Q460 HOLDS as fixed: still voxel +0.526, whole unit +0.526, one turnstile among still +0.924. But: a second still voxel touching the first LOWERS the energy by
  0.363, and a block of all still voxels lies 1.38 t lower than all turnstiles. So the right kind is cheapest only for the first newcomer. A left-handed turnstile
  is no stranger (exact fermions, other parity).
- Q461: top band speed 2.309 t b/hbar; with 0.02-0.2 t per contact length 9e-18 - 9e-17 (0.063: 2.9e-17): the "1e-17 to 1e-15" holds for my string value. 1e-30 m: 7e-12
  (met), 1e-31 m: 7e-10 (broken). The source quoted for 1e-10 (Kume, Hindmarsh) is a paper that WEAKENS that bound, up to near the CMB 1e-7 in some cases. With 1e-7 the
  bound sits near 1e-32 m.
"No rule about order is put in": fair for operators on different voxels (they commute as a tensor product). What makes the minus is the seat's half unit plus the
tetrahedron's angle; the right-for-in left-for-out part is forced by the reverse hop being the reverse, not a hidden string, as long as a voxel holds at most one charge.
