# Independent check of "Does exclusion come by itself?" (lines Q471 to Q478, living document section 9CI)

Order kept: test note, own work (own_verdict.md), saved scripts and outputs, result note, living document. Own code is in own/, copies of the saved scripts in rerun/.

## In one line
The central estimate holds by my own code (plain hard-core bosons lie about 0.15 hop a voxel above the fermions at s=1.5, M=4, and no superfluid or other order that could undo it shows up),
but the statements on the closed block of four ("no hill", "the first voxel gains at once") are an effect of the signs around its short closed ways, and "comes by itself" says more than an energy comparison.

## The question in standard words
Diamond lattice, 4 orbitals a site, half filling, h = M tau_z + sum_j(-tau_z + i s tau_x c_j.sigma). Plain = hard-core bosons with these frustrated hops. Both rules = the same hops for fermions
with static Z2 signs on the contacts (each turning seat carries the Clifford algebra of the four ports, since c_j.c_k=-1/3). Extra seat states only label sign patterns; no other sign pattern lies lower
(a random pattern -10.04, one flipped contact +0.37, none -10.0907). So the fermion state is compared at its best and the local spaces are fairly matched on the endless net.

## Own numbers for the plain vacuum, M=4, s=1.5 (fermions, exact: -10.0907)
- Linked sum, own code: 1..5 contacts, 5+ring: cube axis -10.2275 -9.8332 -9.9393 -9.9062 -9.9137 -9.9093; port -10.2739 -9.8351 -9.9750 -9.9200 -9.9409 -9.9353. Saved: ... -9.9175 -9.9130; ... -9.9438 -9.9381.
  The 0.003 between us is my looser stop: my 61 and 86 levels with 5 contacts lie 1e-5 above theirs and 408 of them count for a voxel. Their figure is the better one.
- Closed 4: -9.923, -9.985 (2+2 nets), -9.958/-9.952 (3+1 nets). Closed 6, four phases a direction: -9.938 to -9.946 (port), -9.921, -9.952 (cube). Closed 8 (cube of four cells): cube axis -9.9140 at the special
  phase, -9.9119 as mean of the eight sign choices; port -9.9367 at the special phase. All ways together: 0.13 to 0.18 above the fermions, best value 0.155.
- So the finite-size error of the closed nets is some 0.01 to 0.03, against 0.14 to 0.17. Averaging over phases is exact only for fermions; for bosons it proved good here because the plain vacuum is gapped (one more charge costs 3.00 on 8 voxels, free 3.00).
- Strict bounds: floor -10.95 (mine, simple star), ceiling -9.05 (closed rings of six joined by a product). Nothing strict settles the sign. The note says so.

## Is a superfluid or another order lower at s=1.5?
No sign of it. Product states with cells up to 128 voxels and any complex texture: -8.200. Tile of 4: answers 0.974 to 0.985 (theirs 0.9845, rerun, same). Closed ring of 6 as a tile: 0.873 (s=1.5), 1.117 (s=2). So larger tiles order less.
Tree states with no number fixed: D=8 gives -9.884 with order 0; started from the ordered state the order dies. Phase-averaged 4, 6 and 8 voxels stay 0.13 to 0.18 above; 8 voxels at six kinds of phases lie between -9.80 and -9.97. At s=2 closed 8 gives 0.25 to 0.28 above the fermions, more than the 0.18 of the note.

## The lines
Q471 holds (0.168 saved, 0.171 mine). Q472 holds as sums (0.0216, 0.064, 0.116, 0.184). Q473 holds (0.173, 0.116, 0.084, 0.063). Q474 fails (turning alone 0.17 to 0.34 below by the sum, which swings by more than a hop).
Q475 holds (0.0255 at 4 contacts by my code; saved 0.026 with 5 and ring). Q476 fails in its second half (0.0255 against 0.0222). Q477 holds as worded. Q478 fails (0.179; block -1.035). All reported verdicts are right.
By hand and script: to second order in s turning alone equals both rules on the endless net to 1e-5 (own pair problem, which also meets exact levels on small open trees where they differ), plain lies 0.1574 s^2 above. Confirmed.

## Faults
F1 (medium) The closed block of four. Its plain level -37.573 is taken with the same sign on all contacts. Charges can circle it in two steps, and with other signs round these closed ways the plain level is -42.332021, equal to six
decimals to the level with both rules (-42.332021). Turning voxels are free to pick such signs, plain ones are not. From the plain level at its best signs the first voxel COSTS 1.60, the way with all four opened climbs 1.55 at 60 degrees,
and the end gains nothing. So "on a tight closed block there is no hill and the first voxel gains at once" (result note, In short; 9CI; also "gain of section 1 is larger on the block") shows sign choice, not the gain of exclusion.
With closed nets of four averaged over phases, opening all voxels to 60 degrees costs 0.25 hop FOR EACH VOXEL (-9.719 against -9.970), so the endless vacuum has a hill that grows with its size if all open together; the note does not say so.
F2 (medium) "The sum misses it by 0.012 to 0.055 hop a voxel" (result note, section 5). For the four-contact row of its own table the miss is 0.133 at s=2 (-11.1739 against -11.3065) and 0.087 at M=3.5 (-9.2678 against -9.3546).
F3 (medium) Title and headline "exclusion comes by itself". What is compared is the lowest level of two media. No way there is shown, the same note finds a hill and a seed of tens of voxels, the ability to turn, half units, the third of a turn and one place for one
charge are put in, on one voxel built for it. The test note defines the phrase as "lies lower", and the title is hedged, so the numbers hold and the words claim more.
F4 (low) "The gap goes from 0.145 to 0.136 from four voxels to six" is a coarse grid of two phases a direction. With four it is 0.148 (port), and 8 voxels give 0.155. Unsaid too: only 2+2 nets (3 of 7) and 2+1+1 nets (6 of 13) were used; the others give 0.13 to 0.14.
F5 (low) At s=2 a mean-field gain counted from a lone tile (-9.34) is set against a gap between closed nets (-11.12). They are not the same kind of number and cannot be subtracted. The error is on the cautious side.

## What only the saved scripts show
The patch table (its rough size, some tens of voxels, fits my own 0.14 and 0.24 for one voxel and 0.155 for the inside), the search over directions, the 20-degree table, "two charges is the best number".

## Verified directly / inferred / not checked
Verified: every level behind Q471 to Q478 by own code (Q474 and Q475 at 5 contacts only at s=1.5 cube axis), all block and star levels, weak-swap figures, tile answers (rerun and own), own-rule floor 0.144 (rerun).
Inferred: that no long-range order beyond 8 voxels lies 0.15 lower; that the endless sign is as estimated. Not checked: 9CH figures other than these, light in a superfluid (standard), Pauli's and Dirac's reasons (standard), the picture, sections 9CG, 9CH and 9HE as such (other steps).
Published: Nie, Katsura, Oshikawa say what is said of them; they PROVE reversal for some lattices by cluster floors. The spin-2 state on the diamond net is reported disordered.

## Reruns of saved scripts (copies in rerun/byitself, outputs in rerun/byitself/out)
sum plain 4 1.5 with 4 contacts, instep 4 1.5, closed 3 plain 4 1.5 with 2 phases, floor own 4 1.5: all run and meet the saved or quoted figures. The same closed nets of six with 4 phases by their script were stopped for time; the 0.148 in F4 is from my own code (own/run6.out).
