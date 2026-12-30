# click2 - blind reader, own work only
Started: Sat Dec 26 22:42:26 UTC 2026

## Set-up as I read it
Corner operator of a crossing by seam a: A_a(P)=C - i S (n_a.sigma) P, P=+1 even / -1 odd number of ends BEFORE the move, C=cos(phi/2), S=sin(phi/2).
With the parity flip of the end operator this is a hermitian Gamma_a. Hand: Gamma_a^2=1, {Gamma_a,Gamma_b}=2(C^2-S^2/3)=2g, g=(1+2cos phi)/3. phi=120: g=0 (four anticommuting Gammas).
Seam dark/lit can be traded for a fixed sign u_e=+-1 on each seam (product of X_e round a closed ring commutes with every move, for ANY thing).

## Hand results before any machine sum
B1: operators on half a unit commuting with Theta=i sigma_y K: a0+i a.sigma, all real = |a| times an SU(2) turn. TRUE.
  T+r/T: strength s=sqrt(1-r+r^2), angle phi' with tan(phi'/2)=sqrt3 (1-r)/(1+r). Unnormalised: Gamma_a^2=1-r+r^2, {Gamma_a,Gamma_b}=2r. g=r/(1-r+r^2). r=1: identity with strength 1.
B2: 2nd order per corner -4 s^4/x (any angle); 4th order, two seams meeting at a corner: (1+3g^2)/x^3 each (6 per corner). So at same strength 120 deg is the best angle and the untouched corner (g=1) lies 18(1-g^2)s^8/x^3 per corner HIGHER, no crossing before r=1.
  Against an untouched corner with strength 1+r: r*=3/(4x^2); against one with strength 1: r*=9/(4x^2) (nets without rings of 2,3,4 seams).
A1: strengths^2 of the 1-dim sorts: 1:(1+r)^2; w,wbar: 1-r+r^2; 3: mean 1+r^2; 2: 1-r+r^2; 2w,2wbar: pair (1-r+r^2,(1+r)^2), mean 1+r/2+r^2.
  Once-round sort best -4(1+r)^4/x, twice-round sort best (2w) -4(1+r/2+r^2)^2/x - O(r^2/x). Level: 12 r/x = 18/x^3 -> r*=3/(2x^2), no t at this order (nets without 3-rings). With 3-rings a term ~t/x^2 enters, r* ~ t/x.
A3: r -> w r only relabels the sorts; r<0: w and 2 have the same strength, leading order level for every r<0, next order gives it to the twice-round sort.

## GUESS for the numbers (before any machine sum)
A2 four corners t=0.75: r* about 0.10-0.15 at x=3, about 0.035-0.045 at x=6. Mixed patterns: nearly level at r* (all patterns level at leading order), maybe lowest in a very narrow window or never.
A3: r<0 no crossing. B: competitor with same strengths never lower before r=1; competitor with strength 1+r wins from r about 0.06 at x=3.
Written: Sat Dec 26 22:42:26 UTC 2026

## Slip 1 (found by the 3-corner path check, Sat Dec 26 22:46:24 UTC 2026)
My hand 4th order missed one crossed process: pair made on seam a, electron walks out by b, positron follows in by a, pair unmade on b (order a b a b, all denominators 2x).
4 such per pair of seams, amplitude t^2 * (-2 n_a.n_b = 2/3) * (2g^2-1) * (-1/8x^3) = -(t^2/3)(2g^2-1)/x^3.
Corrected: untouched minus turned = (3-2t^2/3)(1-g^2)/x^3 per pair of seams, (18-4t^2)(1-g^2)/x^3 per corner.
Corrected r* (A1) = (18-4t^2)/(12 x^2) = (3/2 - t^2/3)/x^2.  t=0.75: 1.3125/x^2.  Path numbers at x=40: 2.6227 (hand 2.625), 1.457 (1.4583), 2.3313 (2.3333): agree.
Competitors in B: strength 1+r: r*=(18-4t^2)/(24x^2); strength 1: (18-4t^2)/(8x^2).

## Note on blindness (Sat Dec 26 22:50:47 UTC 2026)
A process listing (ps) I made to check the load of the shared cores also showed command lines of two other readers, with a few of their first check values
(the r=0 four-corner lowest level -6.287511 and "18-4t^2" for the star). Both were already in my own files/WORK.md above before that; I took nothing from it and make no further listings.

## Odd rings (Sat Dec 26 23:05:04 UTC 2026)
Slip 2: I first compared the K4 piece with free ends in real signs u=+-1 (free fermions -1.2499 per corner); many-body gave -0.9581. Reason by hand: each crossing is -i(m.sigma), so a ring over an ODD number of corners has ring product +-i, not +-1.
Free ends with +-i on each hop and the two pair orientations with opposite sign give -3.83224191 = many-body. (Second slip: in tri.py I first minimised over both relative signs; only the opposite one is allowed.)
Consequence: on three-seam rings the turned corners lose the t/x^2 energy (real part of +-i is nought) while untouched corners gain 6 t c3/x^2 per triangle (c3=0.8165 on the 5-cell with spin carried along great circles).

## More hand (Sat Dec 26 23:15:59 UTC 2026)
- For ANY angle the four Gammas are a Clifford algebra of four unit vectors v_a in 4 dimensions with v_a.v_b=g: Gamma_a = alpha gamma_a + beta sum_(b!=a) gamma_b (gamma's exactly anticommuting, beta ~ g/2 ~ r/2). So a crossing by the wrong angle = right crossing plus an admixture "booked on another seam".
- Exchange of two ends through one corner: turn on the thing with cos = -1+6g^2-4g^3 (matches hand.py), i.e. -1 only for g=0; off by 2 sqrt3 g rad = 198 deg x r at small r, both signs.
- Ring product W: outside seam c touching the ring at a corner: Gamma_c Gamma_a Gamma_b - Gamma_a Gamma_b Gamma_c = 2g(Gamma_b-Gamma_a), so [H,W] is not nought for g!=0; only the products of bare seam flips stay conserved.
- Phase, r=rho e^{i a}: r->w r permutes the sub-sorts, so a may be brought to |a'|<=60 deg. Leading order level: rho* = (18-4t^2)/(8 sqrt3 x^2 cos(|a'|+30)), runs away at a'=60 (= r negative).
- Mixed patterns: 2nd order linear in r and the 4th order are sums over single corners, so at r* ALL patterns are level to leading order (nets without 2,3,4-rings); splitting ~1/x^5.

## Results by machine (Sat Dec 26 23:24:58 UTC 2026), per corner, t=0.75; files blight_*.txt, a2_*.txt, tri.txt, k5cls.txt, star2.txt
Four-corner piece "D4": two cells of the diamond net, 8 seams, all four seams of each corner used, opposite directions at the two ends, seams doubled between neighbours (2-rings are an artefact).
Second piece "K4": four of the five corners of the 5-cell, 6 seams, fourth seam shut, spin carried along great circles.
Checks: half unit r=0 equals free ends: D4 -6.28751118, K4 -3.83224191, K5 -1.22133176 per corner (both ring classes). Star: x^2 r* of one inner corner 1.3123 (hand 1.3125), 0.759 at t=1.5 (hand 0.75).
A2 D4: x=3 r*=0.0915 (all 1: -1.724352, alternating 2w/2wbar: -1.724373); x=6 r*=0.0323. Mixed patterns lie 0.12 (x=3), 0.087 (x=6) per corner or more above - but this is mostly the doubled seams (a double seam between a turned and an unturned corner has ring product +-i and loses its 2-ring energy).
A2 K4: untouched lower already at r=0 (x=3 -0.97132 against -0.95806; x=6 -0.54393 against -0.49587): no level point at r>0. Mixed never lowest.
Extra K5 at r=0: spin carried along great circles: untouched lower (x=3 -1.2852/-1.2213, x=6 -0.7530/-0.6504); flat carrying: turned lower at x=3 (-1.1004/-1.2429), level near x=6 (-0.6553/-0.6526).
Slip 3: I first misread the K5 lines (flat carrying taken for great circles); found by the direct many-body run, set right.
B2 D4: untouched with the SAME strengths never lower before r=1 (tested at .02-.9). K4: untouched lower at every r from 0 on.
A3 D4 x=3, r=-.1,-.3,-.6,-.9: twice-round sort (2) lower each time than w (0.34, 0.53, 1.13, 2.18 per corner). K4 r=-.1: also 2 lowest (-1.1666/-1.1568).

## Last numbers (Sat Dec 26 23:30:38 UTC 2026)
D4 x=6: untouched with same strength minus turned: +0.0012 at r=.5, -0.0016 at r=.7, -0.0002 at r=.9: here the untouched one wins from r about 0.57 (the 2-ring terms no longer commute; artefact of doubled seams, but the same thing happens with any short ring).
Untouched strength 1: D4 r=0.108 (x=3), 0.043 (x=6). Untouched 1+r: 0.038, 0.015.
A3 phase, D4 x=3, r=0.16 e^{i30deg}: twice-round (2w) -2.0363, once-round (1) -1.9845: still twice-round, though for real r the level point is 0.0915. r=0.1 e^{i60deg} gives for "1" the same as r=-0.1 for "w" (-1.54082), as the relabelling says.
Not run: K5 with r>0 (not asked of me), three-fold sub-sort 3 (stopped, hand only), sixth order on the ring-free net.
