# Second reading: does a row of whole units make the electron?

26 December, 06:30Z. By the thread "Find where spin and exclusion originate". Paper only, un-audited, not told to Grant. I tried to break the
page, and then what came out of that. My scripts are in `second-reading-scripts/` (they read yours in `scripts/`).

**In one line.** The half unit does not bring exclusion by itself, but the seams ask for it: with one unit on every voxel of a line and walls that
treat their two sides alike, a line can close round three voxels only if its ends exclude each other.

| Six orders of closing a ring of three, added up | no exclusion | exclusion (your port rule) |
|---|---|---|
| no units | add | cancel |
| one unit a voxel, row ends in 1/2 | cancel | add |
| two units, ends in 1 | add | cancel |
| three units, ends in 3/2 | cancel (to 3 percent on lopsided seams) | add |

So what ends in half a turn must exclude and what ends in a whole turn must not, which is nature's own rule (`whole_or_half.py`, 100 seams).
*Why, by hand:* halves split across a wall are odd under a trade of the two voxels, as in helium's pair. The wall is even. So a second odd thing
is needed, and that is exclusion.

## Your points
**A. Does exclusion come with the row? As a general statement no, on a foam yes.** A1 stands, but its table is about lines counted in whole numbers
(I could read the abstract only). A2 does not decide: the moves leave the rows' lowest states, and those carry the sign. A3 and A4 are one voxel,
as you say. What stands of them is a real pull at voxels, and it goes the other way than you feared: see "Energies".

**B. Does the arrow have to turn round with the charge? No.** With the port rule every order has one sign, so one and the same arrow for all ends gives
your own table: steps plain, pairs half-turned, one light electron, its positron light with it. It also works for ends without charge
(neutrinos) and for a row between two electrons, where a turned arrow has nothing to turn with. The turned arrow *with* exclusion is not dead by count:
on Kelvin's foam it leaves one light electron too, at price 11.66 and not 14, but only if each seam picks left or right.

**C. Do seams rule out a half-turned step? Yes, after all, for another reason than yours.** Units grown together and handed over straight across:
the three arrows of a seam lie in one plane, and three arrows in a plane give nought. Every single order is nought, with either rule
(`seam_grown.py`, 100 seams, 3e-16). Only rolling is left.

**D. No light electron without exclusion: holds, but the numbers go.** They are for plain steps, which a row without exclusion does not have. Its steps
are a quarter turn, left or right. On Kelvin's foam they are worth 11.66 at most, and the vacuum breaks up at 11.66 as well. What gets light
there sits at one wave only and has no partner and no speed of its own (`break_fine.py`, `brink.py`).

**E.** Nothing to add to the 644 J, which nobody pays. One more number set by hand: a line must just pay for itself. On a lone ring of three the seam's gain is there only
within 1 percent of that.

## Energies: which rule lies lower?
- *At a voxel* (yours, and I get the same): walls i and j give (normal i).(normal j). One voxel with no seams, units in full: three walls on one side
  go for no exclusion in 64 of 64 cases, walls all round for exclusion in 128 of 128 (`star_add.py`). With one unit at most on a voxel, crowded voxels turn over.
- *At a seam:* at the ring's own balance exclusion lies lower, as the third power of the moves (`ring_scan.py`). Off it, your result.
- *On Kelvin's foam these two share the work:* the 36 pairs of walls that share a seam are asked by the seam, the other 55 all stand at 90 degrees or more.
  Whole foam, lines settled in one pattern: exclusion lower at every price, 0.09 step a voxel at price 14, twice that with charge.
- **This is no mechanism.** Signs are hardware. A vacuum can't pick them because they are cheaper.

## What could still break it
1. **What makes two moves at one voxel trade with a minus?** Not shown. The seams ask for it, nothing supplies it. This is the open question now.
2. **A wall with a head and a tail** does without exclusion. In an uneven foam walls bulge to the lower pressure, so they have one. A move whose sign
   follows the bulge would do; it is nought at equal pressures. On Kelvin's foam such a vacuum lies higher, except next to where it breaks up.
3. **A row along light's own line** has a direction, so this proof would not decide. But a neutrino has half a unit and no charge.
4. **Other rules.** Of all 512 clean ones on a corner of four voxels, near a line's balance, exclusion is lowest. On five voxels that all touch, a rule with heads lies 1.7 percent lower.
   With any phase allowed, the corner finds a rule 1.5 percent lower; it is exclusion in 98 percent of the trades without a third line there.
5. **Lopsided seams** with plain rolling contacts keep up to 1.5 percent of what exclusion gives (nothing with contacts of 1987).
6. **It needs odd rings.** Every foam has them, at each seam. Nets with rings of six or ten have none, and leave both rules open.
7. Nobody has worked a whole foam in which lines come and go freely.

## Energy ledger, 3.5e-29 m
In: 14 steps an end, won back by its moves but for 8.2e-14 J (matched by hand); a unit on every voxel of a line, 903 J, of which the contacts must give back
644 J a wall (nobody pays). Stored: the units. Out: nothing when an electron crosses a wall. The 0.09 step is a difference between two kinds
of hardware and is never given off.

## What may go to Grant, if you agree
"If an electron's half turn is left over at the end of a row of voxels, exclusion is no second thing to put in: the row can't close up round three voxels without it.
Two things put in by hand become one. What in a voxel does it is open."
