# Challenge of the crowd check on note 9CV

Own code in own/ ; copies of the saved scripts in rerun/halfties. Nothing was stepped in time, no engine was run.
Unit g = one bare ring move. "b lit" = the wall between the two electrons is lit and a, c are dark.

## Files
- vox.py, a1.py, b1.py: one voxel, own code (like spins only, so only states with up-spins outside are needed). au6.py: every choice of a, b, c for make B with one other line.
- loop.c: make A's loop state (norm = integral over a unit 4-vector a voxel of prod (1+z n.n')), with ring energy, order and mean swap. loopz2.c: the same family for bare lines.
- far.py to far4.py: exact trade on closed nets of 4 and 6 voxels with the hidden labels of the ends set by hand.
- closed.py, closed8.py, bare.py, bare8.py: two electrons on closed pieces of 4, 5, 6, 8 voxels, like against opposite spins. ownline.py: the same with a line out at two voxels.
- firm.py: corner of four voxels with finite firmness. cap.py: most ring energy a corner can keep under make A. pulls.py, even.py, vac.py: other pulls, unevenness, price.

## 1. The table and the starts
A, b lit: -1, 0, 1/5, 2/7; state by state -1 or +1 (1 minus and 1 plus; 2 and 3; 5 and 9). B, b lit: -1, -0.109, +0.115, +0.21; single choices are nought 19, minus 41, plus 35, between 6 in 100 at one other line.
A, b dark and a or c lit, no other line: +0.8. a, b, c dark and one other line: +0.5. All starts: A +0.415 to +0.435, B +0.21 to +0.25 from 2 to 35 lit walls in 100. So CROWD-1 holds.
Section 5 of the note does say that two electrons with lines of their own have at least one plus among three trades. Sections 1 and 4 and the picture do not carry it over.

## 2. Where ends begin to run
Same trial family for both tables, 432 voxels:
- bare lines, a cost for each lit wall: the best state jumps from 1 to 29 in 100 lit walls (ring/cost 0.23 to 0.24; the 9PL check has 0.252 to 0.256 and 27). So the family does reproduce the borrowed number, for the borrowed table.
- make A: order sets in at z = 0.36, some 5 in 100 lit (up to 8,192 voxels; the checker has 3 to 5). The best state passes smoothly or in small steps through that region. It takes a ring move of some 2.8 times the cost of a lit wall.
At 5 in 100 the note's own curve is at about -0.87. So its argument "gone where the electron begins to run" fails with the threshold that belongs to make A. Not the lowest state of a table, a family of trial states.

## 3. What the trade says about ends
Under make A each end carries a hidden label with two values. On closed nets with rings:
- two ends only (labels must cancel), like spins: the two ways, seen by the clean end state, have opposite signs (+4.76 and -4.72; +4.09 and -3.97; +6.63 and -5.84). Single starts give both signs, and b-dark starts give +1.
- four ends, labels of the two electrons cancel: opposite signs. Labels alike: same sign (+3.09 and +2.95).
- each electron paired with its own partner: three parts of the plus kind and one of the minus kind, mean +1/2.
So the checker's "exactly +1" is one arrangement of labels, not the rule for own partners. The conclusion that like spins HAVE a plus state, and that Pauli's rule fails if ends of make A run free, stands.
It also follows that a plus in a single local trade does not show that a wave shares: all 364 three-wall choices of make A are +0.8, and yet the wave of two lone ends is odd. "Exclusion asks for a minus in all three" (section 5) is enough but not needed. That is NEW-1.

## 4. Make B
Closed pieces, two electrons, steps as strong as ring moves: opposite spins lower by 0.82, 0.85, 0.80, 0.77 g on 4, 5, 6, 8 voxels (8 voxels: 487,936 states). Bare lines: like spins lower by 2.00, 1.79, 2.61, 2.38.
With a line out at two voxels: like spins lowest in 14 of 15 draws (steps ten times the ring moves), in 10 of 15 (steps equal). Make A on the same pieces keeps opposite spins lowest (9 of 9), as its labels are not free there.
So closed pieces with two ends alone look like exclusion for both makes. For B lines of their own bring sharing on small pieces. A far trade has not been computed. "Likely, not shown" is fair.

## 5. Price
- Corner: energies level at J = 1.48 g; 35 in 100 of the turning left at 1.5 g, 8.5 at 3 g, 4.2 at 4 g. Crowd: not computed by anybody.
- Make A in a crowd: loop state keeps 0.085; a corner keeps at most 0.1654 with an even number of extra lines at each voxel, 0.133 with two odd ones, 0.106 with four. So the true figure lies between 8.5 and 16.5.
- Quoted ties are 3.7 to 3.9 g (A), 2.3 to 2.4 g (B), 1.6 to 1.7 g (C).
- NEW-2: at 2.26 g the lowest level of make B differs between sets with the SAME number of lit walls by 1.3 to 1.6 g (standard deviation). By Q1862 half the ring energy is gone at 0.285 g. So make B needs its costs evened out by hand. The test note puts that in; the result note's list of what is put in does not have it. Make A as (J/2)S^2 has no such spread.

## 6. Disclosures looked up
- Section 9 of the note gives the lower price for A and B, not for C (6 to 10). Q1862's joules are in the test note and outputs only.
- Q1866: saved table has make A, 10 of 10. Not in the note nor in the living document. Make B is reversed in 12, 11, 16 of 20. These are read from spins, so the solver's missing copies (RR-1) do not touch them.
- Test note, section 4: make A may hold its ends together. The result note does not repeat it.
- Ryu 2009 (arXiv 0811.2036), read through a page reader: ordinary four-state sites on the diamond net with emergent Majorana fermions. So "however they are tied" is too wide as a general sentence. The note names this in sections 8 and 12.
- For the cut-down SU(2) table in three directions I found no published statement on whether it holds its ends (arXiv 2610.36608 does not say).

## 7. Not checked
The flat toy of 18.9 million states (read only). Section 3 by own runs (I read ht_dark.py; the rank count holds). A far trade for B. AU-7.
