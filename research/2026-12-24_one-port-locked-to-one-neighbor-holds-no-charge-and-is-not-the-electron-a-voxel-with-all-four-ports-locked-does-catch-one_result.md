# One port locked to one neighbor is not the electron: it holds no charge and costs hundreds of trillions of electrons; a voxel with all four ports locked does catch a charge, and that is new

**Date:** 2026-12-24, 04:32Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level. Paper only: levels of fixed matrices, static responses, sums over levels, one small circuit
solved at fixed rates. No engine, nothing stepped in time, nothing relaxed, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_one-port-locked-to-one-neighbor-at-the-electrons-own-level-and-where-an-uneven-drive-goes-definitions-and-tests_prereg.md`
Prereg-commit: `f73a63894968928f32fd41013319e4aeaab8326f`

**Tags.** *Kind:* ports locked in one place, in a vacuum with every other port open. *Where:* one contact, one voxel, and what gathers round them.
*How fast:* at rest, except Q51 and Q53. *How strong:* full scale at the lock, small signal elsewhere. *Depends on our net:* yes, on the four-port net (diamond) with
the twisted background; Q53 is a plain circuit.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the electron's weight, the grain bound $d<5\times10^{-28}$ m. **Dials of the
medium:** the hop, tied to light's speed; the ripple along a body diagonal, whose size is the electron's rest rate put in.
**Labels.** *Grant*: his words. *Standard*: textbook, from memory. *Mine*: un-audited. *Bookkeeping*: could not have failed.

---

## 1. The answer, asked as a soliton

*Grant*, typed: "That could be it, 4th port locked to a neighbor?" and "Locked, stable soliton".

| | one port locked to one neighbor | a voxel with all four ports locked |
|---|---|---|
| Does it hold a charge? | no | **yes, one level inside the gap, room for two** |
| What conserves it? | nothing: it can be opened by degrees and no level crosses | nothing found |
| What stops it shrinking? | it is one contact already | it is one voxel already |
| What stops it spreading or opening? | nothing: opening it gives energy back | nothing: opening it gives energy back |
| Its size | one contact | core one voxel, tail as wide as the electron |
| Its cost, at the coarsest grain | $1.4\times10^{14}$ to $5.3\times10^{14}$ electrons | $8.7\times10^{14}$ to $9.5\times10^{14}$ electrons |

**So the locked pair is not the electron,** in either reading. Held rigidly it changes nothing a charge can feel. **The new thing is the last column.** When every port of one voxel
locks, a level appears inside the gap, by itself, with nothing tuned. Two ports never do it. Three do it only for a rest rate that is
large against the hop, which the electron's is not.

## 2. The lines

- Frozen (Q46): "the right level, worked again: with the background the four-port net's levels meet at 2 hops below the middle to 1e-9, with speed 2/sqrt3 hops d within 1 per cent in three directions and a quarter of the levels below; an even ripple between the two kinds opens no gap there, and a ripple of level along a body diagonal does" **Holds** (carried, worked again). The two-part unit's levels are these, each twice, to $3.1\times10^{-15}$.
- Frozen (Q47): "nothing is caught: with the rest rate at 0.1, 0.05 and 0.025 hop, neither the shut pair, nor the pair with its six outer ports shut, nor the lone voxel holds a level inside the gap, at any place in the cell of sixteen; so the locked port binds no electron" **Fails, for the lone voxel.** The shut pair and the pair with six outer ports shut hold none at any rest rate. The lone voxel holds one at every place and every rest rate.
- Frozen (Q48): "no charge: shutting the pair's port leaves the count below the gap unchanged, at every place in the cell, so the locked pair carries no charge of its own" **Holds; it was open.** No change for any of the 32 contacts.
- Frozen (Q49): "a dial: if at some strength of the one contact, from reversed twice over to four times open, a level does cross the gap, then the range of strengths that keeps it inside shrinks in step with the rest rate, within 20 per cent when the rest rate is halved from 0.05 to 0.025 hop, so that at the electron's rest rate it would have to be set to about one part in 10^14 or finer" **Not tested as written.** In the range fixed nothing crosses at 0.05 and 0.025 hop.
- Frozen (Q50): "the cost: shutting the pair's port costs the sea, a quarter full, between 0.1 and 1 hop, more than 10^13 electron weights, and nothing keeps it shut" **Holds.** Between 0.21 and 0.80 hop, $1.4\times10^{14}$ to $5.3\times10^{14}$ electrons.
- Frozen (Q51): "the neutral, for light: on the open net and with one contact locked either way, every wave of light with a rate above nought has no common part at any voxel, to 1e-9; so the common part has no mode of its own, locked or not; it is the kept count, which is the charge" **Holds** (bookkeeping). Largest common part $2.2\times10^{-16}$.
- Frozen (Q52): "size: a closed ball of radius 3 to 8 diameters shut off by its ports, with as many voxels of each kind, holds its nearest level at between 0.5 and 4 hbar c over the radius from the meeting level, so that a charge shut in pushes out" **Fails; it was open.** Nearest levels between 0.007 and 0.16 $\hbar c$ over the radius.
- Frozen (Q53): "an uneven drive: with three ports driven unevenly the leftover, the sum, goes to the fourth port and to the voxel's own store in the ratio 1 to the rate times CZ, which for a store of one voxel's size is under 10^-14 at the electron's rest rate; with the fourth shut nothing is kept over a cycle and all of it is sent back by the three, the voxel's level swinging 4/3 as far as with it open; with the fourth tied hard to a neighbor the neighbor's three other ports take a third of the sum each" **Holds** (textbook). Energy in and out agree in all three cases.

## 3. What was found

**One port (Q47, Q48, Q50).** No level comes near the gap: at the least, the shut contact is at 0.52 of the strength it would need. Opening it from shut to open moves no level across, so the count stays and there is no
whole number to keep it. The cost to the sea is 0.21 to 0.80 hop, given back when it opens. The pair with its six outer ports shut costs about 2 hops and catches nothing either.

**All four (Q47; the rest added after).** With all four ports of one voxel locked there is one level inside the gap in the net round it, at each of the four kinds of place tried and at each rest rate:

| rest rate, in hops | where the level sits, in rest rates from mid-gap | its share on the four voxels round the locked one |
|---|---|---|
| 0.1 | -0.55 or +0.44 | 0.31 |
| 0.05 | -0.53 or +0.47 | 0.29 |
| 0.025 | -0.51 or +0.49 | 0.29 |

The two signs are for voxels on the high and on the low side of the ripple. As the rest rate falls the level settles at half a rest rate from the middle, and more than a quarter of it stays on
the four neighbors. So the core is at the grain and only a thin tail reaches out as far as the electron is wide. The level has room for two, one of each spin. With the voxel locked and the level full the
place is neutral; with one taken out it carries one whole charge with spin one-half, of the electron's sign or the other according to whether the sea is taken three
quarters full or a quarter full. Locking costs 1.3 to 1.4 hops, $8.7\times10^{14}$ to $9.5\times10^{14}$ electrons.

**Why it does not need tuning** (*mine*). Two hops below the middle the net looks the same upwards and downwards from the meeting of its levels, as seen from one voxel. A
voxel that is cut out leaves a hole that has to put its level where that balance point is. So the level's place scales with the rest rate and
stays inside the gap however small the rest rate is.

**What it is not.** It is not the electron. It is a trap at one voxel that weighs as much as the cost of locking four ports, and nothing in these lines keeps
it locked. If such voxels were common, charges would fall into them. It does say what a locked surface has to do to hold a charge: close all the way round a voxel.

**The dial (Q49)** was not tested as written: in the range fixed, nothing crosses at the two smaller rest rates. *Added after:* a level crosses only if the contact is
reversed and made about three times as strong.

**The neutral (Q51), his Y transformer.** On the open net, with one contact that passes nothing, and with one tied hard, 126, 125 and 126 waves were worked. None has any part common to a voxel's contacts, to $2.2\times10^{-16}$. In his picture: the neutral current is the charge
arriving at a voxel. It is a kept count, whole, and it has no ringing of its own, locked or not. The picture is right for charge and does not add a wave.

**An uneven drive on three ports (Q53).** The answer to "What happens to the 4th?" for plain lines and a voxel with a store of its own:

| the fourth port | what the leftover does |
|---|---|
| open to the net | half of the sum goes out by the fourth as a wave; the rest is shared back by the three |
| shut | nothing goes in to stay: all of it comes back out of the three, and the voxel's level swings 4/3 as far |
| tied hard to a neighbor | each of the neighbor's three other ports takes a third of the sum |

The voxel's own store takes the rate times $CZ$ of what the fourth port takes. For a store of one voxel's size at the electron's rest rate that is $1.3\times10^{-15}$. So it is
not a transduction into the voxel: at that rate a voxel is far too small to hold anything back, and it passes on or sends back what arrives. The common-mode swing of its level is real while the
drive lasts. On this branch's medium there is one more thing the leftover can be, a whole charge.

**A closed surface (Q52) has no push of its own.** Every ball tried has levels close to the meeting, and the nearest one lives mostly in the outer diameter (59 to 89 per cent of it, against 33 to 61 per cent
of the voxels). A charge shut in would sit on the inside of the wall at almost no cost and would not push out. That is his ruling's picture, a pattern that lives on surfaces, and
it takes away the simplest way of giving a closed lock a size.

## 4. What is not shown

A law by which a charge and the lock hold each other. What a lock costs besides the sea. Whether the charge caught at a locked voxel is free of light's
objections. How such a voxel could move. The corpus's own circuit on the bond.

## 5. Errors and additions

- The count of Q48 was first worked on a block whose far sides let a wave sit exactly at the meeting, which put false levels inside the gap for the six outer ports. The far sides are now
  joined with a change of sign. The line's answer was nought both times; the endless-net sums do not use a block.
- I had left the lone voxel in Q47 expecting nothing. That was wrong, and it is the most useful thing here.

## 6. Sources

- `research/2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md`:122: "- Diamond. The cone's speed is $2/\sqrt3 = 1.1547$."
- `research/2026-12-23_linking-the-two-hands-a-ripple-gives-a-rest-rate-on-simple-cubic-and-diamond-and-holds-the-two-copies-equal-on-our-two-nets-only-an-uneven-link-does_result.md`:69: "level alternating between the two colours has no first-order action on the meeting space"
- `research/2026-12-24_one-port-locked-to-one-neighbor-first-pass-at-the-wrong-level-on-the-four-port-net-the-electrons-place-is-two-hops-below-the-middle_result.md`:24: "So the six lines are answered below for the level they were written for"

