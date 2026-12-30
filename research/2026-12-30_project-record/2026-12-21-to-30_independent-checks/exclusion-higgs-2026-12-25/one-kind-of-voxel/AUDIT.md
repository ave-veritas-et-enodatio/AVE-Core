# Audit of "one kind of voxel" (Q462 to Q470, living document section 9CH)

Order kept: test note, own verdict (own_verdict.md, written first), scripts, result note, living document.
The first two steps were done by an earlier checker that was cut off; I spot-checked its weightiest figures with fresh starts.

## Outcome in one paragraph
The algebra and nearly all numbers hold. One headline does not: that light would stop without turning when the swap is
stronger than the hop. It rests on a one-voxel mean field; with one single contact kept exact it is gone at every swap tried.
Several headlines claim more than is shown: "light runs", "gains by turning / spreads by itself", "published since 2011".

## What I ran (own/)
- second.py: weak-swap sum. Pair of plain-pattern charge (hop -1) and empty place (hop -1 if excluding, +1 if plain).
  Per voxel -1.24536 s^2 against -1.08797 s^2 at M=4: difference 0.15739 s^2; 0.0776 at 4.5, 0.0486 at 5. Agrees.
  The voxel's own rule drops out because the source is a vector on a tetrahedral site and has no on-site part.
- recheck.py: floor without turning, own weights (centre store 7.5): N=10 -9.948117, N=9 and 11 -9.939589 a voxel;
  rest with turning -10.090717. Gap at least 0.1426 (saved script, better weights: 0.1442). "At least 0.14" is right.
  H = half the sum of all stars, each voxel once centre and four times neighbour, all charge numbers searched: rigorous up to Lanczos error.
- extra.py: smallest level >= M-|sum of phases| at every swap (H = tau_z(M-K)+anti-Hermitian part; real part of <v|D|v>).
  At M=4 only the zone centre, four levels, for every swap: one massless four-component electron. Partners lie at 2 hops and up
  (Wilson mechanism). M=4 is tuned; the theorem says nothing off it except a gap above M=4.
  Stiffness signed: M=3.5 -4.2e-3 ... -3.7e-7 (11,000-fold), M=4.5 -6.3e-3 ... -1.8e-6 (3,600-fold), M=4 -2.3e-2 ... -1.4e-3: only 16-fold.
- spread.py: block of four. Rest class -37.166; the quoted -42.332 is the class with half a turn through every two-contact ring.
  Such rings do not exist in the endless net, whose lowest pattern is rest. Not turning -36.839. In the rest class the gain is
  0.08 a voxel, not 1.37.
- tree.py: groups without rings (four and five voxels). Every further voxel that turns lowers the level, and more so if its neighbour
  turns: chain of four 0.137 then 0.172; tree of five 0.382/0.116 alone, 0.433/0.167 beside a turning one. So "spreading" holds in sign, at a tenth of the size.
- stab.py: does the medium WITHOUT turning, WITH own rule, run in step at M=4? Largest eigenvalue of tile response times contacts between tiles, all waves:
  tile of 1: 1.125, 1.25, 1.633, 2.449 at swaps 1.25, 1.5, 2, 3 (= Mc/4, the note's threshold)
  tile of 2: 0.978, 0.899, 0.914, 0.960, 0.979, 0.901 at swaps 0.5, 1.25, 1.5, 2, 3, 4
  tile of 4: 0.821, 0.832, 0.917, 0.985 at swaps 1.25, 1.5, 2, 3
  Below 1 = not in step. Iterating the tile of two from a finite wave (cmf.py) also ends at zero. Without the own rule my code gives the
  author's later table of section 9CI (1.06 and 1.38 for tiles of two), so the method is the same as his.
- limit.py: swap to infinity: eight patterns still have rest lowest (+0.015 and +0.028 times the swap). No ceiling among those eight.
- disp.py: electron's fourth-order terms agree with section 9AG's; the 1.5e-31 m limit reproduces by head (1.49e-31, hard emission).
- place.py: the formulas -2n, -sqrt((n+1)(n+2)), -sqrt(3) n, -(n+1) meet places.json to 1e-14.

## Line by line
Q462 holds (algebra). Q463 holds. Q464 holds. Q465 holds. Q466 fails in the last figure (0.372). Q467 fails in both clauses.
Q468 fails in speed as the author reads it (1.685 against 4s/3 = 2); against the electron's own speed at M=3 (1.633) it would pass.
Q469 holds, but no part could fail, and the stiffness is not tested at the balance. Q470 holds as a line about product states; the headline drawn from it does not.

## Faults
F1 high: "Light asks for the turning only where the steered swap is stronger than the plain hop" (living 9CH; note section 1). See stab.py.
   The author found the same effect for plain charges in 9CI and did not carry it back.
F2 medium: "light runs" (titles). No light in the model. Shown: no phase stiffness in a filled-band state at M=3.5 and 4.5; any band insulator does that.
   At the balance, where the light electron is, the fall is 16-fold only. "Can do it all": the note's own table has one link not joined and half spin put in.
F3 medium: "gains when its voxels turn", "spreads by itself", "take up by itself". The angle is a constant in H, not something that can move. Two Hamiltonians are compared.
   Neither note lists this under what counts against it.
F4 medium: block-of-four sizes (1.37 a voxel, 1.04, 1.92, 4.8) come from half turns in two-contact rings that the endless net has not. Not said.
F5 medium: "published since 2011". Levin and Wen, hep-th/0507118 (2005): a purely bosonic rotor model with massless gauge bosons and massless Dirac fermions, so electrons and light.
F6 low: "each rule alone costs, and only the two together gain" is wrong for the block in the same table: turning alone -40.24 against neither -37.57.
F7 low: the stiffness is negative (half a turn lowers the energy); the note prints it as positive.
F8 low: "three fail, each in one figure or one part": Q467 fails whole.
F9 low: not said: product of all contact signs = (-1)^N, so on a closed net with an even number of cells a side one unpaired electron always comes with disturbed rings (0.37 hop for the cheapest single contact). Pairs do not.
F10 low: the by-hand threshold (largest of three) is up to 0.9 % low for swaps between 1.5 and 1.8 (5.2075 against 5.1603 at 1.58).

## Directly verified / inferred / not checked
Direct: all nine lines' main figures, the floor at swap 1.5, second-order sum, one-electron theorem, counts, block classes, trees, tiles, string wave, rest rates.
Only the saved script (rerun by a helper): floors at other settings, table of rules on star and block, angle scan of the whole block, second half unit (section 6), string weights.
   I read that code and found no error; section 6 also follows by algebra.
Inferred: that no pattern of rings at all beats rest (own descents found none); that longer tiles stay out of step.
Not checked: "the charge's steady field moves the balance by a hundredth of a hop" (section 9AG), the string limit of 1e-10 (Kume and Hindmarsh).
Papers: abstracts only, as summarized by the fetch tool.
