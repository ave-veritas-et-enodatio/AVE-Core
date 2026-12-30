# Skeptic "sums", on the list H1 to H11 (my points: H1, H5a, H5d, H6, H7, H8, H9, H10, slips, not done)
Started Sun Dec 27 16:04:02 UTC 2026. Read: the list, author's note, question sheet, checker's own folder, three WORK.md, co_sorts.py, three functions of co_uneven.py, table_sorts.txt.

## Hand work before any program
(S1) One price p. Longest wave: X = p - Y, Y = T - K (T steps real symmetric, K = sum s_x (x) R_x, R_x real antisymmetric).
  Turning time back gives X -> X+, so on the two nearly light states X is ONE complex number: a = (p - p0) + i h. h is a pseudo-scalar (a mirror turns it over), p0 a plain number.
  So: p0 + i h is a (twofold) eigenvalue of Y. One solve gives both, with the SIGN of h. Waves: |a +- i c k|: one hand nought at c k = |h|, the other at least |h|.
  Mean of h over foams nought (mirror image is as likely), so h ~ 1/root(N) if single corners' shares have a finite spread. Heavy tails would break that: test with many draws.
(S2) p0 differs from box to box as well, nothing holds it. From the checker's own table: p0 at 24 voxels 3.43 to 3.76 (spread .11), at 216 3.50 to 3.62 (.04). That is 20 times h! The list doesn't say it. It goes straight into the weight.
(S3) One strong seam alone, step t, pull g: levels root(p^2+g^2) -+ t. With t = .75 g never under .66 p: no stuck light state on one seam. With t/g = .75 LONG/L > 1 (short seams): nought at p^2 = t^2 - g^2, one real condition, so a finite density of stuck states at nought at ANY price.
  For bigger clumps with t = .75 g: nought needs p0 = p and h = 0, two conditions: number under level E per voxel ~ C E^2. To count.
(S4) Sharing + plain with one price: the lowest level of p - T - G decides, that is a hermitean sum with strong corners: it should get stuck (reader "numbers" says so). Then "one number for the whole foam is enough" holds for the electron's sort only.
(S5) H5a: at k = 0 of a cubic net two first-order forms, S_i and S_i^3; one ratio gives one speed exactly. One dial q reaches it. So "one speed" to first order is sure. Not looked at by the checker: other waves at that price.
(S6) H6: E^2 = (w + D k^2)^2 - c^2 k^2 m^2/S^2. Electron's law with light's c for m = S: w = c^2/D = 3.56. For S = 1 and 3/2 the states differ, so no weight does it for all.
(S7) H8: a price RANGE .022 wide is still a price put right to 7 in 1,000. "Need no fitted price at all" can't be right as it stands.
(S8) H9: .436 only if the step goes down with the pull; with the step kept, u(2.25+3u) = 1 gives .313.

## Programs
Sun Dec 27 16:05:01 UTC 2026 myfoam.py: own Delaunay foams, Kelvin's net comes out exactly (g=1, give=3). hand1.py: p0 + i h for each foam.
24 voxels, 60 foams a kind: see hand1.out. h has both signs, mean nought within its spread. p0 spreads by .115 to .12 (poisson .27), 20 times |h|.
(The shell printed a proxy note on arxiv: not from my programs, I use no web.)
Sun Dec 27 16:11:44 UTC 2026 kel.py (own Kelvin net, 6 corners), h5a.py, h5a2.py, h5d.py, h6.py, h8.py, h910.py done:
- H5a HOLDS: q = -0.470857, price off -0.273339, four speeds 0.050205 in six directions, alike to 1e-6. 60 random starts over the zone: no other wave gets light. Left out: it runs 11.8 times slower than the half unit (5.2 times at equal largest pull).
- H5d HOLDS: product of the six bands = -64 sin^2 sin^2 sin^2 (pi k_i), so nought just on the three planes.
- H6: least 1.0134/.9495/.7671; rest is lowest from 1.912, 1.893, 1.888. BUT between, the end's cheapest state costs as little as one likes: 1.014 at rest -> .068 moving. Electron's law: half unit from 3.72 (3.56 by hand, not 3.6); whole and 3/2: never for all states, slopes 1 : 2.
- H8: range -.3011 to -.2774 = .0237 at a quarter; 3.4e-5 at a twentieth; goes as 5.4 u^4. That is 8 in 1,000 and 1 in 100,000 of the price: still a price put right.
- H9: .436 only with the step cut down as well; step kept: .3135. H10 HOLDS: 2373 -775 -3952 = -2353.
Sun Dec 27 16:17:50 UTC 2026 H7, more programs (hand1.py bigger, stuck.py, stuck2.py, shareone.py, speed1.py):
- rsa foams (nearest to the author's by p0): mean |h| .0053 (200 of 24), .0033 (100 of 96), .0025 (120 of 216): falls by 2.1 where 1/root N asks 3. even: .0032, .0018, .0017: by 1.9. Mean least level (the checker's measure): rsa .0041 .0024 .0019, even .0026 .0015 .0013. So "falls as 1/root" isn't shown by eight foams; the fall is real, slower so far. rms x root N flattens (.036 .046 .046).
- p0 spreads by .67/root N (rsa), .52/root N (even): 20 times the hand.
- stuck ends, step by the triangle: none near the real line in 1,440 voxels each of rsa and poisson. Step by triangle over length: stuck values at every price from 2 up; least level under .07 at nearly every price 2..8 already with 24 voxels. So with THAT law one price does not do at all.
- sharing, plain, one price: the price that holds is set by some 4 corners (12 to 22 pairs), a spread state then weighs 6 to 18 pairs. So one price does for the electron's sort ONLY.
- speed with one price: .91 (even), .87 (rsa), .82 (poisson) of the own-price one, differs by way inside a box (.04 to .12), so "one speed, .5939 on every foam" is lost at the size of the box.
SLIP: from 16:08 to 16:18 I ran short programs beside the long hand1.py run, so two at a time, not one. From here on one.
Sun Dec 27 16:19:22 UTC 2026 rsa 512 (50 foams): mean |h| .00143, x root N .0324. So from 96 voxels on (.0321 .0371 .0324) it does go as 1/root N, mean and largest (x root N .16 .13 .14); only 24 lies low. I take back "slower so far": the box of 24 is too small. The list's .0062 at 24 is a high draw of eight: 200 foams give .0041 (least level).
Sun Dec 27 16:28:02 UTC 2026 last programs:
- h1.py: 1.0134 .9495 .7671 .7648 (S=2) .7623 (S=4), one arrow .76040. Floor proved (trial states), its value computed, at a step of .75 only. Foams by the triangle, 24 voxels: least weight x step 1.08 to 1.29 at the set step, .71 to .75 at ten times it. So two thirds is Kelvin's with strong steps.
- author_foams_more.txt: one_price.py on 16 more foams of the author's maker (seeds 5 to 12, 24 voxels): mean .0044, largest .0126. With the list's eight: .0050 over 24 foams. The list's .0062 has an error of .0026 by itself.
- hand2.out: least level x root N, rsa .020 .023 .027 .024 at 24, 96, 216, 512; largest x root N .13 .11 .09 .10. The fall as 1/root N stands, also for the largest. poisson points: ten times the hand at 24 to 216 (rms x root N .18 .23 .26, not yet flat: strong corners).
- run-on: 1.3e48 voxels in a cube of hbar/mc: hand 3e-26, price spread 6e-25 pairs, electron 4.6e-17. ARGUED: takes each corner's share to be of finite spread and no stuck ends; none seen in some 5,200 voxels of full sums.
- h5d2.py: at price nought, step by the triangle, levels are 1.25 |values of G| on ANY foam; G has 17 values within .1 of nought at 96 voxels, 36 at 216, spread on a third of the corners. So H5d is not Kelvin's alone.
- h5a3.py: foams without order, own prices, same q: the four states part into two pairs, .008 to .02 pairs apart at rest. "A foam without order takes it away" is right.
Not checked by me: that all author's outputs came out the same again (not in my reading list); H2 to H4, H5 b and c, H11.
Done Sun Dec 27 16:28:02 UTC 2026.
