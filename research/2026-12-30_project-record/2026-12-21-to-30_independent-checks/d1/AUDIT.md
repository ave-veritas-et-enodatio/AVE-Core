# Audit of derivation 1 (small-signal wave equation)

## Bottom line
The headline verdict FAIL is right. The near miss (srs net, centres held, twist and roll free) is right too, and I derived it
exactly. Several supporting sentences are too broad or wrong; none rescues the claim. I found no loosened tolerance, hidden
failure or hard-coded answer, and the frozen file is unchanged since commit 9740d9a2 (the result came 2.5 h later in git).

## What I ran
Own code, own/ : net.py (nets from Wyckoff positions, contact law, long-wave perturbation theory), t1 (full frozen sweep, both beta,
M7, variant R in primitive and doubled cells), t2 (doubled cell, corner and random stiffness), t5 and t5b (handedness, full sweep),
sym.py (exact sympy and 60-digit), more.py, last.py, v17.py, g_iso.py. own_verdict.md was written before opening scripts or RESULT.
t1.out has a tolerance artefact for bcc and fcc at k_t=0 (D(0)=0, false negatives); fixed and redone in t2.out.
Reruns: rerun/*.out, seven scripts unmodified, all exit 0. No saved outputs exist, so the comparison is with numbers in the RESULT.
The appendix scripts are identical to the saved ones. d1b*.py belong to attempt 2 and were not audited.

## Derived myself
1. T1/T3 cannot pass with centres free for ANY k_n>0 and k_t,k_w,k_r>=0. The energy, minimised over all other motions, can only rise
   when a stiffness is added. With k_n alone the uniform push-pull motion along [100] already costs a positive relaxed energy
   (srs 1/6, diamond 2/9, sc 1, bcc 4/9, fcc 1; own/more.out). So some travelling branch always has along-k motion, and T2 or T3 fails.
2. k_t=k_n: v_T^2 = z k d^2/12m, v_L^2 = 2 v_T^2 on fcc, bcc, sc, diamond.
3. srs, centres held, twist/roll free: exact D_eff = (k_t d^4/16 I)(k^2 - k k^T) (sympy, own/sym.out). So v^2 = k_t d^4/16I exactly.
   The RESULT calls it numerical, without proof; sympy now supplies the proof.
4. g = 0.1767766952966 = sqrt2/8 on [100], 0.2946278254944 = 5 sqrt2/24 on [111]. Over 3000 directions
   |g| = (sqrt2/8)|1 - 8(x2y2+y2z2+z2x2)| fits to 7e-6 (fit, not derivation). Independent of beta.
5. Gap (2k_w+4k_r)/I, the soft third branch w~k^2, its four exact zero planes, 6 zero modes with free centres: all confirmed.
6. T5 over the full sweep: srs fails at all 32 points, other nets pass at all points.
7. Arithmetic: g d < 3.2e-51 m, d < 1.8e-50 and 1.1e-50 m, 3.36 rad/m, factor 2.1e37, grip bounds 2.4e-49, 5.8e-59, 4.2e-94. All right.
   The GRB bounds (5.2e-17, 1.0e-16) and the form of the relation were found in arXiv:1905.03413 by web fetch.

## Discrepancies
- D1 (medium). "v_L^2 = 17/92 k_n d^2/m for every k_t" on srs is only true for beta = 1/10. At beta = 1/6 it is 5/28.
  My values fit (1+24 beta)/(4+144 beta). The saved script ran only beta = 0.1 and the RESULT does not say so.
- D2 (medium). T4 "fails otherwise" and E2 "srs differs": srs IS exactly isotropic with centres free (spread 1e-14) on the line
  k_t/k_n = 1 + 1/(4 kappa) with k_w=k_r (kappa .01: 26; .1: 3.5; 1: 1.25). None of these is a frozen sweep point.
  T1, T3, T5 still fail there, so the verdict is unchanged.
- D3 (medium). "If the centres can move, there are always three long waves" / "T1 fails everywhere". Not so: srs kappa=0 has 1 and diamond 3-6
  (the RESULT's own table); k_n,k_w>0 with k_t=k_r=0 gives exactly 2 on srs and diamond (one is the push wave, so T2, T3 fail);
  bcc kappa=0 has 6 if the gear point is folded in. What holds is "a push-pull wave is always there".
- D4 (medium). "Over the whole frozen sweep": the saved centres-free scripts use beta=0.1 only, M7 uses kappa=1 only, and T5 uses three k_t/k_n values
  on srs and one on the others. I ran the rest; pass/fail does not change. But the largest g is 0.144, not 0.13.
- D5 (low). "Smallest nonzero g found 0.007": the saved script itself prints 0.00446 (kappa .1, k_t/k_n 2, [111]); bound becomes 7e-49 m.
- D6 (medium). Section 9, "not those of touching spheres with any positive contact stiffness": rests on a from-memory estimate for random
  packings. Its own srs data have v_L^2/v_T^2 about 5 (kappa .01, k_t=k_n; 3.3 on [100], 6.8 on [111]), beyond the 4/3 to 3 range and past 10/3.
  On the isotropic points I found the ratio is 1.75 to 2, so the point may survive for isotropic media.
- D7 (low). Why srs differs: blamed on spheres of a cell shifting. With rotations held srs is isotropic (its own extra), so rotations adjusting are essential.
- D8 (low). The 1e-50 m bound is for typical directions. g vanishes on a cone (the later addendum says so); about 5% of directions have |g| below a tenth of
  the [100] value, so a single burst of unknown orientation gives a weaker bound.
- D9 (low). Section 7 is titled "T6"; there is no frozen T6. Section 2 says variant R gives "none, or three" elsewhere; diamond along [111] has two.

## Were the passes real tests?
- T5 on fcc, bcc, sc, diamond: true by symmetry (inversion). Checks the code only. The RESULT says "not handed" but not that it is automatic.
- T4 at k_t=k_n: follows from cubic symmetry of the second moment for the one-sphere nets. The RESULT explains this.
- T2 where isotropic: nearly automatic once an isotropic medium has a longitudinal/transverse split.
- T1-T4 on srs variant R: real, could have failed (bcc, diamond, sc, fcc do fail). But "centres held" and "twist, roll free" are put in by hand, and
  k is measured from the zone-corner gear state; at the cell centre there is no gapless branch. The RESULT discloses all of this.

## Only from the saved code or from reading
v_fast/v_next minimum 1.25 over 13,195 cases, the number of negative branch-directions in M7 (154, 301, 209, 400, 407), the anisotropy table, and
the list of zero lines and planes for sc and diamond were rerun, not separately recounted. Not checked: corpus quotations,
the photon-mass source, GRB 041219A source, and history (MacCullagh, Mindlin, Digby, Walton).
