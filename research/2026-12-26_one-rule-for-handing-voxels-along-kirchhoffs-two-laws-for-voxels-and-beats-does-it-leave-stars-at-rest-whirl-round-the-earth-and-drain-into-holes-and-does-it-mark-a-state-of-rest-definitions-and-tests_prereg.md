# One rule for handing voxels along: Kirchhoff's two laws, for voxels and for beats. Does it leave the vacuum still round a star at rest, whirl it round the Earth and run it into black holes, and does it mark a state of rest? Definitions and tests

**Date:** 2026-12-26, 00:22Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Twenty-three lines, Q1777 to Q1799. **None is worked by a script at this commit;** section 6 says what is known by head. Paper only: closed formulas, sums over radius, and the shape of one "now" at a time. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the slow motion of the voxels themselves, and the pace at which they beat. *Where:* bulk; round a star, round the Earth, and from far away down into a black hole. *How fast:* slow against a voxel's beat everywhere; near a hole up to a third of light's speed. *How strong:* small signal round the Earth (a sag of $7\times10^{-10}$), large signal at a hole. *Depends on our net:* nothing here does. Only numbers of voxels and beats use a spacing.
**Inputs, named as Grant's ruling asks.** Light's speed, the strength of gravity, masses as measured, the growth of space, 1/137. **Planck's constant,** in every beat and in Q1779. The spacing is open; numbers are for $3.5\times10^{-29}$ m as an example and no more.
**Put in by hand:** gravity's two laws as section 9WA has them (how much room a load brings, and that sliding carries momentum). They are the standard theory's.
**Working assumptions.** *Grant*: no voxel has a state of its own, only the whole vacuum has one. *Grant*, 23:59Z, "Yes for sure": the edge of a black hole is where the vacuum runs in at light's speed, and what lies behind it can be guessed at but not probed. **The coordinator's picks, not Grant's:** voxels may flow (question 220); voxels are all the space there is, and gravity reads from one floor (question 222).
**Labels.** *Grant*: Grant's own words. *Standard* or *published*: textbook, or read today at the page named. *Mine*: un-audited. *By head*: worked without a script. *Identity*: can hardly fail.

**Not chosen by Grant.** I had named this step, and the coordinator picked it at 23:57Z of 2026-12-25. *Grant* can redirect it.

---

## 1. What is asked, and by whom

The coordinator, 23:57Z: the running in itself, on paper, as one rule for handing voxels along that gives stars at rest, the Earth's slow whirl and the drain into holes. And because the thread on the weak force needs to know: does handing voxels along mark a state of rest?

What the branch has. Section 9WA (*added after* there): the sag of a moving mass closes its books only if voxels are handed along, and none is then made or lost. Section 9WC: outside matter each voxel's own momentum is nought. Section 9ED: a medium that keeps its voxels and their size can stand still round stars and drain into holes only, and "what drives the drain is in no law on the branch". Three results, found one by one. The question is whether they are one rule.

## 2. Words, defined

- **Now.** One count of the vacuum's beat, taken everywhere at once: a surface through all voxels on which the count is the same.
- **Pace** $N$. A voxel's own time for one unit of far time. **Sag** $u=GM/rc^2$: how much slower it is near a load, for weak loads.
- **The rule.** (a) *Voxels:* what comes into a place goes out of it. None is made, none is lost, none is stored, for a voxel is one fixed piece of room as our rulers have it. (b) *Beats:* added up once round any closed loop, the differences in beat come to nought. So all share one now, and a voxel's own line runs square to it.
  *In circuit words* these are **Kirchhoff's two laws**: the current law for voxels, the voltage law for beats. *In standard words:* maximal slicing, $K=0$, with the voxels as the observers at right angles to the slices.
- **With growth.** Where space grows, voxels are made alike everywhere, at one rate for each voxel. Then the rule holds with that even rate taken off ($K$ the same at every place).
- **Drift.** How the voxels move against far stars. **Whirl:** the drift round a turning mass.
- $m=GM/c^2$. **Edge:** $r=2m$. $r$ is the radius of a sphere by its area.
- **Strength of the drain** $C$, in units of $m^2c$: voxels run in at $C/r^2$, by their own clocks. $4\pi C$ is the room that passes a sphere in a unit of far time.
- **Swelling.** All spacings round a voxel grow alike. **Price on the rate of swelling** $\lambda$: what it costs beyond gravity's own amount. **Wave of swelling:** its speed is $c_s$.
- **Stream.** All voxels fall freely, one pace for all (section 9ED). **Drain.** The rule's flow into a hole.
- **Skin.** The surface of the star that falls in.

## 3. The laws used

In units $G=c=1$, on one now, with $A_{ij}$ the sliding, $R$ the bending of the room, $\rho$ the energy density, $J_i$ the momentum density, $S$ the sum of the three pressures:

1. *Room:* $R=A_{ij}A^{ij}+16\pi\rho$ (the energy at a place, sliding included, is balanced by the bending there).
2. *Sliding:* $D^jA_{ij}=8\pi J_i$.
3. *The rule:* $K=0$ at every now. For it to go on holding, the pace has to obey $D^2N=N\,(A_{ij}A^{ij}+4\pi(\rho+S))$.

Laws 1 and 2 are gravity's, put in. Law 3 is what the rule adds, and its second half is no further input.

**Round shapes.** Where nothing is but voxels, a round flow has $A_{ij}A^{ij}=6C^2/r^6$, and a sphere's radius grows outward along the now by $W=\sqrt{1-2m/r+C^2/r^4}$ for each ruler's meter. If $C$ changes, $N=W\,(1+\dot C\int_r^\infty d\rho/(\rho^2W^3))$.

**A thin shell of dust.** Flat inside, so nothing flows there. The now has no kink at the shell, only a jump in its bending. For a shell at $r=R$ that falls at speed $v$ against the voxels inside, with $\gamma=1/\sqrt{1-v^2}$ (*by head*, before any script):
$$C=R^2\,\gamma^2v\left[1-\sqrt{1-\frac{2m}{R\gamma^2}}\right],\qquad W(R)=1-\frac{C}{R^2v}.$$

## 4. Limits and facts, looked up today except as marked

| | what | value |
|---|---|---|
| L1 | a theory whose extra piece is a price on swelling only | planets, pairs of pulsars and gravity's waves "show perfect agreement with general relativity"; a star that falls in makes "a regular universal horizon"; the price is under 0.01 to 0.1 (Franchini, Herrero-Valea and Barausse) |
| L2 | the same, from the sky's background light | $\lambda$ off its standard value by $0.003\pm0.014$ (Afshordi) |
| L3 | the other two prices such a theory may have | on sliding under about $10^{-15}$, on differences in pace under about $10^{-7}$ (as told by L1); slowly moving holes are smooth only if both are nought (Ramos and Barausse) |
| L4 | keeping the count as a strict condition, with a push that holds it | the "linear potential" of a published theory: the field becomes a multiplier that fixes the swelling (Bhattacharyya and others). Its surfaces are "Minkowski space analogs of soap bubbles/films" (Afshordi, Chung and Geshnizjani) |
| L5 | a shell of dust that falls in, with such nows | they pile up at $1.5m$, and $C$ comes to $\frac{\sqrt{27}}4m^2$ from above (Saravani, Afshordi and Mann) |
| L6 | the pace late on, in a hole with nobody inside | falls by $e$ in $3\sqrt6/4=1.84\,m$ (Beig and Ó Murchadha) |
| L7 | room inside | grows by $3\sqrt3\,\pi m^2$ for each unit of time (Christodoulou and Rovelli). A slow turn moves the place where nows pile up only by the square of the turn (a paper on the Kerr family) |
| L8 | nows for a star at rest or turning, with no hole | exist and fill everything (Chruściel and Wald), and two sets of nows for the same far state of rest agree (Bartnik, Chruściel and Ó Murchadha) |
| L9 | Einstein's equation in one sentence | a small ball of free particles at rest begins to shrink at a rate that goes with its volume times energy density plus the three pressures (Baez and Bunn) |
| L10 | *against:* the same theory in a space that grows or shrinks | "evolution becomes indeterminate" once a shell has reached the middle; the authors see that as evidence against it, and leave open whether the nows pile up before (Jacobson and Pulakkat) |
| L11 | *against:* the place where nows pile up | may not last under small disturbances that are not round (Blas and Sibiryakov). The extra piece is strongly coupled even at low energy (L1) |
| L12 | 1/137 against the pull | $\frac{c^2}{\alpha}\frac{d\alpha}{d\Phi}=14(11)\times10^{-9}$ (Lange and others) |
| L13 | points strewn at random over space and time | can not pick out a direction in time, "locally or globally" (Bombelli, Henson and Sorkin) |
| L14 | a gauge in which potentials answer at once | what can be measured still answers at light's speed (Bertschinger's notes) |
| L15 | the drag of the turning Earth | $37.2\pm7.2$ thousandths of a second of arc a year, where the standard theory has 39.2 (from section 9WA) |
| L16 | what the medium may weigh, energy and pressure together | under $8.2\times10^3$ J/m³ (section 9ED) |

## 5. The lines, fixed before any is worked

**The rule by itself**

- Q1777: "keeping the count fixes the pace: for a weak load that is the sag of section 9WA with the same number, 4 pi G over c squared, and for a star of even density at 2GM/Rc^2 = 0.5 the rule's equation gives the textbook's pace to 1 part in 1e6; at one pace for all, a free ball of voxels at rest in the Earth's rock would lose 1 per cent of its room in 60 to 70 seconds"
- Q1778: "what holds the count pushes on nothing: its push has one value in the whole vacuum; and any price on the rate of swelling, however small, gives the same flow as the strict rule"
- Q1779: "count and beat are partners, as charge and phase are at a junction, and can not both be sharp without end; but a vacuum that weighs under 8.2e3 J/m^3 leaves room for both: with voxels of 3.5e-29 m the beat strays by under a tenth of a turn as long as waves of swelling run at under 1e80 times light's speed"

**A star at rest**

- Q1780: "round a star at rest no voxel moves: a lasting flow into it would have to lose voxels at its middle, for every star of even density up to 2GM/Rc^2 = 8/9; a shell of mass that shrinks at v drives a drain of strength m R v/c, to 1 per cent for R over 100 m and v under 0.01 c, and none once it stands"

**Under way and turning**

- Q1781: "for a mass under way the rule alone gives the drift of section 9WA, 3.5 u v beside it and 4 u v before and behind, and that carries its 3u more voxels along to the last digit; for the Earth at 370 km/s it is 0.90 to 1.03 mm/s at the ground"
- Q1782: "round the turning Earth one beat for all asks for the whirl: voxels that stood still would miss by 9.5e-17 s once round the equator, 8e20 beats at 3.5e-29 m, and the one drift at which the beats add up to nought is 2GJ/c^2r^2 = 2.1e-7 m/s there, the drag that turned the gyroscopes of Gravity Probe B"
- Q1783: "round a hole that turns slowly the whirl goes on as 2GJ/c^2r^3 down to 3/4 of the edge's radius, and the drain does not change it, to first order in the turn: what Einstein's equation leaves over falls as the square of the turn"

**The drain**

- Q1784: "a thin shell of dust that falls in from rest far away starts the drain by itself: it has a strength of 1.50 as its skin passes the edge, comes down to 3 sqrt3/4 = 1.299, is within 1 per cent of it 5 to 12 GM/c^3 later by far clocks, and stays there"
- Q1785: "whatever falls ends at the same strength, to 1 part in 1e6 by 40 GM/c^3 after its skin has passed the edge: shells let go from rest at 2.5, 3, 5, 10 and 100 m, a shell that comes in with 0.99 of light's speed, and balls of dust let go at 5 and 10 m and from far away; those let go close by come to it from below and the others from above"
- Q1786: "with a star inside, the pace at its skin and what is left of the strength's error die out alike, by e in 3 sqrt6/4 = 1.837 GM/c^3; for the strength that is twice as slow as section 9ED has it for a hole with nobody inside; for ten suns 90 microseconds"
- Q1787: "what stops it from growing is a choke: a lasting flow that comes from far away and has the star behind it can have one strength only, set by the mass alone; a second shell with a tenth of the mass brings it to 1.21 times, and what goes on further in does not change it"
- Q1788: "a guess about the inside, which nothing can probe: at no beat does a voxel from outside get further in than 3/4 of the edge's radius; from the edge to there its own clock runs 1.187 GM/c^3, 25 s for our galaxy's hole and 58 microseconds for ten suns; less than one beat is left to it after some 7 milliseconds of ours for ten suns and about an hour for our galaxy's; and the star's own skin comes to a stand somewhere between 1.3 and 2 m"

**How much a voxel may give**

- Q1789: "between stream and drain lies one dial, the speed of a wave of swelling: at light's speed the strength is 4.00 and the choke sits at the edge, without end of speed it is 1.299 and the choke sits at 3/4 of that, and at a tenth of light's speed the strength is over 1,000; stars at rest and the whirl come out at every setting but nought"
- Q1790: "clocks set the dial: if 1/137 is a count of loads down to the voxel (section 9TA), a voxel may give by at most 3 millionths of the sag with all known charged kinds and 24 millionths with the electron alone, so waves of swelling outrun light by over 300 and over 100 times; a rule that voxels could follow by signals at light's speed is then out"

**The books**

- Q1791: "each sphere round a hole passes the same number of voxels; our galaxy's hole takes in 2e29 cubic meters a second, 5e114 voxels at 3.5e-29 m; the growth of space makes that good inside 0.06 pc; in 1e10 years the inside has taken in some 7e15 times the room of a ball of the edge's radius"
- Q1792: "the books of energy close: a hole's mass does not depend on the strength, so nothing drives the drain and nothing pays for it; the sliding outside the edge holds 0.1 to 0.3 of Mc^2 and is balanced at each place by the bending of the room; if the voxels' own unrest weighed, 10 beats each, our galaxy's hole would take in over 1e60 times its mass each second, so the floor of section 9WC is needed here too"
- Q1793: "growth does not spoil it: with space growing alike everywhere, strength and choke of the heaviest hole known move by under 1 part in 1e11, and its mass creeps by under 1e-30 of itself a second for the largest price on swelling that growth allows; the published trouble of an after-run that nothing fixes asks for nows that reach the middle, and for real holes they pile up before it"

**A state of rest**

- Q1794: "handing voxels along marks a state of rest at every voxel: a count that is kept and is nowhere under nought has a mean flow in time at each place, and a vacuum without a state of rest would need that mean to be nought"
- Q1795: "the rule itself prefers no state of rest: the same star has one set of nows for each even motion of the far vacuum, so it is the far vacuum, or the growth of space, that picks"
- Q1796: "as long as only the rate of swelling has a price of its own, nothing measured sees that state of rest but the growth of space; light's noise puts a price on sliding too, and at 3.5e-29 m that is over 1,000 times what the merger of 2017 allows, so hiding is not free"
- Q1797: "flashes strewn at random mark no state of rest, and then nothing is handed along; so a vacuum that hands voxels along and one in which a voxel can not tell its next beat from a neighbor shut each other out: its next beat is itself, and its neighbors change"

**Rivals, and what it is worth**

- Q1798: "of four rules tried two pass at stars, whirl and holes: free fall fails at stars at rest, staying put fails at the whirl and at the edge, a wave of swelling at light's speed passes these three and fails at clocks if 1/137 is such a count, and keeping count and beat passes all"
- Q1799: "it is no support for voxels: at every place tried the numbers are the standard theory's, to 1 part in 1e6, and what the rule adds is which of its nows is the vacuum's own"

## 6. Known or expected by head before this note was fixed

- *Published or closed formulas, had beforehand:* the pace law and the round flows of section 3, 1.299, $1.5m$, 1.837 for a hole with nobody inside, the 3.5 and 4, the whirl, 4.00 at light's speed, the formula for a shell and from it 1.50 at the edge, 1.40, 1.36 and 1.32 at 1.7, 1.6 and $1.5m$, and a skin that stops near $1.44m$. The own time of 1.187. All numbers of voxels. These can hardly fail as sums.
- *Identities:* Q1778, the first half of Q1791, Q1794, and in the main Q1783 and Q1797.
- *Open:* the time in Q1784 (my rough sum has 8), whether balls of dust do what shells do and from which side (Q1785), the fold with a star inside (Q1786, by a rough formula only), the second shell (Q1787), where skins stop (Q1788), the strength at a tenth of light's speed, the share in Q1792, and how growth enters (Q1793).
- **Dropped beforehand:** that the drain might be slower than the full one, as section 9ED left open. Under the rule there is no such freedom.

## 7. What would count as what

Fixed beforehand.

- **"One rule does all three" stands** if Q1780, Q1781 to Q1783 and Q1784 to Q1787 hold. It falls if a star at rest takes in voxels, if the whirl needs a further input, or if the strength of the drain hangs on what fell in.
- **"Nothing new has to be put in" stands** if Q1777 and Q1778 hold. If the pace has to be given beside the count, it falls.
- **"Handing along marks a state of rest" stands** if Q1794 holds for any voxels that last, in good order or not. The way out of the weak force's conflict in which a voxel can not tell its next beat from its neighbor is then closed for a vacuum that hands voxels along, and only for that one.
- **The rule is in trouble** if Q1793 fails, for then its flow would not be settled in the space we live in.
- **It would be support for voxels** only if something measured told the vacuum's own now from any other. Nothing here can.

## 8. How each is worked

- *By letters* (sympy): the drift of a slow mass, the loop of beats, the metric with drain and whirl put into Einstein's equation, the uniform push.
- *A star of even density:* the pace from the rule's equation as a problem with two ends, against the closed formula. A second now next to the first would need a solution of $D^2\chi=4\pi(\rho+S)\chi$ that is smooth inside and nought far away.
- *A shell:* $C(R)$ from the formula, checked by laying the now through the shell numerically and by letting the volume between two spheres be the largest. Far time by a sum over radius along the now in coordinates that are smooth at the edge; a second time from the pace. Where the now turns back outside the shell ($W<0$ at the skin) the sum is taken along both branches.
- *A ball of dust:* the inside is a piece of a closed or flat universe of dust. One now at a time, from its middle outward: $p'=-2(S'/S)p-3\dot a\sqrt{1+p^2}$, $\tau'=ap/\sqrt{1+p^2}$, joined smoothly to the outside, which gives $C$ and far time. The pace from the difference of two nows, and a second time from the pace law on one now.
- *The second shell:* the same joining between two outsides, with the full drain of the first mass inside it.
- *The dial:* the two books of a steady flow (count, and energy for each voxel) and the place where the flow outruns its own wave.
- *Growth:* the double root of $1-2m/r-\Lambda r^2/3+(Kr/3-C/r^2)^2$.
- Every number is worked a second way. One picture.

## 9. Energy ledger, to be filled in

For a star at rest, a mass under way, the turning Earth, a star that falls in, a hole that drains for ten billion years, and with growth: what goes in, what is stored, what comes out, who pays.

## 10. What it can not show

That there are voxels. Why gravity has its two laws, or its strength. What the inside is. How a foam brings the rule about. Who pays for the voxels that growth makes. Whether shapes that are not round behave alike.

## 11. Sources

- The branch: sections 9ED, 9TA, 9UD, 9WA to 9WD, 9PC and 9PD of the living document, and the notes they name.
- *Published,* read today through a page reader: Franchini, Herrero-Valea and Barausse, <https://ar5iv.labs.arxiv.org/html/2103.00929>. Afshordi, <https://ar5iv.labs.arxiv.org/html/0907.5201>. Afshordi, Chung and Geshnizjani, <https://ar5iv.labs.arxiv.org/html/hep-th/0609150>. Bhattacharyya and others, <https://arxiv.org/pdf/1612.01824>. Ramos and Barausse, <https://arxiv.org/pdf/1811.07786>. Saravani, Afshordi and Mann, <https://ar5iv.labs.arxiv.org/html/1310.4143>. Beig and Ó Murchadha, <https://ar5iv.labs.arxiv.org/html/gr-qc/9706046>. Christodoulou and Rovelli, <https://arxiv.org/pdf/1411.2854>. The Kerr family, <https://arxiv.org/pdf/2404.15140>. Chruściel and Wald, <https://arxiv.org/abs/gr-qc/9304009>. Bartnik, Chruściel and Ó Murchadha, <https://scispace.com/pdf/on-maximal-surfaces-in-asymptotically-flat-space-times-5c3axvl78d.pdf>. Baez and Bunn, <https://math.ucr.edu/home/baez/einstein/node3.html>. Jacobson and Pulakkat, <https://arxiv.org/html/2508.03106v1>. Blas and Sibiryakov, <https://www.arxiv.org/pdf/1110.2195>. Lange and others, <https://arxiv.org/abs/2010.06620v1>. Bombelli, Henson and Sorkin, <https://ar5iv.labs.arxiv.org/html/gr-qc/0605006>. Bertschinger's notes, <https://ned.ipac.caltech.edu/level5/March02/Bertschinger/Bert4_7.html>.
- *From memory:* the steady flow of a fluid into a hole (Michel), the inside of a ball of dust (Oppenheimer and Snyder), how a sound wave's phase strays.

**Nothing here is a ruling.**
