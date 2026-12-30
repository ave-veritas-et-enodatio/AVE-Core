# Sheet N: the numbers, and whether the two files agree

## Answers in brief

1. **The arithmetic is right.** I got every number on the sheet again with my own program, most of them by a second way. No digit has to change, but three sentences around the numbers do (points 2 to 4).
2. **The near-hit on dark energy (readings) is weaker than both files say.** The "one number by hand, near 1/4" holds only if the weights switch on at 100 GeV. The page itself gives 159.5 GeV (as 1.9e15 degrees). There the paper's own formula asks for about 1/160, not 1/4. The note says "some four times smaller"; it's some 46 times, because the factor ε grows, too. The page says nothing about it.
3. **"2e-51 J a second ... by hand from their formula" isn't from their formula.** It's the paper's printed number for water, times 1/4, times c². It's per cubic meter, and that is right. I can't get the paper's number out of its formula at any temperature that water has.
4. **"Fewer than 100" digits holds only for digits that are certain (79).** Written out as tables print them, the numbers have about 108 to 133. Next to 272,000 that changes nothing. But "more goes in than comes out" doesn't follow from it.
5. **"6,200 times" rests on a ray that neither file names:** 51 J, 3.2e20 eV, Utah 1991. That ray's own error makes it 4,800 to 8,600, so "some 6,000" is what it carries.
6. **Four spots on the page contradict each other:** the 174 GeV counts against rows but not against strings on line 11; light's noise is an open bill for readings in the table and "isn't read" on their page; smooth has 26 numbers and "very likely" one more; "only links" have closed books, while strings with partners have them, too.
7. **What a reader of the page alone misses:** the noise of rows is light's alone (electrons bring the other sign), 16 of the 37 papers were read as abstracts only, two expectations were missed, and strings and links have no version like our universe.
8. **The scores add up, except "can't be counted".** By the yardstick used on flashes and strings, links would get at least 28. "About 30" for ours follows from the entries, if it says "at least 30" and "as short as rows". The page's "as short as theirs" is looser than that.

## What this rests on

- Own computation: python with mpmath, no code of the writer's. I skipped section 8 of `sums.py`, as told, and opened no file outside the folder except the setting.
- Paper opened: arXiv 1711.05183 (ar5iv, through a summarizer, the first 100,000 of 105,191 characters).
- **The page-fetch budget, shared by all agents, ran out.** My first two calls were refused (1711.05183 and 0708.4231). The refusal said one call comes back every 36 seconds and not to retry in a loop. Some minutes later I tried 1711.05183 once more, and that worked, twice. Then 1907.12521 was refused, and I stopped. What I say about them is from memory and marked so.
- Three web searches gave titles only.

## 1 and 2. Each number, and the sentence around it

| Number | Mine | Second way | Verdict on the number | The sentence around it |
|---|---|---|---|---|
| 316,000 J | 316,153 J | 197.327 MeV fm gives the same | right | It's h-bar c / a, a scale. A wave one part long has 2π times as much (1.99 million J, 39,000 rays). `sums.py` prints both, the files give only the smaller one. Say "at least" or "some" |
| 6,200 times the hardest ray | 6,199 with 51 J; 6,166 with 3.2e20 eV | with that ray's error (2.3 to 4.1e20 eV): 8,600 to 4,800. With the 2021 ray of 2.44e20 eV: 8,100 | right for 51 J | The ray and its energy stand only in `sums.py`. Two digits are too many. (Ray energies from memory) |
| 85,000 J, 1,700 times | 85,447 J; 1,675 (1,667) | same | right | On the page this is the floor (cubes have to be finer than 3.7e-31 m), and 316,000 is the example. "In short" gives only the example |
| 2.388 h-bar c / a, 755,000 J | 2.387602; 754,847 J | one integral over Bessel functions, no grid and no dice | right | Light alone. The note says "light's noise", and in soft spot 5 that electrons bring the other sign. The page lacks the second half (see 3) |
| 2e49 J/m3, 59 powers | 2.085e49; 58.6 | - | right for 1 TeV | Two things missing. (a) It's an order of magnitude, (1 TeV)^4 with nothing in front; the usual factor 1/(16π²) or 1/(64π²) takes off 2 to 3 powers. (b) Both files say just before that nothing was seen up to 2.3 TeV. That gives 5.8e50 and 60 powers. The note's "1 TeV or more leave 2e49" should be "at least 2e49" |
| 1.8 trillion degrees | 1.816e12 +- 0.017e12 | - | right | fine |
| 1.9e15 degrees | 1.851e15 +- 0.017e15 | - | right (rounded up) | fine |
| 4.7e47 J/m3 | 4.74e47 | count of 28 + 7/8 x 90 kinds of wave with the law for hot light: 4.74e47 | right | With all known particles taken as weightless. Near the melting point it's a few percent less (4.4 to 4.5e47 for a count of 100 to 102). Only in the note |
| 1.3 mPa | 1.300 mPa | - | right | For perfect mirrors at zero temperature. Gold plates pull some 12 percent less (rough formula, 1.15 mPa). One word, "perfect", mends it |
| 2.9 times its own error | 2.93 | - | right | The page says "three times" and drops "129.6 +- 1.5", so its reader can't check it. From memory: 129.6 belongs to a top quark of 173.3 GeV, and the value moves by some 2 GeV for each GeV of the top. With 172.6 it would be about 128. Still too high, but the "2.9" hangs on which top value one takes. Worth opening 1907.12521 for |
| 0.06 to 0.65 | 0.065 to 0.65 | I derived the paper's equation 13 from its equation 10: same factor, 19.92 | right for ε between 1e-3 and 1e-4 | Wider than needed. See 2a |
| 2e-51 J a second | 2.25e-51, per cubic meter | - | right as a conversion | Not "from their formula". See 2b |
| "fewer than 100 digits" | 78.8 | own list of 25 values and errors (from memory), third neutrino weight unknown | right for certain digits | See 2c |
| digits of 10^272,000 | 272,001 written out; 272,000 to name one of them | - | right | The note's "up to 272,000" is exact. The page's "the number has some 272,000 digits" is fine |
| 5.25e-10 J/m3 | 5.253e-10 (67.4 and 0.685) | other fits of the oldest light: 5.25 to 5.47e-10; with 73 and 0.70: 6.3e-10 | right | Three digits are one too many. "Some 5.3e-10" carries it |

Also checked and right: 36 percent (1 - 2/π); 126 +- 2.2 against 125.2 (0.4 errors); 11 + 8 = 19, and 1 + 1 + 1 + 3 + 1 + 19 = 26 over the lines of the smooth table; the marks in all six tables of the page give the counts it states (12, 9, 8, 7, 3, 1; ten open for flashes); 04:00 UTC is 20:00 Pacific.

**One wrong word.** The note says the model of December 2026 "misses by some 20 percent **each** (its electron has 0.744 MeV in place of 0.511)". That electron is off by 46 percent. The page has "by some 20 percent. Its electron is 1.5 times too heavy", which is better; "1.5 times as heavy as the real one" would be clear.

### 2a. The payer on readings
The paper's equation 13 is Λ = 16 α sqrt(5π³/g) m_t⁴ T³ ε / (m_p⁵ h-bar²). Its factor ε isn't free. Equation 14 fixes it, from the point where the weights switch on down to where the top quark gets slow (2 m_t = T). Opened; the summarizer gave the equations, and for ε this quote: it "is a dimensionless correction factor that takes into account the temperature dependence of the quark mass". I worked it out (top quark alone):

| Weights switch on at | ε | α needed |
|---|---|---|
| 100 GeV (the paper) | 2.3e-4 | 0.29 (the paper, with the weak force's carriers in: about 1/4) |
| 130 GeV | 9.1e-4 | 0.033 |
| 159.5 GeV (the note's value; 1.9e15 degrees on the page) | 2.5e-3 | 0.0063, some 46 times smaller |

- So "0.06 to 0.65" can be one number, about 0.3 for the top quark alone. It agrees with the paper's 1/4.
- **Soft spot 4 of the note is wrong in size.** "Some four times smaller" is T³ alone. `sums.py` says "and equal eps", and the note dropped that condition.
- With α = 1 and 159.5 GeV the formula gives some 160 times the measured level. "The right size, as an order of magnitude" then no longer holds without a small number put in by hand. The page needs one sentence: "with the weights switching on at 100 GeV; by today's 159.5 GeV the number by hand would have to be about 1/160".

### 2b. The water
- The paper prints a loss of about α (ρ/ρ_water)² 1e-70 g/(cm³ s), for today, "neglecting the cosmic expansion". With α = 1/4 and c² that is 2.25e-51 J a second in a cubic meter. The unit is right.
- The paper says it comes from its equation 8. The square of the density does follow. The size doesn't follow for me: equation 8 carries the temperature, and for 300 K I get 1.1e-58 x α, some 80 million times less than the 9e-51 x α that the paper prints. To get theirs I need 2.5e10 degrees. Equation 8 also holds only for particles much hotter than their weight, which water isn't.
- By the paper's equation 2, one particle at a time, I get 2e-52 x α for our speed of 370 km/s and 4e-50 x α for a quarter of light's speed inside a nucleus. The answer hangs on which speed and which spins count, and the part of the paper that I got names neither.
- All of them are next to nothing, so the point stands. Write "from the number they print" in place of "by hand from their formula". Only the note has this sentence.

### 2c. The digits
- 79 is the sum of -log10(relative error). Counting figures down to the first doubtful one gives 108, with the usual second doubtful one 133. "Fewer than 100 **certain** digits" is right.
- "So up to now more would go in than comes out" (page) goes further than the sum. 272,000 digits name any one member of the whole list. To name the first member that fits 26 numbers with 79 digits takes only about as many digits as those numbers have, if the members are spread evenly (some 200 if hitting dark energy's level counts as well). What holds: nothing is gained as long as nobody knows what holds the settings.

## 3. note (result.md) against page (tab.md)

### In the note, not on the page, and it matters
1. **Rows' noise is light's alone, and electrons bring the other sign** (soft spot 5). The page says "The noise, and new rows as space grows" as if it were the whole bill. Counting all known particles the same naive way, the sum per cube changes its sign: some -23 million J in place of +755,000.
2. **"The kinds that promise to calculate the numbers (strings, links) are also the ones without a version like our universe."** The page says so for links. For strings one has to put it together from lines 6, 7, 8 and 11. "Runs 9 of 13" sounds like one version that runs nine.
3. **The two expectations that were missed** (E3, E4) and that the expectations were fixed before the reading.
4. **The melting at 100 GeV against 159.5** (2a).
5. **How the papers were read.** 16 of the 37 were read as abstracts only. The page links 13 of those 16 and says only "the long ones only in part".
6. **Counted out: to characterize and owed.** The page gives only the sum, though it names both questions.
7. "A new force carrier by hand would close the gap" (Higgs), and "129.6 +- 1.5".

### In the note, not on the page, and it doesn't matter much
The 4.7e47 J; the 2e-51 J; the older example with less than 1 percent (1604.04183); 4e-45 J for each electron in matter; "what they give when they close is what it takes to open them"; some 10 percent more scattering; "the count would drop to 1" for strings; "0.06 to 0.65"; the 40 rules of ours.

### On the page, not in the note
The six tables line by line; the two tables side by side; the quadrillion versions; helium-3 (2, and 6 by hand); the rule for a win written out. 13 of the page's 43 papers aren't on the note's list of opened pages (0907.1203, 1409.2509, 1409.2568, 2011.10658, 2208.06519, 2301.03433, 2307.13743, 2405.14059, 2612.10143, 2612.33953, gr-qc/0205108, gr-qc/0604040, gr-qc/0605006). They may come from the earlier map, but neither file says so.

### Contradictions
| Where | What | Weight |
|---|---|---|
| Page, line 11 | Strings: "put in", though "the 174 GeV hasn't been shown". Rows: "open", because the recipe is "without the 174 GeV". One yardstick would give strings 8 lines, or rows 8. The order of the kinds hangs on it (9, 8, 7) | matters |
| Page, readings | Table: the open bill is "The noise". Their page: "Light's own noise isn't read there, by rule" | matters |
| Page, smooth | 26 numbers in the table and "In short", then "It would very likely take one number more". The note says it in its count table | matters |
| Page and note, energy books | "**Only** links first has closed energy books, and only in a universe unlike ours." Strings: "The noise cancels only if each particle has a partner just as heavy." So strings have closed books, too, in a universe unlike ours. The note's E3 says so | matters |
| Page and note, settings | "Strings are the **only** kind on which the 26 numbers themselves are settings." The page's own section on known physics lets the 174 GeV fade out on every kind, and the weights go with it. Right would be "the only kind on which **all** 26 are settings" | matters |
| Page, rows | Table: "Flaws in the rows, from 316,000 J a quantum". Text: that's what it takes to **reach** one part. Nobody worked out what a flaw costs | small |
| Page, strings | Line 2 is "put in" because light is one of a string's notes. Line 9 "comes out" because gravity's wave is among its notes. Same reason, two marks. If 1/137 makes the difference, it should say so | small |
| Both, growing space | Rows and ours get a bill for each new cube as space grows. Smooth and strings have "nothing goes in or out", though each new cubic meter comes with its 5.25e-10 J, too. The bill is booked on some kinds and not on others | small |
| Both, flashes | The table and the note's Energy section list the noise. The flashes' own page speaks of the jolts only | small |
| Note against page | "some 30 pages" against "some 35 pages". The list has 37 papers and one PDG page | small |

## 4. The five points of "In short" against the body

1. **No number calculated, three claims came near.** More than the body has. "No kind has" should be "we found none, in some 38 pages". And "three" isn't all of them: 1709.07252 ("Upper bound on the Abelian gauge coupling from asymptotic safety") is on the list of opened pages and bears on 1/137, and neither file mentions it. A search also turned up 1707.01107 ("Top mass from asymptotic safety"), a claim on another of the 26 (titles only). From memory: joining the three forces with partner particles gives one of the strengths from the other two, to a few percent.
2. **Nobody beats 26.** True, but mostly by construction: every score is the 26 plus something. Links aren't covered, and smooth itself very likely needs 27.
3. **Only links have closed books.** More than the body (see the contradictions).
4. **Nothing within reach.** Fits the body. It even says too little: the hardest ray can't be aimed. Against what people can aim, one proton at 6.8 TeV, it's some 3e11 times and not 6,200.
5. **Strings are the only kind with settings.** More than the body: "only" (see above), and a dial that one could turn isn't shown. The body says that nobody knows what holds them. The page's "But nobody knows what holds them" helps; the note's point 5 leaves it out.

**Most overdrawn: 3 and 5, then 1.** 4 is the soundest.

## 5. The scores

| Kind | From the entries | Follows? |
|---|---|---|
| Smooth 26 | 26 + 0 | Only without gravity at the shortest lengths. The setting counts that law as part of smooth, so by the yardstick for readings ("which version of the rule") it's 27. At least "at least 26" |
| Strings 27 | 26 + the shape | yes. "Drops to 1" counts the shape with all its settings as one entry, and the note says so |
| Readings 28 | 26 + step + version | yes |
| Rows 29 | 26 + spacing + which rows + step strength | yes as a sum, and "at least" is needed. The page itself names more: equal top speeds "set by hand" (line 3), and the lone electron's weight "to be trimmed" (line 7). Which gravity is missing as an owed entry |
| Flashes 29 | 26 (level out, wobble in) + density + how far back + rule | yes. The middle of the wobble, put at zero by hand, isn't counted |
| Links "can't be counted" | two of its own, none of the 26 | **No, not by the same yardstick.** Flashes run one line and have no electron, strings have no version like our universe, and both get the 26 added. Links would then be at least 28, or 29 with "which edge is ours" as owed. Either count links so, or say that "26 plus" is a courtesy for all but smooth |
| Ours 36 | 26 + size + nine | yes. The page's ten (size, net, walls, step, six more) add up, too |
| "About 30" | 26 + size + net + step + walls | yes, exactly 30: rows' 29 and one for the walls |

**Is "as short as rows" fair?** Yes, as a statement about rows. Three things to mend:
- The others all say "at least". Ours at 30 has to say it, too.
- The page says "as short as **theirs**". Cut as short as readings (size and rule) it would be 28, and as short as strings 27. "As short as rows" is the honest wording.
- The six that drop out are real. The fair reading is "the others would rise if somebody walked them as far", and not "ours is really 30". The note's text says that; the page's "In short" half says it.

Even at 30 ours stays the highest.

## What I'd change first
1. Dark energy on readings, both files: name the 100 GeV and give the number by hand for 159.5 GeV (about 1/160). Correct "some four times" in soft spot 4 to "some 46 times".
2. "Only links" and "only strings": add "strings with partners, too", and "all 26".
3. Line 11: one yardstick for strings and rows.
4. Page: one line in "How sure is this?" that the noise of rows and ours is light's alone, and that 16 papers were read as abstracts.
5. "Can't be counted": the same yardstick, or the reason said.
6. Small ones: name the ray (51 J, 1991); "2.3 TeV, at least 60 powers, an order of magnitude"; "certain digits"; "each" out of the 20 percent; "from the number they print" for the water; "perfect mirrors".

## Not done, and how sure
- Not opened: 0708.4231 (59 powers), 1907.12521 (129.6 and its top value), 1511.03209 (272,000), 2612.12480 (0.744), and every other link. The fetch budget was used up. I checked no quote except those from 1711.05183.
- Not checked: 6.4e-28 J, 4e-45 J, 3.7e-31 m, "18 and 17 of 21", 17 and 40 rules, and ours' 3.7 million J a voxel. Their sources are outside this folder, or the sheet didn't ask.
- How sure: the arithmetic, very. The factor 46, sure as far as the summarizer copied equation 14 rightly; at 100 GeV it gives 0.29 against the paper's 1/4, which speaks for it. That the water number doesn't follow from equation 8: fairly sure, but the last 5,000 characters of the paper went unread. The contradictions: sure, both sentences are in the files.
- "-23 million J" is a naive count (every kind of particle on the same grid with light's rule). It shows the sign, and not the size.
