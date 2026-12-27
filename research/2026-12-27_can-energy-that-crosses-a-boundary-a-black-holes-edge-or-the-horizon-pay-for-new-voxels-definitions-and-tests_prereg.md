# Can energy that crosses a boundary, a black hole's edge or the horizon, pay for new voxels? Definitions and tests

**Date:** 2026-12-27, 10:33Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Fourteen lines, Q2772 to Q2785. **No script of this step has run at this commit, and no paper has been opened for it.** The numbers "by hand" below come from closed formulas and a pocket calculator, and section 6 says which lines that leaves open. Paper only: arithmetic, sums over redshift, and least-squares fits to published distances with the tools of test 13. Nothing is stepped in time. Not the AVE engine. No file on `main` edited, no claim minted.

**Whose choice.** The idea is *Grant's*, typed 2026-12-27, 05:48Z, on whether new voxels can form: "Yes I think that’s the most natural answer, and that there’s some boundary energy flow we can or haven’t detected (black holes, horizon of universe, ect)". *Grant* said yes to the test at 05:54Z. It is test 16 of the plan: "Can energy crossing a boundary pay for new voxels? [...] Sunk if the flow would have been seen already, if it can’t reach voxels everywhere, or if it only covers the bill for dark energy and leaves light’s noise in each new voxel unpaid". That it comes next is the coordinator's pick (another Claude). The cut into lines is mine.

**Tags.** *Kind:* an energy bill, who could pay it, and what the sky says about each payer. *Where:* bulk, the room between the galaxies, and the two kinds of boundary that *Grant* names. Where matter holds together space does not grow and no voxel comes in. *How fast:* the bill is asked over billions of years, a voxel's beat takes $10^{-37}$ s. *How strong:* dark energy's level is the smallest signal there is, light's noise the largest. *Depends on our net:* no, but for light's noise in a voxel.
**Inputs, named as *Grant's* ruling asks.** **Planck's constant:** in light's noise and in what a horizon or a hole glows by itself. Light's speed, gravity's strength, the pace of growth, the surveys' distances and brightnesses, three numbers of the early sky, counts of black holes and of matter.
**Put in by hand:** the height of the level, today's 5.25e-10 J/m³; new voxels of one fixed size as the way space grows (sections 9A, 9UA); a flat universe with three light neutrinos; each payer's own law.
**Working assumptions, all *Grant's*:** new voxels can form, and gravity reads only changes from the vacuum's resting level (2026-12-27). A flow that is under way counts here as such a change, so gravity reads it. No voxel has a state of its own, only the whole vacuum has one (2026-12-25); nothing here hangs on that.
**Labels.** *Grant*, *the coordinator*, *standard*, *published*, *from memory*, *mine*, *by hand*, *arithmetic* or *identity* (could hardly fail), as in the notes before.

---

## 1. What is known so far

- *Section 9UA:* a level holds steady if new voxels come in freely at one size, because there the pull equals the energy per volume. "For the whole vacuum nobody is left outside to do the work. [...] If the vacuum has an edge, as *Grant* sees it, something there has to hold $5.25\times10^{-10}$ N on each square meter. Open."
- *Section 9LB (arithmetic):* a flow in at the horizon could pay the measured level, some $4\times10^{52}$ W, not light's noise, for that would take $5\times10^{98}$ times the largest power that light's speed and gravity allow together.
- *The framings thread's first pass (by hand, read by nobody else):* 3.75e52 W out to where space recedes at light's speed, 0.16 W for each square meter of that edge. All black holes emptied would pay for some 3 million years. A flow at light's speed would hold 0.75 to 3.6 times the dark energy while under way. The work of the pull does the same 3.75e52 W already.
- *Test 13 (section 9QE):* with one number for all times $-w$ is 0.92 to 1.04 at two sigma.
- *Question 222:* where gravity's zero lies is open.

What nobody on this branch has asked: how much of the bill a flow could pay at the most before the surveys would show it; whether a payer made of matter would show there at all; what passes over the horizon now, and which way; what single black holes would look like if they paid; and what sets how finely a supply has to be metered.

## 2. Words, defined

- **Level, $u$:** the energy per volume that gravity sees where there is nothing. **Pull, $\tau$:** the pull per area of the same stuff.
- **Bill:** what the new room holds as it comes in, $3Hu$ for each cubic meter and second, with $H$ the pace of growth. **Noise bill:** the same with light's own noise in each new voxel, 10,200 J at 3.5e-29 m, in place of $u$.
- **Pull's own work:** force times speed at the walls between voxels. *It is not counted as a flow from a boundary,* because each voxel gets it through its own walls from its neighbors. I fix that here, so that I can't call the old payer a new one afterwards.
- **Flow:** energy that sets out at a boundary far away and is given to new voxels. **Share, $\varphi$:** the part of the bill that a flow pays; the pull pays the rest, $\tau=(1-\varphi)u$. **Under way:** set out and not yet given over.
- **Where space recedes at light's speed:** 14.5 billion light-years. **Event horizon:** what sets out today from beyond it never gets here, 16.7. **Farthest light in view:** 46. *Holes:* black holes, those left by stars and those in the middles of galaxies.
- **Purse:** what gravity's own books hold against everything that gravity reads, $-3H^2c^2/8\pi G$ for each cubic meter.

**The problem space:** energy that crosses a horizon or a hole's edge and ends in new voxels, between redshift 2.3 and today. **The solution space:** something that travels like light; matter; black holes that give off energy, voxels, or a pull from inside; and a horizon whose size sets the level.

## 3. The answer by hand, before any script

**(a) The bill.** $3Hu$ is 3.4e-27 W for each cubic meter. For a room as large as the Earth that is 4 millionths of a watt. Out to 14.5 billion light-years it is 3.73e52 W, 0.157 W for each square meter of that edge. It is 1.03 times $c^5/G$, and that is no clue: the ratio is 1.5 times dark energy's share of everything (*identity*).

**(b) What crosses the horizon now** (*identity*). Through each square meter that stands still at distance $r$ voxels drift out with speed $Hr$ and carry $u\,Hr$ away. The pull does the work $\tau\,Hr$ inward. The two cancel if the pull equals the level. So there *are* two flows at the horizon, 3.7e52 W each, one in and one out, and a detector sees only their difference. The surveys' $-w$ is how well they match. **What is left over is matter that recedes over the edge, and it goes out.** At the event horizon that is 0.40 of the bill today, 2.15 at redshift 1, 5.2 at redshift 2.

**(c) A flow from far away.**
- *From all sides alike.* In an even universe no direction is special. So nothing can stream on the mean, and what comes in from all sides is a store that fills the room. Also each place lies on the horizon of another. A supply at the horizon is therefore a supply at every place, some billions of years earlier.
- *If it travels like light* its store thins as $a^{-4}$ and pays $3\varphi u$ for each $e$ of growth. Used up just today it was $\tfrac34\varphi u\,(a^{-4}-1)$: 3.0 $\varphi u$ at redshift 0.5, 11 at 1, 60 at 2. It would lift the level then. Tests of the distances to a few per cent leave $\varphi$ a few per cent.
- *If it has been under way since the early sky,* 0.3 kinds of neutrino's worth leave 7e-6.
- *What does come in from the farthest horizon* is the oldest light, 3.1e-6 W for each square meter from one side, 50,000 times too little.
- *What sets out today from 14.5 billion light-years* gets here in some 36 billion years, with an eighth of its energy. *From beyond 16.7* it never does.
- *An outer edge of the voxels,* if there is one, lies beyond 46 billion light-years, for the oldest light looks alike from everywhere. Nothing that it ever did has reached us.

**(d) If matter pays.** Then the total is $\rho_m a^{-3}+u$ with matter that loses $3\varphi u$ for each $e$. The sum is $(\rho_{m0}+\varphi u)a^{-3}+(1-\varphi)u$. That is the growth of a universe with a steady level $(1-\varphi)u$, to the last digit. **So distances measure the pull and not the level,** and a payer made of matter does not show in them. It shows as matter that is missing today. All of the bill since redshift 0.5 would have used up 1.5 times all the matter there is.

**(e) Black holes.** Those left by stars hold some 4 parts in 10,000 of everything (*from memory*). They would be empty in 2.8 million years. A hole of ten suns would give off 2e34 W, 50 million Suns. In a pair with a star that loss would widen the orbit: by 19 ms a year in A0620-00 and 10 ms in XTE J1118+480, where the orbits are seen to shrink by 0.6 and 1.9 (*from memory*).
*Voxels in place of energy.* If voxels that run into holes came out again between the galaxies: the edges of all holes pass 1e-20 to 1e-19 of what forms, most of it at the largest. If new voxels came out of the holes in the middles of big galaxies, one in 100 cubic megaparsecs, they would have to stream faster than light out to 240,000 light-years from each.
*Holes whose inside pulls* (*published idea, from memory:* Croker, Farrah and others). Matter that falls in turns into stuff that pulls as dark energy does, and the hole's weight grows with the room. Then the level goes with all the stars made so far, each counted by how dense space was then. With the usual curve for stars (*from memory,* Madau and Dickinson 2014) the level stood at 99 per cent of today's at redshift 0.5, 95 at 1 and 75 at 2. It would have taken half of all atoms, and the holes would weigh 1,700 times what is counted.

**(f) The horizon as the thing that sets the level.** *Published idea, from memory* (Li 2004, after Cohen, Kaplan and Nelson 1999): the level goes as one over the horizon's size squared. With the distance where space recedes at light's speed, or with the farthest light in view, growth would not speed up. With the event horizon it does. Then the level falls first and rises later, and the lean in the surveys goes the other way round. *What light's noise makes of a box of that size* is $10^{-130}$ J/m³, 120 powers too small. *What such a horizon glows by itself* is 125 powers too weak.

**(g) Light's noise.** The noise bill is 1.7e151 W out to 14.5 billion light-years. Energy under way inside a ball of radius $R$, straight in and used up evenly, is $PR/4c$. Once it passes $Rc^4/2G$ the ball closes off as a black hole. So a flow brings at most $2c^5/G=7.3\times10^{52}$ W into any ball, however large. The noise bill grows with the ball's volume. **So a flow could feed only balls of 0.22 micrometers.** With voxels of 3.65e-31 m, where section 9QD has them now, half a nanometer. No hole and no horizon is that near to every voxel.

**(h) How the books close without a flow** (*identity*). In a vacuum that takes in voxels at one size, the whole pull equals the whole level, whatever the level is made of. So there are two ways and no third. Either the noise in new voxels brings its own pull along, and that pull's work is what the noise costs. Or a voxel's own law gives the noise back (section 9LB, put in by hand to 98 digits). In *gravity's* books nobody outside is needed: the pace of growth counts as $-7.67\times10^{-10}$ J/m³ and all that gravity reads as $+7.67\times10^{-10}$ (*Friedmann's law for flat space, read as a balance*). Each new cubic meter adds 5.25e-10 on one side and takes it from the other. For light's noise that purse is $3\times10^{98}$ times too small.

**(i) How finely a supply has to be metered.** Voxels keep one size against a spring as stiff as light's noise, times 0.4 to 10. A supply of voxels that falls short of the room by one part in $x$ stretches them, and the stretch is a pull that gravity reads. A tenth of the level is reached at 1 part in $10^{99}$ to $10^{101}$. Nothing that set out billions of years ago can be metered so well. **So whatever pays has to answer to the pull on the spot.**

## 4. The lines, fixed now

*What crosses the horizon*

- Q2772: "out to where space recedes at light's speed the bill is 3.7e52 W, 1.03 times c^5/G; the pull's work brings in just that and the voxels that drift out carry just that away; what is left over is matter, it goes out, and at the event horizon it is 0.40 of the bill today and 2.1 to 2.2 of it at redshift 1"
- Q2773: "what sets out today from where space recedes at light's speed gets here in 33 to 38 billion years with a ninth to a seventh of its energy, and from beyond 16.7 billion light-years never; so no flow that sets out now at a horizon can pay for the voxels of today"

*A flow that is under way*

- Q2774: "a flow that travels like light, is used up by now and set in at redshift 0.5, 1 or 2 pays at most 0.3 to 9 per cent of the bill at two sigma, with each supernova set and without, the less the earlier it set in; under way since the early sky it pays under 1 part in 100,000; the oldest light, which does come in from the farthest horizon, is 50,000 times too weak"
- Q2775: "a payer made of matter leaves every distance as it is, to the last digit, because distances measure the pull and not the level; it would be missing today, and the published counts of matter today against the early sky's leave it at most 12 per cent of the bill at two sigma; without the pull the room since redshift 0.5 would have used up 1.5 times all the matter there is today"
- Q2776: "if a fixed share of the matter that leaves over the event horizon turned into level, that share would be under 6 per cent at two sigma with each supernova set and without, and would cover under 3 per cent of the bill today"
- Q2777: "if the drift is real it could itself be such a flow: with two dials, its share and when it set in, it gains 4 to 11 with each supernova set, comes within 4 of the two numbers with at least two of them, sets in between redshift 0.3 and 1, pays 2 to 9 per cent of the bill, and takes 4 to 20 per cent of all matter's energy at one stroke"

*Black holes*

- Q2778: "all black holes would be empty after 1 to 6 million years; a hole of ten suns would give off 1 to 5e34 W; the two holes with stars whose orbits are timed best would widen their orbits by 5 to 45 ms a year, and they are seen not to, by more than ten times the error"
- Q2779: "voxels that run into holes and come out elsewhere are 1e-21 to 1e-18 of those that form; voxels that come out of the holes in the middles of big galaxies would have to outrun light within 100,000 to 500,000 light-years of each"
- Q2780: "holes whose inside pulls, with the level set by all the stars made so far and no dial, fit within 5 of a steady level either way with every set and without; the level then stood at 97 to 99.5 per cent of today's at redshift 0.5, 91 to 97 at 1 and 65 to 85 at 2; but they would have to have taken in 30 to 80 per cent of all atoms and to weigh over 500 times what is counted"

*The horizon as the thing that sets the level*

- Q2781: "a level tied to where space recedes at light's speed, or to the farthest light in view, fits worse than a steady one by more than 1,000; tied to the event horizon, with one dial, it stays behind a steady one by 0 to 10 without supernovae and by 8 to 40 with each set, and goes the wrong way for the drift"

*Light's noise*

- Q2782: "light's noise in the new voxels costs 1.7e151 W out to 14.5 billion light-years at 3.5e-29 m and 1.4e159 W at 3.65e-31 m; a flow can bring at most 2 c^5/G into any ball without closing it off, so it could feed balls of 0.22 micrometers and of 0.5 nanometers and nothing larger"
- Q2783: "in a vacuum that takes in voxels at one size the whole pull equals the whole level, so light's noise either brings its own pull along or is given back by the voxel's own law, and there is no third case; in gravity's own books the pace of growth holds just what everything that gravity reads adds up to, 7.7e-10 J/m^3, so dark energy's bill is paid on the spot, and for light's noise that purse is 3e98 times too small"
- Q2784: "a supply that does not answer to the pull itself would have to match the growth of room to 1 part in 1e99 or finer"

*Energy*

- Q2785: "for one cubic meter of today's room since redshift 0.5: the pull 3.69e-10 J in and 5.25e-10 J stored with no flow; with the largest flow that the surveys allow under 0.35e-10 J of it would come from the flow; out nothing; light's noise in the same room is 1.7e89 J at 3.5e-29 m, and no boundary pays it"

## 5. How each is worked

- **Q2772, Q2773, Q2778, Q2779, Q2782 to Q2785:** closed formulas, sums over redshift, arithmetic.
- **Q2774, Q2776, Q2777, Q2780, Q2781:** the program of test 13 with the payer's level put in: DESI's 13 distances, three numbers of the early sky, one supernova set at a time (Pantheon+, Union3.1, the Dark Energy Survey's, all in today's calibration), and none. Matter, pace of growth and ordinary matter are fitted along. *At two sigma* means 4 in chi squared above the best fit with a share of nought or more.
- **Q2775:** *algebra,* and reading: counts of matter today by lensing, clustering and clusters of galaxies; published fits of matter that pays in step with the growth of room, if there are any.
- **Reading, after this commit:** the counts of black holes; the timed orbits; the makers and the critics of holes whose inside pulls; fits of a level tied to the event horizon; the count of neutrino kinds.
- **A second program** by another route for the numbers that carry the answer.

## 6. What could fail, and how the answer is decided

- **By hand, identity or arithmetic, could hardly fail:** Q2772, Q2773, the first half of Q2775, Q2779, Q2782 to Q2784, most of Q2785. They still can show a slip of mine.
- **Could fail:** **Q2774, the counts in Q2775, Q2776, Q2777, the orbits in Q2778, Q2780, Q2781.**
- **A boundary pays dark energy's bill** *stands* if some flow from a horizon or from holes could pay more than half of it since redshift 0.5, at two sigma, with at least two of the three supernova sets, and breaks no other measurement. It is *sunk* if none can pay more than a tenth. *In doubt* otherwise.
- **A boundary pays light's noise** is *sunk* if the boundary would have to lie within a millimeter of every voxel. It *stands* otherwise.
- **The plan's three ways to sink** get an answer each: seen already, can't reach voxels everywhere, noise left unpaid. By the plan any one of them is enough.

**What it cannot show.** That there are voxels. Why the level has its height. *Two ways round that no measurement can close,* and I name them now: a store in the resting level itself, which gravity does not read and nothing sees; and a payer outside of space. A thing that nothing can see can pay any bill, so saying so is no test. The payers are those I could think of.

## 7. Energy ledger, as the result will have to state it

In, stored and out for one cubic meter of today's room since redshift 0.5, by payer; the same at the horizon in watts; for one black hole; and for light's noise in a new voxel.

## 8. Sources

Branch sections 9A, 9ED, 9KC, 9LB, 9QD, 9QE, 9UA, 9WC, questions 162, 210 and 222; the plan's tab of the framings document and its folder on a boundary flow. *From memory, to be looked up after this commit:* Cohen, Kaplan and Nelson 1999; Li 2004; Madau and Dickinson 2014; Croker, Farrah and others 2019 to 2025; counts of black holes left by stars (Sicilia and others 2022); the orbits of A0620-00 and XTE J1118+480 (González Hernández and others).
