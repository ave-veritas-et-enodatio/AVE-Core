# Own verdict on Q834-Q842, written before opening any saved script, output or the result note
(time of writing: see file date; own code in own/: poly.cpp q834.py linkpairs.py ov.py path.py alt.py order.py zero.py fast.py q840*.py su2.py arith.py)

**Q834 HOLDS (could hardly fail).** Standard statement: lattice self-linking Q_x = sum w U T_x dw (cup form) of vortex lines of a compact scalar; integer, gauge invariant, symmetric. 1,000 random patterns on 2^3 and 3^3 cubes, all three axes: 0 failures of re-gauging, forward/back, one-slip rule. "Whole number" is trivial (product of integers). Pair rule: 6,427 pairs of disjoint closed lines (lengths 20-24), 11 with link +-1: 0 violations; by head it is exact because seen along x equal bonds lie 4 apart and the shift is 2, so no touch on the way.

**Q835 HOLDS.** Standard: Wr = mean of directional self-linking (Fuller / Laing-Sumners). All closed lines, my enumeration, polygons per voxel 2, 3, 24, 94, 582 (n=6..14), 3126 (16), 19402 (18): |mean of 3 counts - Gauss writhe| < 3e-15. n=6: (0,0,0); n=8: ALL are of kind (-1,0,1); smallest with a hand n=10 (120 of 240 directed rooted... 240 of 480, +-1/3); smallest with (1,1,1) is n=16. So "12 to 18" holds with 16. The size part could have failed.

**Q836 HOLDS (standard, Fuller 1978 + Berry phase).** Phase = pi - s*pi*Wr for s=+1 along, s=-1 against, to 8e-15 up to n=18. Note: a phase only knows Wr modulo 2 (each half) and modulo 1 (difference between halves): a line with a whole hand (n=16, Wr=1) brings the halves back alike. So "each half counts the hand" is true only up to whole turns.

**Q837 HOLDS (group theory, could not fail).** To 6e-15.

**Q838 HOLDS.** Standard statement: axial anomaly with exactly conserved overlap axial charge (Creutz-Horvath-Neuberger); dN_R = -dN_L = (e^2/4pi^2 hbar^2) * int E.B = -(helicity change)/(2 (h/e)^2). One link of two whole fluxoids: helicity 2 (h/e)^2 -> one R and one L; Q5 changes by 2. Factor right. Own nets: 12^3, side 6, tau .5: flux .215, helicity/2 = .8275, hand .8098 (2.1 % off); 10^3: .7127 vs .6934; 8^3 (flux .16): .3776 vs .3617 (4.2 %). Side by side 0 to 1e-4 (exact by mirror in my placing). Mirror: opposite sign.
  What the count is: the sea's hand on a net held still is NOT a whole number and not an index; the index is the winding of arg det X round a closed loop of nets, = net flow of levels through the middle.

**Q839 HOLDS FOR THE STATED WAY (both drawn together, wide start), but the outcome is not protected; it depends on the way.** Path does start and end at the same net (all contact phases 1 at A=0 and at A=2 pi w). Own: winding of det X = 1.0000 for L=6,8,10 at m=1 (mirror -1, side 0); even way 0. BUT:
  - 6^3 side 3: winding 0 for m=0.5 and 0.8, 1 for m=1, 1.2, 1.5; a straight-line way instead of heat gives 0 at m=1.
  - 8^3 side 4: 1 for m=.5....1.5, 0 for m=.3.
  - one tube drawn thin first while the other is still wide: 8^3: count 1 if the link in the flux at the moment tube 1 passes half a fluxoid per ring is >= .516, 0 if <= .467 (m=1); 10^3: 1 at .553, 0 at .453. So the rule is: the nearest whole number to the linked flux at the half-fluxoid moment is what stays.
  - The reason: there is a point (strength .745, tau .110 at L=6) where X has a zero singular value; the loop's winding jumps by one from one side of it to the other. At half a fluxoid in a ring the index is not defined.
  So "a net can remember" is right, "it outlasts the lines" needs: they must be cleanly linked (more than half of one's flux through the other) when their rings pass half a fluxoid.
  Even way = 0: by charge reversal, exact unless X is singular at s=1/2 (least singular value .0043 at 8^3).

**Q840 MOSTLY.** Theorem: degree of map to S^3 = link of the preimages of two linked circles. Own random smooth coats, 24^3: degree is robust, but link read by slips and a half-voxel step equals it only if the two kinds of lines keep more than a voxel apart: 3 of 30 and 7 of 40 (longest waves only) and 50 of 100 (two shells) fail at 24; 48 and 96 voxels reduce it (7 -> 4 -> 3 of 40). So "exactly for 100" hangs on how smooth the coats are or on how the link is read. Own SU(2) round (degree -1, link -1) on 6^3 with an overlap net: winding of one doublet 1.0000, so one level per doublet.

**Q841 HOLDS (arithmetic).** T3 Q^2: lepton -1/2, each quark colour +1/6, family 0. Standard: the T3-photon-photon anomaly cancels. Caveat: h/e tubes are not whole fluxoids for quarks (charge 2/3, 1/3), so thin h/e lines stay visible to them; the 1/6 is for wide tubes only.

**Q842 HOLDS (arithmetic given f = hbar c / voxel, which is assumed).** f > 3.93e9 GeV, length < 5.02e-26 m (5.06e-26 with 3.9e9; note says 5.1e-26); 5e-28 m: grip 1.295e-15, 100 times under 1.3e-13.

**Electron's sign.** Lowest level in a field: spin against B for an electron (moment along B). R: motion along spin -> against the flux; L -> along the flux. So "left half can run only along the flux, right half only against it" is right for the electron, but only for the one level that passes through nought (lowest Landau level); all other levels run both ways. Positrons in the same field: the opposite hand assignment, same group velocity.
