# Can a voxel's size be calculated from gravity's strength, and is it the pull of its wall that sets it? Definitions and tests

**Date:** 2026-12-28, 00:52Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Nineteen lines, Q2655 to Q2673. **No script has run and no source has been opened on the web for this step at this commit.** All new figures here are by head or from memory; what older sections found is named with its section. What follows is paper: areas of foams that stand still, levels of their circuits, closed formulas. Nothing is stepped in time. Not the AVE engine. No file on `main` edited, no claim minted.

**Whose choice.** *Grant's.* Typed 2026-12-28, 00:33Z, "Yes", to the coordinator's question "For the second try, shall I line up voxel size from gravity's strength?" It is the second of five tries under the stop rule (*Grant,* 00:30Z: "5 works"); the settling test (section 9LF) was the first. The wording of the question is the coordinator's: *is the pull of a voxel's wall the same thing that sets gravity's strength, so that the wall law, with G, c, Planck's constant and entries already on the parameter list, gives one voxel size with nothing new put in?* In the document of key framings it is test 18.

**Tags.** *Kind:* what an evenly bent space does to the cost of a foam. *Where:* the bulk, all voxels alike or as they fell. *How fast:* at rest; Q2669 slow sliding. *How strong:* weak bending, $Rs^2$ under 3. *Depends on our net:* yes, that is the point of Q2657 to Q2663.
**Inputs, named as *Grant*'s ruling asks.** **Planck's constant, without which there is no noise and no Planck length.** Light's speed, gravity's strength $G$, 1/137. No voxel size is put in; it is what is asked for.
**Working assumptions (*Grant*).** No voxel has a state of its own (2026-12-25). New voxels can form, and gravity reads only changes from the vacuum's resting level (2026-12-27).
**Put in by hand:** gravity's own law for weak fields, of which only the strength is asked here; that voxels find new neighbors as space bends; that a wall is a capacitor and a seam a coil (question 210); that light's noise is all the noise on the walls (question 214); one pace for all that a voxel holds (section 9WA); and which wall law holds, and how hard it pulls (section 9LB).
**Labels.** *Grant*, *the coordinator*, *standard*, *published*, *mine*, *by head*, *identity* and *arithmetic* (could hardly fail), as in the notes before.

---

## 1. What counts as a pass and what as a fail, fixed now

The size is written as $s = X$ Planck lengths. $G$, $c$ and Planck's constant always give a length. All that is asked is the pure number $X$.

**Pass.** All four have to hold:
- **(P1) One formula.** $X$ comes from geometry and from entries on the parameter list. Nothing is fitted, and no new number is set by hand.
- **(P2) One size, not a range.** $X$ stays within 10 per cent whichever way the choices fall that nothing on the list decides: which of the wall laws that passed in section 9LB holds and how hard it pulls, how the voxels lie, how light's lines are counted, and which of the known waves ride on the walls. (*Why 10 per cent:* at some 10 Planck lengths a voxel's own noise is deep enough in its own gravity to shift things by about that much, and I leave that out.)
- **(P3) A second line of the spec is met by the same size,** one that was not used to find it: gravity's waves keep light's pace to 3 parts in $10^{15}$, or the growth of space goes by the same strength, or the hardest cosmic ray gets here.
- **(P4) It is the wall's pull.** The pull gives at least half of the strength. If only this one misses, a size has been calculated, but not from the wall.

**Fail.** The size comes out only as a range, or only with a number set by hand. I will say so in those words.

**Out.** No choice gives gravity a strength of the right sign, or every size that comes out is ruled out by a measurement.

*What I expect: a fail.* The number X hangs on how hard the wall pulls and on how the voxels lie, and both are on the list as owed. It would be a surprise if evened foams and foams as they fell gave the same X, and the pull added next to nothing. Then a size near 9 would stand, not from the wall.

## 2. Words, defined

- **$s$:** the side of a cube with one voxel's room. **Beat:** $\hbar c/s$. **$N$:** light's noise in a voxel of Kelvin's foam, 11.65 beats.
- **Bending, $R$:** the curvature of space itself, one over a length squared. **$Rs^2$:** how strongly it is bent over one voxel.
- **Share, $\kappa$:** how many beats a voxel holds *less* for each $Rs^2=1$, at its own room. Each thing that costs energy in a voxel has one: the wall law, light's noise, any other wave.
- **Pull $f$:** a film round a voxel of Kelvin's foam holds $f$ times $N$. Section 9LB lets 0.85 to 7 pass. **Favorite size:** a cost that knows only a voxel's room. **Springy wall:** a wall with a favorite thickness.
- **As they fell:** thrown at random, none nearer than 0.8. **Evened:** each corner of the net then moved to the middle of its room, again and again. **The foam of 120:** the closed bent space cut into 120 alike voxels with twelve five-sided walls each, all angles just as soap has them. $Rs^2=1.80$.
- **Whole lines, plain springs:** a wall holds a whole number of field lines, or any amount.
- **Tie to bending:** a number that says how a plain wave such as the Higgs feels curvature directly.

## 3. By head, before any script

- **The formula.** Gravity's law gives a cubic meter of bent space $-c^4R/16\pi G$. A foam gives it $-\kappa\,(\hbar c/s)\,Rs^2/s^3$. So $s=\sqrt{16\pi\kappa}$ Planck lengths. $16\pi$ is gravity's own. **All of the pure number that is ours is $\kappa$: how much a voxel saves when space is bent.** That is Sakharov's thought of 1967.
- **At rest only bending counts.** Sliding and swelling enter when things move. So $G$ as it is weighed in a laboratory reads $\kappa$ and nothing else.
- **What light's noise gives is known here:** 1.70 with whole lines on foams as they fell, 2.21 with plain springs (section 9UD). That is 9.2 and 10.5 Planck lengths. It comes from lost neighbors: one less for $Rs^2=1$, out of 15.
- **What the pull gives, by three sums.** One ball of given room has $0.01283\,Rs^2$ less skin. Corners thrown by pure chance have 0.0169 less. The foam of 120 has walls of 2.566 a voxel, against 2.657 on Kelvin's flat foam, 2.644 on the best flat one known and about 2.67 on flat ones without order: 0.016 to 0.021. *So a film saves about one and a half per cent of itself.* At 0.85 to 7 $N$ that is 0.13 to 1.8 beats.
- **The estimate of 16 to 45** (another thread's, by hand) set the film equal to $k\,s\,c^4/8\pi G$ with $k=1$ as a guess. By the lines above $k$ is one over twice the share that a film saves, some 23 to 45. So for the film alone 16 to 45 becomes 2.3 to 9.5.
- **A favorite size saves nothing,** for bending at a given room does not change the room. *A springy wall works backward:* for one ball its three terms go as 0.0128, 0.0086 and 0.0043, and put together they cost 0.3 beats more.
- **A dial that closes.** Section 9UD had to put in how much room a voxel takes in bent space, and 2.5 per cent of its side for each $Rs^2$ took the sign away. But a voxel at its settled size does not mind a small change of room. So that dial should turn nothing, once the law is counted with the noise.
- **All other known waves.** In smooth space, cut at one shortest wave, and with light's share as 1: each other force wave 1, each half of a particle −1/4, each plain wave −1/4, or 0 if it is tied to bending as light likes. For the known list that is −1 to +0.75. *The sign hangs on the Higgs's tie, which nobody has measured.* On voxels it is another sum: a plain wave has one number for each voxel, bent or not, so its share should be some 100 times under light's.
- **The film and sliding.** If a wall's pull runs along it at light's pace, voxels that are carried along evenly make a film pay $0.17f$ for sliding on Kelvin's foam, against $0.13$ to $0.26f$ for bending. So a pull does not bring gravity's two terms together.
- **At the size we quote,** $10^{-31}$ m or 6,187 Planck lengths, $\kappa$ would have to be 760,000. Walls and light give one to four millionths of that.

## 4. The lines, fixed now

*Where the factor comes from*

- Q2655: "if a voxel holds κ beats less for each R s² = 1 and all of it runs at the voxel's own pace, then round a mass at rest pace and rulers shift by GM/rc² alike, with one strength, s = √(16πκ) Planck lengths; sliding and swelling do not enter" (*algebra*)
- Q2656: "once a voxel's size is settled the room it takes in bent space moves κ by nothing to first order, for every law that passed, with a given number of voxels and with voxels that come and go at a price; so the 2.5 per cent of section 9UD is no dial any more" (*algebra*)

*The wall's pull*

- Q2657: "a voxel's walls lose 1.1 to 2.2 per cent of Kelvin's area for each R s² = 1, on foams as they fell, on evened foams, for pure chance (formula) and from the settled flat foams to the foam of 120"
- Q2658: "so a film of f N gives κ = 0.13 to 0.26 times f; alone it would give 2.3 to 9.5 Planck lengths over 0.85 to 7 N; the number k of the hand estimate is 23 to 45 and not 1, and its 16 to 45 Planck lengths do not stand"
- Q2659: "a favorite size and nothing else gives gravity no strength at all" (*identity*)
- Q2660: "a springy wall works against it, κ = −0.1 to −0.8 beats for k = 6.25 to 19"

*Light's noise*

- Q2661: "light's noise gives κ = 0.9 to 1.5 on evened foams, and from the settled flat foams to the foam of 120, against 1.70 on foams as they fell; so 6.7 to 8.7 Planck lengths in place of 9.2"
- Q2662: "the noise gives more than the pull for every film up to 4 N, so under those the wall's pull is less than half of gravity's strength; at 7 N it gives 0.35 to 0.65 of it"
- Q2663: "with light alone on the walls, all laws that passed, both kinds of foam, whole lines and springs, X runs over a factor of 1.3 to 2.5, all of it between 4 and 14; so (P2) fails already here"

*What else rides on the walls*

- Q2664: "a plain wave with one number for each voxel gives under 0.05 beats, some 30 to 300 times less than light on the same foams"
- Q2665: "if the eleven other force waves ride on the walls as light does, with their charges as they are at such sizes, κ is 10 to 20 and X 22 to 32"
- Q2666: "a tie of the Higgs to bending of 2 to 10 moves κ by as much as all that light gives; what is measured allows ties of 10¹⁵" (*the second half to be looked up*)

*Does the list fix the pull or the net?*

- Q2667: "of the list's pure numbers a voxel of 10 Planck lengths feels only the charges: 1/137, color's and the weak force's; all weights and the bias are under 10⁻¹⁵ of a beat; and 1/137 moves κ by a quarter and X by an eighth. Nothing on the list fixes how hard a wall pulls or how voxels lie; both are on it as owed" (*arithmetic and reading*)

*A second line of the spec*

- Q2668: "growth gets no strength from the pull or from light's noise, for a foam that swells evenly costs neither anything beyond its size (known for the noise, section 9WC; new for the film)" (*identity*)
- Q2669: "a film whose pull runs along it at light's pace makes sliding cost 0.12 to 0.22 times f, for voxels carried along evenly, 0.6 to 1.7 times less than it gives to bending; so no pull makes gravity's waves keep light's pace by itself"
- Q2670: "the hardest cosmic ray leaves 2.6 Planck lengths at most if it was iron and voxels stand still, so every size here is too wide for it but the smallest; if it was as heavy as lead 4.5 to 34 pass" (*from section 9LD*)
- Q2671: "with voxels that come and go for free a film has no settled size at all, so gravity's strength has nothing to read; the size needs a number of voxels that is given, or a price put in" (*from section 9LF*)

*What it takes off the list*

- Q2672: "nothing. The voxel's size is tied to two entries that the list still owes, how hard a wall pulls and which net the voxels make, and to what rides on the walls. The score stays 27"
- Q2673: "at 10⁻³¹ m walls and light's noise give 0.5 to 5 millionths of the stiffness that space has. So at the size we quote gravity's strength has to come from something else; and voxels much finer than X would make space stiffer than it is, so X is a floor, if nothing works the other way" (*arithmetic*)

*Asked without a line, for I have no guess:* the voxels' own trembling holds 8 to 15 beats (section 9LD) and must have a share too. I work it one voxel at a time, neighbors held, as a guide.

## 5. The rule for the verdict

- **Pass, fail, out** as in section 1.
- **"Is it the wall's pull?"** *Yes* if (P4) holds under every law that passed. *No* if under some of them the pull gives less than half. *Not at all* for a favorite size.
- **A lead** is what is left if (P2) fails by one choice only, and that choice could be worked out from the rest. I name it then.
- A pass would be no proof of voxels: any medium with a shortest length has some $X$.

## 6. How it is worked

- *Foams:* the closed bent space at six strengths of bending (70 to 700 voxels) and flat boxes of 216 and 400, by the tools of section 9UD: the same thrown foams, and the same evened by 10, 60 and 200 moves. Straight-line fits with a second-order term, flat boxes as the zero point.
- *Exact foams:* 5, 8, 10, 48 and 120 alike voxels in the closed space; Kelvin's and three more ordered foams in flat space.
- *On each:* walls' area, area times span and area times span squared, light's noise with whole lines and with springs, a plain wave's noise.
- *Checks:* closed formulas for a ball, for pure chance and for the foam of 120; the law of weak gravity solved round a ball by numbers; each fit with and without its strongest bending.
- *Print:* Sakharov and later reviews of gravity from noise, the area of foams without order, limits on the Higgs's tie to bending, foams in the closed bent space.
