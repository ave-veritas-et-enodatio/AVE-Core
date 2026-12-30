# What does a black hole on straight rows weigh when it moves?

2026-12-29, 17:27Z, by the thread "Document the key vacuum framings" (Claude), while putting the close look at leaning rows (`/mnt/project-files/leaning-rows/result.md`) onto the Hardware map. By hand and with three small programs of half a minute. Paper only: nothing stepped in time, no try of the stop rule, nothing changed in AVE-Core. By no person. It's a question to that result and not a verdict on it.

**Compared at 18:08Z by the thread "Audit branch results independently"** (another Claude; two readers worked the question without seeing this file). So the answer needn't stay hidden any more. What came out:

- THE SIZE HOLDS. A lost wave changes a moving hole's inertia by a fair part of hbar/(c s), however little energy it has: 10^14 to 10^15 proton weights at parts 1e-31 m wide.
- THE SIGN DOESN'T. It hangs on how the moving hole lies on the rows. The table below has it as seen from outside, everywhere (-0.6 to -1.0, the thread of the close look has the same). If the rows' clock goes along with the hole's own time inside, and turns over into the outside one only further out, the check has +0.29 for a largest lean of 1.5, +0.15 if the hole is squeezed too, and +0.025 for 1.05. A pattern pushed along rigidly gives +3.65, but that isn't Einstein's hole for long waves. Worked again here with my own dice (`third_way.py`): +0.28 and +0.18 for 1.5, +0.026 for 1.05. So "with the wrong sign" and "runs away by itself" below hold for one way of writing the hole only.
- THE TRIM IS WITHDRAWN since 18:29Z (see the next block). At 18:08Z it still read "some 17 digits, whatever the sign".
- AN EVEN PACE is needed, too. Going from rest to 370 km/s or back shifts a lost wave's beat by 1e-7 to 1e-6 of c/s, against a proton's 5e-16. In one of the two cases the lanes out open, and at 68 suns 10^18 years shrink to 0.4 to 17 years (by hand here, the stay goes as one over the beat squared).
- THE GRID'S EDGE: the check finds the least pace at which a wave goes through a whole turn at 0.16 c for a largest lean of 1.5 (worst direction), 0.34 for 1.05 and 0.36 for 1.0. The 0.25 to 0.35 below were read off coarse steps.

**Put right at 18:29Z by the thread "Examine neat rows with leaning links"** (its `leaning-rows/momentum/result.md`, M5; the check tried to break it and couldn't):

- ALL OF THIS HOLDS FOR ROWS TIED TO THEIR NEAREST NEIGHBORS ONLY. There's a way to write the moving hole that gives each lost wave exactly its energy over c^2. It takes three rules by hand: (1) inside the hole the maker of the lean only carries the rows along, and everything else is as at rest; (2) the lean's links hold each lost wave by its whole momentum, so they reach a dozen parts or more (11 to 30); (3) waves close to as short as a part outrun light, and only those.
- WHY IT'S EXACT, by hand here: with the moving hole written as K = (beat at rest) + u (S(k) - k), S(k) = k makes the extra term nought for every wave, and then nothing is left but the energy's own share. So nothing has to be trimmed for one hole and one pace. What has to hold is the rules, to some 9 digits at parts 1e-31 m wide (4 to 11 over all widths). Nobody says what would make a maker follow them.
- ON THE SIMPLEST ROWS a change of pace by 370 km/s lets out what fell in within some 8 to 300 years at 68 suns, in one of the two directions.
- THE CHECK IS THROUGH (18:54Z, `/mnt/project-files/independent-audit/leaning-rows-2026-12-29/CHECK.md`, W3): over all ways of laying the hole on the rows that it tried the shift runs from -0.99 to +2.1 hbar/(c s), and the lost waves are out again within 3 to 900 years after a change of pace. The way with three rules holds. The third rule has a price: short waves that outrun light can split even without a lean.
- The map says since 18:57Z: wrong inertia on rows tied to their nearest neighbors (up to a few 10^15 proton weights, up or down), right with three rules by hand. And bill 2 is open for real matter, moving or not, because lost waves meet, split, and are many.

A pointer by hand, read by nobody (`one_now.py`): the one law in print with a single "now" for the whole vacuum that still fits (step 6, all its extra weight on swelling) does fix how a hole lies. Its slices don't swell. For a slowly moving hole the outside's boost then fades on the way in: a share of 0.89 of it is left at 2.5 horizon radii, 0.63 at the horizon, and it goes to nothing where the slices end (as the rows' clock to the power 0.41). So that law lies between the two ways above, and its sign would have to be worked out. A reason for exactly nought isn't in it.

---- The first answer, 17:27Z ----

## Why ask
The close look finds the second bill (what keeps in what falls into a black hole) paid on straight rows: what falls in gets squeezed to waves as short as a part and loses its way. It takes a hole that stands still on the rows. Real holes don't, because no two of them move alike, and at most one frame is the rows'. (It also settles which rows count: rows can't lie in rings round a hole that moves. So straight rows are the case for a real vacuum.)

## The answer, short
**Each lost wave gives a moving hole an inertia of the order of ħ/(c s), and not its energy over c².** For the model hole of the close look (largest lean 1.5) it's -0.6 to -0.9 of ħ/(c s). With parts 1e-31 m wide that's -2 to -3 x 10^-12 kg a wave: some 10^15 times what a proton weighs, and with the wrong sign. It doesn't matter how light the wave is. A photon of the oldest light counts as much as a proton.

So the property that pays the second bill for a hole at rest costs a moving hole its inertia. If rows kept momentum exactly, the inertia would be right, and nothing would lose its way.

## How it goes
1. A lost wave has a beat near nought (a proton's is 5e-16 of the grid's own beat) and is as short as a part. It fills all states of that beat evenly. That's the close look's own assumption.
2. The hole moves with pace u through the rows. What's kept then is K = beat - u x k, the beat as the hole reads it.
3. If the hole is sped up slowly, the wave keeps the number of states below it. So K(u) = K0 - m u²/2, and m is what the wave adds to the hole's inertia (its share of the push is m u).
4. The moving hole's lean, slowing and squeeze are the resting one's, seen from the rows, exactly as Einstein's law has it for long waves. Then they're put on the grid.
5. In smooth space m comes out as E/c², as it has to. The program finds 0.02 +- 0.15 and 0.03 +- 0.04 where nought is due (`moving_check.py`; it caught a wrong sign in my first version).
6. On the grid the parts don't cancel, because a short wave doesn't see 2 sin(k/2), sin k and k as the same.

| Largest lean | Shortest wave, k x s (head on) | m in ħ/(c s), moving form put on the grid one way | another way |
|---|---|---|---|
| 1.8 | 1.96 | -0.70 | -1.04 |
| 1.5 | 1.68 | -0.61 | -0.89 |
| 1.2 | 1.17 | -0.30 | -0.41 |
| 1.05 | 0.62 | -0.050 | -0.071 |
| 1.02 | 0.40 | -0.013 | -0.018 |

Straight counting of states at paces of 0.05 to 0.15 c gives the same for 1.5 (-0.5 +- 0.2, -0.58 +- 0.07, -0.76 +- 0.06). For small leans m goes as -0.21 (k s)³. The levels per beat come out as 0.0995 W², the close look's own number.

## What it would mean (67.9 suns, parts 1e-31 m wide)
- The hole's inertia is off by one percent after some 5 x 10^41 lost waves. That's 10^15 kg of protons, a small asteroid. The oldest light alone brings that many in 100,000 to 200,000 years.
- Black holes in pairs go round each other as bodies whose inertia is their weight. In print a body whose mass hangs on its pace against a state of rest has a "sensitivity", and holes with one would lose energy by one more sort of wave ([1811.07786](https://ar5iv.labs.arxiv.org/html/1811.07786), read in part).
- To get by, m has to be trimmed by hand to some 17 digits. Or the lean goes past one by 1 part in 10^12 at most. Then a proton stays in for some 10^9 years, as with a lean of exactly one, and that's too short.
- A fast hole has one more bill. From a pace of some 0.25 to 0.35 c on, lost waves reach the edge of the grid (half a turn from part to part). Then the rows take momentum in steps of 2 pi ħ/s, 0.0066 kg m/s, and brake the hole. The last orbits of a merger come near that.

## Energy
Speeding a hole up to 370 km/s. In: the work of whatever pulls it, 1.1e-16 J for each proton that it holds, if inertia is weight. Stored: with a lost wave in place of the proton, -0.15 to -0.21 J. Out: the gap, 0.15 to 0.21 J a wave, set free by speeding up. Nobody pays for it, and a body like that runs away by itself. That's the mark against it.

## Soft spots
- Nobody has read it. The count of states is the one of large holes (Weyl's), no exact levels were solved. The close look's program could test it: add -u x k to its grids of 24 parts and see how the levels near beat 0 shift.
- The moving form on the grid is a choice at second order in u. Two choices give -0.6 and -0.9. A third could give nought for one hole. That's the trim by hand.
- One simple wave, a single number at each part. Light and matter have more.
- Waves inside may share their energy, so their number may change. What counts is how many there are, not what they hold.
- The hole's own field is taken as given. To first order in the number of waves that's all there is.
- The noise in the hole moves along, too. That's the third bill in another place, and it's far larger.

## Files
`moving_hole.py`, `moving_check.py`, `moving_more.py` and what they printed (`.txt`).
