# Can voxels be plus and minus in turn? The sponge of walls between them: does it keep one light electron, what gives that electron weight, and how many voxels may have the wrong sign?

**Thickness, in one sentence:** the wall's thickness is the distance, straight through a window from a plus voxel into a minus voxel, over which the vacuum's bias goes from its full plus value through zero to its full minus value.

Two other lengths have been called by that name and are kept apart here. The **depth** $\lambda=\hbar v/M_0$ is how far a wave held on the wall reaches into the voxel on either side. The **distance to the next flip** is how far it is from one place where the bias passes zero to the next one. In the closed shield of section 9XA "thickness" meant this last one. In a sponge it is about one voxel.

**Date:** 2026-12-25, 19:20Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Paper only: levels of fixed patterns, counts and sums. No engine, nothing stepped in time, no file on `main` edited, no claim minted.
**Comes after:** `research/2026-12-25_a-line-that-ends-inside-a-closed-shield-leaves-one-wave-near-nought-on-each-face-whatever-the-shape-but-the-halves-belong-to-the-wall-and-the-whole-weighs-as-much-as-a-voxels-own-level-so-they-are-not-an-electrons_result.md`, commit `f9300de`, section 9XA.

**Whose ideas.** *Grant's*, typed on 2026-12-25: that a wall may have a thickness, "yes, but what do we mean by thickness, thickness of what?" (18:51Z, a yes to testing it, no ruling on question 46); "this looks like it's pos and neg displacement" (18:53Z); "the voxels creating this sponge, where each voxel is a material at the same potential is starting to feel like the missing piece" (18:56Z); "relative to neighbors makes sense", "can it only be opposite of it's neighbors?", "due to port coupling?" (18:59Z); "maybe the effective bulk model is opposite of neighbors, but a more complicated relationship due to number of ports/neighbors changes that locally?" (19:01Z). The order of work, the ordered case first and then local misfits, is the coordinator's. The model below is mine.

**Tags.** *Kind:* an electron's wave in a vacuum whose bias has a sign from voxel to voxel. *Where:* bulk, the sponge runs through all of space; the misfits are local, one voxel. *How fast:* from rest up to one beat per voxel. *How strong:* the wave is small signal, the bias is large signal and held fixed. *Depends on our net:* tried on four sponges, so that it can be seen what does.
**Inputs.** Planck's constant; one top speed $v$ in both kinds of voxel; the strength $M_0$ of the bias inside a voxel; the spacing $s$ of voxels (3.5e-29 m where a number is asked for); an electron's weight. Ratios come out in beats of one voxel, $\hbar v/s$.
**Put in, and said openly.** Each voxel has a sign of its own, and it stays. This steps outside the working assumption "no voxel has a state of its own, only the whole". The wave has two halves and two spins to begin with; they do not come from the sponge. The bias here is not the measured 174 GeV one, which has one sign everywhere and is seen to be small beside a voxel's beat.
**Energy.** Stored: in the walls, the same with an electron or without; in the electron, its rest energy. In and out: nothing is driven here. What pays for a gap in the electron's levels: a difference between plus and minus, and nothing else, if Q1630 holds.

## 1. The thing itself

- **The bias** is $M(\mathbf r)=M_0\,s(\mathbf r)$ with $s=+1$ in a plus voxel and $-1$ in a minus voxel. It says how fast, and in which sense, the left half of the electron's wave is turned into the right half. $H=\boldsymbol\alpha\cdot\mathbf p\,v+\beta M(\mathbf r)$.
- **The sponge** is the surface where the bias passes zero, that is, all windows between unlike voxels.
- **Four ordered sponges:** (D) the four-port net, each voxel grown until all space is filled, with 4 large windows (the ports, to unlike voxels) and 12 small ones (to like voxels); (K1) and (K2) the two orderly patterns that I expect in Kelvin's foam, Q1625; (G) the three-port net together with its mirror image, one plus and the other minus, brought up by the thread on Volume 9 at 19:12Z, whose wall is close to the surface named gyroid.
- **Share of space** of plus and minus: $p_+$, $p_-$. **Imbalance:** $p_+-p_-$.
- **A misfit** is one voxel with the wrong sign. A **swapped pair** is two neighbors that have changed signs with each other.
- **A corner in order** is one where two of the four voxels are plus and two minus.

By head, before any script. (a) Turn the whole pattern inside out about a point in the middle of a window. If plus and minus change places, that turning takes $H$ into $-H$. Then the number of waves that must sit at exactly zero is the same as with no bias at all: four, whatever the strength and the shape. That is one weightless electron: a left and a right half with two spins each. (b) All four are even under this turning. So the left and the right half have the same density at every point: they sit on the same walls and not on two sides. (c) On a flat piece of thin wall the wave runs along it only. Averaged over all lies of the wall the speed is two thirds of $v$, and the weight is the wall's mean bend (section 9AQ).

## 2. The lines, fixed now

- (Q1625): "in foam a voxel can not be opposite to all its neighbors, for three voxels meet at each seam; the best is a corner in order. In Kelvin's foam, 14 neighbors, that can be had at every corner at once and in exactly six ways: two of one kind (K1: 8 unlike neighbors, 6 alike) and four of another (K2: 10 unlike, 4 alike, and the 4 alike ones sit as the four ports do)"
- (Q1626): "in the Weaire-Phelan foam and in foam without order it can not be had everywhere, because a window between unlike voxels needs an even number of sides: the best share of corners in order is 60 to 90 per cent there"
- (Q1627): "each of the four ordered sponges keeps exactly four waves at zero at rest, whether a voxel is 1 or 12 depths across; the next beat at rest lies over 1 $\hbar v/s$, and nowhere else in the zone, from a quarter of the way to its edge on, does a wave come under 0.3 $\hbar v/s$"
- (Q1628): "this electron runs equally fast in every direction, to 1 per cent at a twentieth of the zone, at 0.95 to 1 of $v$ for voxels one depth across, falling to 0.60 to 0.75 of $v$ for twelve"
- (Q1629): "its left and its right half have the same density at every point, to 1 part in a million, and every wall carries its share by area to 25 per cent; so the two halves are not on two faces"
- (Q1630): "the depth has no say in the weight, and neither has the thickness: with voxels 1 to 12 depths across, and with walls from sudden to one voxel thick, the four stay at zero to 1e-8 of $M_0$; thicker walls only make the electron faster"
- (Q1631): "weight comes from imbalance and in step with it: weight $=\mu\,(\hbar v/s)(p_+-p_-)$ with $\mu$ between 0.5 and 2.5 on all four sponges for voxels of 2 to 12 depths, straight to 10 per cent up to an imbalance of 5 per cent; so at 3.5e-29 m the electron asks that plus and minus be equal to about one part in 1e16"
- (Q1632): "a wall that runs through all of space and has two flips (plus, a minus layer, plus) does worse: its lightest wave is at zero at one width of the layer only, where the layer fills 40 to 60 per cent of space, and is heavier for every other width; no width makes it lighter and lighter as the closed shield's did"
- (Q1633): "one misfit is a small spot of weight: weight times room is 1 to 5 beats times one voxel's room, the same to 15 per cent in boxes of 16 and of 54 voxels or the like, and of opposite sign for a plus and a minus misfit"
- (Q1634): "so the fastest electrons known, 2.3 PeV in the Crab nebula, which turn once in 6.9e14 m, allow lone misfits that stay put in fewer than about one voxel in 1e31, and swapped pairs in about one in 1e18; at that ceiling the electron's weight would change from place to place by under 1e-20 of itself, so scattering tells long before weight does"
- (Q1635): "with signs thrown at random, half and half, no electron is left: a wave half a radian long per voxel is scattered within 10 voxels, and there are over 10 times as many slow waves near zero as in the ordered sponge"
- (Q1636): "the electron's own filled sea does not want this pattern: at the same strength and the same cut-off the checkerboard lies higher than the vacuum with one sign everywhere, for voxels 1 to 6 depths across; so what makes neighbors unlike has to come from something else"
- (Q1637): "*Grant's* displacement, on the four-port net with a second hop tied to the spin: sliding one half of the voxels against the other by $\mathbf u$ gives three waves whose weights go as $u_x$, $u_y$ and $u_z$, signs included, to 5 per cent for slides up to a twentieth of the spacing. Two opposite slides cost exactly the same if a turn takes one into the other, and then an even number of the three signs differs; or $\mathbf u$ lies along a cube's edge, one sign differs, and two waves run free through the voxels' bodies"
- (Q1638): "at a flip in a slab the count follows: an odd number of two-part waves where one or three signs change, and an even number or none where two do; along a port the two signs of $\mathbf u$ differ in cost, in step with $u^3$ to 20 per cent"
- (Q1639): "a port that turns the wave's own sign by 180 degrees does not make a voxel plus or minus: on the four-port net it can be named away, for all rings are even, and in foam it can not, for three voxels meet at a seam. The sign that counts is that of the bias inside, and it is put in"

**What can hardly fail:** the count in Q1627, Q1629 but for the 25 per cent, the zero in Q1630 and the even count in Q1637 follow from sums done by head; half of Q1627, Q1628 and Q1631 is known for sponge (D), see section 4; Q1636 and Q1639 are nearly sure. **What can:** the six ways in Q1625 and all of Q1626; what (K1), (K2) and (G) do between rest and the zone's edge; the numbers in Q1631 to Q1633; Q1635; Q1638.

## 3. How it will be worked

- Foam: every way of giving signs on periodic pieces of Kelvin's foam, by trying and following up what each choice forces; for the other foams the best share by slow cooling, many starts.
- Waves: the wave in one repeat of the pattern, on a grid with an odd number of points a side so that turning inside out stays exact, momentum by Fourier sums; the lowest levels of $H^2$. A second way: sponge (D) against the plane-wave numbers of the framings thread.
- Misfits: the same in boxes of many voxels with one or more signs changed. The ceiling: a standard formula for thin scattering, checked on the weight times room.
- Random signs: how a plane wave spreads over the levels, by a series in $H$.
- Displacement: the published four-port net model (Fu, Kane and Mele), four states a cell; slabs with two flips.
- Each part about a minute. Scripts in `research/2026-12-23_spherical-voxel-working-scripts/sponge/`.

## 4. What is known beforehand

- The framings thread computed sponge (D) today and I have read it: four waves at zero at rest, no other in the zone, speeds 0.98, 0.88, 0.75, 0.68 of $v$ at 1, 3, 6, 10 depths a port, and what a uniform addition to the bias weighs. Also random signs on Kelvin's foam: the wall never ends or forks. Un-audited, not mine.
- Section 9AQ: on one smooth thin surface through the four-port net, one light electron at two thirds of the speed, weight = mean bend. Section 9DB: in a medium with a finite list of states, two sides that are exactly alike always give weightless electrons in even numbers. Section 9AP: nothing holds the balance. The sponge is close kin to all three, and part of this step is to say how close.
- In print: Fu, Kane and Mele (2007) on the four-port net; the surface of four hexagons to a corner that parts space into two equal halves (Coxeter and Petrie).

## 5. What would decide

If Q1627 or Q1630 fails, the lightness is no matter of balance and a depth may be what counts after all. If Q1631 holds, "why is the electron light" becomes "why are plus and minus so nearly equal", and the depths of section 9XA have no place in the sponge. If Q1625 fails, the sponge can not come out of foam by a rule for corners. If Q1637 fails to the other side, *Grant's* displacement gives two signs at equal cost and one electron, and would lead. Marks against, known now: both halves on the same walls carry the same weak label (section 9DH), and one pattern would have to run through the whole sky, while new voxels keep joining (section 9UA).

## 6. Not touched

Whether light stays free on the sponge (the thread that draws the vacuum's ideal circuit). What pushes neighbors to be unlike. The measured 174 GeV bias. The weak force. The electron's charge and spin, which come in with the wave.
