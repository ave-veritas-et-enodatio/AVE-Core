# Can the electron's row of waves snap into strong and weak steps? What holds its coils in line, which pattern comes first, does the cut survive, and what is the stop? Definitions and tests

**Date:** 2026-12-26, 02:08Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Written before any script of this step ran. Paper only: levels of small tables of numbers that stand still, and least energies found by going downhill. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Whose choice.** Section 9ZE ended on a quick sum: if the strong and the weak step come from *sliding*, the row should not lean gently but snap, until something stops it. *The coordinator* picked that lead at 01:39Z, on paper, and asked to begin "with whatever could end it soonest: whether another pattern snaps first, and whether the cut in the middle survives", then what holds the coils and what the stop is. It is not *Grant*'s pick. It serves *Grant*'s question of 22:39Z on 25 December, "vacuum, or emergent from the voxels to the bonds/junctions?" The cut into lines is mine.
**Tags.** *Where:* the row is in one voxel's port. Whether it leans is asked of one voxel alone and of the bulk, and the answers may differ. *How fast:* at rest and in slow motion, but for Q2286. *How strong:* the lean is large signal, the electron on it small signal. *Depends on our net:* yes, a cubic net, one kind of particle at a time.
**Inputs, named as *Grant*'s ruling asks.** **Planck's constant.** One top speed for all, light's. Electrons with a half unit of spin and with exclusion, levels filled to the half. The coat's 174.1 GeV, the electron's 0.511 MeV. **That a port has places in a row, who is next to whom, and an even tie** of 0.4042 beats, the geometric mean of the trial's two steps 0.6327 and 0.2582 (section 9DP, question 49, on which *Grant* has not ruled). The trial's steps serve as the target.
**Working assumption** (*Grant*, 2026-12-25): no voxel has a definite state of its own, only the whole does.
**Labels.** *Grant*, *standard*, *published*, *mine*, *by hand*, *by head*, *identity*, *arithmetic*, *checked* as in the notes before.

## 1. Words

- **Place, step, light half, partner, pairs, arrow, beat:** as in section 9ZE. Step *a* ties the left wave of a place to the right wave of the next, *b* the right wave to the left wave of the next. An arrow is a over b, the same way all along.
- **Own tie:** what ties the left and the right wave of *one* place. It runs through the voxel's walls and counts only differences between neighboring voxels, so it is nought for a wave at rest. It is what makes the electron run as one wave and keeps its seven copies heavy.
- **Coil:** a left or a right wave of one place, taken as a thing that sits somewhere along the row. **Comb:** all left coils of a port, or all right ones.
- **Slide x:** the right comb moves along the row against the left one. x is counted so that a = c·exp(x) and b = c·exp(−x) for small x, so x = 1 is the way on which a step falls to 1/e. The trial's steps are x = 0.448.
- **Core:** a part of its own in each gap between two places, between coils that stay put. It leans toward one of the two steps that cross there: one grows by exp(θ), the other falls by it. An LVDT does that, a transformer with a movable core between two windings that are read against each other (*standard*). Its lean θ is counted like x.
- **Hold η:** a slide x takes the share ηx² off the own ties.
- **Contact tie C:** how strongly two coils would be tied if they lay face to face.

**One coil body for each place can not make an arrow at all** (*identity*): then a and b hang on one and the same distance and stay alike. An arrow asks for two bodies a place, or for a core.

## 2. Known beforehand, not to be sold as news

- From sb_slide.py, un-audited: the even row gives way to a slide once a slide of one length costs under 0.2078 beats, *if the own ties do not notice it*. The stiffness that would balance grows from 0.2078 to 0.2346 at the trial's steps.
- From sb_steps.py: how strongly the even row answers an arrow, 0.457, pairs, 0.176, an arrow that turns over from place to place, 0.395 (per beat, at a slightly larger even tie).
- *Checked,* section 9ZD and the note of 01:51Z today: a cut row has a partner at the cut. With 15 places a piece no place may then have an own tie at rest of more than $4\times10^{-12}$ beats, and light's noise makes 0.04. A partner that the coat gives its weight is excluded by the Higgs particle's decay into two lights. **Nothing in this step can cure that.** It asks only whether the cut stays open.
- Section 9ZE: which way an arrow points is a toss.

*Published, read today.* A ladder with crossed rungs and half a unit of magnetic flux in every mesh has a wave locked on each end, and nothing in it has to snap (Creutz, hep-lat/9902028). For carbon a table of ties and pushes gives a push that falls 1.3 to 2.0 times as fast as the ties at a chain's spacing (Wang and Mak, chem-ph/9410002; the ratio is my arithmetic). A carbon-like chain with spin keeps its strong and weak bonds under quantum trembling, one without spin loses them if the pull is weak (cond-mat/0508227 and what it cites).

## 3. What I expect by hand

- **(a) The coils hold each other.** The own ties are the strongest ties of the row, some 2 beats, and the steps 0.4. If a tie falls with distance, a slide moves the two coils of one place apart as well. The filled levels lose some 3.7 beats for each unit by which the own ties shrink (in the logarithm), and gain only 0.21 x² by the slide. So the slide pays only if η is under some 0.055. For the softest law I can think of, a bell-shaped tie, η = 1/(4 ln(C/c)). That asks for C over 30 beats, where the strongest tie in the net has 2. **In a drive this is cogging:** the teeth of the two combs lock by the same ties that carry the current.
- **(b) So pairs come first.** If a place moves as a whole, its own tie does not notice. That gives pairs, and pairs keep no light half apart.
- **(c) A core has neither trouble.** The coils stay, so the own ties stay. And since a core always raises one step while it lowers the other, it can not make pairs. So one voxel by itself would lean too.
- **(d) The cut.** A tie that the weak label forbids is nought at every distance. So nothing pulls on the core at the cut, and the W notices nothing. In the last step's rule it was the traffic itself that closed the cut. But the two pieces then toss separately.
- **(e) The stop.** If a push along the steps holds the core, one that falls β times as fast as the tie and just balances the levels in the even row, then the slope at small x gives an arrow for β under 1 + 0.299/0.117 = 3.55. Going on by powers of x, the trial's steps come out at β near 3.0. Two full shells push with β = 2 (*standard*, the square of the overlap). There the row should run out to a near 5 beats. Past a + b = 1.406 the next resting points of the net get light too, and the vacuum has more than one electron.
- **(f) A core trembles.** Between stops at ±0.448 its lowest state sits astride the middle. To take a side it has to be heavy, some 1,200 in units of ħ² over a beat for a lean of one. In a carbon chain the atoms are 22,000 times as heavy as the electrons. A port has nothing like that that I know of.

## 4. The lines, fixed now

*What could end it soonest*
- Q2277 (coils, bulk): "if own ties fall with distance along the row as the steps do, they hold the two combs in line. The even row gives way only for η under 0.045 to 0.070. For every law whose steepness does not grow faster the farther apart, that takes a contact tie over 20 beats, ten times the strongest tie in the net; and at no even step up to 0.703 does a contact tie as strong as the net's own 2.109 beats suffice"
- Q2278 (coils, bulk): "whole places that move in turn do not touch the own ties and give way at a stiffness of 0.10 to 0.13 beats; with the own ties' hold of a bell-shaped law and C = 2.109 the slide does not come at any stiffness; so pairs come first, and with 14 places no light half is left"
- Q2279 (cores, bulk): "a core makes no pairs. Of all leans that change from voxel to voxel on a grid of 8 by 8 by 8, or along the row, the one that is alike everywhere gives way first, at 0.205 to 0.210 beats; the one that turns over from gap to gap follows at 0.17 to 0.20"
- Q2280 (cores, one voxel alone): "one voxel by itself, 14 or 15 places, cores between stops at ±0.448 and a holder at nine tenths of the bulk's threshold: from 24 random starts the least energy leans the same way in every gap but at most the two at the ends, and there is a light half at each end. So the half turn would not need the walls"

*The cut*
- Q2281 (cores, joined voxels): "a row cut in two pieces of 15 places leans up to its ends: at rest every core is at its stop, each piece has one light half at each end, and an electron with the coat's 174 GeV at the cut weighs 0.45 to 0.60 MeV. No lean closes the cut, since what is forbidden stays nought (*identity*)"
- Q2282 (cores, joined voxels): "the two pieces toss separately: all four ways cost the same to 1e-9 beats a voxel without the coat; the coat's joint prefers the two that fit together by $10^{-22}$ to $10^{-20}$ beats a voxel. For one voxel that is nothing, and only a whole region can feel it"

*What holds, and what stops*
- Q2283 (bulk): "a push along the steps that balances the levels in the even row and falls β times as fast as the tie lets the row lean for β under 3.4 to 3.7, and gives the trial's steps at β between 2.8 and 3.2"
- Q2284 (bulk): "at β under 2.1 to 2.6 the reach a + b passes 1.406 and the vacuum has more than one light electron; at β = 2, two full shells, the row runs out to a strong step of 4 to 6 beats and over 50 to one. So plain exclusion is not the stop"
- Q2285 (bulk): "a stop takes the narrow window away: one per cent of a hard stop's place moves the electron's weight by 10 to 15 per cent, one per cent of the push's rate or strength by a factor of 1.3 to 3, where one per cent of the pull took a factor of 56"
- Q2286 (bulk, quantum): "a core with less inertia than 500 ħ² over a beat, for a lean of one, does not take a side, even with nothing but its stops to hold it"

## 5. How it is worked

- **Q2277:** the slope of the levels' energy over the logarithm of the own ties, from the closed sum over waves and along an endless row, grids of 16, 24 and 32. Least η by going through all even steps from 0.05 to 0.703. The bound for the laws: let $L(z)$ be the logarithm by which a tie has fallen at the offset $z$ along the row, with $L''$ not growing. Then $L'(h)$ is at most $h L''(0)$ and at most $2\,(L(h)-L(0))/h$, so $\eta=L''(0)/2L'(h)^2\ge1/(4\ln(C/c))$, and the bell shape meets it. Then the whole way of the slide up to a full notch, for a bell-shaped and a plain exponential law.
- **Q2278, Q2279:** the answer of the even row to small changes with every wavelength, along the row and across the voxels, for the four things that can move: slide, whole places, lean, and shrinking as a whole.
- **Q2280, Q2281:** downhill from random starts with hard stops, all cores free, on the shared levels of sb_row.py. One voxel alone: no walls, only the wave at rest counts. Joined: 24 by 24 by 24 waves, folded.
- **Q2282:** two pieces side by side, each up or down, and the coat's joint as a small tie at the cut, by its second order.
- **Q2283 to Q2285:** the endless row with one number for the lean, roots of the slope.
- **Q2286:** one core between hard stops, in the mean of all others: the inertia at which a lean first pays, from the exact states of the box.
- **A second code** for the main numbers: patterns laid out on real rows of 12 places in one table, both spins, energies compared by small differences.

## 6. The verdict, by a rule fixed now

- **"Coils that slide are out"** if Q2277 and Q2278 hold.
- **"A core that leans can do it on paper"** if Q2279, Q2280 and Q2281 hold. The price is then what Q2283 to Q2286 ask of it.
- **"The snap lead is dead"** if Q2277 and Q2278 hold and one of Q2279 or Q2281 fails.
- **"The stop is found"** only if a push that is known gives the trial's steps, or a hard stop has a reason. Otherwise the stop is put in, and I say so.

## 7. Energy, to be stated with the result

For each place and for a voxel: what the levels give, what the own ties, the holder and the stop take, what is given off, and who pays where it does not balance.

## 8. What it can not show

That there are voxels, places in a row, coils or cores. The reckoning is a mean one. What a core would be is not asked here, only what it would have to do. The partner at the cut stays, whatever comes out.

Nothing here is a ruling.
