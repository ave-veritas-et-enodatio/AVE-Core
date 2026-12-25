# The trembling lined up the heavy ends of flat walls. Does it do so on the four-port net itself, and is a steady bend left there? Two more lines, fixed before they are worked

**Date:** 2026-12-25, 03:07Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. It adds two lines, Q558 and Q559, to section 9DG of the living document. **Neither is worked by script at this commit.** Paper only: the rates of small moves of points on springs, sums of half quanta, forces and moves at rest. No engine, nothing stepped in time, no file on `main` edited, no claim minted.
**First test note of this step:** `research/2026-12-25_why-would-one-boundary-have-two-slightly-different-sides-its-own-weight-a-little-off-its-middle-whether-its-thickness-can-hold-the-net-and-what-could-put-the-weight-on-one-side-definitions-and-tests_prereg.md`, commit `62f1e607`.

**Tags.** *Kind:* the boundary between voxels and gaps, made of pieces, and its shaking at rest. *Where:* local, twenty pieces a voxel. *How fast:* the pieces' own rates; the bend asked about is steady. *How strong:* small signal, to first order in Planck's constant. *Depends on our net:* yes, this test is on the four-port net.
**Inputs.** **Planck's constant, which causes all the shaking.**
**Put in by hand:** pieces with a heavy and a light end; springs that are the same for both kinds of end, with their strengths; that a piece can turn over.
**Labels.** As in the first test note.

## 1. Why two more lines

The first eight lines are worked, and the result note will say what became of them. One of them asked whether the trembling itself can put all heavy ends of a wall's pieces on one side. I expected no. What I found, *added after* the lines were fixed: **it depends on how the wall is tied.** To second order in the difference of the weights the part of the half quanta that knows the arrangement is

$$\frac{\hbar}{32}\sum_{a,b}|\langle a|\,e\,|b\rangle|^2\,\frac{(\omega_a-\omega_b)^2}{\omega_a+\omega_b},$$

with $e$ the relative difference of weight at each point and $a,b$ the waves. It is never negative, and it is least when heavy sits next to heavy along the strongest springs. On flat walls of 16 by 16 pieces on a square grid all heavy ends on one side is best in all 105 walls tried whose springs from face to face are at most 0.6 as strong as those within a face, and in none of the 30 with 1.5 or more.

That would answer the question of this step. So it must not rest on lines written after the fact, on a flat wall, or on a square grid. The real boundary is bent like a saddle everywhere and has no reason to be a square grid.

## 2. The wall on the net

- **Pieces:** 20 a voxel, 40 in a repeat of two voxels, spread evenly over the level four-port boundary, starting from places drawn by lot. Each stands across the boundary. Its ends lie $0.155R$ to either side of the middle, half a step between pieces in all.
- **Springs:** each piece is tied to those whose share of the surface touches its own. Like end to like end with strength 1, crossed with strength $x$, and through the piece itself with 1. **All are at rest** when the boundary is level. Both kinds of end have the same springs.
- **Weights:** heavy to light as 2 to 1.
- **Half quanta:** all moves of all points in three directions, 32 phases of the repeat or more.
- **The bend that is left:** the trembling pulls on every spring. To first order in Planck's constant the pull follows from how far the two ends of the spring tremble against each other. The points then move to a new rest under these pulls, with the size and shape of the repeat unchanged. How far the middles of the pieces move outward gives the average bend: over the boundary it is the average of $K$ times that move, with $K$ the product of the two bends. As before, average bend $=C/(RS)$ with $S=\sqrt{\kappa\sigma}\,R^2/\hbar$, and $\kappa$ is the stiffness against an even bend of a flat piece of the same wall with six neighbors all round.

## 3. The lines

- Q558: "lined up on the net itself: with 20 two-ended pieces a voxel spread by lot over the level boundary of the four-port net, heavy to light as 2 to 1, and springs of strength 1 within a face and 0.25 from face to face, in each of five spreads the half quanta are smaller with all heavy ends on one side than in every one of 20 drawings of the ends by lot, and than with the two voxels of a repeat lined up opposite ways, and turning over any single piece raises them; with 1.5 from face to face at least one drawing in each spread is lower than all on one side"
- Q559: "a bend on the net itself: with the heavy ends lined up on the voxels' side and 0.25 from face to face the trembling leaves a steady average bend by which the voxels bulge, in each of the five spreads; with them on the gaps' side the gaps bulge, in each; and C lies between 0.05 and 0.8, on average over the five spreads"

## 4. What I expect, by head

- **Q558:** that it holds. The rule above does not ask for a flat wall. What could spoil it: pieces with fewer or more than six neighbors, and the bend of the surface, which ties waves within a face to waves across it.
- **Q559:** the sign should come out as said, since on a flat wall rolled into a tube the half quanta are less with the heavy ends outside. The size I can only guess. On the tube it would be 0.8. But a wall with fixed neighbors is stiff in its own plane, and on a surface bent like a saddle that resists the bend. *By head* a seventh or so is left.

**What each outcome would show.** Q558 failing: the lining-up belongs to flat walls or square grids, and the question why one side has the weight stays open. Q559 failing in its sign: what holds on the tube does not on the net. Failing low: a wall with fixed neighbors is too stiff in its own plane, and the boundary has to flow sideways.

## 5. What it cannot show

What the pieces are, or why one end is heavier. Whether they can turn over, and how fast. What happens where two regions meet that are lined up opposite ways.
