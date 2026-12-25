# Does a foam swap hand over phase cleanly? The kind that wraps and the odd-or-even kind, a contact that opens from nothing, one that shuts, and a voxel that swells in or splits. Definitions and tests

**Date:** 2026-12-25, 19:11Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Fourteen lines, Q2000 to Q2013. **None is worked by a script at this commit;** section 8 says which I have by head. Paper only: levels and lowest states of small nets by linear algebra, nets that stand still at each size of the wall, sums over them, closed formulas. No engine, nothing stepped in time, nothing weighed by chance (the foams are thrown by chance and then only measured), no file on `main` edited, no claim minted. No black holes.

**Tags.** *Kind:* the phase between two voxels, once the kind that wraps after a full turn (its partner is the number of field lines, so charge), once the kind that is only 0 or 180 degrees (its partner is odd or even, so matter). *Where:* a rule at one contact; the five voxels of one swap; and what a bulk foam makes of it, where said. *How fast:* a swap far slower than light's beat over a voxel, but for Q2005. *How strong:* a swap is a large change of a few voxels; all long waves are small signal. *Depends on our net:* no net with a pattern is used. It depends on the voxels filling space as a foam, and on how a contact stores.
**Inputs, named as Grant's ruling asks.** **Planck's constant,** in everything here. Light's speed. 1/137. The spacing only sets the unit, one *beat* being $\hbar c/d$: $5.6\times10^{21}$ eV at $3.5\times10^{-29}$ m.
**Working assumptions.** (1) *Grant,* 2026-12-25: no voxel has a state of its own, only the whole vacuum has one. Light's lines are treated so. **The voxels' places are not:** in Q2000 to Q2012 each arrangement is given as if it were settled. Q2013 lifts that for a single swap. (2) **Voxels fill space as a foam does:** *Grant*'s lean of 18:34Z, not a ruling. (3) **A contact stores by its area over its gap,** as a plate capacitor does, and a ring by the length of its seam over its area (question 210). That is the coordinator's pick. Grant has not answered it and can change it. Marked [A/g] where a line leans on it.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Identity*: could hardly have failed.

---

## 1. Whose question

*Grant,* in the project chat on 2026-12-25. 18:39Z: "what if the bonds are fixed orientation/phase, and they remember the twist, but converge with 2 full rotations?" 18:44Z, asked what has to be handed over when voxels rearrange: "Phase?" The coordinator then asked whether to test it: does a foam swap hand over phase cleanly, both the wrapping kind (charge) and the odd or even kind (half spin), with nothing lost and no energy made. *Grant,* 18:45Z: "yes". Paper only.

The coordinator, another Claude, had made a guess and asked me to try to break it: **a contact that has just formed syncs itself, because the loop it closes has shrunk to nothing.** I am also asked to look at the real swap in three dimensions and at voxels being added, and to state the energy that goes in, is stored and comes out.

*Shared work.* The lane on gravity as a common mode has the height of the hump that light's noise puts in the way of a closing wall (Q1723), and what a flow may cost (Q1724 to Q1726). The lane on spin and exclusion has the odd-or-even lines alone on the five voxels of a swap (its result, section 11, and two scripts of 18:57Z). The lane on voxels that form under tension has the net frozen as it fell, with an electron on it. I take the *phase*, and I work the hump again, another way, because the ledger needs it.

## 2. Words, defined

- **Foam:** bubbles that fill space, one voxel to a bubble. Middles are thrown at random, no two nearer than 0.8 of the mean spacing $d$. A **wall** is where two bubbles touch, and is a **contact.** A **seam** is a line where three walls and three bubbles meet. A **corner** is a point where four bubbles meet.
- **Lines** go through walls. How many go through a wall is a whole number $n$, for light. For the odd-or-even kind only odd or even counts. At each bubble lines add up to its charge, *Kirchhoff*'s current law. **The phase** of a contact is what its number of lines is the partner of: if the one is sharp the other is open to all values (*standard*).
- **A ring** is the shortest closed way through contacts. In a foam that is three bubbles round one seam. The phases round a ring add up to the magnetic flux through it, and that flux runs along the seam. Only rings have a phase that means something. A contact alone has not.
- **In step:** the mean cosine of a ring's phase is near 1. **Open:** it is near 0, so that all phases are there at once.
- **Opening.** A seam shrinks to a point, five bubbles meet there, and between the two at its ends a wall with three sides opens. **Shutting** is the same run backward. A full change of neighbors is one of each, in either order. **The wall's side** $s$ is measured in units of $d$.
- **What a contact costs [A/g].** Lines: $E_c n^2$ with $E_c=\frac g2\cdot\frac{gap}{area}$. Rings: $K(1-\cos\varphi)$ with $K=\frac1g\cdot\frac{seam}{ring\ area}$, in beats, with $g=4\pi/137.036=0.0917$. So for a small wall $E_c=\alpha/s^2$, and the three new rings together have $K=\beta s$.
- **Voxel as a corner:** the other reading, with four ports, used in section 9EE. There the seams are the contacts and the walls are the rings.
- **Hump:** the highest point of the lowest level on the way from shut to open. **Beat time:** $d/c$.
- **Handed over cleanly** means four things. (a) *Count:* every bubble has the same charge, and the same odd-or-even mark, before and after. (b) *Memory:* every ring that was there before keeps its phase, to within the jitter it has at rest. (c) *Nothing is thrown away:* what a shutting contact had, is on others before it is gone. (d) *Energy:* a slow swap gives back what it took, and a round of swaps that ends where it began returns all of it.

## 3. By head: the guess, looked at closely

**What shrinks to nothing is not the loop.** On bubbles the new contact joins two that are already joined, three times, by way of the three bubbles around. The smallest loop it closes has three contacts and full size. What shrinks to nothing is the *wall*. A wall of no area cannot hold one line, for a whole line would cost $\alpha/s^2$, without end. So what is sure at birth is the *number of lines,* which is nought. And then the phase is not right, it is open to everything. That costs nothing, since the rings' grip $\beta s$ is nought as well. As the wall grows the three rings pull it into step.

In circuit words: a breaker between two feeders that already run in step by other ways. The guess says that it closes in phase. What I expect is that it closes with no conductance at first, so that it does not matter.

**So a bond remembers nothing, and it need not.** The memory is in the rings round it.

On the other reading, with voxels as corners, it is the ring that shrinks to nothing. There the guess is right about the phase, and I expect trouble elsewhere (Q2008).

## 4. The lines, fixed before any is worked

**The kind that wraps, on bubbles [A/g]**

- Q2000: "in a foam that is moved about at random every change of neighbors is one wall with three sides that opens from a point or shuts to a point, and the three bubbles round it touch both of its ends before and after, in all of at least 300 changes on foams of 200 bubbles; by its shape alone the hump of a swap is 5 to 8 beats in the middle and 4 to 11 for nine in ten"
- Q2001: "a contact that has just opened has no phase to hand on: at a side of 0.02 all its phases are alike to 1 per cent; it comes into step by itself, the mean cosine passing one half at a side of 0.07 to 0.11, and from 0.6 on it stands within 15 degrees of its neighbors; so the outcome of the guess holds and its reason does not"
- Q2002: "with whole lines on all ten contacts of the five bubbles, worked whole, the rise from shut to hump is that of one contact with all else held still, to 10 per cent at light's strength 0.0917 and to 25 at 0.5; and the gap above the lowest level never falls under 0.7 of what it is with the wall shut"
- Q2003: "the rings that were there before keep their phase: from shut to a side of 0.1 no old ring's mean cosine moves by more than 0.02, and none jumps"
- Q2004: "with a line's end on the one end bubble and the opposite on the other, the chance that a line is still on a shutting wall falls as the sixth power of its side, within 0.1, and is under 1e-6 at a side of 0.01; the lowest level passes without a jump, so the lines have gone round by the three others before the wall is gone"
- Q2005: "how slow is slow: a wall that opens to a side of 1 in 25 beat times or more leaves under a millionth of a beat behind in the new contact, in 5 beat times 1e-3 to 0.3, and at once 50 to 80 beats"
- Q2006: "long light does not notice a swap: what one swap does between the slowest waves of a box falls with the number of bubbles to the power -1.67, within 0.25, where a plain dent in one contact falls with the power -1; so what a slow swap sends off as light goes as the eleventh power of its slowness"
- Q2007: "if contacts are all alike in place of [A/g], a swap has no in-between and is always sudden: a wall cut at full size then holds a line in 80 to 95 cases of 100, 2 to 3 lines on the average, and leaves charge of both signs on its two bubbles"

**The other reading**

- Q2008: "with voxels as corners [A/g] the new ring is in step from the start, and yet no swap can be paid for: light's rest noise in it grows as the side to the power -1/2 without end, with whole lines as without, and is above 15 beats at a side of 0.01, where on bubbles it is under 1"

**The odd-or-even kind, on bubbles**

- Q2009: "the rule that a crossing counts minus if the lines at the ports before it are odd in number is, on the five bubbles of a swap, the same thing as electrons that exclude each other beside a line counted odd or even: all levels agree to 1e-9 of a hop, for two electrons and for four, at every size of the new wall"
- Q2010: "the new contact's sign is set by the three rings and not chosen: plus and minus are alike at a side of 0.03, and the sign is wrong less than once in 1,000 from 0.3 on, with two electrons on the five bubbles as without; if an odd line costs nothing on a shut wall it is a coin toss at every size"

**A voxel that is added [A/g]**

- Q2011: "a bubble that swells in at a corner starts in one single state, with no line on its four contacts and no charge; its three free phases come into step at a side of 0.05 to 0.11; the hump is 15 to 35 beats at a regular corner and 12 to 45 for nine in ten corners of a random foam"
- Q2012: "a bubble that is split by a wall across it, its two middles starting from one point, has no way in at a finite price: light's rest noise grows as the distance of the middles to the power -1/2, within 0.05, with whole lines as without, at 5 to 15 beats times that power"

**Who pays**

- Q2013: "the hump is hardly in the way: with light's own inertia alone, and none for the voxels, the exponent for passing it is a pure number, the same for every strength and shape, of 0.3 to 1.2 for one contact, and 0.3 to 3 for at least eight in ten of 30 real swaps in a foam; so such a foam trembles by itself at more than a hundredth of its beat"

## 5. How each is worked

- **Q2000.** Foams of 200 bubbles in a box that repeats. Every middle moves in a straight line to a new place some tenths of $d$ away. The list of contacts, rings and corners is taken at many points on the way, and each change is closed in on by halving until one change is left. Gap, sides, area and ring areas are then read off beside it. For one contact with all else held still the lowest level of $\alpha n^2/s^2+\beta s(1-\cos\theta)$ depends on one energy only, $E^*=(\alpha\beta^2)^{1/3}$, and one length, $s^*=(\alpha/\beta)^{1/3}$. By head the hump is $0.62\,E^*$.
- **Q2001, Q2004, Q2005, Q2007.** That one contact, exactly: a table over $n$. For Q2005 the first-order formula for a slow change, as a sum over the levels at each size, with the side growing as a smooth ramp, $s=\tau-\sin(2\pi\tau)/2\pi$ with $\tau$ from 0 to 1. No state is stepped.
- **Q2002 to Q2004.** Five bubbles: three around, two at the ends. Ten contacts, six free rings, whole numbers on all of them, by *Lanczos*. At strengths 1 and 0.5 straight over whole numbers. At 0.0917 the five old rings by their own phases and the new contact by whole lines. The two ways are compared at 0.5.
- **Q2006, Q2012, Q2013.** Foams of 50 to 800 bubbles as nets of coils and capacitors, their waves by linear algebra. The one contact whose wall is small is put right for whole lines by the difference between its exact level and its level as a plain spring. **Light's own inertia** is what the standard formula for slow changes gives: twice the sum over all higher states of the square of how fast the lowest state turns toward each, over the energy to that state. The exponent is the usual one, $\int\sqrt{2M(E-E_0)}\,ds/\hbar$, from the hump down to the level of the open wall on the one side and the same level on the other. For a real swap the two end bubbles move along their line and all others stay.
- **Q2008.** One ring of three contacts with whole lines, exactly, and the net of Q2012 read the other way.
- **Q2009, Q2010.** All states of two or four electrons on five bubbles with ten contacts, each contact with an odd or an even count, *Kirchhoff*'s law as odd or even at each bubble. Once by the rule of the spin lane, written anew; once with electrons that change sign when two are exchanged and a sign of plus or minus on each contact.
- **Q2011.** Four contacts, three free phases, exactly, for a regular corner and for corners of random foams that lie inside their own four bubbles.

## 6. What would count as what

Fixed beforehand.

- **A swap hands over cleanly on bubbles** if Q2002's gap, Q2003, Q2004 and Q2010 hold and Q2005 gives a finite speed under which it does.
- **The guess is wrong as worded, right in its outcome,** if Q2001 holds. It is broken if the new contact is not in step at a side of 0.3, or if the gap closes on the way.
- **Voxels with four ports, as corners of a foam, cannot swap** at any finite price if Q2008 holds, as long as contacts store by area over gap. Then a vacuum that rearranges asks for bubbles.
- **New voxels swell in and do not split** if Q2011 and Q2012 hold.
- **Nobody has to pay for the hump** if Q2013 holds, for then no arrangement of the foam is ever settled, and the hump is part of the vacuum's lowest energy. If the exponent is large the hump stays an open bill.

## 7. Energy ledger, to be filled in

For one opening, one shutting, one full change of neighbors, one new voxel: what goes in, what is stored on the way and at the end, what comes back, what is left behind as light, and what pays for any gap. The measured limit: all that swaps leave behind in 13.8 billion years has to be less than the dark energy, which is $5.6\times10^{-116}$ of a beat for each voxel and second at $3.5\times10^{-29}$ m (*by head*).

## 8. Known or expected by head before this note was fixed

- **By head, and could hardly fail:** Q2001, Q2004, Q2007 and Q2008, from the closed forms of one contact. Of Q2010 the two-way switch, which the spin lane has. The powers in Q2012, and in Q2006, where light's fog on such nets goes as the eighth power of its wave number (section 9EE). By head the hump is 4.8 beats for a wall with equal sides, a gap of 1 and rings of area 0.5, and 23.6 for a bubble at a regular corner. The exponent of Q2013 for one contact comes out near 0.6.
- **The other lanes:** the height of the hump was worked by the framings thread for one contact, 4.8 beats (`new_contact_sync.py`, 18:46Z), and is fixed as 1 to 10 in Q1723.
- **So the risk lies in** Q2002, Q2003, Q2005, Q2009, the sizes in Q2000, Q2006 and Q2011, and above all Q2013.
- **An identity, so no line:** the lowest level is a function of the arrangement. So any round of swaps that ends where it began returns the energy, if it is slow. No energy can be made.

## 9. What it can not show

That the vacuum is a foam, or that there are voxels. What moves the walls, and how fast. Why a contact should store by area over gap. Whether a foam that trembles keeps three dimensions. What the odd-or-even lines of neutrons cost. Nothing is asked here of top speeds or of a state of rest: *Grant*'s question of 18:47Z, whether syncing by itself could be behind Lorentz invariance, comes after this and gets a note of its own.

## 10. Sources

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:5226: "A swap can hand the lines on every time."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4522: "But it has to take hold slowly: a sudden one costs some hundred hops, which run off as light."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:6585: "Whether the way in has a hump."
- `research/2026-12-25_does-an-electron-run-clear-while-the-voxels-move-voxels-handed-along-with-a-mass-voxels-that-swap-neighbors-and-one-slow-down-for-electron-and-light-near-a-mass-definitions-and-tests_prereg.md`:108: "What makes the arrangement tremble, and with what inertia."
- *Published,* read for this note. On moves that change a net: a step is not reversible "if at least one pre-constraint" is a real restriction, which here is that no line may be left on the wall that goes, Höhn, <https://arxiv.org/abs/1401.7731>. Two vacua for such nets, one "peaked on fluxes and has maximal uncertainty in the holonomies" and one "peaked on flat holonomies", which are the two readings of section 3, Dittrich and Geiller, <https://arxiv.org/abs/1401.6441>. The two moves in real packings of cells, where "initially separated cells become neighbors by sharing the new triangle", <https://arxiv.org/abs/2309.04818>. Signs read from the lines in place of electrons: Zohar and Cirac, <https://arxiv.org/abs/1805.05347> (*as summarized to me*). A contact too small for one whole charge: <https://en.wikipedia.org/wiki/Coulomb_blockade>.

**Nothing here is a ruling.**
