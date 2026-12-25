# Does the row of waves that isolates the electron's two halves need voxels in good order? Voxels as they fell, two kinds of tie, light's noise, and the push of its filled levels: definitions and tests

**Date:** 2026-12-25, 21:31Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` ·
**Lane class:** test note, hypothesis level, *mine*. Twelve lines, Q1430 to Q1441. **None is worked by script at this commit.** Section 6 says what was known before. Paper only: levels of fixed nets by linear algebra, and closed formulas. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Whose choice.** *Not Grant's.* The project's coordinator, another Claude, asked at 20:04Z that I take only what the step on foam walls leaves open on the tie inside the wall. That step (commit `ef7c69c1b`) closes one version: a wall in space can not hold one half on each face, since each face has both. What it leaves is the other barrier, the row of waves at each voxel (section 9DP). That is *Grant's* isolation transformer of 18:06Z in the form that has been worked. So far it was worked on nets in good order only. *Grant* can redirect it.
**Tags.** *Kind:* the joint between the electron's two halves. *Where:* a place of the row is a rule of one voxel and its contacts. A light half, its leak and its pace exist only in the bulk. *How fast:* at rest, but for Q1435 and Q1436. *How strong:* small signal, one electron; the filled levels in Q1438 to Q1440. *Depends on our net:* worked on two kinds without order and on two in good order.
**Inputs, named as Grant's ruling asks.** **Planck's constant.** Light's speed, 1/137, the electron's weight, the strengths of the known forces carried to a voxel, the Crab nebula's electrons of 2.3 PeV.
**Put in, not derived:** the row itself, a trial that *Grant* has not ruled on (question 49), with its number of places and the strength of its steps as section 9DP has them; the electron as two halves that hop by a contact's area; equal top speeds; how strong the tie is.
*Working assumptions.* *Grant's,* 2026-12-25: no voxel has a state of its own, only the whole vacuum has one; voxels fill space as a foam does (a lean, 18:34Z). *The coordinator's, which Grant has not answered:* **a contact stores by its area over its gap (question 210).** Light's noise is worked with it, and one of the two ties. The other tie does without it. **Nothing is said of what is inside a voxel,** nor where at a voxel the places of a row are.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook. *Published*: in print, looked up today through a page reader. *Mine*: un-audited. *By head*: worked without a script. *Identity*, *arithmetic*: could hardly fail.

## 1. Why it matters

Two hidden things can make an electron as light as it is, by what is on the branch. One is the **mix** of plus and minus voxels. It needs order across the whole vacuum, with at most one misfit in $10^{31}$ voxels. The other is the **row.** If the row needs no order, it is the one that goes together with *Grant's* foam. If it needs order too, both do.

## 2. Words, defined

- **Net as it fell, four ports, bubbles, room, contact, area $A$, gap $l$, $s$, beat:** as in section 9UB. $s$ is the side of a cube with a voxel's room. A beat is $\hbar c/s$, $4.9\times10^{21}$ eV at $s=4.0\times10^{-29}$ m.
- **Row:** $N$ waves side by side at each voxel, its **places,** 1 to $N$, the same at every voxel. At each place both halves hop to the neighbors by a contact's area (rule 1 of section 9UB).
- **Tie:** at each place it joins the one half with the other, and sees only differences between a voxel and its neighbors. Two kinds. **By area over gap:** $\tfrac12 r\,s\,A/l$, the one of section 9UB. **By area alone:** $\tfrac12 r\,A$. At $r=1$ the second is just as strong as the hop, so a contact then passes each half in one direction only. I call that a **matched** contact.
- **Steps:** from a place to the next the halves are joined by a step $A_1$ for the one hand and $B_1$ for the other. **Even** row: both have one sign. **Twisted** row: they have not.
- **The trial's row:** the even one of section 9DP at steps of one hop, put into beats. $A_1=0.633$, $B_1=0.258$, 14 places on each side, a tie by area alone of $r=0.81$, or by area over gap of $r=0.70$. On the four-port net in good order the two ties are one and the same.
- **Light half:** the wave that is left over at one end of the row, with no weight of its own. The other half of the same wave is left over at the other end.
- **Reach:** a row holds a wave light as long as the tie gives it less than $A_1+B_1$, which is 0.891 beat for the trial.
- **Odd waves:** waves that belong to the net and not to the electron. They change from voxel to voxel, their hop is close to nought, and only the tie lifts them. **Start:** the least reach at which such a wave lies within 0.05 beat of nought in some net of a set with 10,000 voxels or more. A reach over the start gives a second light electron.
- **Leak:** how strongly the wave left over at the one end is joined with the one at the other end, all other waves worked in, at rest. **Isolation:** 20 log of one beat over the leak, in dB. *Still:* without noise.
- **Noise:** light's own unrest, from its lowest state on the same net, as a phase on every contact, drawn once and held still. That is harsher than light, which moves on. Two strengths: 1/137 for light alone, and 0.0213 for all known forces on the electron's left half together, which is 2.9 times as much (*arithmetic,* first order alike).

In standard words: a domain-wall fermion with hops $a\,\psi_{n+1}+b\,\psi_{n-1}$ in the extra direction, whose Wilson term is a graph Laplacian on a Voronoi or Delaunay net. The question is whether quenched geometry and gauge noise give the three-dimensional Wilson kernel states near nought at the domain-wall height.

## 3. By head

1. **At rest nothing changes.** Both ties see only differences, and a voxel's areas with their directions add up to nought. So an even wave passes the hop and the tie untouched on every net, and the row acts on it as if there were no net.
2. **What could go wrong is known from print.** In computer runs of the strong force the leak of such a row falls as $(c_1e^{-\lambda N}+c_2)/N$. The second part stays, and "$c_2$ is proportional to the density of near-zero modes" ([RBC and UKQCD, 2007](https://arxiv.org/pdf/0705.2340)). There the noise makes them. Here odd shapes could.
3. **That such a state can live on sites strewn by chance is in print too.** [Agarwala and Shenoy, 2017](https://arxiv.org/pdf/1701.00374): "Here we theoretically demonstrate topological insulators in systems with a random distribution of sites in space", in three dimensions for one setting.
4. **Relative against absolute.** With a direct tie the electron's weight is what is left of a balance, and light's noise throws it off by $3\times10^{14}$ weights (section 9UB). With a row only the side of the reach counts on which a wave lies. So a push of a few hundredths of a beat should do nothing.
5. **The price.** Every place of the row has a filled sea of its own, and each feels where the voxels are.

## 4. The fixed lines

- (Q1430): "at rest the leak over 14 places is the same on every net and with either tie as for a row without any net, to 1 part in 1e9" (*identity*)
- (Q1431): "with the tie by area alone, r = 0.81, the odd waves start at 1.0 to 1.6 beats on bubbles and at 1.1 to 2.2 on four ports as they fell; the trial's reach is 0.89, so on both it has one light electron and no second"
- (Q1432): "with the tie by area over gap, r = 0.70, they start at 1.0 to 1.6 on bubbles and at 1.1 to 3.0 on four ports; for both ties the start goes in step with r, within 15 per cent from r = 0.6 to 1.2"
- (Q1433): "noise at 1/137 and at 0.0213 takes nothing from the even row of 14 places: the mean isolation over 24 draws is at most 2 dB under the still one's and no draw is more than 12 dB under it, on bubbles and on four ports, tie by area alone; the twisted row loses 5 to 25 dB on the mean at 0.0213"
- (Q1434): "from 14 to 28 places the even row gains at least 45 dB more under the stronger noise, against 54 when still; so down to 110 dB no part of the leak stays"
- (Q1435): "in flight, up to a tenth of a radian a voxel, the leak of the still row changes by less than 1 dB on every net. A direct tie grows as the square of the wave number instead: 540 MeV at 2.3 PeV and 3.5e-29 m, a thousand times the weight. In the motor view the front-to-back ratio climbs on to 199 dB with the row, while with the direct tie it tops out at 163 dB near 71 TeV and is back at 139 dB at 2.3 PeV" (*the second half is arithmetic*)
- (Q1436): "the pull is gone, under 0.02 where the direct tie has 1.0 to 1.2. The pace b is 0.22 to 0.34 on both kinds of net and the same in all directions within 0.03. So with nothing set the Crab's electrons ask for voxels under 1.9 to 2.4e-32 m, and the row does not lift that limit"
- (Q1437): "a new bubble that swells in brings no second electron: at the trial's reach the lowest level stays over 0.2 beat at every width from 0.02 to full size, with either tie"
- (Q1438): "place for place the row's filled sea is that of one directly tied electron within 25 per cent, 3.8 to 5.8 beats a bubble; on four ports as they fell 25 to 60 with the tie by area over gap and 7 to 14 with the tie by area alone"
- (Q1439): "it pushes a bubble of the foam in good order out of its place, by 3 to 14 beats over s squared for each place and with either tie. Light and all waves like it hold a bubble with some 508 (section 9WC). 24 kinds with 28 places each push with 2,000 to 9,500. So on voxels that are free to move the row's sea throws the bubbles out of their places at any tie from 0.1 to 1"
- (Q1440): "as a gap closes the sea falls without end with the tie by area over gap, and by less than 2 beats a place with the tie by area alone; as a bubble shrinks it falls with both, as 4 to 12 beats over the width for each place"
- (Q1441): "the tie by area alone serves an electron without a row too: on bubbles and on four ports as they fell there are no slow states, the pull is 0.8 to 1.4 at r = 1, and the fog for long waves is at most ten times that with area over gap. So the electron does not need question 210"

## 5. The rule for the verdict

- **The row needs no order** if Q1431, Q1433 and Q1434 hold. It needs order if the odd waves start under the trial's reach with both ties, or if the isolation stops growing with more places before 110 dB.
- **Question 210 no longer matters for the electron** if the first half of Q1431, Q1433 and Q1441 hold.
- **The row can not sit on voxels that are free to move, unless something not named here holds them,** if Q1439 holds. That goes against the row as long as nobody has named what holds them. It does not go against the row on voxels that stand still.
- **The row does not help with the size of a voxel** if Q1436 holds.
- None of this touches the row's open debts: the two partner waves at its inner ends (section 9DQ), the weak label, and why there should be a row at all.

## 6. What was known before, and what is not independent

- *From section 9DP,* on four ports in good order: 57 dB for a side of 14 places when still, 69 and 61 dB with the noise of the known forces on the electron's left and right half; the twisted row goes from 53 to 41 and 49.
- *From section 9UB:* the sea with the direct tie by area over gap, on bubbles 3.4 beats at $r=0.5$ and 5.9 at 1, on four ports 35 and 68; the pull 1.01 to 1.17; $b+r^2/4=0.26$ to 0.28; a new bubble's sea falls as 11 to 13 beats over its width at $r=1$.
- *From section 9WC:* a bubble's spring from one sea is $-16.0$ at a tie of 1, $-6.8$ at 0.3 and $-4.3$ at 0.1; $+41.8$ from light, twelve kinds of that sort, and $+1.5$ from a plain wave, four of them.
- On the plain cubic net the odd waves start at $2r$, 1.62 for the trial's tie (*standard*). That is a check of the scripts and no line.
- The nets and the parts of the rules are those of section 9UB's scripts. So a mistake there would be one here.
- **Energy ledger.** By *Grant's* rule of 17:23Z the result will say what goes in, what is stored, what goes out and what pays for any gap.
- **What no line can show:** that there are voxels, or a row. In a smooth vacuum an electron needs neither.
