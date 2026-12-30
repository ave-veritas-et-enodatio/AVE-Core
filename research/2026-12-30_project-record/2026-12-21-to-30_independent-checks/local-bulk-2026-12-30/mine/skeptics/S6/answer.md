# S6: X10, X11 and the 91 boxes
Sums: `boxes.py`, `steps.py` here.

## X10: STANDS WITH CHANGES
Its counts are right (51, 50, 56; 24/7/8, 19/10/10). Four faults:
1. "Boxes where both differ" is wrong for two: on line 7, links, only B2 differs; on line 8, strings, neither does.
2. It moves line 6 on smooth space and not on ours. The map's reason for ours is "the same". The readers split there because our sheet worded the two differently.
3. It forgets line 5 on links: half unit put in, and never two alike follows as on smooth space.
4. Both were "sure" on line 1, smooth ("no rule says it"). But our sheet left out the map's "One of the 17 rules". And 48 of the 64 fact lines carry a word like told, put in or follows, so the agreement isn't independent.

**Should move, by the author's own rules**
| Box | Old | New | Reason |
|---|---|---|---|
| 1 smooth, links, strings | told | grows | See below |
| 5 readings, strings, links | told | half | One piece told, one follows: half on smooth and ours. A picked version is half on strings 4, 11, 12, 13 |
| 6 smooth, ours | told | half | "Trimmed by hand"; readings' "one number set to fit" is half |
| 7 smooth, links | half, told | grows | Numbers don't count, as fixed (both half by the later rule) |
| 7 readings | half | told | The motion isn't shown. cells.tsv gives it line 13's reason, and that's told |
| 8 strings | grows | open | "No version has both". Readings' line 8 is open for that |

Line 1: by the letter no answer fits. Rule d names it, so not "grows". But the author notes that d follows "on every kind alike", so not "told". The author's precedent decides: rule g is on the list, follows, and counts as coming out (line 12). On smooth space Einstein's law alone gives d back.

Line 7: the later rule ("where the line itself asks for the number") isn't used evenly. Line 2 asks for 377 ohms, line 8 for 13.6 eV, and those boxes grow.

**Where, by the definitions (both readers agree):** 1 flashes, 9 readings, 12 ours from local to bulk; 4 links from bulk to edge; 3 flashes from bulk to whole. Two sit badly with the page: gravity "can't sit in a single part", and color's eight waves on ours are "told to the bulk only".

**Taste:** 1 rows (named on each link, new rows owed), 1 ours, 5 rows (neither reader says "grows": one told, one half), 7 rows, 9 links, 3 flashes (the space they're thrown into has the symmetry already), line 5 told everywhere instead of half.

**Counts (told, half, grows)**
- The 39: 25, 9, 5 becomes 18, 11, 10. Line 7 by the later rule: 18, 13, 8. Line 1 left told: 21, 11, 7 or 21, 13, 5.
- Smooth 9/3/1 to 7/3/3. Ours 6/4/2 to 5/5/2. Links 5/0/3 to 2/1/5. Strings 4/4/3 to 2/5/3, open 2 to 3. The rest: same totals.

**Sentences that change:** "25 are told outright, 9 are half, and in 5..."; "Two have to be told" (line 1 isn't told on every kind); "Bulk, fundamental is a promise" needs "on our voxels", once readings' gravity is bulk.
**Don't change:** four lines not in one part, six can grow, lines run, the razor (its rule 8 keeps d on every list).

**New wording:** "Two blind readers agree with the 64 judged boxes in 51 and 50, with each other in 56, and call half of them toss-ups. Our sheet carried many of the map's reasons, so that's a ceiling. By the author's own rules these move: 1 on smooth, links, strings to grows; 5 on readings, strings, links to half; 6 on smooth and ours to half; 7 on smooth and links to grows; 7 on readings to told; 8 on strings to open. The 39 are then 18 told, 11 half, 10 grow (21, 11, 7 if line 1 stays told). Say on the page that 'told' means: off the list, it doesn't come back. No line count and no razor count moves."

## X11: STANDS WITH CHANGES (small)
The source stands only in the box files, not on the page. It fits the box's first half: with unequal steps the speed "must be tuned", so by hand. "Sound" says too much: equal steps give one top speed when time is a fourth row in computers' sum. With real beats the plain neighbor rule blows up in three directions: sin²(w/2) reaches 3, the shortest wave grows 9.9 times a beat.
**New wording:** "Line 3 on rows cites 0708.2254 for one top speed out of one rule. The paper (quarks on computers' grids) backs only 'by hand': the speed must be tuned where steps in time and space differ. For the one rule write 'by the net's symmetry, with time as a fourth row, as computers run it'. Parts with real beats don't get it from the plain neighbor rule."

## Missed
- `count_lb.py` lets a box be open only where the old map is. So 7 on readings and 8 on strings couldn't be, and no fixed rule says that.
- If line 1 grows on links, "two lines come out by themselves" there becomes three (both readers mark it so).
- `local-bulk.tsv`: links_on copies smooth space, so its lines 1, 6, 7 move along.
