**Changed 15:02Z: point 4, L2, the table and the two lines on limits. L2 is withdrawn. It was my misreading, not a slip in `fp_dark.py`.**

# Do 24 known kinds keep the footprints going if a voxel's rim can never outrun light? One settled list (question 259, lines Q2140 to Q2144)

26 December 2026, 14:38Z, thread "Audit branch results independently". Asked for by the author of the footprint step at 13:41Z, not Grant's pick. My own two sums were done and sent (14:06Z) before I opened the author's lines. Then three workers who saw neither (sum/, bounds/, law/) and for each a second one who tried to refute the first (challenge-*/). No person has checked this. Nothing on the branch was changed, no engine was run, nothing was stepped in time.

*Law:* a ring of weight m (in beats of 903 J at 3.5e-29 m) with its rim half a voxel distance from the middle: F(J) = sqrt(m^2 + 4J(J+1)) - m beats. One step is some 194 J. "Alike" and "by area" are the two rules for how strong a wall is.

## In short
1. **The hole is real, and the author found it.** Light's speed sets no least inertia, so "the known kinds are enough if nothing outruns light" does not follow. What light's speed does set is the most that a turn can cost.
2. **From a small weight on, the yes stands.** With some two beats (1,800 J) or more at the rim, 24 kinds keep the vacuum full of footprints under the dark one by some 2.7 steps (alike) and 3.7 (by area), where the sums may be off by 0.7.
3. **At the worst case, a rim without weight, it is not decided with walls alike** (about 0.4, give or take 1) and leans to yes by area (about 1.9, give or take 1).
4. **One thing in the dark vacuum was counted too dear** (L3), in the author's sums and in mine. Put right, it speaks against the footprints. *Withdrawn:* a second one (L2), which I had put here at 14:38Z and which seemed to make up for it.

## The lead, in steps a voxel
| weight m | alike: author | mine, 14:06Z | blind sum | blind limits | **say** | by area: author | mine | blind sum | blind limits | **say** |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.62 | 0.7 to 0.9 | 0.2 | 0.5 | **0.4 ± 1** | 2.15 | 2.2 to 2.4 | 1.6 | 2.3 | **1.9 ± 1** |
| 1 | 2.03 | 2.0 to 2.2 | 1.7 | 1.9 | **1.8 ± 0.8** | 3.17 | 3.2 to 3.4 | 2.7 | 3.2 | **3.0 ± 0.8** |
| 2 | 2.91 | 2.8 to 3.0 | 2.6 | 2.8 | **2.7 ± 0.7** | 3.80 | 3.8 to 4.0 | 3.5 | 3.8 | **3.7 ± 0.7** |
| 4 | 3.99 | 3.9 to 4.0 | 3.8 | 3.9 | **3.8 ± 0.6** | 4.64 | 4.6 to 4.7 | 4.4 | 4.7 | **4.6 ± 0.6** |
| 8 | 5.05 | 5.0 | 4.9 | 5.2 | **5.0 ± 0.5** | 5.54 | 5.5 | 5.4 | 5.7 | **5.5 ± 0.5** |

The two blind columns are those of the second workers, after each had tried to refute the first. They have L3 in them, the author's and mine do not. In both I have taken L2 out again: "blind sum" is that worker's own run with the shares of `fp_dark.py`, "blind limits" is its own number less what L2 had added (0.77 to 0.07 alike, 0.64 to 0.06 by area; not run again). The bare price in all of them is 10.6 to 10.7 steps at m = 0 and 11.3 at m = 8 (alike), 10.7 to 10.8 and 11.3 by area.

*By limits alone,* with nothing summed on the ring side: the footprints lie lower from two beats on with walls alike and from one beat on by area. At m = 0 the limits decide nothing. (The dark side is an estimate there, not a limit.)

## The list
| No. | Weight | What was written | What is right |
|---|---|---|---|
| L1 | **high**, *found by the author* | A voxel's inertia is at least 1.03 to 1.07 hbar d/c, or its rim outruns light | That is the slow law used past its range. With the right one the rim never gets there. The old bound is a true end of the slow law only for a ring of the stiffest stuff there can be |
| L2 | *withdrawn* | *I had written:* a pair made on a dark wall never leaves "no unit on both", and `fp_dark.py` is wrong | **`fp_dark.py` is right,** a quarter and three quarters. The author pointed it out at 15:00Z. My question sheet had the footprint's two halves cancel. In sections 9PL to 9PO they are half-turned against each other about the wall's line (word list of 9PL, `fp_small.py` lines 55 to 57, `fp_corner.py` lines 72 to 74), as the ends are. Then half a turn of all that sits on one voxel makes both pairs cancel and changes no unit. Checked again by explicit spins, both ways. The two workers and their challengers "found" it because all four had the sheet from me: that was one error and not four findings |
| L3 | **high,** *new* | In the dark vacuum a unit on the far voxel always pays the full F(1) | The second unit on a voxel is much cheaper when F bends (3.9 steps against 13.2 at m = 0). Put right, the dark one goes down by some 0.3 to 0.45 alike and 0.4 to 0.6 by area at m = 0, and by 0.1 or less from two beats on. Exact on a foam of four voxels: the old way misses by 0.009, the new one by 0.0004 |
| L4 | medium | Halves of the ends counted as swings (`own_price.py`, from my own earlier challenger) | Harmless with the slow law, wrong where F bends sharply. It puts the price 0.45 too low at m = 0 and the lead 1.4 too high. The first blind value of 2.7 at m = 0 came from that and is withdrawn. With real halves the price is 10.7 |
| L5 | medium | "However light the ring is" | m = 0 is the cap only if the *neighbors* hold the ring in. A voxel that has to hold itself needs at least 1.49 J hbar c/r in all, holder included. A light ring with a holder made on the spot costs up to 1.4 times the law for one unit, and then the dark vacuum may win |
| L6 | medium | The weight m decides | Not alone. Inertia is rest energy *and push* times r squared. A voxel pressed by its neighbors turns more easily than its weight says (as little as half the cost), one under pull less easily (up to twice). At a given weight a shell costs 1.2 to 1.5 times the ring, a ball 1.3 to 2.3 times |
| L7 | low | The cap is 2 sqrt(J(J+1)) beats | In plain J it is 2J: rim speed is r dE/dJ. The root belongs to one particle on a sphere. With plain J the lead at m = 0 is about 1 step more. A real body also has nine states for one unit, not three |
| L8 | low | Rim at half the distance | Kelvin's wall middles lie at 0.47 and 0.54 d, its corners at 0.605. That is 1.07 to 0.83 times the cost at m = 0 |
| L9 | low | One unit at 903 J | is m = 3.5 beats, not 4 |

**How firm is m = 0?** The lead changes by some 5 to 7 steps if F doubles. It is level at some 1.1 times F alike and 1.3 to 1.4 times by area. So each of L5 to L8 can turn it either way.

**The author's lines, by my numbers.** Q2140 (from two beats on the lead is more than the two ways differ) *holds:* 2.7 against 1.35, 3.7 against 1.5. Q2141 (within two steps of each other at m = 0) holds alike and can't be told by area (1.6 to 2.3). Q2142 first half: my code gives the old numbers back too. Q2143 and Q2144 I did not work.

## What it does not show
That a voxel's unit is a turning of its body at all. What a voxel weighs, or what sets that. Whether the steps' cap of 0.85 holds with the new law. Any sampling with the new law. The error is a judgment, taken from the spread of five sums, the price (0.2 step of price is some 0.5 of lead) and what the walls' answer may be off by.
