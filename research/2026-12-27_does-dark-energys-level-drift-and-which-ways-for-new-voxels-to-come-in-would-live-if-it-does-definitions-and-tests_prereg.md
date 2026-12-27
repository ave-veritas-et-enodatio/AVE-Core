# Does dark energy's level drift, and which ways for new voxels to come in would live if it does? Definitions and tests

**Date:** 2026-12-27, 09:38Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Thirteen lines, Q2759 to Q2771. **No script of this step has run at this commit, and no paper of 2026 on the subject has been opened.** Seen so far: the titles on one page of search results, no abstract. The numbers "by hand" below come from closed formulas and a pocket calculator, and section 6 says which lines that leaves open. Paper only: sums over redshift and least-squares fits to published distances. Nothing is stepped in time but one swinging number and one leaking one (Q2763). Not the AVE engine. No file on `main` edited, no claim minted.

**Whose choice.** It is test 13 of the plan. The plan's words: "Does dark energy's level drift? The latest survey leans toward a slow drift, at about 3 sigma. If that holds up, voxels that all come in alike are out". That it comes next is the coordinator's pick (another Claude), in the plan's order. The cut into lines is mine.

**Tags.** *Kind:* a measurement read, and what it says about new voxels. *Where:* bulk, the room between the galaxies, billions of light-years at a time; no single voxel is asked anything. Where matter holds together, in the galaxy or here on Earth, space does not grow and no voxel comes in. *How fast:* the level is watched over 5 to 10 billion years, a voxel's beat takes $10^{-37}$ s. *How strong:* the smallest signal there is, the level itself. *Depends on our net:* no, but for the two numbers for light's noise in Q2767.
**Inputs, named as *Grant's* ruling asks.** **Planck's constant:** only in the voxel's beat and in light's noise (Q2766, Q2767). Light's speed, gravity's strength, the surveys' distances and brightnesses, three numbers of the early sky.
**Put in by hand:** the height of the level, today's 5.25e-10 J/m³; new voxels of one fixed size as the way space grows (sections 9A, 9UA); that they can form at all (*Grant's* working assumption, 05:48Z); a flat universe with three light neutrinos; that matter thins as room grows (but in Q2765); and each make's own law. The voxel's width of 3.5e-29 m is the branch's old ceiling, and out for an electron since section 9QD.
**Working assumption (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one.** Nothing here hangs on it. All that is asked is what very many voxels hold on the mean.
**Labels.** *Grant*, *the coordinator*, *standard*, *published*, *from memory*, *mine*, *by hand*, *arithmetic* or *identity* (could hardly fail), as in the notes before.

---

## 1. What is known so far

- *Published, and from memory:* DESI's second release (2025, <https://arxiv.org/abs/2503.14738>) has 13 distances to galaxies and quasars. Together with the early sky a level that is described by two numbers fits better than a steady one at 3.1 sigma. With supernovae it is 2.8 (Pantheon+), 3.8 (Union3) and 4.2 (the Dark Energy Survey's). The last set has since been calibrated anew, which left 3.2.
- *Section 9UA (2026-12-25), mine:* DESI's distances and three numbers of the early sky, without supernovae. Steady fits. Voxels that come in late do so only if they come in very sharply (steepness over 8 to 11). A level that rises and then falls gains 7.9 in chi squared, 2.3 sigma. "No skin, no clamp and no resistor does that."
- *Section 9KC:* a given number of voxels leaves a level that surveys rule out.
- *Section 9WC, question 222:* light's even noise need not weigh if gravity reads from a floor common to the whole vacuum. *Grant's* working assumption of 2026-12-27, 05:48Z, goes the same way: gravity reads only changes from the resting level.
- *The plan's datasheet:* "A dark energy level that never drifts. New voxels that all come in at one size give that on paper. How high the level is, is still put in."

What nobody on this branch has asked: what the supernovae do to the makes of section 9UA; what a drift would say about a new voxel beside an old one; whether anything a voxel vacuum could do looks like the drift that is hinted at; and whether "never drifts" and "gravity reads only changes" go together.

## 2. Words, defined

- **Level, $u$:** the energy per volume that gravity sees where there is nothing, dark energy. **Pull, $\tau$:** the pull per area of the same stuff. Both as read from how fast space has grown.
- **Drift:** the level at an earlier time over today's is not one. **Falls, rises:** as time goes on.
- **Cost** of a new voxel: what the pull pays for its room. **Holding:** what a voxel that is there holds on the mean. Both only in the part that gravity reads.
- **Two numbers:** the surveys' own yardstick for a drift, $w=w_0+w_a\,z/(1+z)$. It is no make. **Gain:** by how much chi squared falls below that of a steady level on the same data.
- **Make:** a rule for how new voxels come in, or for how the vacuum's state changes, with its books closed. One **dial** is one free number.
- **Three supernova sets:** Pantheon+, Union3 and the Dark Energy Survey's newest calibration. They share supernovae, so only one at a time. **Early sky:** three numbers from the oldest light. **Near ones:** supernovae nearer than redshift 0.1.

**The problem space:** the level between redshift 2.3 and today, as distances see it. **The solution space:** makes of a voxel vacuum with one or two dials, each with its books closed.

## 3. The answer by hand, before any script

**(a) The books.** Growth by a factor $e$ in length: $du/dN=3(\tau-u)$ if nothing but the pull feeds the vacuum (*identity*). So **the level can only fall if the vacuum pulls less than it holds, and only rise if it pulls more.**

**(b) A new voxel beside an old one.** Voxels have one fixed size. Then the pull is what a new one costs and the level is what the old ones hold on the mean, each over a voxel's room. So the surveys' number is
$$-w(z)=\frac{\text{what a new voxel costs at }z}{\text{what a voxel holds on the mean at }z}.$$
A steady level says that new and old are alike. That is all that "all come in alike" means, and any drift says they are not. It is a fair test, because growth has brought in most of the voxels between the galaxies lately: with 0.315 matter 65 per cent of them are younger than the Sun, and 70 per cent came in since redshift 0.5, 5.2 billion years ago.

**(c) The makes.** $E$ is the pace of growth over today's, 1.32 at redshift 0.5.

| Make | Its law | Goes which way | Dials |
|---|---|---|---|
| all alike, a battery on charge | $u$ stays | nowhere | 0 |
| **late:** voxels come in only as the pull climbs over what they cost | $u\propto E^{1/n}$, $n$ the steepness; or a battery with an inner resistance, $u=1-r+rE$ | falls, and less and less | 1 |
| **leak to rest:** what the vacuum holds over its rest goes into heat that stays, with a time of its own $t_c$ | $\dot V=-V/t_c$, heat thins with the room | falls, and more and more | 1 |
| **swing to rest:** the whole vacuum starts off its rest, is held still by fast growth and swings back when growth has slowed | $\ddot\varphi+3H\dot\varphi+m^2\varphi=0$, rest at nought | falls, and more and more | 1 |
| **young unlike old:** since redshift $z_s$ a new voxel costs $c_1$ and not $c_0$ | $u=c_1+(c_0-c_1)\left(\frac{1+z}{1+z_s}\right)^3$ | falls or rises toward $c_1$ | 2 |
| **matter feeds it** or is fed by it | matter not made of atoms thins as $a^{-3-\delta}$, the vacuum gets the rest | rises for $\delta>0$ | 1 |
| *two numbers* | *no make* | either | 2 |

*Late* has $1+w_0=0.16/n$ and more of it earlier. *Leak* has $1+w_0\approx0.27x/(1+0.27x)$ with $x=1/H_0t_c$. *Swing* has $1+w_0\approx0.15\,(m/H_0)^2$ up to a few per cent.

**(d) What the hint asks for.** With the published pairs of numbers from memory a new voxel costs today 16 to 33 per cent less than the mean one holds, and cost 15 to 21 per cent more at redshift 1. The two were alike at redshift 0.35 to 0.44. So the level rose first and then fell. *Late* falls less and less and goes the wrong way. *Leak* and *swing* can do the fall and not the rise.

**(e) Rare means sharp.** A new voxel, or a slip of an old one, that comes once in $10^{54}$ beats goes as the pull to the power of 120 or more (section 9UA). Then the level goes as $E^{1/120}$ or, if it leaks that way, as $t^{-1/120}$. Either is under half a per cent since redshift 0.5. So **a drift of some per cent can't come from anything that single voxels do rarely.** What is left is a motion that all voxels make together, with a beat of its own of 1.2 to $1.7\times10^{-33}$ eV, 54.6 powers of ten under a voxel's beat.

**(f) If the size of the voxels did it.** Say the level goes as one over the third or fourth power of the size, as a fixed energy a voxel or light's noise does. Then 10 to 20 per cent since redshift 0.5 are 2.5 to 7 per cent in size. Where light's noise on the voxels is what stiffens space (sections 9UD, 9LD), gravity's strength goes as the size squared, and would move by 1 to $2.7\times10^{-11}$ a year. Lunar ranging allows $2.4\times10^{-14}$. 1/137 runs with the voxel's size, by 1.7 in 137 for each factor of $e$, and would move by 0.6 to $1.7\times10^{-13}$ a year. Clocks allow $6.8\times10^{-19}$. If the level is instead the small rest that light's noise leaves, $2\times10^{-99}$ of it at 3.5e-29 m, a change of size by 1 part in $10^{100}$ would do, and nothing else would show it.

**(g) Two working assumptions side by side.** *Gravity reads only changes from the resting level.* *Voxels come in alike and the level never drifts.* A level that never moves is the resting level. So at its word the first says that gravity sees nothing there, and there is no dark energy at all. Either gravity's floor lies 5.25e-10 J/m³ under the resting level, which is one more number put in. Or the vacuum is not at rest yet, and then the level has to fall and can never rise, with one dial.

**(h) The books of a drift.** For each cubic meter of today's room 0.30 were there at redshift 0.5. *Steady:* the pull put in 3.70e-10 J since. *With the hint's numbers:* 3.4 to 3.6e-10, since the pull was weaker than what is held. *No gap in either.* A leak's heat would be some 10 to 20 per cent of the level, over a thousand times all the light in the sky, so it would have to be dark.

## 4. The lines, fixed now

*What is measured*

- Q2759: "the newest published joint fits of galaxies, early sky and one supernova set put a drift with two numbers at 2.3 to 3.9 sigma, by the set; none with a supernova set of today's calibration reaches 4 and at least one is under 3; without supernovae it is 2.5 to 3.3; if Euclid's first release has a number of its own, it lies within 2 sigma of a steady level and of that drift as well; so by the rule of section 6 voxels that all come in alike are in doubt, and neither out nor safe"
- Q2760: "on DESI's 13 distances, three numbers of the early sky and one supernova set two numbers gain 4 to 9 with Pantheon+, 9 to 16 with Union3 and 6 to 13 with the Dark Energy Survey's newest set; the level then peaks between redshift 0.3 and 0.6, 5 to 20 per cent over today's, and was 0.6 to 0.9 of today's at redshift 2"

*What it says about voxels*

- Q2761: "at one fixed size and with nothing but the pull to feed the vacuum, -w is what a new voxel costs over what a voxel holds on the mean; 65 per cent of the voxels between the galaxies are younger than the Sun; with one number for all times new and old are alike within 6 per cent at two sigma with every supernova set; with the best two numbers a new one costs today 10 to 35 per cent less than the mean one holds and cost 10 to 25 per cent more at redshift 1"
- Q2762: "voxels that come in late go the wrong way: with every supernova set and without any the best lateness is nought or less, or within one sigma of nought, and gains under 2; lateness that makes 10 per cent since redshift 0.5 fits worse than steady by more than 10"
- Q2763: "a vacuum that goes to its rest, by leak or by swing, gains under 1 without supernovae and 1 to 8 with them, most with Union3; it stays behind the two numbers by 4 to 9 with every set, so by the rule of section 6 neither lives as an account of the hint, and the rise alone is worth 1.5 to 3 sigma"
- Q2764: "young unlike old from one date on gains at most 3 more than the leak or the swing, with a date later than redshift 0.6, and the young then hold 5 to 35 per cent less"
- Q2765: "matter that is not made of atoms feeds the vacuum: without supernovae that gains 2 to 5 with one dial, 1 to 6 per cent of that matter's energy since the early sky; with supernovae it gains under 4 with every set"

*Why a drift is hard to make*

- Q2766: "anything that single voxels do as rarely as once in 1e54 beats is so sharp that it moves the level by under half a per cent since redshift 0.5, late or leaking; a drift of some per cent would leave only a motion that the whole vacuum makes together, with a beat of 1e-33 eV, 54 to 55 powers of ten under a voxel's"
- Q2767: "if the voxels' size carried the drift, gravity's strength would move 300 to 1,200 times faster than lunar ranging allows and 1/137 some 1e5 times faster than clocks allow; if the level is the rest that light's noise leaves, 1 part in 1e100 in size is enough and nothing else shows it"

*Grant's rule for gravity*

- Q2768: "gravity that reads only changes from the resting level, and voxels that all come in alike with a level that never drifts, do not go together without one more number: at its word the rule leaves no dark energy, which fits worse than steady by more than 300; a vacuum that is not at rest yet has a level that only falls, and at two sigma its leak takes longer than 12 to 40 billion years, by the supernova set"

*How firm the hint is*

- Q2769: "what supernovae add to the gain hangs on the near ones: with the brightness of those nearer than redshift 0.1 left free the gain falls to within 2 of that without supernovae, and the offset that does it is 0.02 to 0.06 magnitudes, 2 to 6 per cent in brightness"
- Q2770: "the rise hangs on the early sky: with only its share of ordinary matter kept two numbers gain 1 to 6 with Pantheon+, 4 to 11 with Union3 and 3 to 10 with the Dark Energy Survey's, and the level at redshift 1.5 is not known to better than 25 per cent either way"

*Energy*

- Q2771: "for each cubic meter of today's room the pull has put in 3.7e-10 J since redshift 0.5 if the level is steady and 3.4 to 3.6e-10 with the best two numbers, 5.25e-10 are stored, nothing goes out, and there is no gap in either; a leak's heat would be 5 to 20 per cent of the level and more than 500 times all the light in the sky, so it would have to be dark; light's noise in each new voxel stays unpaid as before"

## 5. How each is worked

- **Q2759.** Reading: DESI, the Dark Energy Survey, Union, Pantheon, the Atacama and South Pole telescopes, Euclid, and at least one review of 2026. A table of who finds how many sigma on which data.
- **Q2760, Q2762 to Q2765, Q2768 to Q2770.** One program for all: DESI's 13 distances with their covariance, three numbers of the early sky with theirs, one supernova set with its full covariance and its common brightness left free. Matter's share, the pace of growth and the share of ordinary matter are fitted along in each case. Supernova data from the public repositories of their makers. If a set can't be had it is left out and said so. *Checks:* the published gains for the same data within 2; section 9UA's numbers without supernovae.
- **Q2761.** Ages from the closed formula for a flat universe. The rest from Q2760.
- **Q2763.** The swing by stepping its one equation from far back, the leak by a sum over time. *Check:* the closed formula for a slow swing.
- **Q2766, Q2767, Q2771:** closed formulas and arithmetic.
- **Sigma** for two free numbers more: a gain of 6.2 is 2 sigma, 11.8 is 3, 19.3 is 4, 28.7 is 5. For one more: the root of the gain.

## 6. What could fail, and how the answer is decided

- **By hand, identity or arithmetic, could hardly fail:** the first two clauses of Q2761, all of Q2766, Q2767, the first half of Q2768, most of Q2771. They still can show a slip of mine.
- **Known from memory in part:** Q2759, Q2760.
- **Could fail:** **Q2759 for all that came out in 2026, all numbers of Q2762 to Q2765, the times in Q2768, Q2769, Q2770.**
- **"Voxels all come in alike" is out** if a published joint fit with a supernova set of today's calibration has a drift at 5 sigma or more, and a second set that was calibrated by others has it at 4 or more. **It stands** if all of them are under 3. **It is in doubt** otherwise.
- **A make would live if the hint is real** if it comes within 4 of the two numbers' chi squared with at least two of the three sets, and breaks no other measurement. **It goes the wrong way** if its best dial is nought within one sigma, or on the side where it means nothing.
- **If no make of a voxel vacuum lives,** then a drift that firms up sinks more than "all alike": it sinks every way for new voxels to come in that this branch has.

**What it cannot show.** That there are voxels: a plain constant fits as well as "all alike" with nothing to set. Why the level has its height. Where the surveys have a fault, if they have one; only what a fault would have to look like. The makes are those I could think of. *A boundary that pays* is test 16's business.

## 7. Energy ledger, as the result will have to state it

In, stored and out for one cubic meter of today's room since redshift 0.5, for a steady level, for the best two numbers, for a leak, a swing and matter that feeds the vacuum, and what stays unpaid.

## 8. Sources

Branch sections 9A, 9EB, 9KC, 9LD, 9QD, 9UA, 9UD, 9WC, the plan's tab of the framings document. *Published:* DESI's second release, <https://arxiv.org/abs/2503.14738>. Limits on gravity's strength (lunar ranging, arXiv 2012.12032) and on 1/137 (clocks, arXiv 2301.03433) as quoted in the note of 2026-12-23 on what sets the level.
