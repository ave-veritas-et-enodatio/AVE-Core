# LL1: last look at out/CHECK.md and out/PAGE-TEXTS.md

2026-12-28, 12:45 to 13:00 UTC, both files as of 12:45. Quotations, "now" texts and lengths were checked by program (`run3/LL1_work/chk.py`, `pts3.py`). I made four short runs with the author's program (point 2). No web. No person has checked this. Row D1 leans on the ring, which one skeptic threw. LL2 is throwing it again, and I didn't.

**In short.** The numbers and quotations are right. The main fault is that two headlines say of every setting what's shown for the wish alone, while D1, D2 and the page call the price on crooked walls open. And the "catch" about the flow doesn't hold at the author's own best settings: there the net stands and flows.

## What must change, ranked

**1. Two headlines clash with the rows under them (95 percent).** The author's third result covers both prices. "It isn't the winner" is shown for the wish alone and up to b = 0.2 (128 voxels, g = 1). D1 itself calls crooked walls "your best lead", and nothing has let go at b = 0.4.
- Old: **It lasts for a while, and it isn't the winner.**
  New: **By the wish alone it lasts a while, but loses.**
- Old: **The third holds for a while only.**
  New: **The third is shown for a while.**

**2. The flow (90 percent).** "The catch is the flow" is true at g = 1. At the author's settings with b = 0.4, where nothing lets go, the net does flow. My runs (his program, kc = 0, well 0.005):

| voxels, g, b, seed | first walls left after 100,000 / 200,000 / 300,000 rounds | mean way at the end |
|---|---|---|
| 432, 0.3, 0.4, 1 | 0.35 / - / - | 3.35, laid out |
| 432, 0.3, 0.4, 2 | 0.36 / 0.22 / 0.14 | 3.37, laid out |
| 432, 0.1, 0.4, 1 | 0.16 / 0.07 / 0.05 | 3.39, laid out |
| 1,024, 0.3, 0.4, 1 | 0.48 / - / - | 4.37, laid out |

Chance alone would leave 0.03 on 432 voxels. So for 300,000 rounds one setting does both, and that's the best news for soft spot 2. Also new in `mine/life2.txt`: 1,024 voxels at g = 0.1, b = 0.4 still stood after a million rounds. "Hardly anything moved" at b = 1 rests on 27,000 to 30,000 rounds, set beside 300,000 without saying so.
- Old: The catch is the flow: at b = 0.5, 74 of 100 first walls were left after 300,000 rounds, and at b = 1 hardly anything moved (432 voxels)
  New: At g = 1, b = 0.5 the catch is flow: 74 of 100 first walls were left after 300,000 rounds. At your b = 0.4 it's 5 and 14 (432 voxels)
- Old: *At g = 0.3, b = 0.4* nothing has let go yet: not your nets, and not one of 1,024 voxels in a million rounds.
  New: *At b = 0.4* nothing has let go: not your nets, nor our two of 1,024 voxels (g = 0.1, 0.3; a million rounds).
- Old: at your firmest setting a net of 1,024 voxels still stood after a million rounds (D2)
  New: at b = 0.4 two nets of 1,024 voxels stood a million rounds, and such nets flow (D2)

"Not one of 1,024 voxels" can also be read as "not a single voxel".

**3. A2 clashes with D3 and is hard to read (90 percent).** "No net of 128 voxels let go" is true of the author's eight nets (kc = 0). D3 says that at one of these settings, with kc = 1.9, two of four let go within 200,000 rounds. "At the firmest one of 1,024" trips the reader, and this table row has no "such threads".
- Old: At firm settings no net of 128 voxels let go in 600,000 rounds. At the weakest of these all six larger nets did, after 240,000 to 330,000. At the firmest one of 1,024 voxels still stood after a million. If crooked walls cost enough, the foam may win over such threads for good. Nobody has shown that
  New: At four firm settings all eight nets of 128 voxels held for 600,000 rounds. At the weakest all six larger nets let go, after 240,000 to 330,000. At two others a net of 1,024 voxels held for a million, with neighbors swapping. That any holds for good isn't shown

**4. "In short" loses the size, twice (90 percent).** "Far outweigh" is earned (e²³⁰ is a lower bound), but on 128 voxels only. The ring became the foam on 128 voxels. The three of 432 hadn't. "Larger nets let go sooner" clashes with D2, where 1,024 don't go sooner than 432. And "leave a thread for your foam" isn't clear.
- Old: with the wish alone, threads that branch meet the same wish and far outweigh the foam, none came back, and larger nets let go sooner (D1, D2)
  New: with the wish alone branching threads do as well, far outweigh the foam (128 voxels), none came back, and from 432 on nets go sooner (D1, D2)
- Old: the dice leave a long thin thread of the same price for your foam (D1)
  New: on 128 voxels a thin ring of the same price turns into your foam (D1)

**5. D2 leaves out what speaks against it (90 percent).** At g = 0.3, b = 0.2 two of the author's four nets of 128 let go after 38,500 and 102,600 rounds, sooner than all six larger ones, and two stood at 200,000 (F3). So at this setting size does no visible harm. The draft names only the larger nets.
- Old: after 243,000 to 334,000. At g = 0.3, b = 0.2 all six did (one is yours), after 118,000 to 287,000.
  New: at 243,000 to 334,000. At g = 0.3, b = 0.2 six did at 118,000 to 287,000, two small ones sooner.
- Old: From 128 to 430 voxels it gets shorter, and from there to 1,024 about the same (D2).
  New: From 128 to 430 voxels mostly shorter, from there to 1,024 about the same (D2).

**6. "About the same" stands beside numbers that don't look the same (85 percent).** 30,000 to 82,000, then 71,000 to 88,000 (g = 1). The middle values differ by a factor of 1.3 at g = 0.7 and 2 at g = 1. S1 found the reason (the fixed well is stiffer for a larger net) and offered a sentence. It was left out, and the author will ask.
- Old: Two other programs find the same: a fall up to some 250 to 430 voxels, then flat.
  New: Two others find it flat from 250 or 430 on. (A fixed well is stiffer for 1,024.)

**7. A5 and B6 clash with D5 and "Energy" (95 percent).** "Some 200,000 J at most" against 120,000 to 220,000. In A5 "deal with both" isn't clear (both what?).
- Old: A flat foam has six corners a voxel, and the leanest nets do with three. So by itself the noise would pull a foam apart, and up to 1.8 million J a voxel would come free. The threads that our dice ran into keep about six corners, and there some 200,000 J at most would come free. Whatever keeps the layout has to deal with both, and nobody has shown what does.
  New: A flat foam has six corners a voxel, the leanest nets have three. So by itself the noise would pull a foam apart, and up to 1.8 million J a voxel would come free. The threads of our dice keep about six corners and would free only 120,000 to 220,000 J. Whatever keeps the layout has to outweigh that, and nobody has shown what does.
- Old: would free some 200,000 J at most.
  New: would free 120,000 to 220,000 J.

**8. "Surely" reads the wrong way in five page texts (85 percent).** "No setting surely stops that" can mean "certainly none does". "Slow the fall" in A4 is the wording that S1 threw out elsewhere, and A4 names no fall before it. In order: A8, A9, B1, B4, C2, A4.
- Old: no setting that we tried on our voxels surely keeps them.
  New: on our voxels no setting is shown to keep them for good.
- Old: on our voxels nobody has found one that surely holds.
  New: on our voxels none is shown to hold for good.
- Old: and no setting that we tried surely stops that (framing 94).
  New: and no setting is shown to stop that for good (framing 94).
- Old: the numbers that we tried don't surely stop the fall, and
  New: the numbers that we tried hold it for a while, and
- Old: The numbers by hand that we tried don't surely do it (framing 94).
  New: The numbers by hand that we tried do it for a while (framing 94).
- Old: The numbers by hand that we tried slow the fall and don't stop it for sure.
  New: The numbers by hand that we tried are shown to do it only for a while.

**9. A3 and B3: "That holds for the whole history" points at the wrong thing (85 percent).** The sentence before it is about Einstein's law and the blocks. "By its room" says little to an engineer.
- Old: That holds for the whole history. One instant of it is frayed: by its room it has three directions, but whatever wanders about in it spreads as if there were only one and a half.
  New: What grows has three directions as a whole history. One instant of it is frayed: three by volume, but whatever wanders about in it spreads as if there were only one and a half.
- Old: That holds for the whole history. One instant of it is frayed, with three directions by its room and about one and a half for whatever wanders in it.
  New: What grows has three directions as a whole history. One instant of it is frayed: three by volume, about one and a half for whatever wanders in it.

**10. B2 is the longest text, and "none came back" (A1, B2) has nothing that "none" stands for (80 percent).**
- Old: Then it runs out into threads, later if the wish is firmer, and none came back. In threads each voxel can have some 14 neighbors, too
  New: Then it runs out into threads, where voxels can have some 14 neighbors, too. A firmer wish delays that. No net came back
- Old: If each voxel wants some 14 neighbors, the foam stays laid out in three directions, and its neighbors keep swapping. Then it runs out into threads, later if the wish is firmer, and none came back. In threads each voxel can have some 14 neighbors, too. If crooked walls cost something as well, it holds longer, and from some price on the foam may win over such threads. Nobody has shown that. At the weakest of four firm settings two nets of 128 voxels held for 600,000 rounds (one try at a swap for every corner in each), but all six of 432 and 1,024 let go after 240,000 to 330,000. At the firmest none has let go so far.
  New: If each voxel wants some 14 neighbors, the foam stays laid out in three directions, and its neighbors keep swapping. Then it runs out into threads, where voxels can have some 14 neighbors, too. A firmer wish delays that. No net came back. If crooked walls cost something as well, it holds longer. At the weakest of four firm settings two nets of 128 voxels held for 600,000 rounds (one try at a swap for every corner in each), but all six larger ones let go after 240,000 to 330,000. At the firmest none has let go so far. Nobody has shown that it holds for good.

**11. C3: "set up to 1.8 million J a voxel free" reads as "set up" (80 percent).**
- Old: would pull towards nets with fewer corners and set up to 1.8 million J a voxel free, and
  New: would pull towards nets with fewer corners and free up to 1.8 million J a voxel, and

**12. D1: "as you saw, too" isn't what he wrote (90 percent).** With the wish alone he never saw threads fold back. With both prices he reports one return in ten, and D4 takes it apart.
- Old: with the wish on, as you saw, too.
  New: with the wish on (your one: D4).

**13. A question half answered, and credit that's missing (80 percent).** Question 8 also asks if line 14 is fair. "Put in" against "open" isn't "a step". And "What stands" doesn't say that the count of three while the foam stands comes from four programs (the author's, A, B, C), as S2 pointed out. That was the author's surprise, and it held. The first one here is 5 characters longer, the second 10 shorter.
- Old: "Not free" is fair. "One or two more numbers" isn't shown (D1).
  New: "Not free" and line 14 are fair, "one or two more" isn't shown (D1).
- Old: Flashes, readings and links differ by a step (D8).
  New: Flashes, readings and links differ (D8).
- Old: That a net that starts laid out stays so for a while with the wish,
  New: That the wish keeps three directions for a while (four programs),

**14. Two small ones.** Readers A and B used none of the numbers they saw by accident and didn't work them out again. C, D and E did (90 percent). And the paper's footnote says that instants "are in no way physically distinguished", not that they can't be measured (75 percent, by way of S2).
- Old: said so, and worked them out again.
  New: said so, and used none unchecked.
- Old: For the authors an instant is nothing that could be measured, so
  New: For the authors nothing physical singles out an instant, so

## The skeptics' points, one by one
**S1.** Taken over rightly: 1 (but "In short" lost the size, my point 4), 3 (now six nets), 5, 7, 8, 9, 10, 12, 13. Point 2 went in with "as you saw, too" (my 12). Point 4 went in, but its catch holds at g = 1 only (my 2). Point 6: the headline went in, the reason was left out (my 6), and that does some harm. Point 11 was changed to "two programs besides yours", and that's right: reader C's two free runs on 432 voxels give 2.65 as well (`run/C/big.txt`), which S1 had missed. The thread of 60 voxels with exactly 14 neighbors each (run/C) was left out. No harm. The page texts went in as written.

**S2.** Taken over rightly: 1, 2, 3, 4, 6, 7, 8, and 9 but for one. Point 5, "one long wrapped thread still costs the same", was left out of "In short". Rightly so, since the rings of 128 went over to the foam. Left out from 9: reader B's tempering at g = 0.05 saw 4 and 5 changes of state, direction not said. Little harm, since "In short" speaks of the wish alone and those runs had both prices. "Four programs" for the count was left out (my 13).

## The four phrases you asked about
- "Far outweigh": earned on 128 voxels at g = 1, as a lower bound. Needs the size.
- "None came back": right for the wish alone (seven runs of the author's, reader A up to 30,000 rounds, reader B's grown start).
- "The dice leave a long thin thread ...": right on 128 voxels, eight of eight. Not finished on 432.
- "About the same": fair up to 1,024 if the reason stands beside it.

## Checked and found right
- All 18 "now" texts stand word for word on the page, once each. All quotations in CHECK.md stand in their sources. Only capitals at the start and bold marks differ. ("Directions by count" in D6 is from our own sheets, the author writes "by count".)
- Every lifetime in D2 against life1.txt, life2.txt and F3/F4 of the author. The counts "all six (one is yours)". 5 of 100 walls after 32,000 rounds.
- D1: 0.55 to 0.58, 0.76 to 0.96, 19 to 20, 7, 4.2 and 3, e²³⁰, e⁴⁵, three foams for 300,000 rounds, eight rings and five, 74 of 100.
- D2's universe, worked again: ln(voxels x rounds) = 531, 4 x 10²¹ swaps a second at g = 50 (once a day at the other end), none in the whole history at 210.
- D3 and D4 against run/G and run/A. D5 against run/C, noise_out.txt and S2's table (593,000, 3.56 million, 646,000, 1.75 to 1.79 million, 30,000, 100,000 / 150,000 / 300,000). D6 against run/D. D7 and D8 against run/F, run/E and cells-line14.tsv: five of eight marks, 60 percent.
- "What stands", "Energy" and "What we did not do" but for the points above. "Eight times as stiff" is right (0.04 against 0.005 on 128 voxels).
- A6, A7, B5 and C1 are plain and can go out as they are.

## Not checked
The papers themselves, the ring (LL2 has it), and the time 11:25Z (the copies in src/ were written between 11:19 and 11:22). My flow runs have one or two seeds each.
