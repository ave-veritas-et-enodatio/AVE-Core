# Audit: the push of the row's filled levels (Q1437 to Q1440 and what the result builds on them)

## What I did, in order
1. Read the test note only. Wrote own code (`own_lib.py`, `own_power.py`): own Voronoi nets, own hop, own tie, own light, own sea. Nothing was taken from the saved scripts. Verdict written to `own_verdict.md` before opening anything else.
2. Read `st_sea.py`, `st_short.py`, `st_start.py` (part hole), `st_lib.py`, `cl_net.py`, `cl_new.py` and their saved outputs.
3. Read the result note, then sections 9UC and 9WC of the living document. Further own runs after that: t13 to t16, short rows in t3.
No engine, nothing stepped in time; only levels of nets that stand still.

## The main question
**Do the filled levels of a row push voxels out of their places?** Yes, for a foam in perfect order (body-centered) and a row without a counterweight. Every number of the note for that case came out again with independent code.
**How hard against light?** For ONE bubble moved with all others clamped: 4,200 to 7,900 against 508, 8 to 15.5 times. With ALL bubbles free to move: 15 to 30 times.
**Does it follow that a row fits only voxels that something else holds still?** No, not as said. (a) A counterweight row takes the push off entirely, and it is part of the standard recipe. (b) With the tie by area over gap the same happens without any row. (c) On voxels "as they fell" light does not hold at all: it pushes. (d) A stiffer hold alone does not cure the second half, the shrinking.

## Numbers from own code
| | note | mine |
|---|---|---|
| light's spring on one bubble | 41.8 | 41.83 (box 16, 54; 1 to 27 wave numbers) |
| plain wave | 1.5 | 1.53 |
| direct sea, area over gap, r = 1 / .3 / .1 | -16.0 / -6.8 / -4.3 | -15.97 / -6.7 to -6.9 / -4.3 to -4.8 |
| a place of the row, by area .81 / area over gap .70 | 6.2 / 11.7 | 6.25 / 11.7 |
| filled sea a place, voxels as they fell | 5.1 / 4.5 | 5.10 / 4.46 |
| the same, good order | - | 4.717 / 3.822 |
| light and like, good order to as they fell | +115 | +114 (146 to 260) |
| small new bubble, sea times width | 5.8 to 7.7 | 5.98 / 7.34 |
| counterweight leaves (sea, push of the whole row) | 0.1, 0.2 | 0.078 to 0.108, 0.02 to 0.20 |
| lowest level while a bubble swells in | 0.75 | 0.747 |
| one-way step, dB a place | 8 to 9, 12 to 13 | 9.5 to 9.7, 14 (54 bubbles, rows up to 5) |
| very large bubble, 10 times the room: start | 1.8 / 0.71 | 1.69 to 1.78 / 0.71 to 0.77 |

**All bubbles moving together** (full spring matrix, box of 16; box of 54 in brackets). Light and like hold the softest pattern with 243 (224), the mean is 508.
Places a kind (24 kinds) that light can bear before the order gives way: row by area 1.87 (1.88); row by area over gap 0.95 (0.92); direct tie, area over gap: r = 1 0.64, .70 0.92, .5 1.2, .3 1.6; direct by area .81 1.88; short one-way rows 1.9 to 2.4.
So the note's 3.4 and 1.8 shrink to 1.9 and 0.9. Under 1 means: the electron WITHOUT a row already loosens the foam. This agrees with the table in section 9WC ("0.7 and 1.0: the good order runs away").

**On voxels as they fell** (32 bubbles, no two nearer than .8). Force on a bubble, median, beats over s: light and like 3,300 and 6,100; the row's 672 seas 1,130 to 1,180 (area), 1,940 to 2,010 (area over gap). Light pushes harder than the row by area on 24 and 27 of 32 bubbles. Reason, derived: a wall that shrinks to width e has a store ~ e^2 and lines ~ e, so a rate ~ 1/root(e), without limit. Seen: a wall of 6e-7 s^2 gives +256 beats for one kind of light. So a "spring of 508" does not exist there, and each change of neighbors is a wall of energy for light's noise.

**Size of a voxel.** Everything is hbar c over a length. All voxels alike: a bubble carries +146 (light and like) - 3,170 (row by area) = about -3,000 beats: shrinks without end. With 24 directly tied kinds: +25 to +57 in good order, +140 to +156 as they fell: grows without end. One bubble shrinking to width w: sea -6 to -7.3 over w a place, light only +5.6 over root(w) a kind. The sea wins at small width with 28 places, and also with 24 directly tied kinds and no row. No case has a preferred size.

**Is it a number to build on?** Sign yes, size with care: all of it is made by waves at the net's own scale. Other contact rules for light at the same long-wave speed give 26 to 56 in place of 42. A further wave with a weight of one beat of its own would add: like light, nearly the full amount, +41 a kind (t16); a plain wave +1.4; an untied electron -2.9. Steps of 10 beats in place of 0.6 bring the push down to 1.05 a place (but then the net's odd waves come in).

## Faults
- **P1 (high)** Title and short summary give 8 to 15 without saying: one bubble, perfect order. The title's first half is about voxels as they fell; there light has no hold and itself pushes harder than the row on about three bubbles in four.
- **P2 (high)** The threshold "held at least 8 times more stiffly", "3.4 and 1.8 places", "short row 2 to 3 times too much" and the proposed next test (question 212) rest on the one-bubble test, which section 9WC, written 90 minutes earlier in the same lane, says it does not trust. With all bubbles free: 15 to 30 times, 1.9 and 0.9 places, short row 4 to 5 times.
- **P3 (medium)** The mark is booked to the row alone. With the tie by area over gap at the row's own strength 24 direct electrons already loosen the order (22 seas are enough), and shrinking runs without end without a row too.
- **P4 (medium)** "What has to be true" names only stiffness (or a counterweight). A stiffer spring does not stop a bubble from shrinking (-4,000 to -4,900 over the width against +67 over its root).
- **P5 (medium)** Energy table: "A direct tie leaves some 100 to 120 beats to be set" is the filled sea alone. With the +260 of light in the same row the gap is 140 to 156 beats OVER nought. Size and sign are wrong; section 9WC has +25 to 33 in good order.
- **P6 (medium)** "Unless something that nobody has named": the note names it itself in section 6 (counterweight), and every domain-wall calculation carries it. The bullets, the verdict in section 4 and the table in section 9 leave that condition out; only the paragraph "in standard words" has it.
- **P7 (medium)** Not a word in the result that gravity's side (9WC) needs voxels that slide past each other. "Something holds them still" and "they flow" cannot both be had, short of a hold that lets go.
- **P8 (medium)** "Throws the foam apart", "comes loose, 130 to 300 beats come free" compares two end states. The way between was not worked; with the note's own rule for light each change of neighbors stands behind a wall without limit in height (narrow).
- **P9 (medium)** Q1440, four ports, tie by area: "does not change at all" is true up to the moment of the swap; at the swap the sea of ONE place jumps by 9 to 763 beats (45 swaps, median 26, in `sea_close.json`; part of it is that a swap adds or removes one block, worth some 9 beats, the rest is flat blocks). Not told. On bubbles, bringing two middles together lowers the sea by 3.6 a place, over the frozen 2; not tested.
- **P10 (low)** "At best 8 to 9 dB, 12 to 13": own table has 9.4 and 13.9 (r = 1.2). Changes nothing: that tie pushes harder.
- **P11 (low)** Q1439 "Holds": the line says 3 to 14 a place and up to 9,500 for any tie to 1. At 1 the note itself has 15.8, that is 10,600.

## Could the lines have failed?
Q1437 yes. Q1438 hardly on bubbles (steps are small beside the tie; at r = .1 it would miss with 32 %). Q1439 yes. Q1440: shrinking is scaling, sure beforehand but for the factor; the gap with the tie by area is an identity.

## Verified directly / only inferred / not checked
Directly: all numbers in the tables above, quotes from the two papers on the counterweight. Inferred: that a flow needs swaps of neighbors; that shrinking goes on below widths of 0.002. Not checked: where the ordered foam ends up; four-port light noise; section 9DP's 110.6 dB; Q1430 to Q1436, Q1441.
