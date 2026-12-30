# WORK, blind reader "print" (published papers), question 157n, parts 1-6 and fairness

## 0. My guess, before any sum or search. Time: Sun Dec 27 11:19:50 UTC 2026
(I have read only the three sheets.)
- Part 1: Levin & Wen 2003 hopping algebra: t1 t2 t3 = e^(i theta) t3 t2 t1 for three seams at one corner, theta = pi for fermions. Guess: the clicks obey it with a minus, exactly, for ends of the SAME spin. With both spins free the two orders end with the two spins at swapped places, so as it stands the rule is not an operator identity for the sum over spins; it holds up to a swap of the spin labels. Guess that the paper assumes no spin and one end at a place.
- Part 2: Kauffman bracket at A = +-1 / Penrose's binor calculus: ring -2, curl -1, crossing = sum of the two smoothings (up to sign), over = under, so knotted ring = flat ring apart from the curl signs. Three-dimensional lines on the net: Levin-Wen 2005, section on three dimensions (over = under, only +-1 for exchange).
- Part 3: aba = bab holds iff cos(angle between axes) = (cos^2 h - 1/2)/sin^2 h, h = half the turn. 120 deg -> -1/3 exactly the tetrahedral angle. Known list: turn = 180 - 360/(k+2) deg: k=2: 90, k=3: 108 (golden, dense), k=4: 120 (finite). Finite for k = 1, 2, 4 (and k=8 with three strands); all else dense (Freedman-Larsen-Wang 2002, Jones 1987). Mixed forward/back does not braid.
- Part 4: aba = bab is the group of the trefoil; (aba)^2 = (ab)^3. Two oscillators 2:3 on a 3-sphere of constant energy: orbit is a trefoil. Lock: Adler 1946 / Arnold tongues. Trefoil complement = SL(2,R)/SL(2,Z). Nothing at the corner itself fixes a 2:3 between two clocks.
- Part 5: Poenaru & Toulouse 1977: lines cross freely iff their group elements commute; else a line of the commutator joins them.
- Part 6: Levin & Wen "quantum ether" rotor model 2005/06; spin put in? guess: fermions spinless on the net, Dirac from pi flux; missing: handed (chiral) fermions, gravity. Net of the sheets lacks light (two-valued seams), has spin besides (put in by hand).
- Fairness: Part 1 exact match for like ends; part 3 an exact algebraic match at one corner but only a likeness to anyons; trefoil only as a group, no evidence for an electron as a trefoil.

## 1. Log
- Sun Dec 27 11:20:47 UTC 2026: shell download from arxiv.org refused by the network settings (403, 5 tries in one loop). Not retried; papers read only through the page-reading tool.
- Sun Dec 27 11:26:24 UTC 2026: scripts corner.py, spins.py, spins2.py, lines.py run (outputs *.out). All one program at a time, one thread.
- Slip: in spins.py my first test of "same as plain electrons" gave only 68 non-zero closed words out of 4000; done again with random walks (spins2.py), 400 words, 0 off.
- Slip: page-reading tool cuts long pages at 100,000 characters and quotes at 125 characters; several asked-for passages not seen (quaternion braid theorem, crossing wording in the string-net paper, R-matrix at level 4).

## 2. Hand work
Part 1. Click quaternions U_a = 1/2 - i (sqrt3/2) n_a.sigma. As four-vectors: U_a.U_b = 1/4 + 3/4 (-1/3) = 0. For unit quaternions a b^-1 c + c b^-1 a = 2[(a.b)c + (b.c)a - (a.c)b] = 0 when all three dot products vanish. So U1 U2^-1 U3 = - U3 U2^-1 U1 exactly, whatever the state of the half unit. With "even/odd number of ends" as a second two-valued label G_a = [[0,U_a^+],[U_a,0]]: G_a G_b + G_b G_a = 2 delta_ab. The clicks ARE four anticommuting switches. General half turn h: dot = cos^2 h - sin^2 h/3 = 0 only at h = 60 (or 120) deg.
 Both spins free: electron from 1 and from 3 trade over 0 and 2. The two orders end with the spins at swapped places: T1 T2+ T3 = - Swap . T3 T2+ T1. For alike spins Swap = 1. For the sum over spins the bare equation is false.
 Whole rule = electrons with spin: step = c+_i (i eta_ia eta_ja) c_j; the seam factor commutes with all steps and squares to 1, so ring signs stand still.
Part 2. ends/seams part: G1G2.G3G4 = -(G1G3.G2G4) = +(G1G4.G2G3). Half units: P = 1 + E with E = cup.cap, E^2 = -2E. Curl = close one strand of P: -2 + 1 = -1. General: curl x sign of ring = exchange sign.
Part 3. a = p + s n, b = p + s m: aba - bab = (2Re(ab)-1)(a-b), Re(ab) = p^2 - s^2 n.m. So n.m = (p^2 - 1/2)/s^2.

## 3. Results (Sun Dec 27 11:28:22 UTC 2026)
Computed (corner.out, spins.out, spins2.out, lines.out, clocks.out) and by hand:
1. Clicks = four anticommuting switches (exact). Trade at one corner -1 for alike ends; with spins free: -1 AND the spins swapped; bare equation of the paper false for the sum over spins (|L+R| = 1).
   Any closed word of steps = the same word for plain electrons with spin, up to one sign for the word (400 of 400).
2. Half-unit line: ring -2, plain swap = )( + cup-cap, curl -1, trefoil +2 = (-1)^3 (-2). With minus swap: curl +1, trefoil -2. Curls taken off, knotted = unknotted.
   Two-valued part: crossing -1 between ways of joining, curl -1.
3. aba=bab at 120 deg iff ports at cos = -1/3; all six pairs, both forward or both back; one forward one back: not (error 1.0). U1..U4 make 24 elements; steps in-and-out Ua Ub^-1 make only 8.
   IMPORTANT: a crossing always changes the number of ends by one, so clicks at a corner strictly alternate forward, back. Two forward clicks in a row never happen. The braid rule holds for the matrices, not for any run of the moves. For alternating clicks: a b^-1 a = -b, b a^-1 b = -a.
   List: k=1:60 deg, 2:90 (48 el.), 3:108 (never closes), 4:120 (24), 8:144 (120 el. for three strands), others grow without end up to my cap of 3000 (a cap is no proof; proof is FLW).
   Tetrahedral ports with 90 or 108 deg: no braid rule (error 0.27, 0.12). Golden needs cos = -0.23607 = -1/phi^3, 103.65 deg.
4. (ab)^3 = (aba)^2 = -1: group of the trefoil. Two clocks 2:3 on the 3-sphere: knot determinant 3, 4 crossings in one view.
   A half unit alone under a steady turn: phases +w/2, -w/2, ratio -1:1, plain circle. 2:3 needs a second clock. (5:1 between common phase and turn would do it; nothing at a corner sets it.)
   Lock: psi = 3 phi1 - 2 phi2, held if mismatch < pull; drift sqrt(D^2-1) outside, seen at D=1.05 and 2.
5. Lines a-b and c-d through one corner: share one port -> commutator -1 (12 of 15 pairs); no port shared -> loose (3 of 15).
   Lines that carry the clicks: third turns about different seams leave a half turn; two half turns about different axes leave a full turn; anything passes 0 and 360, or one about the same axis.
6. see papers.
## 4. Papers: seen through the page-reading tool (a helper model reads the page and gives short quotes; I did not see the pages myself)
 cond-mat/0302460 (eq. 2,3,4; "n hard-core particles"; cubic model gamma^ab = i lambda^a lambda^b), cond-mat/0404617 (eq. 18,32,33; "only solutions ... gauge theories and twisted gauge theories"), hep-th/0507118, cond-mat/0407140, math/0103200 (Theorem 0.1, sec. 4), 0707.1889, 2312.16747, 1603.07827 (quaternion theorem), Kauffman spinnet.pdf, 1504.02098, 0805.4222, cond-mat/9204009, 2410.19293, 1906.07958, 0811.1380, 0811.2036, Adler via eprints.whiterose 93697.
 Abstract only: Poenaru & Toulouse 1977; Casasayas et al 1998.
 From memory only: Jones 1987, Mermin 1979, Penrose 1971, Milnor 1971, Adler 1946 itself, Lickorish-Millett 1986.
## 5. My guess against the result
 Right: parts 1,2,3 (formula and list),4,5. Not foreseen: strict alternation (braid rule never acted out); four anticommuting switches exactly; massless electrons, four kinds, in the rotor net.
