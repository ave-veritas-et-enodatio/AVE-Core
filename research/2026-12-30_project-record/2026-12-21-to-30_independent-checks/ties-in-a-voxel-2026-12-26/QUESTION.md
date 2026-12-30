# The question, with its words fixed, and no answer in it

(Compiled by the reader who runs this check. Definitions are those of the notes; nothing here says what was found.)

**Picture.** The vacuum is a foam of "voxels". For numbers take Kelvin's foam: voxels on the points of a body-centered cubic lattice (cube edge 2), each with 14 walls, 6 square ones to the neighbors along the cube's edges and 8 six-sided ones to the neighbors along the body diagonals. 7 walls and 12 seams for each voxel. Three voxels and three walls meet at every *seam* (edge of the foam), four voxels and four seams at every *corner*. A wall is also called a *port* of each of its two voxels.

**The line.** Every wall is *dark* or *lit* (crossed by a line that counts only odd or even). An *end* sits on a voxel round which an odd number of walls is lit. An electron is such an end and also carries a charge. With no end on a voxel an even number of its walls is lit.
- *Ring move:* the three walls round a seam change over together, lit to dark and dark to lit. A bare ring move has strength 1 and pulls the energy down when all configurations have the same sign.
- *Step:* an electron's charge goes from one voxel to the next through their common wall, and that wall changes over. At most one electron on a voxel.
- *Pair:* an electron on one side of a wall and a positron on the other appear or vanish together, and that wall changes over. (Left out in the pieces that the notes compute; to be thought about here.)

**The halves.** Every lit wall brings two *half units* of turning (things with spin 1/2), one on each of its two sides. They are ORDINARY: two of them, and also two charges, change places with a plus. A wall that becomes lit brings its two halves in one fixed common state, a *tie across the wall*: either *plain*, they cancel, eps_{ss'}/sqrt 2, or *turned*, the same after half a turn of one of them about the line d that joins the two voxels, (sigma.d eps)_{ss'}/sqrt 2. A wall that goes dark has to find its two halves in that state (overlap).

**The pull inside a voxel.** Each voxel pulls on the halves at its own lit walls and stays in its lowest level; if that level has several states, all are kept. With an odd number of lit walls one half unit is left over: that is the electron's spin. Three *makes* are defined:
- (A) plain ties, all alike: the pull is (J/2) S², S the whole turning of the voxel's halves. The lowest level is S = 0 for an even number of lit walls (1, 2, 5, 14 states for 2, 4, 6, 8 halves) and S = 1/2 for an odd one. Walls plain.
- (B) plain ties, near first: the pull is minus the sum over pairs of ports of w_ab times the projector on "a and b cancel", w = 1/distance², ports on a ball of radius one. Walls plain.
- (C) turned ties, all alike: the same with turned ties between ports a and b (about the line that joins them) and turned walls.
Ring moves and steps are then the bare ones with the overlaps of these states.

**Words.** *Share:* two electrons in one lowest wave can be alike in spin (three states, like things that obey Bose's rule). *Exclude:* they can not (one state, spins opposite, Pauli's rule). *Trade through one voxel:* one electron on the voxel, one beyond its wall b, like spins. First way: the first leaves by a, the second comes in by b and leaves by c. Second way: the first leaves by c, the second comes in by b and leaves by a. Both ways end with one electron beyond a and one beyond c and the same walls lit. The trade is the overlap of the two results divided by their size: -1 as for things that exclude, +1 as for things that share. The voxel may have other lit walls m times two that take no part.

**What is asked.**
1. Can such halves and ties make two electrons exclude each other, with no minus put in by hand anywhere? For which ties across the walls, which pulls inside a voxel, with how many other lines through the voxel, with and without pairs?
2. More widely: which kinds of hardware (local, ordinary parts; things at the walls, things in the voxel, things at the seams) can make the ends of a line exclude each other in a vacuum in which ends run free, and which can not? What is the least that a maker must have?
3. What does the one-voxel trade say, and what does it not say, about whether ends share or exclude in a whole vacuum?
4. On small pieces (four voxels round a corner: 6 walls, 4 seams; five with two corners: 9 walls, 7 seams; six round a square wall: 13 walls, 12 seams), with strengths of ring moves and steps drawn at random between half and three halves of their mean: do two electrons have one lowest state or three, and what does an extra minus by hand for every trade of two charges do?
5. What does it cost: how much of the bare ring moves' energy is left, how firm must ties inside a voxel be to win against ties across walls, in units of 903 J, the cost of a whole unit of turning on a voxel at a voxel distance of 3.5e-29 m?

**Background that may be used, from earlier checked steps:** a light electron on a net (energy² = cost² + pair², with its positron) needs ends that exclude: with ends that share, the pair term lowers instead (energy² = cost² - pair²) and the vacuum runs away. Ends run free only where rings of lit walls form and part everywhere; in one table (a fixed cost for each lit wall, a ring move against it) that is from some 27 in 100 lit walls on, in a jump. In the newest table some 35 to 40 in 100 are lit. A rule that would do, by hand: a crossing at port a counts minus for every lit wall that comes before a in a fixed order of the voxel's ports (Levin and Wen 2003).
