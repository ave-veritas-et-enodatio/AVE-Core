# Can a count be handed on at an uneven corner with nothing coming back, and can a corner let an electron straight through? Definitions and tests

**Date:** 2026-12-27, 06:57Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Sixteen lines, Q2720 to Q2735. **No script of this step has run at this commit.** What I know already comes from algebra by hand and from earlier sections, and section 6 says which lines that leaves open. Paper only: algebra at one corner, and linear algebra on small boxes of voxels that stand still. Nothing is stepped in time. Not the AVE engine. No file on `main` edited, no claim minted.

**Whose choice.** It is test 7 of the plan. The plan's words: "A matched handoff at an uneven corner. Put the count on one voxel and hand it on. Can it pass a corner without stopping? The (2,3) of test 5 hangs on that. Sunk if it reflects or gets stuck where a plain wave still gets through, on voxels of 1.2 to 3.8 × 10⁻²⁹ m." *It goes back to Grant,* typed 2026-12-27, 04:35Z: "Yes absolutely, the voxel is just the lock", and 04:36Z: "it's just a port condition that has to be able to losslessly propagate". That losing nothing is not enough, and that each handoff has to be matched too, is the coordinator's addition. The coordinator, another Claude, also asked for the question whether a corner lets an electron straight through (section 9MD). The cut into lines is mine.

**Tags.** *Kind:* what comes back when an electron is handed from place to place. *Where:* the condition is a matter of one corner, being thrown off one of the bulk. *How fast:* waves much longer than a voxel, up to the 2.3 PeV electrons of the Crab nebula. *How strong:* small signal, one electron, first without its own field. *At rest:* the voxels do not move. *Depends on our net:* the condition does not, the numbers do.
**Inputs, named as *Grant's* ruling asks.** **Planck's constant, in every line.** Light's speed, the electron's weight, the Crab nebula's electrons of 2.3 PeV in 112 microgauss, the 98 GeV beams of the LEP ring with a lifetime of about five hours. The voxel's width of $3.5\times10^{-29}$ m is the branch's ceiling and no measurement.
**Put in by hand:** the electron itself, as two halves whose half unit points along the way they run, or against it; that voxels lie as they fell and stand still; one top speed.
**Working assumption (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one.** Kept: a corner is a place in one state of the whole net, and a rule at a corner says how that state goes on.
**Labels.** *Grant*, *the coordinator*, *standard*, *published*, *mine*, *by hand*, *by head*, *arithmetic* or *identity* (could hardly fail), as in the notes before.

---

## 1. What is known so far

- *Section 9UB:* a half that crosses each wall by the wall's area feels nothing of the disorder at rest, since a voxel's surface is closed. On corners the same rule allows cubes of $1.2\times10^{-29}$ m, on voxels $3.8\times10^{-29}$ m, by bumps alone. By pace both ask for some $10^{-32}$ to $10^{-31}$ m.
- *Section 9CW:* an electron that lives on the corners of a foam, with **all seams alike.** That section looked whether one price fits the whole foam for the steps alone, and at waves of three boxes. Nobody has looked at its even wave with its pairs on an uneven foam.
- *Sections 9ZB and 9ZC:* a rule in which an electron never stays at a voxel, but goes in by one wall and out by the others in one go. On a foam with ticks all alike it asks for voxels under 2 to $4\times10^{-34}$ m.
- *Section 9MD:* an electron that passes a corner in one go turns the corner's two dials 2 and 3 rounds, the (2,3). If it stops there they turn 2 and 2.
- *Section 9QA:* with its own field no size is left on an uneven foam that stands still, whatever hands the electron on.

## 2. Words, defined

- **Wall, seam, corner:** where two, three and four voxels meet. **The middles:** the points from which a foam with flat walls is cut. **A seam's triangle:** the one between the middles of its three voxels, which the seam pierces at a right angle. **A corner's room:** the four-faced block between its four middles.
- **Strength, or pull,** of a seam: how strongly it hands on; as a pull it points along the seam, away from the corner. **Store:** how much a corner and its seams hold for a given beat.
- **Even wave:** the electron's longest wave, the same everywhere. **Plain wave:** one number at each corner on the same net with the same strengths, as a voltage has it. **Lane:** one way along one seam for one half.
- **Pace:** how the speed of a short wave differs from that of a long one; $b$ is its measure, $E^2=m^2+k^2[1-b(ks)^2]$ for light waves (section 9UB).
- **Matched:** the even wave passes with nothing back at any corner. **Echo:** what comes back by the seam it came in by. **Lossless:** what goes out is what came in.
- **Straight through:** an end is on a seam, or on another, and never at a corner. **Stop:** ends are at corners, and a seam is crossed at once.
- **Pair,** as a unit: 1,769 J at a voxel distance of $3.5\times10^{-29}$ m (section 9CW). **Beat:** $\hbar c$ over the side $s$ of a cube with a voxel's room, 903 J at $3.5\times10^{-29}$ m. A foam has some 6.4 corners for each voxel, so a corner's own cube is 1.86 times smaller than a voxel's.
- **What times what.** Crossing a seam takes a third of a beat of the seam's length, or nothing with a stop. The wave's own beat is some $4\times10^{-7}$ of that at 2.3 PeV. *Bulk* are the waves, *local* is what one corner does.

**The problem space:** one electron, a net at rest, every corner with four seams. **The solution space:** strengths, stores and a corner rule that are read off the foam's shape, with no number set by hand for each corner, for which the even wave passes every corner and long waves are not thrown off.

## 3. The answer by hand, before any script

**(a) The condition.** Let seam $a$ have strength $w_a$ and direction $n_a$ out of the corner. The half that runs with its half unit forward comes in along $-n_a$ and goes out along $n_a$. If the wave is the same everywhere, with half unit $\chi$, then in all lanes together

$$\text{in}=\sum_a w_a|\langle -n_a|\chi\rangle|^2=\tfrac12\sum_a w_a(1-n_a\!\cdot\!S),\qquad \text{out}=\tfrac12\sum_a w_a(1+n_a\!\cdot\!S),$$

with $S$ the way the half unit points. A lossless corner can pass that for every $S$ if, and only if, **$\sum_a w_a n_a=0$.** That is four ropes on a knot at rest. A plain wave has $\sum_a w_a$ on both sides and passes always. For an electrical engineer: a node of four lines is matched for a voltage at any admittances, for a half unit only if the admittances balance as forces do.

**(b) Any foam can do it.** The four triangles round a corner close a block. So their areas, each with its direction, add up to nothing, however uneven the corner is. *Published:* every foam with flat convex walls, four voxels at each corner, has such middles (Aurenhammer 1987; Lautensack and Zuyev 2008, theorem 3.2, <https://cambridge.org/core/journals/advances-in-applied-probability/article/random-laguerre-tessellations/F947B0D01D64F8D12D3FCBACA043B9EF>). And there is no second set: four directions leave one number open at one corner, and each seam ties the numbers of its two corners.

**(c) A corner without a stop.** With $W=\sum w_a$ let a lane that comes in go over into the lanes that go out by

$$S_{ba}=\frac{2\sqrt{w_aw_b}}{W}\langle n_b|-n_a\rangle\ \text{(own half)},\qquad S_{ba}=e^{i\theta}\Big[\delta_{ab}-\frac{2\sqrt{w_aw_b}}{W}\langle -n_b|-n_a\rangle\Big]\ \text{(other half)}.$$

If the pulls balance it is lossless, the same with time run backward, and passes the even wave. For seams all alike and four even directions it is the rule of sections 9HA and 9ZB. In its own half nothing comes back by the same seam, since $\langle n|-n\rangle=0$. As the other half $(1-2w_a/W)^2$ comes back, just what a plain wave has, 1/4 at an even corner. There 1/2 goes on in its own half, 1/6 by each of the three other seams, and 1/12 by each as the other half.

**(d) Why the halves have to be tied.** Without the tie, what the even wave leaves over in the lanes that come in has to go out in the same half. At a corner as even as a tetrahedron those two leftovers belong to different thirds of a turn (*representations of the tetrahedron's turns, by hand*), so no rule that treats its seams alike can join them. A corner could do it only by singling out one of its three axes at 90 degrees.

**(e) Stop or no stop.** Take the lanes out of the sums, at $\theta=-90$ degrees, with a time $\tau_{ij}$ on each seam. What is left is an equation for the corners alone,

$$\tau_x b_i=\sum_j\frac{w_{ij}}{\sqrt{W_iW_j}\cos E\tau_{ij}}\,(\tau_x+i\tau_y\,n_{ij}\!\cdot\!\sigma)\,b_j+\sum_j\frac{w_{ij}}{W_i}\tan(E\tau_{ij})\,(1+\tau_z\,n_{ij}\!\cdot\!\sigma)\,b_i ,$$

($\tau$ with an index acts on the two halves, $\sigma$ on the half unit; energies over $\hbar$). That is the equation of a net in which electrons stop at corners, with steps and pairs equally strong, each step over $\cos E\tau$ and a store that goes as $\tan E\tau$. For long waves nobody can tell the two apart.

**(f) How fast on a seam.** For any foam $\sum w\,\ell\,n\,n^{T}$ over all seams is the whole room times one, so the long waves run at the room over $\sum w\tau$. With $\tau=\ell/u$ that is $u/3$. An electron without a stop has to run along its seams at three times light's speed, and faster still if it also waits at corners. (*Standard* for nets of lines: a net's long waves are slower than its lines.)

**(g) What is left for long waves.** If a seam's time goes by its length, the stores add up to the room, region by region, but for the rim. Then what is thrown off falls as in section 9UB, with the sixth power of the wave number. If all seams take one tick alike it does not, and falls with the fourth.

**(h) Seams all alike, a guess.** The unbalanced pull at each corner pushes the electron's weight at second order. With angles that are off by some 14 degrees it is about 0.4 of one seam's pull, and the push some $0.2\times0.4^2=0.03$ pairs, uneven by about as much.

## 4. The lines, fixed now

*One corner*

- Q2720: "a half unit's even wave passes a corner with nothing lost and nothing back if, and only if, the pulls of its seams add up to nothing, as four ropes do on a knot at rest; a plain wave passes whatever the strengths; with all seams alike the pulls miss by 0.25 to 0.55 of one seam's pull on evened foams (root of the mean square) and by 0.4 to 0.9 on foams as they fell"
- Q2721: "a foam leaves no choice: on each net there is exactly one set of strengths, up to one number for the whole foam, that balances at all corners at once, and it is the area of each seam's triangle"
- Q2722: "with those strengths there is a lossless rule, the same with time run backward, in which an end never stays at a corner; what comes in alone by one seam comes back by it never in its own half, and as the other half exactly as often as a plain wave does, 0.25 of the time at an even corner and 0.25 to 0.35 on the mean at uneven ones; for the even wave all of that cancels, to 1e-12 at every corner"
- Q2723: "a corner as even as a tetrahedron can keep the two halves strictly apart only by singling out one of its three axes at 90 degrees, so a rule that reads off nothing but a corner's shape has to tie them"

*Whole nets: does it come back or get stuck where a plain wave gets through?*

- Q2724: "with the triangle's strengths the four even waves stand at nought in every box, to 1e-10; with all seams alike, as in section 9CW, they do not: on uneven foams the electron's weight is pushed by 10 to 300 J on the mean at 3.5e-29 m, and unevenly by 0.005 to 0.15 beats a voxel, which falls from box to box as one over the root of the number of voxels"
- Q2725: "so with all seams alike electrons of 2.3 PeV fly less than a tenth of a nanometer at 3.5e-29 m, and those of 98 GeV, which went round in LEP for hours, less than 5 centimeters; a plain wave as short as that of the Crab's electrons flies at least a million times farther on the same net than they do; and no voxel size above a Planck length is left"
- Q2726: "strengths that go as one over a seam's length do no better, their push on the weight is at least twice as uneven as with seams alike"
- Q2727: "near enough will not do: at 3.5e-29 m the pulls have to balance to better than one part in a million, and the price of an end has to match its own seams' steps to 2e-15 beats, at every corner; evenness alone would need angles right to a ten-thousandth of a degree or better"
- Q2728: "with the triangle's strengths, a tie of strength 1 and stores by room, bumps alone let electrons of 2.3 PeV make their round in the Crab with voxels of up to 1.5 to 3e-29 m on foams as they fell and 2 to 6e-29 m on evened ones, and no waves are stuck near nought"

*Straight through, or a stop?*

- Q2729: "leave the seams out of the sums and a net of corners without a stop obeys the stopping net's own equation, each step over the cosine of its phase and a store that goes as the tangent, to 1e-10 on nets without order; so for waves much longer than a voxel passing and stopping look the same"
- Q2730: "the lanes that an electron does not use need a phase of their own that is neither 0 nor 180 degrees: there two waves for each corner are stuck at nought; at a quarter of a turn only the four even waves are at nought, and the next level is no lower than 0.7 of that of the longest wave that fits the box"
- Q2731: "if the time on a seam goes by its length, long waves run at the same speed in every box, to 1e-6, and bumps alone allow voxels of 0.8 to 5e-29 m; if all seams take one tick alike, the speed differs by 0.01 to 0.4 a voxel, and they allow 2e-34 to 3e-33 m"
- Q2732: "without a stop the electron has to run along its seams at three times light's speed; its pace has b between 0.02 and 0.25 in cubes of a corner's room, and with a stop, at strength 1, between -0.1 and 0.1, so by pace both ask for voxels under 2 to 15e-32 m and what tells them apart is of the order of 1e-14 at 2.3 PeV and 3.5e-29 m"
- Q2733: "the minus stays: with clicks of a third of a turn about a corner's own uneven seams two electrons that trade by way of it count -0.5 or below at 95 or more of 100 corners of evened foams, and -1 exactly at every corner if each port has a turn of its own at right angles to the others' (section 9MB)"
- Q2734: "so a corner can let an electron straight through, and then the (2,3) of section 9MD is there; but neither match nor loss nor the count asks for it, since a corner at which it stops is matched as well, and there it is 2 and 2; what decides is whether an end can be anywhere along a seam or only at its two ends"

*Energy*

- Q2735: "energy: in, nothing; stored, the electron's own 8.2e-14 J, at the corners if it stops there and on the seams if it runs through; out, nothing; with seams all alike no energy is lost either, only the way, and the push on the weight is paid by nobody; what the electron's own field does on a still uneven foam (section 9QA) is not touched by any of this"

## 5. How each is worked

- **Nets.** Corners and seams of foams: middles thrown at random, no two nearer than 0.8 of the mean spacing, as they fell, and the same evened in three rounds as in section 9CW; boxes of 54 to 216 voxels that repeat, many drawings; Kelvin's foam as the even case.
- **Q2720 to Q2723.** Matrices at each corner; the number of solutions of the balance at all corners at once; for Q2723 the turns of the tetrahedron.
- **Q2724 to Q2726.** The four lowest levels of each box, all orders, seen from the even waves. Scatter from box to box times the root of the number of voxels is the strength of an unevenness without memory. The way before being thrown off follows from the golden rule, as in section 9QA. The plain wave: the same net's speed for long waves from box to box, and the usual fourth-power law. Boxes with a fixed number of voxels leave out what a changing number adds, so both scatters are lower bounds.
- **Q2728, Q2731.** Second-order sums on the leftovers, as in section 9UB, with the store that belongs to each rule.
- **Q2729, Q2730.** The full matrix of all lanes on small nets, against the equation for the corners alone.
- **Q2732.** Levels at a small twist of phase, along edges, faces and body diagonals.
- **Q2733.** The three passes of section 9CY, at every corner and for every three of its seams.
- **Q2721, Q2727, Q2734, Q2735:** algebra, arithmetic and earlier sections.

## 6. What could fail, and how the answer is decided

- **By hand or arithmetic, could hardly fail:** the first two clauses of Q2720, Q2721, Q2722 but for its last number, Q2723, the first clause of Q2724, Q2727, Q2729, the count at 0 and 180 degrees in Q2730, the first clause of Q2732, the last clause of Q2733, Q2735. They still can show a slip of mine.
- **Could fail:** the numbers in Q2720, **the pushes in Q2724 and all of Q2725,** Q2726, **Q2728,** the quarter turn in Q2730, **Q2731,** the pace in Q2732, Q2733.
- **A matched handoff stands** if one rule that is read off the foam's shape passes the even wave at every corner, leaves nothing stuck near nought and lets the Crab's electrons through on voxels in the plan's range, 1.2 to $3.8\times10^{-29}$ m (Q2724, first clause, Q2728). It is **sunk** if there is no such rule.
- **The corner model as it stands,** with all seams alike, is **sunk on an uneven foam** if Q2725 holds: it throws an electron off where a plain wave still gets through. It stands in good order, where the pulls balance by themselves.
- **The (2,3)** is *possible* at a corner if a rule without a stop passes the same tests (Q2722, Q2730, Q2731), and *asked for* only if a stop fails one that it passes.

**What it cannot show.** That the vacuum has voxels. What sets a seam's strength by that area. The electron's own field at a corner. Curved walls: a foam at rest has all its corners even, but its seams bent, by 19.5 degrees along a wall with four sides, and I expect alike seams to fail there as well (*by head*). A foam that trembles as a quiet liquid, where by section 9WB nothing stands still that could throw an electron off (*by head*). Two electrons at once.

## 7. Energy ledger, as the result will have to state it

In: nothing for an electron in flight. Stored: its own energy, and where it sits. Out: nothing if matched; nothing but the direction if not. Who pays: for a push on the weight nobody found so far; for a price that has to fit its corner to 15 digits nobody either, unless the rule only knows differences between neighbors.

## 8. Sources

Branch sections 9CW, 9CY, 9HA, 9MB, 9MD, 9QA, 9UB, 9ZB, 9ZC and the datasheet's tab of the framings document. *Published:* Aurenhammer 1987, *A criterion for the affine equivalence of cell complexes in R^d and convex polyhedra in R^(d+1)*, Discrete and Computational Geometry 2, 49; Lautensack and Zuyev 2008, *Random Laguerre tessellations*, Advances in Applied Probability 40, 630; Bardarson 2008 on scattering of half units with time run backward, <https://arxiv.org/abs/0805.3232>; Nzongani and others 2024, *Dirac quantum walk on tetrahedra*, an electron stepped through equal four-faced blocks, <https://arxiv.org/abs/2404.09840>; for LEP the performance report of 2000, some 5 hours at 98 GeV, <https://proceedings.jacow.org/e00/PAPERS/TUOBF101.pdf>.
