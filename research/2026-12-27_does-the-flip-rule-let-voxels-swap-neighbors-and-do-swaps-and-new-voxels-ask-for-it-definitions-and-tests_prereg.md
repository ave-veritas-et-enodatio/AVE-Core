# Does the flip rule let voxels swap neighbors, and do swaps and new voxels ask for it? Definitions and tests

**Date:** 2026-12-27, 12:42Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine,* written before any of its scripts was run. Paper only: signs at one place, levels of nets at rest before and after a change of neighbors. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

**Tags.** *Kind:* a rule at a corner, and what a change of neighbors asks of it. *Where:* one place, two to four corners; what the electron and the flicker make of it is a matter of the bulk. *How fast:* before and after, at rest. *How strong:* signs in full, levels in full for free ends. *Depends on the net:* the signs don't, the joules do.
**Inputs.** Planck's constant; light's speed; the electron's weight; for joules a voxel distance of $3.5\times10^{-29}$ m, the widest that light alone allows. *Working assumptions of Grant's:* no voxel has a state of its own (25 December); new voxels can form (27 December, 05:48Z).

## 1. What is asked

*Grant,* 24 December, 19:13Z: "if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?" That is the question this whole lane started from.

**Question 157r: does *Grant's* flip rule let voxels swap neighbors and new ones come in, and does it work the other way round, too: do swaps and new voxels ask for the flip rule?**

*My own step on question 154, not Grant's pick and not the coordinator's, who can both redirect it.*

**What the branch has already, so that nothing here is sold twice.**

- *Half a unit and exclusion, both or neither.* On a wall with an odd number of corners each of them alone makes the two ways round cancel (section 9CW; for ends on voxels section 9CU). On nets with even walls only, such as Kelvin's foam and the net of four ports, both rules were left open.
- *The reading rule hands one vacuum on to one vacuum,* on 15 swaps in foams, and on 29 swaps and 24 new voxels in small closed ones, by signs that hang on the seams right there (section 9CW, Q1871).
- *A new contact is set by its three rings* (section 9PA). *A new corner wants a ground and footprints that cost a little* (section 9MA).
- *A thought, not checked:* with half a unit of its own at each corner swaps would have to come in twos (section 9CY).

**What is new, if it holds:** the reason; that a net with even walls only is no way out as soon as one voxel comes in at a corner or two swap; that nothing else hands on without a trace; and what a trace would cost an electron.

## 2. Words, defined

- **Place:** the few corners that change. **Outer seams** lead into it, **inner seams** lie in it. **Walk:** the way of a line's end through the place, in by one outer seam and out by another.
- **A swap:** a seam shrinks to nothing and a wall with three sides opens, so two corners become three, or the same backward. **A new voxel** comes in *at a corner* (one corner becomes four), *on a seam* (no corner becomes two), or *in a wall* (no corner at all).
- **A seam's sign $\zeta$:** what it counts to pass one seam twice the same way. **A corner's sign $\eta$:** what it counts to pass one corner twice the same way, in by one seam and out by another. The flip rule is $\eta=-1$, sharing is $\eta=+1$. $\eta$ is also what counts when two ends trade places (*standard,* Levin and Wen 2003).
- **Footprint:** the pair of half units, tied to nought, that a step leaves on a lit seam.
- **Hand-over:** one fixed rule that takes every state of the old place with no end in it to a state of the new one and leaves the outer seams as they are. **Without a trace:** every walk through the place, by whichever inner way, counts after the change what it counted before.
- **Kind:** one kind of particle with its opposite, two spins. **Flicker:** its pairs that come and go. **Pair:** 1,769 J.
- **Pull, step, room, price:** as in section 9MF, tie by area. A seam pulls by half its triangle's area over the root of the rooms of its two corners, a step is 0.75 of that, and an end costs what its steps give back in the longest wave.

## 3. By hand, before the runs

**A seam with a footprint counts a minus.** Let a step from $v$ to $w$ light a dark seam with the strength $a$ times the tied pair $[v,w]$ and put a lit one out with the strength $b$. A tied pair of half units turns its sign if it is read from its other end, $[w,v]=-[v,w]$. If a seam's two ends are alike, the step from $w$ to $v$ is the same rule read from the other end, so it has the strengths $-a$ and $-b$. It is also the first step undone, which has $b^*$ and $a^*$. So $b=-a^*$, and passing twice the same way counts $ab=-|a|^2$: $\zeta=-1$. For whole units, whose tied pair is even, $\zeta=+1$.

**A walk over $m$ seams, with $m-1$ corners between them, counts $\zeta^m\eta^{m-1}=\zeta\,(\zeta\eta)^{m-1}$ if it is gone twice.** So how finely the way is cut does not show if, and only if, $\eta=\zeta$. *Half units then have to exclude each other, and whole ones have to share.*

**What a change of neighbors does to walks.** A swap has 15 walks. Six of them (between two seams of the same old corner) gain a corner and a seam, three lose one, six stay. A new voxel at a corner adds a corner and a seam to all six walks. One on a seam adds two and two, and one in a wall none. *So swaps and voxels at corners ask for $\eta=\zeta$, and voxels on seams or in walls don't, until they swap for the first time.*

**If $\eta=\zeta$ there is just one hand-over without a trace.** The walks of the new place, with every inner ring at plus, combine and trade like those of the old one: $P_{jk}P_{ij}=\zeta P_{ik}$, two walks that share one seam trade with $\eta$, two that share none or both plainly, and each counts $\eta$ if it is done twice. *So any box of corners whose inner rings are at plus is one large corner of the flip rule to everything outside.*

**If $\eta=-\zeta$ there is none.** An inner ring of three seams then squares to minus one, so it is a quarter of a cycle, one way or the other. A swap has two such ways, and a new voxel at a corner eight: all four walls the same way out (2), or two and two (6). A film run backward turns each into its opposite. *So each swap would leave a hand behind, left or right.*

**Corners of different sorts don't help.** Let each new corner choose its own sign $\eta_k$. A new voxel at a corner where ends share, with half units, asks for $\eta_i\eta_j=-1$ for all pairs of its four corners. No four signs do that, nor any three.

**With a loose half unit at every corner no swap can happen alone.** Ends come in pairs and footprints are pairs, so the number of half units in a closed net is even or odd as its number of corners is. A swap changes that number by one. Nothing that is unchanged when a film is run backward twice leads from an even to an odd number (*standard,* Kramers; Wick, Wightman and Wigner 1952). Swaps would have to come in twos, right beside each other. The gate of eight switches leaves nothing over, and a corner that is held by a ground doesn't either (section 9MA). *This settles the thought of section 9CY.*

**The rule for two ends at one and the same corner is washed out.** It is a rule of its own at one corner. After a new voxel has come in there, two ends that arrive by two seams stand at two different corners, and then $\eta$ counts. *By head:* where four corners stand for one, three in four places are apart.

## 4. The lines

*Signs, by script*

- **Q2487** (*can hardly fail*). For $\eta,\zeta=\pm1$ and all inner ways: the number of independent hand-overs without a trace is 1 if $\eta=\zeta$, for a swap, a new voxel at a corner and one on a seam. If $\eta=-\zeta$ it is 0, 0 and 1.
- **Q2488** (*can hardly fail*). With quarters of a cycle allowed, $\eta=-\zeta$ has 2 ways for a swap and 8 for a new voxel at a corner.
- **Q2489** (*can hardly fail*). Half units, each new corner with a sign of its own: in a place of corners that share none of the 8 (swap) and 16 (new voxel) choices works, in a place of the flip rule just one.

*What a trace costs an electron that shares*

- **Q2490, it decides whether the trace matters.** Net of four ports, one electron, steps by the pulls, one new voxel at one corner. With the flip rule its longest wave still costs nothing, to $10^{-10}$ pairs. If electrons share and leave footprints, the place weighs on it: its lowest level times the number of corners tends to between 0.3 and 1.5 pairs, whichever of the eight ways is taken. *By head:* 1 pair is $2\times10^{16}$ electron weights, so one such place in every $2\times10^{16}$ corners would double an electron's weight.

*Energy*

- **Q2491.** Two foams of 24 voxels, one evened and one as it fell, set in motion by lot, at least 20 swaps in all, flip rule, one light kind: at every swap that opens a wall the flicker lies lower right after it than right before, by 0.8 to 3 pairs in at least nine of ten.
- **Q2492.** A new voxel at a corner, at the moment it opens, at 40 corners of these foams whose middle lies well inside its four voxels' middles: lower by 3 to 10 pairs, in at least nine of ten.
- **Q2493.** If a swap happened at once, with no end in the place, the chance to find one kind's flicker in its lowest state is 0.3 to 0.85 in the middle of these swaps. For 24 kinds it is under 1 in 100.
- **Q2494.** One new seam with the wrong sign costs 0.3 to 1.5 pairs right after such a swap, in the middle.

*One rule for all*

- **Q2495.** Steps only, one electron and one positron, seams alike. At a corner where the two trade with a plus, while ends at two corners trade with a minus (the rival $(--+)$): seen from outside the sign is $+1$ for one corner, between $-0.2$ and $-0.8$ once one voxel has come in there, and under $-0.6$ once another has come in at each of the four new corners.

*What is written in advance about the books:* a round of swaps and new voxels that ends where it began takes in and gives out nothing. A recut that adds corners gives off what Q2491 and Q2492 say, for each kind, and nobody is known who takes it; its opposite takes as much, and nobody is known who gives it. Footprints that have to be tied anew cost what a footprint costs, nought to some 140 J (sections 9PP, 9MA).

## 5. How each is worked

`corners/co_recut.py`. *Signs:* the place's lit and dark seams as a vector, every walk as a matrix, all inner ways; the hand-overs are the null space of "first the walk, then the hand-over, is the same as the other way round". *Q2490:* boxes of 64 to 4,096 corners that repeat, one electron, the lowest level by linear algebra; new corners have a quarter of the old one's room, their triangles by geometry. *Q2491 to Q2494:* foams by section 9MF's own builder; all voxels drift along straight lines by lot, and the moment of a swap is found to 1 part in $10^9$; free ends (section 9MF), all ring signs at plus; the chance is an overlap of two filled seas. *Q2495:* all states of two ends on 4 and 16 corners.

## 6. What could fail, and how it is decided

- *Could hardly fail:* Q2487 to Q2489, and the first half of Q2490. They are worked by hand above and check my hand and my script.
- **Swaps and new voxels ask for the flip rule if Q2487 and Q2489 hold.** That answers *Grant's* question of 24 December for exclusion, on one condition each: that ends have half a unit, that each passed seam keeps its tied pair, that a seam's two ends are alike, and that a recut may leave no trace.
- **If Q2490 fails low** (the place weighs next to nothing), a trace of this kind is harmless, and "without a trace" is a wish of mine and no demand of nature's.
- *Ways round, known and named:* whole units share; a tie that is odd itself (section 9CU, V1 and V18) turns $\zeta$ over; an arrow on every seam does, too, and needs a lasting mark on voxels, which is against the working assumption; a vacuum with a hand; a new place that stays shut to electrons.
- *What it can not show:* that there are voxels; where the half unit comes from; what in a corner makes the minus; how long a swap takes; who pays.
