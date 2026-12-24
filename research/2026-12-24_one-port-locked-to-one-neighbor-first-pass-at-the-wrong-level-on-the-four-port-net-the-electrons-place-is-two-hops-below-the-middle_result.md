# One port locked to one neighbor, FIRST PASS AT THE WRONG LEVEL: the lines as fixed looked at the middle of the charge's levels, and on the four-port net the electron's place is two hops below it

**Date:** 2026-12-24, 04:24Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level. Paper only: levels of fixed matrices, sums over them, arithmetic. No engine, nothing stepped in time,
nothing relaxed, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_one-port-locked-to-one-neighbor-is-that-pair-a-locked-stable-soliton-and-is-it-the-electron-definitions-and-tests_prereg.md`
Prereg-commit: `605c947dc441f02fff2a083587dc6a778f687b80`

**Tags.** *Kind:* ports shut or held in one place, in a vacuum with every other port open. *Where:* one contact, one voxel, then a closed surface.
*How fast:* at rest. *How strong:* full scale at the shut port. *Depends on our net:* yes, on the four-port net (diamond) with the twisted background.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the electron's weight, the grain bound $d<5\times10^{-28}$ m. **Dials:** the hop; the ripple.
**Labels.** *Grant*: his words. *Standard*: textbook, from memory. *Mine*: un-audited. *Bookkeeping*: could not have failed.

---

## 1. The mistake

The test note took the electron at rest to be a charge at the level $m$ of an even ripple between the two kinds of voxel, near the middle of the levels. **On the four-port
net that is wrong,** and the branch already had it right: the step on both hands at one level found that at half filling this net has whole lines of meeting levels, with no single
speed. Its cones, which are what stands for the electron, are two hops below the middle, with a quarter of the levels under them. The step on linking the two hands
found that the even ripple does nothing there; the one that works runs along a body diagonal. I found it when the slope of the levels came out as nought in one direction.

So the six lines are answered below for the level they were written for, and **they do not answer his question.** New lines at the right level are fixed in
the next test note.

*Also touched:* lines Q33 and Q35 of today's two earlier steps used the same even ripple and called it the ripple. Their results stand, since they compare a net with itself in
other frames and hold for any pattern of level. The word was wrong there.

## 2. The lines

- Frozen (Q40): "nothing below the rest rate: with an even ripple m, no pattern of ports shut, weakened or reversed in sign gives a level between -m and m, because the square of a level is m squared plus a square; shown to 1e-9 hop at m of 0.3 hop on blocks of at least 1000 voxels for the shut pair, the pair with its six outer ports shut, one voxel with all four ports shut, and fifty patterns picked at random" **Holds, at the wrong level** (bookkeeping). 54 nets of 1024 voxels; the nearest level is 0.3 away to $7.9\times10^{-15}$.
- Frozen (Q41): "at the rest rate itself only when the kinds do not match: the shut pair, one voxel of each kind, gives no level at exactly m or -m; one voxel with all four ports shut gives two on itself and two in the net round it, and those two have more than half their strength within 3 diameters of it" **Fails in its last clause, and at the wrong level.** The counts hold: none for the pair, two in the net round the lone voxel. Within 3 diameters those two have only 0.44, 0.12, 0.24 of their strength on blocks of 432, 1024 and 2000 voxels: with lines of meeting levels they spread.
- Frozen (Q42): "the cost and the count: shutting the pair's port costs the sea between 0.3 and 1 hop, more than 10^14 electron weights; as it is shut by degrees no level crosses nought, so the count does not change, the pair catches no charge, and no whole number keeps it shut" **Holds, for a sea half full, which is not the right one.** 0.37 hop, $4.2\times10^{14}$ electrons.
- Frozen (Q43): "rigid: a pair held rigidly at its calm twist changes no level of a charge that rides, to 1e-12 hop, and costs nothing at rest; it lowers the rate of no wave of turning; so it is not seen and holds nothing" **Holds** (bookkeeping).
- Frozen (Q44): "the corpus's pair, with its six outer ports shut, holds its charge at the root of m squared plus one hop squared, more than 10^14 electron weights, and costs the sea between 2 and 6 hops" **Holds, for a sea half full.** Levels at 1.044 hops for a ripple of 0.3; cost 2.6 hops.
- Frozen (Q45): "size: a ball of voxels with as many of each kind, of radius 3 to 8 diameters, closed off by shut ports, holds its lowest level above m at between 1 and 4 hbar c over its radius when m is nought, so a trapped charge pushes out; with the port's cost from Q42 the balance is at under 3 diameters; to balance at the electron's length a shut port must cost less than 10^-40 of that; and a charge shut in has more energy than one that is free and at rest" **Fails.** Four of the six balls have levels at nought itself, on or near the surface, and the other two at 0.06 and 0.05 $\hbar c$ over the radius. No push at this level.

## 3. What still carries over

- **The square.** At the middle of the levels no pattern of shut ports can pull a level inside the gap. That is exact there and says nothing two hops lower.
- **The rigid pair (Q43)** changes nothing at any level, since it changes no hop.
- **The cost of a shut port** has to be worked again for a sea a quarter full.
- **A closed surface at the middle of the levels has waves of its own at nought,** in four of the six balls tried, which is why Q45 fails. Whether that holds at the right level is open.

## 4. Sources

- `research/2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md`:228: "| diamond | lines at half filling | passes (§3) | passes at 120° only |"
- `research/2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md`:122: "- Diamond. The cone's speed is $2/\sqrt3 = 1.1547$."
- `research/2026-12-23_linking-the-two-hands-a-ripple-gives-a-rest-rate-on-simple-cubic-and-diamond-and-holds-the-two-copies-equal-on-our-two-nets-only-an-uneven-link-does_result.md`:69: "level alternating between the two colours has no first-order action on the meeting space"

