# Own verdict, written from the test note alone (before opening result note, saved scripts or outputs)

Own code: own/*.py, own outputs own/*.txt. Hop unit: free level = sqrt(sum sin^2 k).

| line | own verdict | decisive numbers | could it have failed? |
|---|---|---|---|
| Q825 | HOLDS | 12 sheets: right parts of far sheet removed -> none at k=0, one level pair at each of the 7 other corners, hand from the determinant of the velocities (-1)^(n+1): 3+1=4 right, 3 left; whole sheet removed -> twin at sheet 11 of 12; net +1 always | No. It is a dimer chain at each k; net count is topological (Nielsen-Ninomiya / index) |
| Q826 | HOLDS (arithmetic) | 116.6 and 360.1 GeV from f^2=(m^2/pi^2) ln(L^2/m^2), f=246 | No. Note top quark alone would use 0.81 of f^2 at 4e11, so 117 is generous. The 1,045 GeV limit is for vector-like doublets, not for weight from the supply |
| Q827 | sums HOLD; the clause "a supply that keeps every strand's count leaves something weightless" holds ONLY for a supply that does not take up label/Y | sum of counts x T3^2=+2, x Y^2=-2, x colour^2=0, x 1=0; per strand +1/2,-1/2,0,0; all differences 0 | No. The in-step supply (Higgs) keeps every count and does weigh the twins: there what is weightless is the label's own soft wave, eaten by the W. Rule excludes: gap + label, Y and total count all kept. Does not exclude: label broken; count broken spontaneously; weightless composites; says nothing about whether a node DOES the job |
| Q828 | HOLDS, by a wide margin | mean-free, c=0 and 0.2, N=6 and 8, 3 draws: lowest <=0.023 at y=1/4..8 (0.25 allowed). In step y=1: 1.000. Helix c=0.902 N=8: 0.668 at y=1. Also c=0.5: <=0.07, c=0.7: <=0.155 | At grip 1/4: could not (level <= grip). In the middle: yes. But static quenched quaternions: does not touch the case that is put (supply moving as fast as waves). Also the draws are not what a slow supply would do: sea is 0.09-0.14 hop per seam voxel lower in step |
| Q829 | HOLDS, derivable exactly | SO(5)xflavour: E=-g(C2[SO5]-C2[SO4]); 8 flavours: (8,0): -88 single; vector -85 (3g); next -80 (8g); one wave: -78 (10g). Checked by full diagonalisation for 1,2,3 flavours: -4,-10,-18, gap 3, odd gap n+2 | No, group theory |
| Q830 | The numbers HOLD for the hand used; the READING does not | see below | yes in detail, but see the projector theorem |
| Q831 | HOLDS | K=0.0287 hop (soft hand), 0.074 (linear version), 0.022 (sharper): mW = 2.2e10 GeV; (80.4/mW)^2=1.3e-17 | The window 0.001-0.5 is 500 wide; sign could have been either. For a TRUE projector the w^2 cost is 0 |
| Q832 | HOLDS | 720 splittings of 16 waves in layers of that shape; colours alike: 1; both alike: 1; it is the four strands; sum a^2 b = -(1/4) sum of shares = 0 | counting. "Without neutrino's right half no way" cannot fail: 15 is not a multiple of 4. The published charges are of a U(1) (hypercharge), not of the label's SU(2) |
| Q833 | see looked-up part | | literature |

## Q830 in detail
* Hand operator: Gamma = i C1C2C3 with eigenvalue +-|cos k1 cos k2 cos k3|. NOT a projector: P^2-P up to 0.249 (max possible 0.25) on N=8; hand of plane waves runs from 0.79 down to 0.056 (N=8).
* Label charges P_L tau P_L commute with H only when all quaternions are 1; they do not close into SU(2) (P_L^2 != P_L); with neighbours turned differently they are no symmetry.
* H at the end is not equivalent to H at the start: lowest level N=8 0.538 -> 0.269-0.289, N=10 0.466->0.311, N=12 0.406->0.328; largest shift of a level 0.8 hop. With the label on the voxel: identical to 1e-3. If they were equivalent the count could not differ at all: the +2 IS the non-equivalence.
* Count +2: N=6,8,10,12; radius 2 to 6; centre in a cell, on a voxel, mid-contact, mid-square; flattened; other hands that are equally soft (linear, cubic, quintic): +2. Radius 1.5: 0. Other way round: -2.
* THEOREM (Sylvester): with true projectors H_end = S diag(D_L,D_R) S^dagger, S square; so count at end = count at start whenever S is invertible. Checked N=8: true projector sign(Gamma): count 0 at the end, 34 levels pushed to within 1/4 hop of the middle, lowest 0.009. Steepness scan Gamma/sqrt(Gamma^2+eps^2): +2 for eps>=0.05, 0 for eps<=0.03.
  So "+2 and none up" is owed to the short waves without a definite hand. True projector is not short-ranged.
* A rough pure turn that does not go round: label on voxel: nothing. Here: N=8 none of 1024 levels within 1/4 hop at rest; 42 for turns of 1 rad, ~270 for any turns, ~100 within 0.1; count then +0 or +-2 by accident; sea costs up to 0.2 hop per voxel. So pure turns are felt strongly: once the quaternions move freely the light waves of the smooth background are gone. That is the published failure of models that couple a gauge field to one hand with a momentum-dependent hand (rough gauge problem; Smit-Swift, Golterman-Petcher-Smit, Shamir; Golterman-Shamir 2025).
* Right-handed levels: at the end the levels near the middle have no definite hand (0.2-0.26 on N=8), so the clause on right-handed levels depends on how they are picked.
* Fair summary: in a smooth, given field, one hand flows, as in the continuum. This is standard and expected. It does not show that no twin is needed.

## Q833 (looked up, abstracts and one full text through a summarising fetcher, before opening the result note)
* 1994: hep-lat/9409013 quoted right; its own conclusion goes further: "no lattice chiral gauge theory can be obtained from this approach therefore remains valid".
* 2601.04304: 1+1D 3450 model exactly solvable; 3+1D is for the U(1) of hypercharge only; one step "a plausible but unproven conjecture"; the paper says the full SU(3)xSU(2)xU(1) is NOT covered, so the weak label's SU(2) is not. Charges a q_V + b q_A with (1,1),(-1,1),(0,-1),(0,-1) = the note's a+b, b-a, -b, -b. OK.
* 2505.20436: when its conditions hold the weightless spectrum must be vector-like (speaks to both roads).
* "no paper found": a statement on a search; cannot be confirmed.
## Q828 addendum: sea energy of a 4^3 coat at grip 1, per seam voxel above in step: random +0.144, agreement 0.5 +0.092, helix +0.058, turns by +- +0.228 hop. A slow supply left to itself would fall in step.
