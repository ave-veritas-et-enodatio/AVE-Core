# Neighboring voxels do line up, but a (2,3) wound into that is not what locks the electron: it weighs tons at the electron's width, shrinks to the grain, and holds no charge

**Date:** 2026-12-24, 04:09Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level. Paper only: a static response, counts, static sums over fixed arrangements, levels of fixed
matrices, arithmetic. No engine, nothing stepped in time, nothing relaxed, no file on `main` edited, no claim minted.
Prereg-file: `research/2026-12-24_do-neighboring-voxels-line-up-and-is-a-2-3-wound-into-that-alignment-what-locks-the-electron-definitions-and-tests_prereg.md`

Prereg-commit: `6425f4159173cfe4c6ee1ee6e931d8ba627aa0d0`

**Tags.** *Kind:* the turning of the voxels as a field, and knots in it. *Where:* one contact, then a knot of any width up to the electron's.
*How fast:* at rest. *How strong:* small signal for Q28; full scale for the knots. *Depends on our net:* Q29 is about our three-port net, the rest about
diamond, the four-port net with the twisted background. **All of it is for smooth voxels that touch anywhere.** Fixed ports are the next step.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the electron's weight, the grain bound $d<5\times10^{-28}$ m. **Dials of the
medium:** the contact's grip on twist $K$, at its least value from line Q23.
**Labels.** *Grant*: his words. *Standard*: textbook, from memory. *Mine*: un-audited. *Bookkeeping*: could not have failed.

---

## 1. The answer

**Yes, neighbors polarize each other. No, a (2,3) in that is not what holds the electron.** The alignment is what holds the background steady, and the
background is what gives the electron its rest rate and its spin one-half (section 9P of the single document). The electron itself is kept by its count.

- **They line up.** Turn one voxel a little and each neighbor follows by 0.44 of it. The pull fades as one over the distance.
- **A (2,3) can be wound into it, and it is a real whole number: six.** Nothing in the medium could undo it while it is wide.
- **It weighs tons.** At the electron's width, at the least grip the background can have, a (2,3) knot weighs $3.5\times10^{33}$ electrons, about 3.2
  tons, and the simplest knot $8.9\times10^{32}$, about 0.8 tons. The electron's own weight is a small signal on this field and cannot be a knot in it.
- **It has no width of its own.** A smaller knot always costs less, so it shrinks until contacts slip, under four voxels across its radius, and is gone.
- **It holds no charge,** and an even number like six can only have whole spin.

## 2. The lines

- Frozen (Q28): "they line up: on diamond with the twisted background, a voxel held turned by a small angle turns each of its four neighbors by 0.44 of it, to two figures, in the voxels' own frames, and the turn falls off as one over the distance, distance times turn being constant within 10 per cent from 4 to 10 diameters" **Holds.** 0.4422 for each of the four; distance times turn between 0.406 and 0.414.
- Frozen (Q29): "polarity: on our net the pairings of fourth ports are fixed row by row, two for each row of voxels along its axis and none between, so on a block of 32 voxels with 16 rows there are exactly 65536 ways and changing one row needs every voxel of that row to change; so polarity on our net is a two-way switch for a whole row and has no angle for a (2,3) to wind" **Holds** (bookkeeping). Two ways for every row tried, of 2 to 12 voxels; $2^{16}=65536$.
- Frozen (Q30): "the number: the (2,3) knot has whole number 6 and the (1,1) knot has 1, each to 1 part in 1000 by adding up the winding; and as a tube only odd against even counts, so that of two and three only the three is kept, as a one; so a (2,3) in the alignment is an even knot, which can only have whole spin" **Holds** (bookkeeping). 6.000000 and 1.000000 by adding up; two full turns leave a spin-half as it was, three reverse it.
- Frozen (Q31): "the weight: at the least grip that line Q23 allows and the coarsest grain light allows, a (1,1) knot and a (2,3) knot of the electron's length each weigh more than 10^30 electrons" **Holds.** $8.9\times10^{32}$ and $3.5\times10^{33}$ electrons.
- Frozen (Q32): "no size of its own: laid on diamond, the (1,1) knot's energy falls all the way as its size goes from 8 diameters down to the size where the first contact slips, which lies between 3 and 5 diameters; and at each size its energy is below that of the smooth formula, so the net itself does not hold it open" **Holds.** First slip between 3.5 and 3.8 diameters for four places of its middle; below the smooth formula at every size.
- Frozen (Q33): "no charge: on an open block of at least 700 voxels, with and without a ripple of level of 0.3 hop between the two kinds of voxel, the levels of a charge that rides are the same with a (1,1) knot of size 5 diameters as with none, to 1e-9 hops, so the knot holds no charge and binds none" **Holds** (bookkeeping). 775 voxels; largest difference $2.8\times10^{-14}$ hops.
- Frozen (Q34): "a tube: a closed line round which the voxels' frame makes one full turn changes the ring sign of the six-rings that it threads and of no others, so a charge does feel it; and at the electron's circumference it weighs more than 10^30 electrons" **Fails as written.** The six-rings at the line itself do not follow the rule; every circuit one diameter clear of it does (section 3). The weight holds: $2.5\times10^{33}$ electrons.

## 3. What was found

**Lining up (Q28).** In the voxels' own frames the twisted background is calm everywhere, and a small turn spreads as in a resistor network: one voxel
held turned by a small angle, its four neighbors follow by 0.44, a voxel four diameters away by 0.10, one ten diameters away by 0.04.
Distance times turn stays between 0.406 and 0.414 from 4 to 10 diameters; the smooth formula gives 0.410.

**Polarity on our net (Q29).** On the three-port net the fourth port points up or down the voxel's own axis, and voxels along that axis pair off. A row has
two ways to do it. It is a switch for the whole row, with no dial between: nothing that a two and a three could be wound into.

**The number (Q30) and the weight (Q31).** 

| knot | whole number | energy, in $K$ times size over $d$ | weight at the electron's width |
|---|---|---|---|
| (1,1) | 1 | 103 | $8.9\times10^{32}$ electrons |
| (1,2) | 2 | 191 | $1.7\times10^{33}$ electrons |
| (2,3) | 6 | 400 | $3.5\times10^{33}$ electrons |

The size is that of the simplest shape with these windings, not the best one. At best the energy could be lower by a number of order one, against
thirty-three powers of ten.

**No size (Q32).** Laid on diamond with its middle at four different places, the (1,1) knot's energy falls all the way from a radius of 8 diameters to first slip
at 3.5 to 3.8 diameters. At 5 diameters it is 509 $K$ on the net against 513 $K$ for the smooth formula. The net does not stiffen and hold it.
*Added after:* the (2,3) knot first slips near 9 diameters.

**No charge (Q33).** On an open block of 775 voxels, contacts up to 46 degrees off, the levels of a riding charge are the same with the knot as
without it to $2.8\times10^{-14}$ hops, with and without the ripple. *Added after:* with a knot of size 2, past slip, levels move by up to
0.29 hop. So a charge feels slipped contacts and not the turning.

**A closed line (Q34) fails as written, and the reason is useful.** A line round which the voxels' frame makes one full turn was to flip the
six-rings that it threads and no others. On four circles of radius 3, 4.5, 6, 7.5 diameters:

| radius | six-rings threaded | six-rings flipped | in both |
|---|---|---|---|
| 3 | 32 | 42 | 14 |
| 4.5 | 42 | 52 | 32 |
| 6 | 56 | 78 | 24 |
| 7.5 | 70 | 102 | 44 |

Every flipped ring has its middle within 1.4 diameters of the line.
So the six-rings right at the line disagree. The reason: a full turn shared by the six contacts of one ring is 60 degrees each, and 60 degrees is just
where a contact can first slip. *Added after:* of about five thousand circuits on each circle that keep at least one diameter clear of the line,
the sign flips on exactly those that go round it, with no exception. So the line flips every circuit round it and its core is one voxel wide. That a charge
feels it stands; which small rings are flipped is settled contact by contact. Its weight at the electron's circumference is $2.5\times10^{33}$ electrons.

## 4. What this says about what locks the electron

Three things were being called a lock, and they are now separate (*mine*).

1. **The stage.** Voxels lock to their neighbors, 120 degrees at every contact. That is his polarization, and it is needed: without it no half turn round
   the rings, so no rest rate and no spin one-half.
2. **The actor.** The electron is a whole count on this stage. A count cannot leak away, so it needs no knot to hold it.
3. **The (2,3).** In the corpus it lives in the two phases of a ring of current and not in the turning of the voxels. Nothing here tests that one. What is
   shown is that it cannot be moved over into the voxels' alignment and keep the electron's weight, width, charge or spin.

## 5. What is not shown

That no other field of the medium holds a (2,3). Anything with fixed ports, where the turning comes in steps and the pull between neighbors no
longer fades as one over the distance: that is the next note. Whether a charge is caught by the closed line. The least grip is a bound and
not a value; a larger one makes every weight here larger. A finer grain does too.

## 6. Errors and additions

- The first pass of Q28 gave distance times turn between 0.34 and 0.48 and would have failed. The block's far sides were taken out in one power of the width
  only. With the next power taken out as well, and three block sizes, the figures are those above, and two sets of blocks agree. The line was
  not changed.
- My lean on Q34's first half was wrong, and could have been seen by head: six contacts, 360 degrees.
- The (2,3) knot was not summed to all distances on the net, so no energy is given for it there.

## 7. Sources

- `manuscript/ave-kb/common/vocabulary-register.md`:164: "Clifford-torus phasor coordinate space"
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/electron-identification.md`:77: "$(2,3)$ Clifford-torus phase-space winding"
- `research/2026-12-23_what-holds-a-wide-pattern-open-nothing-in-the-medium-as-it-stands-the-pattern-is-a-small-signal-only-a-kept-action-braces-it-and-the-weight-fixes-one-number_result.md`:32: "2. A pattern with the electron's weight, spread over the electron's width, is a small"
- `research/2026-12-24_the-three-extra-waves-do-not-kill-the-twist-a-charge-that-rides-its-voxel-feels-none-the-oldest-light-leans-against-free-ones-and-four-fixed-ports-take-them-away_result.md`:68: "degrees, a third of the way to a flipped sign, $\sqrt{KI}$ must be at least"
- *Standard, from memory, not looked up:* that a knot of even number can only have whole spin (Finkelstein and Rubinstein, 1968); that such knots
  shrink when only a stiffness holds them (Derrick, 1964).

