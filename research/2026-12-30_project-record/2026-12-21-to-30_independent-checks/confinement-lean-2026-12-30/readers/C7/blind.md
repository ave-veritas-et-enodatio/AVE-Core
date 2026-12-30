# C7 blind notes (written before opening PAGE.md, README.md or reading the author's comments; the commented source was only machine-compared and keyword-searched)
17:12 UTC. No READY file, nothing compiled by me.
1. Hunt: no sorry/admit/axiom/opaque/native_decide/bv_decide/implemented_by/extern/unsafe/partial/macro/elab/notation/syntax/attribute/run_cmd/decide +kernel in 23 files. No look-alike letters. Only set_option is linter.unusedSectionVars false (hides warnings about unneeded hypotheses; cannot make a false thing true). bare == src after stripping comments, zip == src.
2. All 8 kinds of new instances are Prop-valued (SecondCountableTopology, ContinuousInv, IsTopologicalGroup, IsProbabilityMeasure, IsMulLeftInvariant, IsInvInvariant). None can replace the topology, sigma-algebra, group law or order. Data instances for SU(n) come from Mathlib: Submonoid group with inv = star, subtype topology of Matrix (product), Borel sigma-algebra, haarMeasure of the whole group (total mass 1).
3. Shadowing in namespace Confine: Inv (hides the class Inv), comp, hs, sec, two, tr, line, next, slice, cross. Inverse notation resolves to the root Inv.inv by hygiene, so no change of meaning. Inside the headline statements none of the shadowed names is used, except tr (own def, = Matrix.trace).
4. Hidden hypotheses: SU theorems have only n, [NeZero n], beta, L, Even L, 0<L, box. No type class left open. General theorems: compact, Hausdorff, second countable Borel topological group + left-invariant, inversion-invariant probability; met by SU(n) and Count3.
5. BoxFamily is a structure with the hard facts as fields, but OneBox.boxes builds it with every field proved from torZ. So not assumed.
6. Satisfiable: box_passes gives a real passing box, L=2, 0<=beta<=1/250000. SU3_explicit wants 1/100, box_passes only gives 1/50 (4096/250000 = 0.0164). So SU3_explicit is NOT instantiated by beta=1/250000 through box_passes; beta <= 1/409600 does it.
7. NOT satisfiable by anything in the files or known: GoodBoxOfFixedSize. color_held_if_good_box is a conditional whose hypothesis has no instance. step is any positive function. A growing step makes the hypothesis false (then theorem says nothing).
8. SU_first_failure is an either/or proved from continuity alone, for any compact group and continuous action. It decides nothing about color.
9. balanced_three_free: the zero flow plus 1+1+1=0 mod 3. linear_circuit_spreads: R layers times a links times (1/a)^2 = R/a, no net and no Kirchhoff law in it. lone_phase_needs_wire: true for ANY additive group, also real currents; so not special to color.
10. L=0 would pass the box test (empty box, Z=1, defect 0); every headline has 0<L, so harmless.
11. n=1: phase is 1, loneShare 0, SU_one_box true for an empty reason. Pair theorem asks 2<=n.
12. No gauge invariance statement or proof anywhere in the code; true, I will write a proof. No statement that the twist can be moved.
13. Main's list lacks: count_no_box_passes, count_lone_share, linear_circuit_spreads, one_box_gap, pair_confines, one_box_explicit, D_double, box_passes, boxDefect_pow.
14. Conclusion not empty at i=j=0: loneShare <= 1/(4n) while its ceiling is (n-1)/n.
