# Does a row of touching voxels, each turning in whole units, have half a unit at its end, and does the contact tie that half unit to the end's motion? Definitions and tests

**Date:** 2026-12-24, 21:09Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Eight lines, Q414 to Q421 (the numbers up to Q399 and the Q500s and Q600s are kept for steps that run beside this one). **None is worked by script at this commit; section 5 says what is expected by head.** Paper only: levels of fixed small rows, states of fixed endless rows, levels of one hop on a net, counting. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the turning of whole voxels, and the state of a whole row of them. *Where:* the coupling is local, at a contact; the half unit belongs to the end of a row. *How fast:* at rest, except the long waves of Q420. *How strong:* whole units, one to a voxel; the contact weak except in Q418. *Depends on our net:* the shapes of rows and the number in Q420 do; the half unit should not.
**Inputs, named as Grant's ruling asks.** Planck's constant: it is what makes turning come in whole units.
**Put in by hand:** that a line of flow is a row of voxels that carry one whole unit of turning each, while all others carry none; that the contacts resist slipping and twisting; that a contact can hand a unit on; exclusion, which is not touched here.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

The last step (section 9CA of the living document) found that one rule, "one full twist in a line counts minus", gives an electron half spin and exclusion together. It left two things open. The rule is put in, and nothing ties the spin to the motion. It named a lead: lines made of parts that turn in whole units, neighbors opposite ways, have half a unit at their ends though no part of them does.

At 20:51Z Grant was shown a card with this lead as the recommended next step. **Grant has not chosen yet.** I start because the work is on paper and can be dropped.

## 2. Words, defined

- **A unit of turning** is Planck's constant over two pi. A voxel is taken as a round body with inertia $I$ that turns in whole units $L$. Nothing is said about what is inside it.
- **A contact** has an axis $n$, the line that joins the two centers. It resists *slipping* (two directions, across $n$) and *twisting* (one, about $n$). Two kinds of hardware are used: a *spring*, which stores energy when the surfaces have been moved against each other, and a *flywheel*, which stores energy while they move, as a coil does with a current: $\tfrac12\mu\,|(\omega_1+\omega_2)\times n|^2+\tfrac12\,x\mu\,((\omega_1-\omega_2)\cdot n)^2$, the voxel's radius taken as one.
- **Evenness** $x$: how strongly the contact resists twisting, over how strongly it resists slipping. $x=1$ is an *even* contact; $x=0$ slips at a cost and twists freely. **Strength** $\nu=\mu/I$.
- **A weak contact** ($\nu$ small) couples only the two voxels that touch:
$$H_c=-\frac g2\Big[\,\big|(L_1+L_2)\times n\big|^2+x\,\big((L_1-L_2)\cdot n\big)^2\Big].$$
- **The half turn $T_n$** turns a direction by half a turn about $n$: it keeps the part along $n$ and reverses the part across. For $x=1$ the coupling is $H_c=g\,L_1\cdot T_nL_2$ and a constant.
- **A row** is a path of voxels on the net, each touching the next, one unit on each. *Straight:* all contacts in line. The net has no such row; it is the textbook case. *Zigzag:* two contact directions by turns. *Screw:* the four by turns. *Random:* the next port drawn at random, never straight back.
- **Half a unit at the end** is tested by one yes or no: does running time backward twice count minus for the end? If so, the end has half a unit that no small change can take away, as long as the change reads the same when time runs backward. If it counts plus, there is none.
- **Handing on.** An end moves by one voxel when the contact gives the next voxel a unit. The new unit is taken to be $T_n$ applied to the last one, with the part along $n$ weighed by $x$. In general the half unit then passes through as $a+i\,b\cdot\sigma$, with σ the half unit's own three directions. **The share of the half turn** is $(b\cdot n)^2/(a^2+b^2)$.

## 3. What would count

Half a unit that nobody put in, at the end of a row of *every* shape, for a contact that need not be set finely; and the tie of spin to motion from the same contact. If it holds for straight rows only, or for a contact set to a per cent, the lead is weak. If a contact that only resists slipping already does it, it is strong.

## 4. What is known already

*Standard:* a straight row of whole units with an even contact is the chain that Haldane described in 1983. Its ends have half a unit, and there is a gap of 0.41 couplings above. What protects the half unit is any one of three symmetries, running time backward among them. For a straight row the edges of the state are known as a map of evenness and of a cost for turning along the row. For meshed gears in the quantum range the energy is nought when both carry the same units (MacKinnon).

*On this branch:* half a unit of turning at each contact was put in by hand (section 9AK, question 48), and so was the charge being turned with its voxel as it hops (question 40). Rolling with gripped twist was used in the cage of seven.

*Not found by me:* rows that bend from contact to contact, and what the contact does to the half unit on its way.

## 5. Expected by head before this note was fixed

- **Which way two voxels want to turn.** Meshed gears *move* opposite ways across the contact. But what comes in whole units is not the motion alone; it includes what the contact has taken up. Any contact that only feels slipping and twisting lowers the energy most when the units are the *same* across and *opposite* along the axis. That is $L_1=-T_nL_2$.
- **An even contact does not see bends (Q415).** Give each voxel a frame turned by $T_n$ from the one before. In these frames every row is the textbook chain. So Q415 could hardly fail.
- **An uneven one does (Q416).** In the turned frames the contact axes fan out. *Zigzag:* they go round in the plane. *Screw:* they lie on a cone, 0.6 being the square of the cosine to its axis. Averaged over the row, and put on the published map, the half unit should live for $x$ from 0.40 to 1.11 on straight rows, from 0.79 to about 4 on zigzag rows, and from below nought to 1.29 on screw rows. Averaging is rough, and the map is read off a figure. **This line can fail in any of its ten places.**
- **Too strong a contact makes pairs (Q418).** With $x=1$ the coupling of any two voxels in an endless row falls by a factor λ for each step, $\nu(1-\lambda)^2=\lambda$. For a very strong contact the energy is the turning that each contact has to pass on, squared, and that is least when the voxels lock two by two. Where the change comes I can only guess: near λ = 0.6 to 0.75, which is ν of 4 to 12.
- **Handing on (Q419).** For $x=1$ it is $i\,\sigma\cdot n$ exactly. For other $x$ I do not know.
- **Tied (Q420).** With that hop the four ports sum to $-\tfrac43 t\,d\,k\cdot\sigma$, the wave of a two-part unit whose spin follows its motion. Could hardly fail.
- **Both rules (Q421).** The ribbon's half turn of section 9CA and the row's half unit add up to a whole one, so the two results cannot simply be joined. They can if half a fluxoid rests in every neck. The loops round all necks of one voxel cancel, so that takes an even number of ports. Could hardly fail.
- **What I do not expect a row to give:** exclusion.

## 6. The lines, fixed before any is worked by script

- Q414: "the contact: for two voxels with one unit each and a contact with a spring against slipping and a spring against twisting, worked in full with the springs' own swing, when both springs swing at 5 or more times the voxel's own rate (Planck's constant over two pi, over the voxel's inertia) and their stiffnesses are up to 4 to 1 apart either way, the nine lowest levels come as one, three and five with the two steps between them as 1 to 2 within 10 per cent, and in the lowest the mean of the first unit times the half-turned second is below -1, where -2 is the most it can be"
- Q415: "any bend: with a weak even contact the levels of a row do not depend on its bends, to 1e-9 couplings for 20 random rows of 8 voxels; its four lowest levels draw together by at least a quarter for every two voxels added from 8 to 12; and the fifth stays at least 0.41 couplings above the lowest"
- Q416: "which contacts: with a weak contact in an endless row, running time backward twice counts minus at an end for straight rows at evenness 0.5 and 1.05 and not at 0.3 and 1.2, for zigzag rows at 0.9 and 2 and not at 0.6, and for screw rows at 0 and 1.2 and not at 1.5"
- Q417: "any shape: at evenness 0.9 and 1.1 it counts minus for each of ten random endless rows with a repeat of eight contacts"
- Q418: "not too strong: with an even contact a row keeps the minus when the contact's inertia equals the voxel's, and has lost it, with the voxels locked in pairs, when it is thirty times the voxel's"
- Q419: "handed on: when a row of eight voxels grows by one through a contact with axis n, the half unit at its end is given half a turn about n: exactly, to 1e-8, at evenness 1, and with a share of at least 0.98 at evenness 0.9 and 1.1, for each of 100 random rows"
- Q420: "tied: an end that hops so on the four-port net has long-wave levels of plus and minus four thirds of hop times wavenumber times contact length, to 1 per cent in 100 random directions, each made of states with spin along and spin against the motion, while without the half turn the level is a parabola"
- Q421: "both rules at once: half a fluxoid can rest in every neck at once on closed blocks of the four-port net but not of the three-port net, and where it rests the rule of section 9CA makes a swap of two ends count minus and a full turn count plus"

**What each outcome would show.** Q414 failing: the contact does not couple as I think, and the rest is about a contact nobody has. Q416 failing at the low end would tell how far a contact that hardly resists twisting can go; the screw losing its half unit at nought would mean that slipping alone never does it. Q417 failing: some bends spoil it, and a real line has all kinds. Q418 failing at one: the contact has to be weak, a new condition. Q418 failing at thirty: it may be as strong as it likes, good news. Q419 failing: the tie to motion would have to be put in after all. Q421 failing: the two halves of the electron, exclusion from the ribbon and the tie from the row, cannot be had together on this net.

**What it cannot show.** Why a voxel on a line should carry a unit when its state of rest is none. What holds a line together. What happens where many lines cross one voxel at once, as they must in the real vacuum. Exclusion, the half-full sea, the bend. Whether voxels turn at all.

## 7. Sources

From the branch:

- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:69: "It is a second yes or no: whether running time backward twice counts minus for an end."
- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:115: "The ends in that state do not exclude."
- `research/2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half-a-unit-of-turning-at-each-contact-and-a-sign-by-order-at-each-voxel-neither-brings-the-other-but-the-electron-needs-both_result.md`:69: "A contact passes a wave with half a unit of turning about its own axis, either way round."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:807: "May the half unit of turning at a contact be named as an input, as Planck's constant is?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:771: "Is a charge turned with the voxel it sits on as it hops?"
- `research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_result.md`:98: "with centres held and twist gripped at every contact, neither cage has a free turning motion"

Looked up on 2026-12-24 (as summarized to me, not the full papers):

- The odd chain's half unit "is protected by any one of the following three global symmetries", running time backward among them: Pollmann, Berg, Turner and Oshikawa, <https://arxiv.org/abs/0909.4059>
- The map for straight rows: Chen, Hida and Sanctuary, <https://arxiv.org/abs/cond-mat/0209403>
- Chains with a second-neighbor coupling, which lose the half unit at 0.744 of the first: Chepiga, Affleck and Mila, <https://arxiv.org/abs/1608.08109>
- Quantum gears: MacKinnon, <https://arxiv.org/abs/cond-mat/0205647>
- A coupling that is even after half a turn about the contact, in crystals: Kimchi and Vishwanath, <https://arxiv.org/abs/1303.3290>

*Standard, from memory:* Haldane's chain, its gap of 0.4105 couplings; that a round body turns in whole units.
