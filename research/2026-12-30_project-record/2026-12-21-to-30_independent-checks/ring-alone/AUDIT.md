# Audit: a ring that can slip alone

## What was run
- own.py, own2.py (before opening any saved file): srs built as the maximal abelian cover of K4; ten-rings counted in the endless net and wrapped on 256/500/864 spheres. Verdicts in own_verdict.md.
- After reading the result: own3-own6 (ties, other dead-ring sets, larger blocks, pole energy, constants). own3 and own4 were stopped before finishing; own5/own6 completed what mattered.
- rerun/: saved scripts copied, br_dress.py added from saved .../sign/, only the /tmp/calc paths repointed (rerun/patch.diff). mknote_ring.py likewise repointed to saved outputs, writing to rerun/regen_result.md: identical to the RESULT file.
- Prereg unchanged since commit 262e501.

## Verdict per frozen test
A2, B1, C1, C2, D1, E1, E2, F1, F2, G1, G2: all hold in my own work.
- A2 13.262, 20.048, 23.477, 25.172 kappa. B1/C2/D1/E2/F2: integer elimination with unit pivots only and zero remainder, an exact proof of no second state (ranks 126, 248 / 126 at all ten contacts / 117 / 125 / 124).
- C1 least cost at k=8 6.217, zero at k=9. E1 10.933. F1 10.873.
- G1: I prove more than frozen. Charge on the 256 cells (Laplacian top eigenvalue 6) forces charges of exactly +-1/2 at any energy as low as 3.316 kappa; the leftover sheet part was minimised over a sampled pool of lattice vectors, not a proof.
- G2: largest excursion 0.0820 turn.
Reports: C3 56.448/56.453/56.612; D2 34.0349, 9 motions; G3 6.6215/6.7694/6.8497, and 6.8981, 6.9295 on L=7,8, agreeing with the 1/L^2 fit (7.03 without bound); G4 no member of 5,120 in the band; I1 same number as G3.
S formula: derived by hand (Gaussian overlap, equal to the barrier integral through the midpoint) and checked on a one-angle double well.

## Which were real tests
- Known or true by construction: C1 at k=9 and hence C2's meaning; first half of G1; D2 exponent; I1=G3; G2 (off-diagonal entries of any projector are at most 1/2, here at most 1/3, so no other ring can pass 1/4, here 1/6, of a turn). D1's slip outcome was declared, the block-wide no-second-state test was not.
- Real but with wide margin: A2 (cost of r0 alone known), B1, C1 for k<9, C2, D1, E1, E2, F1, F2, second half of G1.
- S1: G's qualification was argued in the frozen file (items 9-11) before computing; only G1's second half and G2 were open.

## Discrepancies
- D1 (medium). Section 5: "Loosening the grip thickens the barrier only up to 25, and the next step dissolves the pair." True only for the nine rings through one contact. With other sets of dead rings among the same fifty neighbours, r0 stays gripped, the two states stay different, and S goes on up. Example with 40 dead neighbours (list in own6.log): S=35.37, energy per state 0.504 kappa, no torsion, path margin 0.449. 61 of 446 random members lie in the 29.674-38.885 band (own6.log). An earlier random set reached S=42.3 (own3.log; that member's list was not saved). This does not rescue the electron reading: the bias is still by hand, the energy is still about 1 hbar c/d, and choosing the set is arithmetic by the note's own section 5 rule. The frozen G4 as stated is unaffected.
- D2 (low). S1 table says G is equal "by a symmetry, not a chosen value: yes". f=1/2 is itself a value put in; only f=0 or 1/2 has the symmetry. A detuning eps splits the states by 26.5 kappa eps. The note does say the bias is put in by hand.
- D3 (low). A3: "both share five contacts" for the cheapest pair. A (5,3) pair ties exactly (4 patterns against 2); triples tie with a three-contact ring too, which the text omits. The rerun picks the other tie.
- D4 (low). B1: "reached 1 after 7 minors" on 500 spheres did not repeat: rerun got gcd 2 after all 12 minors and passed by the fallback (rank mod 2 = 248). So the remark tying even minors to "a block of even side" is unsupported (500 has odd side; C2 on the even block gave 1). Conclusion unaffected. Minor counts elsewhere also vary though seeded.
- D5 (low). I row: equal "by the net's own shift". Two cells sharing a ring are of different kinds within a repeat, so a pure shift cannot join them; a rotation or screw is needed. (Reasoned from the K4 quotient, not computed.)
- D6 (low). The result does not say G2 could not fail. It says "five requirements" and lists six rows; the frozen file says four.

## Only from the saved code or reading
Exact lone-ring hop 3.0461e-15 (formula 3.0454e-15 is mine); which spheres the cheapest rim rings pass through; costs agreeing at three rings; the odd minor.

## Physical numbers recomputed
d_max 5.0052e-28 m, R_max 1.29615e-15, S_min 34.2794, kappa 1.92775, 6.392 hbar c/d = 4.93e15 electron energies, pole 15.440 kappa = 29.8 hbar c/d. All agree.

## Limits
Finite blocks. The front factor for many angles is not computed by anyone here. Whether the slip of r0 alone is the lowest path was checked only by greedy search over whole turns; at one k=8 member another image is lower by 0.0006 in S.
