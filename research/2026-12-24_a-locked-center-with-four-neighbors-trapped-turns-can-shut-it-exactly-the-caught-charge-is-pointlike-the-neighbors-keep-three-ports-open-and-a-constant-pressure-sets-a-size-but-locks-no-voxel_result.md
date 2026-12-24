# A locked center with four neighbors: trapped turns can shut its ports exactly, the caught charge is pointlike, the neighbors must keep their other three ports open, and a constant pressure can set a size but cannot lock a voxel

**Date:** 2026-12-24, 04:53Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level. Paper only: static responses of a fixed net, levels of fixed matrices, sums, one balance of two terms.
No engine, nothing stepped in time, nothing relaxed, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_a-locked-center-its-four-neighbors-trapped-turns-and-a-constant-pressure-on-the-ports-can-they-hold-each-other-definitions-and-tests_prereg.md`
Prereg-commit: `83674eb9d61b2d66eb62de72d83a8abe31aa3126`

**Tags.** *Kind:* ports shut at one voxel; whole turns; a steady push. *Where:* a center voxel, its four neighbors and the net round them; then a hollow of the electron's width.
*How fast:* at rest, except for one slow wave of light. *How strong:* full scale at the center, small signal at the electron's width. *Depends on our net:* yes, the four-port net with the twisted background.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight, the grain bound $d<5\times10^{-28}$ m. **Dial:** the pressure.
**Labels.** *Grant*: his words. *Standard*: textbook, from memory. *Mine*: un-audited. *Bookkeeping*: could not have failed.

---

## 1. His whole picture, part by part

*Grant*, spoken 04:46Z, machine-transcribed, given as something he imagines and not as a ruling: "Okay, for me to repeat back the overall physical picture of what I'm imagining from the medium or the
vacuum box's perspective. You have a central voxel who has a 2-3 recirculation current in it. From having all four ports blocked, and that is from four neighbors forming a tetrahedron around it.
Where one port from each of the neighbors is blocking a port on that center voxel. And then the neighbor ports are probably all slightly different, right? So if there's four ports, there's one different
port blocking. That would mean that you have a consistent, even influx or pressure from the 377 ohm impedance of the vacuum all around, with the connected nearest neighbors, rather. Of the voxel on the
tetrahedron portion. Pushing back against the sealed charge within the central voxel. Or something along those lines."

| part of the picture | where it stands |
|---|---|
| Four neighbors in a tetrahedron, each blocking with a different one of its ports | **Right.** Name a port by the way it points: the center's four ports point four ways, so each neighbor meets it with a different one |
| A current in the center, with its ports blocked | **They fit together, if a contact has a rim.** A turn round a port is what blocks it: open as a hole for the turn, shut for the charge. No tuning (Q60) |
| Each neighbor blocks with that one port only | **It has to be so.** With one more port shut on each neighbor nothing is caught (Q63) |
| The current is two and three | **Not picked.** The cheapest set that shuts all four is one, one, minus one, minus one (Q61) |
| The charge sealed inside the center | **Possible, and dearer.** The level that is caught by itself lies on the net round the center, two thirds of it within 1.8 diameters. A charge inside sits two hops higher (Q62) |
| An even push from all round | **Even, yes.** It gives no net push and no twist, and it can only squeeze a volume (Q66) |
| from the 377 ohms | An impedance is a ratio of push to flow. It sets no level by itself. The level is the dial |
| pushing back against the charge | **It can set the electron's size, with its level calibrated.** It cannot be what shuts a voxel: too weak by 61 powers of ten (Q67) |

## 2. The lines

- Frozen (Q60): "turns shut a port: what a contact passes is its strength averaged round its rim against the difference of the turns on its two sides; for a round rim every difference but nought passes nothing, and for a rim of three alike places every difference that is not a multiple of three; so a trapped turn shuts a port exactly, with nothing to tune" **Holds** (textbook).
- Frozen (Q61): "all four at once: the center is shut on every side only by a set with no nought in it; the cheapest is one, one, minus one, minus one, at twice the cost of the cheapest set of all and in six ways; on a rim of three places a set with a three in it leaves that port open; and every trapped set is a magnet along some axis" **Holds** (bookkeeping).
- Frozen (Q62): "who holds whom: the caught charge sits on the net round the center and not in it; it gains at most one and a half rest rates by being caught, under 10^-14 of what the lock costs, so the lock holds the charge and the charge does not hold the lock; a charge inside the center sits two hops above the electron's level" **Holds, read at the electron's rest rate;** see section 5. The share in the center is nought to rounding.
- Frozen (Q63): "the four neighbors: with three, two, one and no ports left open on each neighbor the least cost to the sea rises at every step by more than a tenth of a hop; and a level stays inside the gap in every pattern with three, two or one left open, at rest rates of 0.1 and 0.05 hop" **Fails.** The cost rises at every step (1.30, 2.40, 3.42, 4.16 hops). The level is there in all 8 cases with three left open and in none of the 648 with two or one.
- Frozen (Q64): "struck: the caught charge's mean square distance from the center doubles within 25 per cent at each halving of the rest rate from 0.1 to 0.025 hop; carried on to the electron's rest rate its root lies within a factor of five of the root of d times the electron's length, 1.4 x 10^-20 m, which is under the measured bound of 10^-19 m; so it is pointlike with a thin wide tail" **Holds.** The mean square grows by 1.96 and 1.97.
- Frozen (Q65): "to a slow wave of light the group is a whole charge with the weight of the lock, so it scatters about 10^-30 as much as an electron does; and its magnet is at most half e c times the charge's mean distance, under 10^-11 of the electron's; so pointlike, but not the electron" **Holds,** on two standard limits.
- Frozen (Q66): "common mode: the same steady push on all four ports gives a voxel no net push and no twist, and does work only on a volume that changes; so by itself it cannot start a current, pick a direction or shut a port" **Holds** (bookkeeping). The four pushes and their twists add to nought.
- Frozen (Q67): "the balance: one unit of Planck's constant over a full turn's angle, running round at light's speed against a pressure, settles at one size, and with the electron's weight that is 4/3 of the electron's length and a pressure between 10^22 and 10^23 J/m3; the same pressure is worth less than 10^-40 electron weights on the volume of a voxel, and a pressure that paid for the four locked ports would be more than 10^58 times greater; so one pressure cannot do both jobs" **Holds.** Radius 1.3333, pressure $3.58\times10^{22}$ J/m3; on a voxel $2.9\times10^{-47}$ electrons; the ratio is $1.6\times10^{61}$.
- Frozen (Q68): "what the balance leaves open: it holds against any small change of size, two units of kept action would weigh 2 to the power 3/4, or 1.68 electrons, and no such particle is known; and the hollow must be a wall for its own wave and nothing to light" **Holds** (bookkeeping and *standard*). Two units would weigh 1.682 electrons, 0.86 MeV.

## 3. What was found

**Turns shut a port (Q60, Q61).** Give a contact a rim, and let the phase turn by a different whole number on its two sides. Then the push goes once round all directions on the way round the rim and adds
to nothing. *Standard:* a ring-shaped Josephson contact with a trapped turn. So the last result's lock, which had nothing to keep it shut, gets a whole number that keeps it. It costs the trapped
turns: twice the cheapest set, about $10^{18}$ electrons for lossless skin. On a contact with three alike places round its rim a difference of three passes freely, so there a set with a three in it leaves a port open.

**Who holds whom (Q62).** The lock holds the charge. The charge gains about one and a half electron weights by being caught (1.55, 1.53 and 1.51 rest rates at the three rates worked, closing on 1.5) and the lock
costs some $10^{15}$. So the charge is no help in keeping the lock.

**The neighbors' other ports (Q63).** The least cost rises each time, but the second half of the line fails, and it is the useful part:

| ports left open on each neighbor | least cost, hops | in electrons | a level inside the gap |
|---|---|---|---|
| three | 1.30 | $8.7\times10^{14}$ | yes, always |
| two | 2.40 | $1.6\times10^{15}$ | no, in none of the patterns |
| one | 3.42 | $2.3\times10^{15}$ | no, in none of the patterns |
| none | 4.16 | $2.8\times10^{15}$ | no, in none of the patterns |

*Added after:* counting further shut ports one at a time at a rest rate of 0.1 hop, the level survives any one, and some pairs, when the center is on the high side of the ripple; on the low side it is lost at the
first. So what catches the charge is one blocked voxel in an otherwise open net.

**Struck (Q64).** The caught charge is pointlike, with a thin wide tail.

| rest rate, hops | mean distance, $d$ | mean square, $d^2$ | share within 1.8 $d$ | share within 10 $d$ |
|---|---|---|---|---|
| 0.1 | 2.66 | 17.1 | 0.69 | 0.97 |
| 0.05 | 3.16 | 33.5 | 0.67 | 0.95 |
| 0.025 | 3.69 | 66.1 | 0.66 | 0.93 |

The mean square doubles at each halving, so it goes as $d$ times the electron's length. At the electron's rest rate its root is about $1.7\times10^{-20}$ m at the coarsest grain, 6 times under the measured bound. The mean distance grows by half a diameter
for each halving, and would be about 27 diameters. This is a form the medium supplies: a sharp charge whose tail knows the electron's length.

**And it is not the electron (Q65).** *Standard:* a slow wave of light sees only charge and weight. With the lock's weight the group scatters $1.1\times10^{-30}$ to $1.3\times10^{-30}$ of what an electron does. Its magnet is at most
$3.5\times10^{-14}$ of a Bohr magneton. An electron answers light and magnets as something of its own small weight, free to move. The group is a heavy seat with a charge on it.

**The pressure (Q66, Q67, Q68).** His correction is right: common mode is a push the surroundings hold, the same on every port, with nothing stored in the voxel. One unit of kept action running round against it
settles at 4/3 of the electron's length. The pressure is then $3.58\times10^{22}$ J/m3. A quarter of the weight is the push and three quarters the running round. It is a calibrated number and not a derived one.
This is the bag model under another name, and before that Poincaré's pressure, which was proposed in 1905 and 1906 to hold the electron's charge together (*from memory*).

What the medium adds is a problem. Its own price for a wall of shut ports goes by area, and at that size comes to more than $10^{45}$ electrons. Nothing in it yet makes a wall that weighs about nothing.

**The vacuum's own back push (*added after, a published result*).** His words ask whether the push comes from the vacuum all round. Casimir proposed that in 1953: a charged shell held together by the vacuum's own push.
Boyer worked it out in 1968 for a conducting sphere and found the push goes outward. So that push cannot be the inward one, unless the wall is of another kind.

## 4. What is not shown

A rim on a contact, or a skin on a voxel: both are added. What starts the turns. What supplies the pressure. A group that can move.

## 5. Errors and additions

- The first pass of Q64 placed the net's cells on the wrong side of the center and gave a mean distance of 5.7 in place of 2.7 diameters. It was found because the share on the four neighbors did not match
  the last result's 0.31. It now does.
- Q62 says "at most one and a half". At the rest rates worked it is 1.51 to 1.55 and closes on 1.5 from above. Read at the electron's rate, as the line's own figure of $10^{-14}$ is, it holds.
- The cost in Q63 was worked at 0.1 hop only, with 27 of the 81 patterns at two and at one open port, drawn at random.

## 6. Sources

- `research/2026-12-24_one-port-locked-to-one-neighbor-holds-no-charge-and-is-not-the-electron-a-voxel-with-all-four-ports-locked-does-catch-one_result.md`:26: "| What conserves it? | nothing: it can be opened by degrees and no level crosses | nothing found |"
- `research/2026-12-24_one-port-locked-to-one-neighbor-holds-no-charge-and-is-not-the-electron-a-voxel-with-all-four-ports-locked-does-catch-one_result.md`:56: "| 0.1 | -0.55 or +0.44 | 0.31 |"
- `research/2026-12-24_circulating-current-as-the-2-3-lock-his-tetrahedron-of-ports-is-real-turns-are-held-only-round-open-ports-nothing-picks-two-and-three-and-the-twist-gives-one-and-two_result.md`:102: "*Standard:* a contact between two skins passes no net current when the phase"

Published, looked up on 2026-12-24 after the lines were worked: K. A. Milton, "The Casimir effect: Recent controversies and progress", arXiv hep-th/0406024, for Casimir's proposal and the sign of Boyer's result. The
years and the size of the electron's measured bound are from memory and from the branch.

