# S3: noise, energy, engineering, the links, and the list as a whole

Checked: K5, K8, K9, "In short", "Energy", "What stands", "What we did not do", and page texts A1, A3, D1, D2, E3, E4, F1, F3, F4, F5, G1, H1, H2, I1, J3. Own sums: `S3_work/noise.py`. Quotes: `S3_work/quotes.py`. Eight web pages, all as extracts from a summarizer. Percent = how sure I am that the point is right.

## What must change, ranked

### 1. "Nobody pays" for the growth of dark energy goes against the author's own ledger (95 percent that they clash, 85 that it has to change)
The draft says it five times: K1 "nobody pays for that here either"; K5 "though each new cubic meter there brings 5.25 × 10⁻¹⁰ J and nobody pays"; Energy "*Who pays for the rest:* nobody, on any kind"; A3 and D1 "nobody paid" and "nobody paid for that".

`src/datasheet.txt`, line 652, on a cubic meter of empty space: "None. The pull pays, at each voxel's walls, with a drift or without one (tests 13 and 16)." Line 634, on a new voxel: "5 × 10⁻¹⁰³ J, the work of the vacuum's own pull at its walls". Line 910: "Dark energy's own pull pays that bill, at each voxel's walls, with no gap." (Test 16 is marked "Done, not checked". Test 17, which is checked, says the same: "The stretch pays only what gravity reads".) That's the textbook rule, too: a level that stays has an equal pull, and its work on the new room is just the new room's energy. The draft's own reader has it (P5: "balanced locally by negative pressure. There is no global account"), and P3 says only that "general relativity keeps no account".

So the author's split is right. The level that comes with growth has no gap on any kind. New *parts* have one, because their noise is some 10¹⁰⁸ times more than the pull pays. The third "clash" in K5 has to go. The page also does say "Nobody pays" for smooth space and for strings, so "get none" isn't quite true either.

- **K1**, for "So nearly all of today's dark energy came with the growth of space, and nobody pays for that here either. Matter set the level.": "So nearly all of today's dark energy came with the growth of space. By your datasheet its own pull does that work, on every kind. Matter set the level."
- **Energy** (whole paragraph): "The pages move none. *In:* on readings hot matter gives 5.25 × 10⁻¹⁰ J for each cubic meter of that time, once. *Stored:* as a level that stays. *Out:* nothing. *As space grows* the level's own pull pays, on every kind (your tests 13 and 16). *No payer:* the noise of new parts, on rows and ours."
- **A3**, last two sentences: "In one proposal matter sets dark energy's level, and pays once, early on. As space grew, the level's own pull did the rest, as on every kind."
- **D1**, for "Since then space has grown more than 10⁴⁵ times, the level came along, and nobody paid for that.": "Since then space has grown more than 10⁴⁵ times, and the level's own pull paid for that, as on every kind."

### 2. The sign of the noise isn't settled, and the draft's page text says that it's minus (90 percent)
K5: "By free waves there are 28 against 90 per cube, and the sum turns negative on every rule that we tried: 15 to 39 million J a cube, with a minus sign." F1: "All known particles together make it a bigger number with a minus sign (by hand)."

- 15 to 39 million fits `run/P5` for two rules only (−49 to −124, times 316,153 J = 15.6 to 39.2). P5 tried a third, the plain rule. Counted as P5 counts it, that gives −6.4 to −7.5 million. So "every rule that we tried" isn't what the report has.
- There's a rule in every textbook on this that turns the sign. Staggered electrons (Kogut and Susskind) don't throw the unwanted copies out, they use them as the particles. One field "describes two Dirac fermions" (arXiv 2501.10862, extract). Then each kind of particle costs only 0.30 ħc/a, and the sum is **plus 26.7, or plus 8.4 million J a cube** (96 waves: plus 8.3). I checked the half-filled sum and the count of two on an 8 × 8 × 8 grid.
- So the sign hangs on exactly the rule that the sheet asks about. The draft's end ("nobody knows the size or the sign") is right, but not for the reason it gives.
- What the draft leaves out: one constant per cube, set by hand, can swallow the whole sum. P5 says so ("or a loose constant, set by hand"), smooth space does just that with a sum without end, and the author has the rule "gravity doesn't read it". Then a new cube brings 5.25 × 10⁻¹⁰³ J, and the pull pays it.
- *The count:* I get 28 (light 2, color 16, W and Z 9, Higgs 1) and 90 (quarks 72, electron-like 12, neutrinos 6), or 96 with right halves for neutrinos. The datasheet's "24 kinds" are the 96.

**F1, new:** "Stored: 755,000 J of light's noise in each cube (by hand). Matter's waves take from it, and even the sign of what's left hangs on the rule one picks (by hand). As space grows each new cube brings its share, and nobody settles that bill."

### 3. "The same goes for the 3.7 million J of our voxels" tells the author what the datasheet already says (95 percent)
Line 675: "3.7 million J of light's own noise, less 4.9 to 6.5 million J for each kind of particle that flickers." Line 637: "If the flicker outweighs the noise, a new voxel gives energy off, and nobody named takes it". Lines 318, 635, 689 and 815 all say "light's own noise" or "light's noise". Only `cells.tsv` leaves "light's" out (line 1, ours: "their 3.7 million J of noise"). The tab doesn't name the number at all. Energy's last sentence, "we know light's share only", is wrong for ours as well: matter's share is worked out and marked "not checked".

In the "Also" note of the page texts, for the last sentence: "`cells.tsv`, line 1, ours: put "light's" before "noise"."

### 4. The clash on readings isn't one, and D2 makes a new one (80 percent)
K5: "the table gives readings "The noise" as an open bill, and their page says "Light's own noise isn't read there, by rule"." Ours has the same rule ("our rule says that gravity doesn't read it", line 637) and keeps the open bill. "Not read" and "nobody pays" go together. If D2 takes the noise off readings, readings get a better deal than ours for the same rule. And D2's new bill ("New space brings its level along") has no gap, by point 1.

**D2, new:** "The noise, though gravity doesn't read it. Matter set dark energy's level, in one version"

### 5. "What stands" and "In short" say more than the reports (90 percent)
- "Every number on your sheet" and "Every sum on your sheet came out again". `run/N` lists what it did not check: "6.4e-28 J, 4e-45 J, 3.7e-31 m, "18 and 17 of 21", 17 and 40 rules, and ours' 3.7 million J a voxel". And the draft itself corrects three numbers: "some four times", "three times its own error", "20 percent each". (I counted the marks again: 18 and 17 of 21, and 12, 9, 8, 7, 4, 3, 1 lines, are right.)
- "nothing within reach is left to engineer on any kind (K8)" and "That nothing within reach is left to engineer". P2 says: "this is "not found", not "nobody has"". The page is more careful than the draft: "We found nothing within reach". K4 asks the author for just this care.
- "Five sentences say more than their evidence." K6 weighs "matters", too, and isn't among them.
- "All 46 links lead where they should." S2 has one that "says something else". Better: none is dead or on the wrong subject.

**In short, new:** "**The two main results hold as "we found none".** We, too, found nobody who has turned one of the 26 numbers into a calculated one (K4), and nothing within reach that's left to engineer (K8). The sums that we redid came out again. **Six sentences say more than their evidence.** [K1 to K4 as they are.] The noise on rows is light's share only, and even the sign of the whole is open (K5). And that more goes in than comes out on strings doesn't follow (K6)."

**What stands, first sentences:** "The sums on your sheet, but for three statements (four times, three times, 20 percent each), and all totals of the tables. That we found nobody who has calculated one of the 26, and nothing within reach to engineer." Last sentence: "All 46 links open, and none is on the wrong subject."

### 6. K5 on strings contradicts itself (90 percent)
"say "at least" for 2 × 10⁴⁹ J/m³ ... The usual factor takes 2 to 3 powers off." If a factor takes powers off, "at least" is wrong. The source has "giving at least (1 TeV)⁴" because the level hangs on the scale at which partners split off, and it uses no such factor. The factor alone isn't fair either: 1/(16π²) to 1/(64π²) takes 2.2 to 2.8 powers off, but some 120 partner waves give 2.1 back. "With partners at your own 2.3 TeV it's 60 powers" clashes with K9, which says that 2.3 holds for one partner only. Both sentences should go. **E3:** drop "or so": "Partners of 1 TeV leave at least some 2 × 10⁴⁹ J/m³, some 59 powers of ten above what's measured."

*Links:* "in flat space" is wrong for the inside, which is bent the wrong way there. P4 says "flat edge", and that on a ball a remainder stays.

**K5, right column, new (shorter than now):**
"**2.38760 is right, four ways. But it's light's alone, as your soft spot 5 says and the page doesn't.** Matter's waves count minus, 90 of them per cube against 28 that count plus. The sum hangs on the rule for a grid's unwanted copies. Two rules that remove them give minus 15 to 39 million J a cube. One that uses the copies as particles gives plus 8 million. And a constant set by hand can swallow all of it, as on smooth space. So the bill is open, and no number belongs on it yet. (For our voxels your datasheet says so already.) *One place clashes:* strings have closed books, too, if each particle has a partner just as heavy, as your page says. So it isn't only links. *Links:* what cancels in the best-worked case is the average, on a flat edge, with partners. The jitter of any one patch stays (from memory). *Strings:* say "at least" for 2 × 10⁴⁹ J/m³, as the source does. It's the plain fourth power of 1 TeV, a size and no sum."

### 7. K9: one part is wrong, three are cut short, three can go
- **The water (85 percent).** "By the formula we get another one" is one reader's result from equation 8, which doesn't hold for water, as that reader says. From equation 2 the same reader gets 2 × 10⁻⁵² to 4 × 10⁻⁵⁰ α, with the paper's 9 × 10⁻⁵¹ α in the middle, and P3 writes "So this agrees". Drop the sentence.
- **Waves from cell to cell (75 percent).** The quotation lost its condition. What gets no strict proof is that some quantities are never zero *at generic points*. For the simple nets of the simplified version the waves are worked out (extract, my own look). The page's "shown only in a simplified version" is fair. Drop it, and drop **I1**.
- **The instrument (85 percent).** The article doesn't mention links, true. But the instrument's name is "Gravity from the Quantum Entanglement of Space-Time" (2404.07524, extract), and `README.md` of the map has that link already. Say: "2404.07524 from your README fits better." **H1** then needs only the new link and not new words.
- **"Is one side of the dispute" (90 percent).** `cells.tsv` has a second source, 2212.06086, but it argues for the same side. The other side is 1806.08362 (from memory). Name it, or drop the point.
- **Can go:** Einstein's law (1409.2509), because S2 says "For Rows the condition is met" and `cells.tsv` has it for ours. The extra number (1812.02110), because the page says "in one model". 1/137, a matter of rounding, and "a year" is missing in the draft.
- **Missing, and worth more than those:** (a) `cells.tsv` has 2.6 × 10⁻⁹ eV a second for the trap, that's 4.2 × 10⁻²⁸ J. The page has 6.4 × 10⁻²⁸. They differ by 3/2, for the third direction. (b) S2 didn't find "its smallest size picks a state of rest" in 1409.2568. `cells.tsv` names 2111.05556 for it, and that abstract doesn't mention it either.
- **The magnet:** the second step is 15 percent low, too. **F4, new and shorter:** "the electron's magnet on a computer's grid, to some 12 to 15 percent at each of the first three steps."

**K9, right column, new:** "46 links, none dead, none on the wrong subject. Worth a word on the page: *6.4 × 10⁻²⁸ J a second* isn't in 2208.06519, which looks for dark light and gives a rate of jumps. It's your own sum from it, so mark it "by hand". (`cells.tsv` has 2.6 × 10⁻⁹ eV, two thirds of that.) *The magnet on a grid (2103.10106)* is 14, 15 and 12 percent off at its first three steps. *Bent space as flaws (gr-qc/0307033):* the crystal there has lost its rows, "undergone a quantum phase transition to a nematic phase". *Up to 2.3 TeV* goes for the partner of color's waves. The top quark's is excluded to 1.3, the electron's to 0.7. *State of rest (1409.2568):* we didn't find it in the 84 percent we got. *Noise in space:* 2404.07524 from your README fits better. *The 20 percent of 2612.12480* are for the nine weights only. *In `result.md`:* "misses by some 20 percent each" isn't right, the electron is 46 percent off. And the water is "from the number they print"."

### 8. K8 holds, with four repairs (85 percent)
- "it's the soundest line on the page": N said the soundest of the five points of "In short".
- "What a flaw costs nobody has worked out": we found nobody. P2 has a rough sum of its own, about 1.6 million J for the smallest loop.
- "next to a proton in the biggest collider it's 300 billion times" follows on "2 million J". For those it's 1.8 trillion. 300 billion goes with 316,000 J.
- "there's one thing in print": P2 lists three for smooth space, among them a wormhole held open (Morris, Thorne and Yurtsever, 1988).
- F3 mends the table for rows and leaves the same slip in the row for ours, "Swaps and new voxels, from 316,000 J a quantum". By the datasheet (line 643 and on) a swap has its own bill: light's hump of 1.9 million J, and nothing for the electron's signs.
- Question 2, "Two more searches found nobody": P2 did four for flashes and three for readings.
- P2's main caveat is missing: 316,000 J is the yardstick for hitting one part, not for slow, wide ways.

**K8, right column, new:** "**It holds as "we found nothing", and it's the soundest of your five points.** 316,000 J is what it takes to reach one part, so the table should say so, for rows and for ours. We found nobody who has worked out what a flaw costs. Slow, wide ways (shear, sliding fields) need another sum, not done here. And nobody can aim a cosmic ray: 316,000 J is 300 billion protons in the biggest collider. *Smooth space, "Nothing":* in print are a universe grown in the lab (Farhi and others, 1990) and a wormhole held open. Both need what known physics doesn't offer (from memory). *Readings:* black holes that turn into white holes, and matter that feeds the grain, by themselves."
**F3, new:** "Flaws in the rows. Reaching one part takes 316,000 J a quantum", and for ours "Swaps and new voxels. Reaching one part takes 316,000 J a quantum".

### 9. "What we did not do" (95 percent)
- "The fetch limit ran out for three readers." It was six: N, P1, P1b, P2, P3 and P5 all report refusals.
- Add what nobody looked at: the 3.7 × 10⁻³¹ m (your test 11, "not checked", and only for cubes that stand still, which the page leaves out though `cells.tsv` has it); helium-3's 2 and 6 lines; the 17 rules; the 36 numbers of ours one by one; and that an electron has nothing to sit on at a flash.
- "Seen before": the sheet for strings and links quoted two claims of the page, "the books are exact" and that the noise cancels. Say it.

**New:** "The fetch limit ran out for six readers, so most of what the reader on marks says is from memory." and "Nobody looked at the 3.7 × 10⁻³¹ m (your test 11, for cubes that stand still), helium-3's lines or the 17 rules."

## Smaller points
- **K1's quotation** "the right size, as an order of magnitude" isn't on the page. The page has "The right size, but as an order of magnitude and with one number by hand". Every other quotation from the page, `result.md` and the reports that I tested is word for word. All "Now" texts are, too.
- **A1 against K4:** "Six claims came near" against "At least three more". Make it "At least six claims came near."
- **J3:** "A second Claude has checked them, but no person has." It should go in only after the fixes.
- **E4, shorter:** "None has been seen, up to some 2.3 TeV for the partner of color's waves and 0.7 for the electron's, in the simplest cases."
- **"Your seven questions"** aren't in the folder (`result.md` has eight soft spots), so I couldn't compare them.

## What I tried to break and couldn't
- 2.38760: from a way that nobody used, the return chances of a walk on a cubic net, as exact fractions: 2.38760224, or 754,847 J.
- 28 against 90, or 96. The 316,153 J. 15 to 39 million for the two rules named.
- 2 million J for a whole wave, 300 billion for 316,000 J, 59 powers for 1 TeV, 60 for 2.3 TeV.
- 6.4 × 10⁻²⁸ J: 148 GHz times the rate of jumps, times 3/2, gives 6.37 × 10⁻²⁸.
- 46 different links, 37 papers on the list, 16 of them abstracts only.
- That strings have closed books with partners just as heavy. The page says it, and `result.md` under E3, too, so "only links" does clash.
- F5, G1 and H2 are right and can go out.

## Not done
No paper whole. The staggered sum is for free waves without weight, like P5's. I didn't check that the known particles with their left halves can be put on such a net. The sign only shows that the rule decides. Nothing on K2, K3, K6 and K7 beyond how they fit together.
