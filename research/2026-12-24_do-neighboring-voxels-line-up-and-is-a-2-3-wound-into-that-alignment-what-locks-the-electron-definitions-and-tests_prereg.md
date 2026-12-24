# Do neighboring voxels line up, and is a (2,3) wound into that alignment what locks the electron? Definitions and tests

**Date:** 2026-12-24, 04:02Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Seven lines, numbered on from Q27. **None is worked at this commit.** Paper only: a static
response, counts, static sums of a fixed energy over fixed arrangements, levels of fixed matrices, arithmetic. No engine, nothing stepped in time,
nothing relaxed, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the turning of the voxels as a field, and knots in it. *Where:* one contact, then a knot of any width up to the electron's.
*How fast:* at rest. *How strong:* small signal for Q28; full scale for the knots. *Depends on our net:* Q29 is about our three-port net, the rest
about diamond, the four-port net with the twisted background.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the electron's weight, the grain bound $d<5\times10^{-28}$ m. **Dials of the
medium:** the contact's grip on twist $K$; its least value is carried from line Q23.
**Labels.** *Grant*: his words. *Standard*: textbook, from memory. *Mine*: un-audited. *Bookkeeping*: could not have failed.

---

## 1. His words

Spoken at 03:27Z on 2026-12-24, machine-transcribed, a question and not a ruling: "Would it be possible for adjacent voxels to actually get
polarized through this port? With each other? And if their orientation is locked into the future phase space, is that what's actually blocking the
electron?" Read (*mine*): "future" as (2,3), "blocking" as locking.

## 2. Definitions

**Alignment.** On diamond, each voxel's own frame compared with the calm background. All alike is calm.
**Polarity.** On our net, which way along its own axis a voxel's fourth port points, and with which of the two voxels there it is paired.
**A knot in the alignment.** An arrangement that is calm far away in every direction and cannot be smoothed to calm. Its whole number says how many
times the voxels' frames, taken with their sign, cover all turns (*standard*).
**A (2,3) in the alignment, two readings.** The corpus puts the (2,3) in a space of two phases, on a torus. *As a knot:* the two phases of that
space wind two and three times, and the frame at each place is read off from them. *As a tube:* round a ring-shaped tube the voxels' frame makes
two full turns the long way and three the short way. For comparison, a (1,1) knot has each phase wind once.
**Size.** The radius that holds half of the winding.
**Slip.** A contact more than 60 degrees off changes which way is the short way round. A knot can then come undone.

## 3. Known or worked before this note was fixed

- By head: in the voxels' own frames a small misalignment costs $\tfrac12K$ times the square of the difference between neighbors, for each of three axes on
  its own. So the alignment is three separate resistor networks on diamond. From memory the constant for that net is 1.7929, so a neighbor follows by
  $1-1/1.7929=0.44$.
- By head, Q30: the whole number is two times three. *Standard, from memory* (Finkelstein and Rubinstein): a knot of even number can only have whole
  spin; one of odd number may have half.
- By head, Q31: a wide (1,1) knot of size $L$ costs $24\pi^2AL$, $A$ being $0.433K/d$, which at the electron's length is about $10^{33}$ electron weights.
- By head, Q32: slip sets in below about 3.8 diameters.
- By head, Q33: from line Q21, a charge that rides feels no arrangement without slip.
- *Carried*: nothing the medium has can hold a wide pattern open by itself (section 9E of the single document).
- **No lean:** the second half of Q32.

## 4. The lines, fixed before any is worked

- Q28: "they line up: on diamond with the twisted background, a voxel held turned by a small angle turns each of its four neighbors by 0.44 of it, to two figures, in the voxels' own frames, and the turn falls off as one over the distance, distance times turn being constant within 10 per cent from 4 to 10 diameters"
- Q29: "polarity: on our net the pairings of fourth ports are fixed row by row, two for each row of voxels along its axis and none between, so on a block of 32 voxels with 16 rows there are exactly 65536 ways and changing one row needs every voxel of that row to change; so polarity on our net is a two-way switch for a whole row and has no angle for a (2,3) to wind"
- Q30: "the number: the (2,3) knot has whole number 6 and the (1,1) knot has 1, each to 1 part in 1000 by adding up the winding; and as a tube only odd against even counts, so that of two and three only the three is kept, as a one; so a (2,3) in the alignment is an even knot, which can only have whole spin"
- Q31: "the weight: at the least grip that line Q23 allows and the coarsest grain light allows, a (1,1) knot and a (2,3) knot of the electron's length each weigh more than 10^30 electrons"
- Q32: "no size of its own: laid on diamond, the (1,1) knot's energy falls all the way as its size goes from 8 diameters down to the size where the first contact slips, which lies between 3 and 5 diameters; and at each size its energy is below that of the smooth formula, so the net itself does not hold it open"
- Q33: "no charge: on an open block of at least 700 voxels, with and without a ripple of level of 0.3 hop between the two kinds of voxel, the levels of a charge that rides are the same with a (1,1) knot of size 5 diameters as with none, to 1e-9 hops, so the knot holds no charge and binds none"
- Q34: "a tube: a closed line round which the voxels' frame makes one full turn changes the ring sign of the six-rings that it threads and of no others, so a charge does feel it; and at the electron's circumference it weighs more than 10^30 electrons"

**How much of it is a test.** Q29, Q30 and Q33 are bookkeeping once seen. Q28 and Q31 I expect to hold from the work by head. Q32's second half is open.
Q34's first half I expect.

**What each outcome would show.** Q28 holding: yes, neighbors polarize each other, and that is what holds the background. Q31 holding: a pattern in the
alignment as wide as the electron cannot be the electron, whatever its winding. Q30 and Q33 holding: nor would the (2,3) kind have the right spin,
nor any of them the charge. If Q31 fails, the idea is alive and the size question comes next.

**What it cannot show.** That no other field of the medium holds a (2,3). What holds the corpus's own (2,3), which lives in the two phases of a ring
of current and not in the voxels' frames.

## 5. Not done here

Whether a charge is caught by the closed line of Q34. Knots with fixed ports, where the turning comes in steps. No run, no engine.

## 6. Sources

The corpus:

- `manuscript/ave-kb/common/vocabulary-register.md`:164: "Clifford-torus phasor coordinate space"
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/finkelstein-misner-spin-half-derivation.md`:60: "the rotation group of the K4 tetrahedral lattice is $T = A_4$, order 12"
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/finkelstein-misner-spin-half-derivation.md`:14: "SELECTION — the ½ (spinor) branch over the integer (tensor) branch"
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/electron-identification.md`:77: "$(2,3)$ Clifford-torus phase-space winding"

Carried from the branch:

- `research/2026-12-24_the-three-extra-waves-do-not-kill-the-twist-a-charge-that-rides-its-voxel-feels-none-the-oldest-light-leans-against-free-ones-and-four-fixed-ports-take-them-away_result.md`:68: "degrees, a third of the way to a flipped sign, $\sqrt{KI}$ must be at least"
- `research/2026-12-23_what-holds-a-wide-pattern-open-nothing-in-the-medium-as-it-stands-the-pattern-is-a-small-signal-only-a-kept-action-braces-it-and-the-weight-fixes-one-number_result.md`:32: "2. A pattern with the electron's weight, spread over the electron's width, is a small"
- `research/2026-12-24_our-net-is-the-four-port-net-with-one-port-shut-on-every-voxel-an-inside-alone-or-twisted-material-does-not-give-the-background-and-a-half-shut-port-sets-the-two-hands-apart_result.md`:84: "So the fourth port points up or down"

