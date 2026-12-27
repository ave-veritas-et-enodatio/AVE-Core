# Do the corners of a new voxel take on the rule by themselves? What a wound-up corner may cost. Definitions and tests

**Date:** 2026-12-27, 00:17Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, written before any run with a cost. Paper sums only. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

**Tags.** *Kind:* how a corner of a foam gets its sort. *Where:* the cost is local, one corner; which sort wins is a matter of the flicker all around. *How fast:* at rest; how long a corner takes is not asked. *How strong:* in full, one kind of particle on small pieces; many kinds by hand and on one very small piece. *Depends on the net:* seams that meet at 109.47 degrees.

## 1. What is asked

*Grant*, 24 December, 19:13Z: "if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?" And 25 December, 18:39Z: "what if the bonds are fixed orientation/phase, and they remember the twist, but converge with 2 full rotations?"

Section 9CX (question 157c) took a corner as a plain body that hangs on its four seams, sits in one of twelve ways, and remembers one full turn, as anything on strings does (*standard*, Dirac's belt). Each crossing clicks it on by a third of a turn. Such a corner is of one of two sorts: home after one full turn, then electrons share, or home only after two, then they keep apart. The vacuum lies lowest if all corners are of the second sort. **But a wound-up corner cost nothing there, and so each corner kept its sort for life.** A new corner that comes in at rest is then an even mix of both sorts, and stays one. *The rule would not spread to new voxels.*

**So let being wound up cost something.** *Question 157i, first part: does a new corner then take on the rule by itself, how much may the cost be, and does the rule still hold?* A step in question 154, what in a voxel keeps two electrons from sharing a place? *My own step, not Grant's pick and not the coordinator's.*

## 2. By hand, before the runs

**Which seams are lit fixes how a corner sits.** With no seam lit, or all four, it sits at home. With one or three it is a third of a turn away, with two half a turn. What is left open is one bit, a full turn more or not. The same place can then be reached the short way round or the long way: 0 or 360 degrees, 120 or 240, and 180 or 180.

**The cost.** Nought at rest, T for one full turn, and by the angle in between. Two laws, to see what hangs on it: *cos,* $T(1-\cos\frac\theta2)/2$, the simplest that tells 360 degrees from 720; and *square,* $T(\theta/360^\circ)^2$, a plain torsion spring.

**What it does.** The full turn is worth +1 in the one sort and -1 in the other. A cost that tells the two ways round apart is therefore just what turns the one sort into the other. *So with any cost at all a corner can change its sort.* And a corner of one definite sort is wound up half the time, so it costs $T/2$ on the mean (exactly, with the law cos).

**How much of the wrong sort is left.** Let $\delta$ be the least that a corner of the wrong sort costs the vacuum, per such corner and kind of particle. The lowest state with the cost can't lie above that of the all-good vacuum, $nT/2$ higher for $n$ corners, and the cost itself is never negative. With $N$ kinds, which all pull the same way (section 9CX), the share $p$ of the wrong sort is at most
$$p\le\frac{T}{2N\delta},\qquad\text{and for small }T\quad p\approx\frac{T^2}{16\,N^2\Delta^2}\ \text{ at the most,}$$
with $\Delta$ the cost of the first wrong corner. From section 9CX's numbers on four corners, price 3: $\Delta=0.415$, $\delta=0.258$ pairs. So $p\le1.9\,T/N$ and about $0.36\,T^2/N^2$ at the most, T in pairs. *With 24 kinds, before a tenth of the corners is of the wrong sort, a full turn may cost 1.2 pairs, 2,200 J at the widest voxel, by the strict limit, and about 12 pairs, 22,000 J, by the second formula, which is good for small shares only.* (For the law square both are upper limits as well: its mean cost is less than $T/2$, and it mixes the sorts no more.)

**A trail.** With the law cos the cost, averaged over both ways round, is the same for every pattern of lit seams. So in a vacuum of one sort an electron's trail costs nothing at first order. With the law square corners with lit seams are cheaper than those with none, by about a quarter of T.

**When it is large.** If T is much more than all else, a corner can't be wound up. An electron still gets through (two lit seams cost the same both ways round), but a second one that goes the same way would have to wind the corner up. *What a trade counts then I can't say by hand.* The flicker still favors the second sort wherever it can heal a wound-up corner, so I expect a minus at every cost, smaller and smaller.

## 3. How it is read off

*The share of the right sort:* how much of the lowest state has corner c home only after two full turns, 1 at no cost, 1/2 if the corner is frozen at rest. *The trade:* two electrons, both up, stand at two corners of a three-cornered wall, the third is empty; three crossings let them trade places, beside one electron alone that goes round by the same three (section 9CY). Ends that share count 1, ends that exclude -1. *Definite:* how much the ring round one wall, taken by one electron alone, still has one value; 1 at no cost.

## 4. What I had seen

- No run with a cost, of any size, on any piece.
- *At no cost,* to try the script (`co_twist.py`): four corners, price 3, no electron more: -4.107173 for the piece, all corners of the second sort; two electrons more: -1.346242. Both are the levels of ends that exclude, to six digits.
- From question 157c, no cost, on four corners: -1.0268, -0.9230, -0.8661, -0.8142, -0.7689 pairs a corner with 0 to 4 corners of the first sort. On the net of four ports with four corners: -1.572 with none, -1.302 with all four.

## 5. Words and what is put in

*Unit:* a pair, 1,769 J at a voxel distance of $3.5\times10^{-29}$ m. Step 0.75, price 3, one kind of particle and its opposite, two spins, unless said otherwise. *Four corners:* six seams, four walls of three corners. *Four ports:* the net of four ports with four corners, eight seams, all rings even. *One wall:* three corners, two seams at each. **Put in:** a body at each corner that a crossing clicks on by a third of a turn, always the same way round; that it remembers a full turn; what that costs; half units with footprints along the seams, and with them a quarter of a cycle for each crossing; a minus for two different ends at one corner, never two alike there.

## 6. The lines, fixed before any run with a cost

*Which decide:* **Q2440 and Q2442.** *Which can hardly fail:* Q2445.

- **Q2440, it decides.** Four corners, both laws, a cost of a quarter and of half a pair for a full turn: every corner is of the second sort to at least 0.90 in the vacuum's lowest state.
- **Q2441.** The same at one pair: at least 0.75. At eight pairs: less than 0.75.
- **Q2442, it decides.** Four corners, two electrons more, both laws, at a cost of 0.25, 0.5, 1, 2, 4 and 8 pairs: two that trade count a minus on every wall, both ways round.
- **Q2443.** The same at 0.25 pairs: at least 0.9 in size, and the ring definite to at least 0.85. At 0.5 pairs: at least 0.8, and to at least 0.6.
- **Q2444.** The net of four ports with four corners, both laws, at 0.25, 1 and 4 pairs: the share of the second sort falls with the cost, is at least 0.9 at 0.25, and stays above one half.
- **Q2445.** Every share of the wrong sort in these runs is under the strict limit $T/2N\delta$ of section 2, where that is below 1.
- **Q2446.** One wall, one kind and two kinds of particle: with two kinds a cost of 1 pair leaves less of the wrong sort than one kind does at 0.5 pairs, or the same to within a tenth of it.

**What would change.** *If Q2440 and Q2442 hold:* a corner need not be of the right sort from the start, and need not be free to wind up at no cost. New corners take on the rule from the flicker around them, if something takes the energy they give off. *If Q2440 misses:* the cost has to be much smaller than the flicker, and that becomes a demand on the hardware. *If Q2442 misses:* above some cost electrons share, and the rule hangs on a soft corner. *Either way:* no part of a foam is named that clicks, the minus for two different ends at one corner stays put in, it is no support for voxels, and a second reader goes over it.

*Energy.* Vacua at rest are compared, nobody pays. *Stored:* a corner of one definite sort is wound half the time, $T/2$. *Out:* a corner that comes in at rest is half of the wrong sort; when it settles it gives off about half of what a wrong corner costs, $N\Delta/2$, 370 J for one kind and up to 24 times that for all. *Where that goes, and how long it takes, is not asked here.*
