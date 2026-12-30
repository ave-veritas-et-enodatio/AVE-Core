# LL2: last look at the page texts

December 28, 2026. No web fetch. Read: `out/PAGE-TEXTS.md`, `out/CHECK.md`, `src/live/map.txt`, the parts of `first.txt` and `framings4.txt` that touch step 7, S1, S2, S3, the author's `result.md` and `cells-liquid.tsv`. Work in `LL2_work/`: `put.py` puts every "new" into the page (`new_map.txt`, `new_first.txt`, `new_framings4.txt`), `final.py` does the same with the wordings below (`mine_map.txt`, `mine_texts.txt`) and counts words. Percent is how sure I am.

Every "now" stands on the page, compared by program. The 19 "yes" texts replace 621 words by 1,056. With the wordings below the same 19 come to 1,006. If A3, B2 and H3 become "yes" as well, it's 1,174 against 1,095.

## Must change

**1. The list forgets two places on the first tab that say the same wrong thing. [98]**
`first.txt`, "Where we are", the paragraph on the newest step. J2 only mends the news further down, so the tab would contradict itself.
- Now: "The newest step is worked and waits for its check. A real liquid, helium-3 near absolute zero, gets part of the way by itself. Some of its waves run like an electron's halves, and they can't tell that there are atoms."
- New: "The newest step is worked and checked. A real liquid gets a small part of the way by itself. In superfluid helium-3 some waves are like an electron's left half, and on paper slow ones can hardly tell that there are atoms."

Same tab, "What's next".
- Now: "Six of its steps are worked on paper and checked. The seventh, helium-3, waits for its check, and what comes after that is open."
- New: "Seven of its steps are worked on paper and checked. What comes next is open."

Under "Threads" the words "the helium-3 step and" go out of "On its list now are". The last paragraph of PAGE-TEXTS names only the news on that tab, so add these three. "Under the big table" can go from that paragraph, because A2 already replaces it.

**2. The energy paragraph: one place forgotten, one order wrong, one condition lost. [92]**
- *Forgotten.* Step 7, end of Energy: "A liquid that grows needs new atoms. That's the same open bill as ours." CHECK.md says the opposite: a liquid takes loose atoms from outside, and for space nobody has named such a store. New: "A liquid that grows takes loose atoms from outside. For space nobody has named such a store."
- *Order.* E2 ends on the waves' noise. Then E3 says "outweigh their noise in the same way", and "the same way" now points at the wrong noise. "Inside that total" has no total before it, either. Move the last sentence of E2 behind E3. New end of E2: "... and that much left as heat when the liquid formed." New E3: "What holds our voxels together would have to outweigh their noise in the same way, and nothing that we know does. The noise of the liquid's own waves is only a few tenths of a joule, and those sums already hold it (by hand)." In J1 drop "The noise of the liquid's waves is already inside that total."
- *Condition.* E1 stands right behind "Nobody has found what pays for it" and reads like the solution. CHECK.md says that it doesn't show who pays for a vacuum's noise, and E4 says so, E1 doesn't. "It" also makes the vacuum's noise and the liquid's the same thing.
  - E1 new: "In a liquid such noise is already inside the total energy. Whether a vacuum could do that is open."
  - E4 new: "In liquid helium-3 such noise is already inside the total energy (step 7). Whether a vacuum could do the same is open."

**3. Three "if you like" texts are needed, or the page contradicts the "yes" texts. [93]**
- *A3.* Without it the first pass still says "The best flowing parts in print are liquid helium-3, and that runs 2 lines and 6 in part". A2 and A7 say that helium-3 itself doesn't.
- *B2.* Without it the table still says "Manchester measured that" of a count that isn't kept. A6 says that only a push was measured.
- *H3.* Without it the page says "slow waves can't tell" two paragraphs below A6's "hardly".

**4. A3 breaks the paragraph it's put into. [95]**
After A3 the page goes on: "Count what's done by hand as well, and it's 10 against 11. What rows lack is gravity." That's rows against our voxels. Behind "helium-3 is real" it reads as helium-3 against ours. Take the old sentence out, and put the new one at the END of the paragraph, behind "What rows lack is gravity." The rest of A3 repeats A2 and isn't needed.
- New: "For flowing parts the best in print is a liquid like helium-3, and that runs 2 lines and 6 in part (step 7)."

**5. Eight new texts lose nine links, and one new row has none. [97]**
The "now" column was printed without its links, and nothing says that they stay. Whoever pastes the new text drops them. Put this in the head of PAGE-TEXTS: "Links stay: behind "one hand only" (B1), "Manchester measured" and "to half a percent" (B2), "Maxwell's" (C), "some 560,000 J" (E2), "the hardest cosmic rays" (G), "55 m/s" (H1), "pushes on nothing" (H2) and "the law for" (H4)." Row I needs one behind "2024": https://arxiv.org/abs/2310.10078

**6. A6: words that nobody has introduced, and a magnet that's too strong. [88]**
- "The drop is phase B": A6 stands BEFORE the table, and the drop first appears in it. "Every wave of this sort": which sort?
- "A strong magnet": CHECK.md has some 0.34 T, from memory. That is what a good permanent magnet has at its surface, and an electrical engineer will think of much more.
- "The range ... takes a few millionths of a degree" can be read as the width of a range.
- The sentence on Manchester stands again in B2, three rows down, and "a charge whose count isn't kept" comes before the row that explains it. With B2 in, it can go.
- New (117 words, was 125): "It can't be our vacuum as it is. But it's a real example of parts whose waves behave a little like the physics we know, and nobody put that in. Most of it is known on paper only. Slow waves could hardly tell that there are atoms, but only within a few millionths of a degree of absolute zero, and as far as we know no lab has been that cold. The table joins two forms of the liquid. The row on empty space is phase B, where all waves like an electron's halves have a weight. The other rows are phase A, and close to absolute zero that takes a magnet, some 0.34 T (from memory)."

**7. B3 can't be followed. [87]**
- The page says "There a wave's other hand is its own antiparticle". Then B3 says that a rough pull "ties a wave to its antiparticle", as if that were something else. What it does is in S1: it mixes the two and gives the wave a weight. (S1 and one reader have that, CHECK.md has only the tie.)
- "But its wave isn't quite light: lengthwise turns cost energy" sounds as if that came from swinging on its own. CHECK.md says "smooth or not". C already says that the law is only partly Maxwell's, so it isn't needed.
- "The force's own wave": which force?
- New (87 words, was 90): "That works because the liquid's waves keep no count of atoms, and only for a smooth pull. A rough one mixes a wave with its antiparticle and gives it a weight. If the axis swings on its own, no twin has to come back (by hand). On a net that keeps its charge place by place the twin does come back, or the weak force's own waves get far too heavy. Our own work on paper found that for voxels on December 25, so their conflict stays."

**8. D1, D2 and G: the first sentence answers a question that nobody asked any more, and two words have another meaning on this page. [87]**
- With the old text gone, nothing says why a liquid should show in dark energy at all. "The level" has no owner.
- "A frozen rest": on this page "rest" is the state of rest. It will be read that way.
- G's "its waves would have to stay light-like" follows on "If light came about ...". So it says that light's waves have to be like light.
- D2's sentence in parentheses stands again in D1 and isn't needed in a list of signs.
- D1 new (96 words, was 97): "Not in dark energy, as far as we've read. If such a liquid were still settling, dark energy's level might sink, but nobody knows how. In print there's only [a kin of it](https://arxiv.org/pdf/0806.2805). Its level rings so fast that the push averages out, so it would count as dark matter. What could act as dark energy is [a frozen leftover](https://arxiv.org/pdf/1102.3152), steady like our voxels' level. Versions that do sink don't fit what's measured (by hand). So a steady level doesn't strike a liquid out, and a drift doesn't speak for it. Its parts would stay hidden."
- D2 new: "A dark energy whose level sinks: perhaps strings."
- G new (37 words, was 37): "the vacuum's waves would have to run like light down to a billionth of the Planck length, or [the hardest cosmic rays](https://arxiv.org/pdf/0801.0724) would have shown it (an estimate). Made like helium, its parts would be finer still."

**9. A5, J1 and J2: "one hand" isn't explained there. [85]**
"In short" stands at the top of the tab, and "hand" is first explained in step 7. The old text had "an electron's halves" to hold on to. The whole tab calls them left and right halves. "What plays their charge isn't kept" is hard to read, and it lost the word "count".
- A5 new (58 words, was 56): "A real liquid gets a small part of the way by itself. In one form of superfluid helium-3 waves run like an electron's left half alone, and on paper slow ones can hardly tell that there are atoms. But the count of their charge isn't kept, and gravity's law, the weak force and color aren't there (step 7)."
- J2, first two sentences: "In one form of superfluid helium-3 waves run like an electron's left half alone, and on paper slow ones can hardly tell that there are atoms. But the count of their charge isn't kept, and Einstein's gravity, the weak force and color aren't there."
- J1, first two sentences: "In one form of it some waves are like an electron's left half alone, with no twin left over, as long as what pulls on them is smooth. But the count of their charge isn't kept."

**10. A7 clashes with the row on one top speed, and "at least" got lost. [86]**
The row says "Nobody made of these waves could notice, because they all share it". Below it A7 says that helium-3 conflicts on one top speed. CHECK.md has the reason, "because of sound", and "at least four lines". Both are missing.
- New: ""In part" means that a piece is there. A vacuum just like helium-3 would still conflict at least on light, top speed (because of sound), whole charge and gravity."

**11. A1 and A2 can be shorter, and F makes the next sentence wrong. [85]**
- A1: the paragraph under the table says that all columns but ours judge the best in print. "Best in print" on one column says that the others don't. It's also seven words over a narrow column. New: "A liquid like helium-3"
- A2 repeats "judged by the best in print" from the sentence before it, and the list of conflicts from A7. New (66 words, was 84): "The last column is a liquid like superfluid helium-3, of the same kind as our voxels. Nobody has joined the versions behind its boxes. Where its waves have one hand alone, the count of the charge isn't kept, so lines 4 and 11 don't go together there. A vacuum just like helium-3 itself would conflict at least on lines 2, 3, 4 and 9 (step 7)."
- Right after it stands "Four marks changed with the check: lines 3 and 13 for links, line 4 for readings and line 13 for strings." With F it's five. New: "Five marks changed with the checks: lines 3 and 13 for links, line 4 for readings, line 13 for strings and line 8 for the liquid."

**12. B1, B2 and B4: words. [80]**
- B2 and A6 have "the liquid's whirls". One row higher the page says "Its atoms whirl round each other in pairs". The reader will take the two for the same thing. "The formula for it" points at the missing hand. New: "Manchester measured a push on the liquid's eddies that fits the formula for that loss to half a percent, at 29 bar and not far below the temperature where the liquid turns superfluid"
- B1 new (41 words, was 40): "In part. Phase A has waves without weight that have one hand only, like an electron's left half. No twin is left over, a gain for the weak force. But an electron has a right half, too, with the same charge"
- B4 sends the reader to count strikes. The strike on parts with a state of their own is got round by all seven kinds, and the table says so. New (24 words, was 33): "That gets it around one of the six strikes further down, the one on left halves, but only for a charge that isn't kept."

## Small
- "Not checked yet" has no replacement text. For the tab's opening: "Another Claude has checked all of it but one sum (21:55 and 23:17, and steps 6 and 7 at 1:14 and [time] on December 28), and no person has." The one in the paragraph on the falling shell (step 6) belongs to that one sum and stays.
- The new texts have straight apostrophes and quotation marks, the page has curly ones.
- C: 140 to 280 is right for the part with the logarithm. CHECK.md's fuller sum is 180 to 470. "A few hundred times too strong (by hand)" would hold for both. If you like.
- I: "The pattern lies in the space of spins and not in space" is hard. "What stretches is the pattern of the spins, and not space" says the same. If you like.

## Checked and found right
- All "now" texts, word for word. No em dash, no arrow, no "leak" in any new text.
- A4, B5, F, H1, H2, H4: they fit where they stand and agree with CHECK.md.
- "2 lines and 6 in part", "both put in", 5 open after F: counted again in `cells-liquid.tsv`. "10 against 11" and "7 against 4" are still right for rows and voxels.
- 2.05 and 1.02 against 1/137 give 280 and 140 times, 3.44 and 1.29 give 471 and 177.
- D1 against CHECK.md: three versions sink and none fits, the first one rings and averages out, 1102.3152 is steady. D1 and D2 agree with step 5's own table, which never names a liquid.
- B1 and B5 agree with "Can hardware made of parts hold left halves alone?" and with line 11 "open".
- H2 agrees with line 6 in the first pass and with framing 91.
- Searched: helium, liquid, "pays for", "who pays", "can't tell", "comes out", "by itself", Maxwell, drift, "two of the six", settle, "not checked yet", on "Hardware map", "All framings" and the first tab. Beyond points 1, 2 and 11 nothing was forgotten.

## Weak spots
- I read the page as text, without its layout, and only the tabs that are in `src/live/`.
- Whether a sentence is plain enough is my judgment. No engineer read it.
