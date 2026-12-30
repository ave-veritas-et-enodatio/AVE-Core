# WORK, blind reader, folder run/trade (parts 1, 4, 5)
Read: only QUESTION.md and QUESTION-before.md.

## 0. Guess and hand work BEFORE any machine sum (Sun Dec 27 00:10:11 UTC 2026)

Turn: u_a = exp(-i phi n_a.sigma/2) = c - i s N_a, c=cos(phi/2), s=sin(phi/2), N_a=n_a.sigma. Entering an even corner by seam a: u_a.
Leaving an odd corner by seam b: u_b^-1. No sign for ends otherwise.

**P1.** Yes: 1->0->3, 2->0->1, 3->0->2, six steps, never two ends at one corner.
Corners 1,2,3 see u^-1 then u (or u then u^-1) = 1. Each seam is crossed once each way: footprint marks +i -i = 1, seam comes home.
Corner 0: W = u2^-1 u3 . u1^-1 u2 . u3^-1 u1 = Y^-1 X, X = u2 u3^-1 u1, Y = u1 u3^-1 u2.
(X+Y)/2 = c^3 + c s^2 (n2.n3+n1.n3-n1.n2) - i s [c^2 (N1+N2-N3) + s^2((n2.n3)N1+(n1.n3)N2-(n1.n2)N3)]
        = (c^2 - s^2/3)(c - i s (N1+N2-N3)) for n_i.n_j=-1/3
(X-Y)/2 = s^3 D + i c s^2 A.sigma, D=n1.(n2xn3), A=n1xn2+n2xn3+n3xn1 (any directions)
=> half trace of W = cos(omega) = 1 - 2 s^4 (s^2 D^2 + c^2 |A|^2); four alike: D^2=16/27, |A|^2=16/3
=> cos(omega) = 1 - 6 z^2 + 4 z^3, z = (4/3) sin^2(phi/2) = (2/3)(1 - cos phi).
W = exp(-i omega m.sigma): real part of what it counts is cos(omega) in EVERY state of the half unit.
Clean minus: z=1, phi = 120 (or 240 = 120 the other way), nowhere else. Zero at z=1/2: cos phi = 1/4, phi=75.52 deg; other roots z=(1+-sqrt3)/2 out of reach.
So real part negative for 75.52 < phi < 284.48. At 180: -5/27=-0.185. Near 120: omega = 180 - 2|dphi|. Near 0: omega=(2/sqrt3)phi^2.
Way round: phi -> -phi keeps cos(omega), turns the sign of the imaginary part.
Star: six arrangements of two ends form ONE ring of six, so levels are 2t cos((+-omega+360k)/6), lowest -2t cos(omega/6).

**Rings.** Lone electron round a ring of N: i^N prod P_i, P=u_b^-1 u_a, half trace 1-z. Trade: at the corner where the second one starts u_a u_b^-1 in place of u_b^-1 u_a.
Brought in and out by a third seam c: u_c^-1 u_a u_b^-1 u_c; beside the lone one this is u_a^-1 u_b u_c^-1 u_a u_b^-1 u_c = the same word W. So same formula for N=3,4,6,any; marks cancel.
On a BARE ring (no third seam) u_a u_b^-1 is only a turned copy of u_b^-1 u_a: same levels, nothing to be seen.

**P4 guess.** Clean angle: hands by lot make no difference at all, whole spectrum incl. multiplicity over all ring patterns the same (passes P_ab ~ gamma_a gamma_b, hand = gamma1gamma2gamma3gamma4=+-1).
Off it: cos(omega) of every trade the same, only phases differ; energy difference small, guess order d^4 for a mirror-even ring pattern, at most d^2.
Two states: clean relation = three anticommuting unitaries Q_a=u4^-1 u_a, so even number of states; in two states Q1Q2Q3 is a number that turns over in a mirror: impossible. Own mirror image needs four states (both hands).
With two states the only angles that are their own mirror image are 0 and 180 -> +1 and -5/27.

**P5 guess.** (a) 4 seams, 6 walls, 4 voxels: all even, so whole units; lit seams + ends even: whole. Four halves tied to nought leave two states, but turns by 120 there are all about one axis: trade +1. One quarter-bit (Majorana, sqrt2 states) per seam: 4 -> 4 states, parity fixed -> 2 = the half unit.
(b) phases 0, 90, 180, 270 (4 Phi = 360 k). Levels -3,1,1,1 / +-sqrt3 twice each / 3,-1,-1,-1. Twofold at 90, 270. Moving the three voxels round the seam on by one place = turn by 120 = clean minus by itself; mere push = turn about n_a by any angle.
(c) three pairings, quarter turns in both planes = unit quaternions i,j,k on four real amounts; clean minus, if all of the same hand; one pair only turned: no minus.

## 1. After part-1 sums (Sun Dec 27 00:13:21 UTC 2026) : p1_star.py/.out, p1_ring.py/.out, p1_ed.py/.out
All of part 1 as guessed to machine accuracy (star with 4 half units, 6 arrangements, seams dark/lit kept). Marks on/off, bystander at the middle, hands per corner, two alike allowed at one corner: cos(omega) the same.
Rings 3,4,6 with parking seam: L^-1 T has the same cos(omega); |T+L|=0 at 120. Bare ring: one and two ends have both ring signs in their half units, so nothing to see.
New by hand before part 4 runs: at the clean angle a unitary V (even corner), V' (odd corner) turns hand + into hand - at one corner at the price of the sign of ONE seam there: V' u+_a V^-1 = s_a u-_a, s1s2s3s4=-1. And two seam signs at one corner can be taken away by the half unit itself (Q8). So ring signs and hands together are only ONE sign for a whole closed foam: prod(hands)*prod(all seam signs). To be checked on five corners.

## 2. Parts 4 and 5 sums (Sun Dec 27 00:20:13 UTC 2026)
p4_alg: hand + -> hand - at one corner: unitary exists exactly for sign choices with an odd number of minus seams (8 of 16); own signs absorbed: even number (8 of 16). Off 120 none (180: hands are one and the same). Mirror on one hand needs a sign on one seam, also with time turned back; four states (both hands) carry the mirror with no sign.
p4_k5: five corners, n=1,2,3 alike ends: levels depend only on prod(hands)*prod(seam signs), all levels one by one = free fermions over 32 ring patterns. Marks off: the same statement, other levels.
p5: (a) four halves tied to nought: two states, trade +1 (all totals 0,1,2: +1). Majorana count: two states, trade -1.
 (b) as guessed. (c) 16 of 4096 choices of sense give -1 for all trios; these are exactly those whose passes add up (a->b, b->c = a->c), 8 of each hand. SLIP/addition to guess: 'same hand' alone is not enough (128 choices, only 16 good); they must also add up.
 one pair only: mean 0.
 extra: lit +1/4, dark -1/4, end 1/2 of a cycle: whole total <=> lit+ends even (the parity rule), but two lit + two dark is NOT twofold (levels -2.414,-0.414,0.414,2.414): so the seams must be alike whatever they carry.

SLIP in section 0 (found Sun Dec 27 00:26:33 UTC 2026, p1_axis.py): "phi -> -phi turns the sign of the imaginary part" is wrong. W = cos(omega) - i sin(omega) m.sigma keeps omega; the AXIS m goes to another one (by hand: sin(omega) m = -2k[c^2 s^2 A + s^4 D v - c s^3 v x A], v=n1+n2-n3, k=c^2-s^2/3; only the last term is odd in phi). Mean over the half unit is cos(omega) both ways. At 180 both ways are one and the same.
SLIP: once typed a ps command (its output was thrown away by head -0); nothing seen or used.

## 3. Off the clean angle (Sun Dec 27 00:31:49 UTC 2026), p4_off2.out (p4_off.py stopped by me: too slow under load, nothing taken from it)
Five corners, two alike ends, t=1, lowest over all 64 ring patterns and all half units; 0 / 1 / 2 corners turned the other way (all turned = none turned exactly).
118: spread 3.6e-4, 115: 2.3e-3, 110: 9.7e-3, 100: 3.6e-2, 122: 3.8e-4, 130: 9.5e-3; that is 0.30-0.32 dphi^2 (rad). My guess "order dphi^4 when mirror-even" FAILED here: order dphi^2.
120: spread 9e-16. 180: spread 0 (hands are the same thing there).
Beside it: the level itself falls about 0.43 |dphi| both ways from 120 on this small piece (patterns that lie level at 120 mix at first order).

## 4. Vacuum on five corners (Sun Dec 27 00:44:06 UTC 2026), p4_vac.py, p4_vac_t.py
Room for one end per corner, electrons+positrons, t=0.75, x=3, pairs n.sigma i sigma_y (left frame of the sphere), Lanczos, 17952 states.
120: lowest depends only on prod(hands)*prod(seam signs): +1: -4.622297, -1: -4.553778 (positron steps with the electron's sign); -4.762819 / -4.782628 (other sign).
110, positron with electron's sign, 32 ring patterns of the better sign: 0 corners turned -4.621952, 1 turned -4.622505, 2 turned -4.622878. Spread 9.3e-4 of 4.62, i.e. 0.03 dphi^2 for five corners.
100 and 130: not finished (machine loaded), nothing quoted. p4_vac_off.py same as p4_vac_t.py, only its first line came (725 s): agrees.
NOT done: larger pieces, flat nets off the clean angle, the exclusion model with several ends per corner off 120.
