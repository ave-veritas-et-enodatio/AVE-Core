# Own answer, written before opening any note but QUESTION.md

**Main question: can ordinary halves with ties across walls and a pull inside each voxel make ends exclude, with no minus put in?**
YES, under one condition: no voxel ever carries more than two lit walls (one line), and the ties cancel (plain).

Counterexample to any "it cannot be" (cap2.py, cap2b.py, net.py):
- plain ties across all walls; inside a voxel the pull makes the two halves cancel; the voxel does not admit more than two lit walls
  (a cost that counts its own lit walls; local, ordinary, no sign).
- pieces of 4, 5, 6 voxels, all configurations: the signs of ALL ring moves and steps with 2 and 4 like electrons fit ends that EXCLUDE
  (one free sign per state, per seam and per wall), and do NOT fit ends that share. 30/117/610 states.
- vacuum not frustrated: lowest level = level with every sign helping (-0.6614, -0.8591, -1.0120).
- two electrons: one lowest state in 58 of 58 random draws. With an extra minus by hand for each trade: three appears in 17 of 58.
- same net with all ties turned about ONE axis (ud+du): fits SHARE only. So the kind of tie decides.
Proof. Write the half at wall w as f+_{w,s}. A tie is an even object, so ordinary halves on lit walls = one f per lit half, no sign lost.
On a voxel with 0,1,2 lit walls the lowest states are |0>, f+_a,s |0>, (cancelling pair on a,b), the last symmetric in a<->b in this
language. So P f+_{w,s} P = (wall turns lit) x c+_s x (1 or 1/sqrt2): one genuine Fermi pair of modes c per voxel, positive sizes.
c+c+c+=0 is why it stops at two lit walls. Halves with k states and cancelling ties: same proof up to k lit walls (c_kstates.py: k=2,4,6
all trades exactly -1). So 14 lit walls need halves with 14 states or more (e.g. 4 two-state halves on each lit wall side: 16).
Ends run free with such lines (worm.c, at rest, equal weights x per lit wall): from about x=0.09, some 3.5 in 100 walls lit; not 27.
Not shown: that the BARE ring moves alone (strength + overlaps, 10 to 16 % of the bare energy left) give that vacuum, and not another.

What is impossible (short proof): single two-state halves, plain ties, and voxels with THREE lit walls admitted on equal footing.
w_a = tie(b,c) x loose half at a, etc., cyclic: w_a+w_b+w_c = 0. Starts {a} and {c} (middle wall b) need <w_a|P|w_b>, <w_b|P|w_c> > 0 for the pull's
projector P, start {a} with middle c needs <w_a|P|w_c> > 0; sum of the three rows with <w|P|w> >= 0 forbids it. Same for the four pairings (d with a, b, c):
v1+v2+v3=0, so for no state (or mixture) of 4 halves are all three trades minus. Each "no" is "not always", never "nowhere".

Shortest true reasons: walls' parts commute, so with the pull acting only at the end every trade is exactly +1. The pull BETWEEN crossings is
what can turn the sign, and two crossings then no longer act independently. So "they commute, therefore share" is no proof for tied halves.
One voxel trade, make A: start with a or c lit only +1, with b lit only -1 (the line between the two electrons), start on a fourth wall +0.5. So one-voxel trades do not decide.

(a) Two routes: pair route / step route = +1 for share, -1 for exclude (a_routes.py), if pairs and steps have wall parts of one sign.
With fixed signs f_w of the pair part: share gives f_p f_q, product round three walls +, so never minus for all three (2 of 3; 4 of 6; 49 of 91).
With a pair part that reads whether its OWN wall is lit (sign turns): minus for all pairs of walls when both are dark or both lit, plus when one is lit.
So minus at an empty voxel for 14 walls is possible with ends that share. Cost: averaged over a vacuum the pair term keeps (dark - lit); zero at half lit, about 0.25 at 37 % lit.
It changes nothing about whether ends share: no light electron from it. Direction of charge gives nothing (all walls of one voxel get the same).
For the capped plain ties the natural pair is, in the exclude language, of the reading kind, strength (dark - lit) >= 5/7: raises energy^2. Derived; the small pieces do not show it.

(c) If turning symmetry is given up (each half pinned) and the tie is one plain product state, unique states psi_L with exactly the fixed-order signs exist
(n = 2..5, smallest crossing .575 .507 .437 .392). With cancelling ties across the walls (n>=3, all sets of lit walls) not exactly.

(d) Known: Levin-Wen 2003 (triple needs an ODD number of clashing pairs), Ryu diamond, Kitaev nets in 3D; pyrochlore quantum dimer liquid of ordinary
spin-1/2 with plain singlets: fermionic spinons in 3D from the rearrangement of dimers (arXiv 1503.07271). A general "cannot" contradicts the last.

(e) Makers: reading other walls; a clashing part in the voxel: 14 walls 64 states (groups 13+1 or 7+7), not 128; 4 walls 2 states (1,X,Y,Z), not 4;
capacity limit k with cancelling ties; pinned marks; the end's charge itself; a second line with a flux end (dyon) or a framed line (twist counts -1).
A list of "two kinds and no more" is not complete. A minus by hand on top of plain ties with few lines gives ends that SHARE.

Correction made before opening the result note: for capped plain ties the coherent pair part is (weight of walls with both voxels empty) minus (weight of lit walls),
not (dark - lit): a pair can be made at a dark wall only if both voxels carry no line. It passes zero at some density; "at least 5/7" above is wrong.
