# Independent check of the step on the vacuum's bias (Q1100 to Q1113, section 9KA)

Order kept: test note, own work (own_verdict.md), saved scripts, result note, living document. One slip of mine (a missing half in the four-port ratio) was found while reading bi_edge.py and is marked as a correction in own_verdict.md.

## What I ran
- Own code in WORK/own: rge.py (two-loop strengths), quad.py (lattice sums, light on the four-port net), four*.py (four-port loads with one light wave, hops varied, first-order term), c24.py (balance, growth law), c3.py (W and Z in a crowd), q1101, q1102, q1105, q1106, q1109, q1111, q1112, nf2.py, last.py, lines_check.py.
- Copies of all seven saved scripts in WORK/rerun. All finish in under 15 s each. 1,054 stored numbers come back; the largest difference is 5e-11 of itself.

## Verified directly (own code or own derivation)
- Cubic net: 0.25 and 2.00 (exact). Four-port, equal hops: 0.281. Needed ratio 0.516 with my starting values, 0.537 with theirs.
- Push over stiffness: 1e18 at 5e-28 m, 2 to 18e20 at 3.5e-29 m, 1 to 5e33 at Planck's length. So "20 digits" is right for 3.5e-29 m (18 to 19 at 5e-28 m).
- Row step 0.1103 r^2 per pair; four-port slopes 0.0962 and 0.125.
- Crowd 1 in 21.3; empty net 1 in 5e17; slides 0.576, 0.561, 0.333.
- Growth law: 9.30, 0.0342, 1 in 24.6; 27.3 and 42.1.
- 540 / 632 GeV, 5/3, 7/3, 15.15; least self-push -0.0117 at 3.5e17 GeV, 128.85 GeV.
- Eight voxels, 398,567 states: 0.0827 bit, 1.888 bits, 0.3685 U, 0.0634 U.
- Balance linked/locked 1.3e-18 at 5e-28 m, 6e-21 at 3.5e-29 m.
- Long W and Z in a crowd (own derivation): w^2 = M^2 + u^2 k^2; cross parts w^2 = M^2 + c^2 k^2.

## Faults

**F1 (high). The title: "Only a push that feeds itself can".** The lines compare the ways named in them. The note's own table has a crowd at 1 in 24 and lines at 1 in 377, both inside its rule of 1 in 1,000; they fall by measurement or because a length is put in, not because they cannot. Q1113 as frozen says only that push "gives a level under 1e-8 with nothing trimmed closer than 1 part in 1,000": by the same table that is not so, yet it is marked "Holds". Supersymmetry, relaxation, many species and conformal or walking dynamics are nowhere named (searched for in both notes). One of them, two fixed points that merge, needs by my arithmetic 1 in 510 at 5e-28 m and 1 in 720 at 3.5e-29 m, inside the rule. True: "of the ways looked at, only that push stands with what is measured".

**F2 (medium). "On four ports with one electron wave noise holds the bias off."** Two things are wrong with it.
 (a) On that net the sea leans at first order (their own 1.694 per voxel, section 9). A bias that gives weight there has an energy with a first-order term, some 7e11 times the square term at 174 GeV. bi_edge.py keeps only the square term. With the first-order term kept, noise pushes the bias on, for one sign, to the voxel's own level (own sum: falls steadily to phi = 20 in voxel units). A true weak label forbids the first-order term, but then the net's own level of 4 hops between the halves is forbidden too, so the net cannot carry the bias. The caveat "stand-ins" is in section 13 of the result only, not in the living document.
 (b) The square term's sign is not the net's: with one light wave kept, the ratio runs from 0.11 to 0.92 as the crossing hop goes from half to four times the straight one (0.55 at twice). One copy on the cubic net gives 0.23 (Wilson), 0.24 (overlap) or 0.83 (straight line to the edge).
 Also: W and Z are counted as three plain waves a voxel; the four-port net has only two link waves a voxel, which lowers the threshold there to about 0.44. "On, off or trimmed" is untouched.

**F3 (medium). "They keep to it within 4 parts in 1e13 (published)" of the W and the Z.** The cited paper (hep-ph/0403116) has no measurement on the W or the Z. Its 4e-13 is called "a very weak bound", comes from comparing the cyclotron rates of antiprotons and hydrogen ions, and is carried over to the Higgs field's own term by a change of coordinates; the paper says of that term that its observability "is nothing but a matter of convention". A 2025 paper (2512.22916) says the weak sector "remains essentially unconstrained" and gives about 2e-9 as a sensitivity, not a limit. The frozen "known to better than 1 part in 1e9" has no source either. The verdict stands on plainer ground: 70 per cent of the W's from top quarks are long ones at 67 GeV; at 0.577 they would look like 59 GeV and not 80. And a filled sea sets a rest frame for the loads themselves.

**F4 (medium). "Noise multiplies a weight that is there, by 1.82."** 1.82 is what the sea leaves per unit of weight, per hop of push (bi_edge.py: mean of 2/sqrt(s^2+m^2)). For the push of a hundredth of a hop in the same sentence the weight is multiplied by 1.018. That the factor does not hang on the weight, and that nothing is added, is right.

**F5 (medium). "1 in 27" stands alone in "In short" and in section 9KA.** That is for the new push's own level f. The bias has to sit 4.3 times under f, for which the note's own section 5 names 1 in 19 (own: 18.8 from f, 18.8 from partners at 1,670 GeV, the same cost seen twice). Both together are 1 in some 500. The living document leaves the 19 out beside "20 digits", which is counted on the bias itself.

**F6 (medium). "So one whole electron stands out from the vacuum only because the bias is on."** By head. The bias gives the electron a gap, a rest frame and a charge that stops wearing down. It does not make the charge whole: that holds for a weightless electron too. And with the bias off the quark pairs of the strong force would still tilt the bias's field through the top quark's grip, so the electron would weigh a little and not nothing. "Without it one more charge would cost next to nothing" is fair.

**F7 (low). Two kinds of load.** bi_more.py uses 49/3 per kind in the second step of the growth law; the right figure is 49/6 (sign change at 5.55 kinds, known; theirs gives 2.78). 0.045 to 0.048 becomes 0.043 to 0.046.

**F8 (low). Lines.** The short formula in bi_pull.py drops a 1/2 that the empty-net formula beside it keeps. 1 in 335, 377, 607 should be 400, 450, 725. Checked against their own full sum at three hops.

**F9 (low). "Linked or locked? Both, by the label (standard)."** For the weak label the two are one phase (Fradkin and Shenker), which the result says and the living document does not. "One more count under 0.1" on eight voxels is the block's own floor, 1/16 = 0.0625, and not the phase.

**F10 (low). "Light needs voxels without a state of their own."** The bound is right for a strict product. It does not say how much: a linear wave needs only correlations that fall off as a power, and a weakly coupled condensate has them with next to no uncertainty shared. The figure 1e-28 uses the noise of the best single-voxel state.

**F11 (low). Q1112's push is put in,** not worked from any noise. The size is that of light's own noise on such nets (a few hundredths), so the order is fair.

## The rules of section 4
Kept, but for Q1113 (F1). The spacing was changed from 5e-28 to 3.5e-29 m for the headlines, and the note says so. The growth law's "30 per cent": 24 per cent low, or 32 the other way round.

## Only inferred
Crossing of the weak label with the four-port net's own level; the quark tilt of F6; that a crowd without the label cannot escape (it cannot weigh the W).

## Not checked
Section 9DM's 15 waves, 9DN's fading, the figure for 2041, strontium titanate, the inside of 0901.3958 and 1602.06559 (abstract only), the picture.
