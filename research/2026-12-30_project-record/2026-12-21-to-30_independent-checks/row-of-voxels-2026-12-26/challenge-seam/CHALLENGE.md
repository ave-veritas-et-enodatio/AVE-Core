# Challenge of the seam check (9PJ, 9CU). Own code in own/, reruns of copies in rerun/ (out1.txt, out2.txt)

## The point that decides: is the TIE across a wall even or odd when the wall is turned end for end?
"Tie" = everything that joins the two voxels: the bound halves, what the wall holds, and the state "a line is here".
p = +1 (even) or -1 (odd). Theta = +1 for ends that share places, -1 for ends that exclude.
- Ring of three turned over: p^3. It closes only if theta = p. (tie.py: S=1 bare wall -1.000; unit on wall +1.000; line odd +1.000; both -1.000.)
- Pair made on one wall alike on both sides, ends of ONE kind, loose halves S/2 each joined to J straight along n: trade gives (-1)^(S-J), n -> -n gives (-1)^J.
  Together (-1)^S for every J. So the pair is allowed only if p = (-1)^S. (tie2.py, S = 1, 2, 3.)
- Both together: theta = (-1)^S WHATEVER THE WALL HOLDS. For ends that are their own opposite the note's "only if" is therefore wider than the note proves.
- An end and an opposite end: the pair may change sign when + and - trade sides. Then p is free, and p = +1 lets ends share. That is where the checker's counterexample lives (its factor kap = -1).
Limits: lowest states of the row, pair straight across. Through raised states of the row a ring can close for sharing ends of one kind too
(neutral_ring2.py: pair move left in the lowest four states 3e-16, six orders nought; all states allowed: sum/sizes 1.000).
A direction t lying in the wall also evades it (inwall.py).

## The step in the text that is wrong
9PJ section 4, bullet 1: "The wall treats its two sides alike, so nothing there makes up for it." 9CU: "The wall is the same from both sides and the line has no direction. So ...".
A wall can be alike on both sides and still hold a state that is odd when turned: one quantum of its bulging to and fro, or one whole unit tied to both voxels.

## Simplest counterexample (SE-C9 repaired), oddline.py
The notes' own unit on every voxel, own bare arrows, own contacts, NOTHING on the wall. Only the state "line here" is odd. An end and an opposite end.
101 seams, both senses of light's line, share of the six orders left:
  line even: no exclusion 0.000 (1987) / up to 0.026 (even contacts), exclusion 1.000
  line odd : no exclusion 1.000, exclusion 0.000 / up to 0.026
SE-C9 as worded (half a unit on the end voxel, tied in) does not work: nothing is loose at the end. endhalf.py, levels above the lowest at 4, 6, 8 voxels:
whole unit on ends 0.509, 0.308, 0.202 (closing up); half unit on ends 0.844, 0.726, 0.651 (staying away).

## New: walls of unequal strength (uneven.py, uneven2.py)
9CU: "an uneven seam keeps up to 2.4 in 100"; "It takes no even seam ... whatever an end costs on each of the three voxels". All those runs have three contacts of EQUAL strength.
With even contacts by area times r squared (the notes' Q2079), 85 real seams whose walls lie within the notes' own 0.19 to 1.49:
  bare: median 0.013, most 0.189, over 0.024 on 26 in 100. True energies of the states passed: median 0.019, most 0.204, over 0.024 on 41 in 100.
  Walls alike on the same seams: most 0.014. The worst case repeated with the notes' own Piece moves: 0.1891.
The sense of what is left goes with the seam's shape (+ on about half). Rows of 1987: nought at any strengths. The main line (exclusion adds, plain nearly cancels) stands: with exclusion never under 0.58.

## Each point
- F1 partly. False without conditions, but the counterexample asks for ends with an opposite. The text says itself "so this is no proof that it must be so"; table row and heading do not.
- F2 partly. Pauli's abstract speaks of the relativistically invariant equation (read through a page reader). Vacuum output 500 of 500 hold without exclusion at 12 to 60 steps. light28 by hand: (E-g)^2-g^2 = E^2-2Eg, g at most 14, so it holds down to 28.
  The checker's substitute "the magnet g = 2 asks for it" is no better: sharing things can have any positive table K as levels squared, so K = (the electron's table)^2 gives the same levels and magnet,
  both states and a vacuum that holds, with moves over two walls. 9CU itself says "a look at patterns and no proof".
- F3 upheld. arg3.py rerun on 5, 6 and 8 voxels. And in print: Levin and Wen 2003, the note's own source for equation 4, section VI: an exactly soluble model on a cubic net, four states a site, ring terms that all commute, line ends that exclude.
- F4 upheld, wider: the list must say the wall adds nothing AND the line is even.
- F5 partly. Third way exists. But the published row vacuum is fully packed (every voxel always holds its unit) while the notes have "none in the others", and its authors work with "two inequivalent sign conventions":
  reversing ALL arrows is a name, the pattern is not. In the notes' hardware each seam's loop squares to -1 (values +i, -i), so an arrow vacuum cannot arise there by itself. The note cites both papers.
- F6 partly. The sentence is true as written (nature's rule). For ends of one kind the match is more than an accident of the hardware, see above.
- F7 upheld, low. commute.py: overlap = cosine. Conclusion of 6.1 stands (Q2085: +1).
- F8 upheld, low. Rerun: 0.621, 0.047, 0.028, 0.010; 26 in 100 seams over 85 degrees.
- SE-C1 partly (see F5). SE-C2 partly: the two senses are the two values of one global sign; even loops never change the parity of the number of lines, so "only even loops settled" is an even mixture, no third vacuum.
- SE-C3 upheld, sharper: see New. SE-C4 = F3. SE-C7 partly = F6; the restriction to foam is disclosed in 9CU ("It asks for a foam").
- SE-C8 refuted. Short proof: let a wall make c+_i (n.sigma i sigma_y) c+_j. Trading i and j turns n and trades two excluding ends: minus times minus. The table is symmetric, so no wall needs a side, all walls can carry +1, all seams are plus, on any net.
  9 corners in my rerun of the checker's script (18 in its own output, seeds may overlap): the four signs multiply to plus in all. Renumbering ports is a change of names (a sign for each pair of lines at the voxel).
- SE-C10 refuted as a fault. A ring has no ends, so its sign does not know what an end voxel holds. A half tied in at the end voxel leaves nothing loose, so the whole unit there is needed.
- Ways: unit on the wall: open. Arrows by themselves: closed in the notes' hardware, open only if every voxel always holds its unit. Even loops only: closed. Labels on seams: open and built in print. Direction in the wall: open by sign, but nought on Kelvin's walls and it turns over where the lopsidedness passes nought.

## Not done
Papers read through a page reader, not in full. No whole-foam vacuum with odd lines was worked. Exchange of ends in the odd-line hardware by hand only.
neutral_ring2.py: two of three random draws finished (both agree); the third was stopped by me.
