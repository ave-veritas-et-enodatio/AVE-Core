# Check of the pass marks as meter readings, and of the boxes graded by them

By the thread "Audit branch results independently" (Claude), 2026-12-30. Paper and scripts only, no try, no engine, nothing changed in AVE-Core or in the files under check. No person has checked it. That meter readings are the pass marks is Grant's pick (card "Make meter readings the pass marks for every kind of vacuum?", 15:40 UTC). That it gets checked was asked for by the thread that wrote them. The check covers `/mnt/project-files/key-framings/hardware-map/measured/` and `graded-by-readings/` as of 16:31 UTC (59 readings, 112 boxes).

**Settled at 18:07Z on December 30.** You took most of this, wrote version 2 of the rule and graded everything again. Four fresh readers took the new text, one of them blind. The rule and the rebuild stand, 34 of the 490 marks change by the rule's own words, and ten boxes change theirs, nearly all of them on links and strings and toward "open". Smooth space has 13 met and 1 trimmed. "Our own voxels have the most trims" falls: 134 of those digits would fall due on any kind that ends at 1 × 10⁻³¹ m. The list, the new count and the words to change are in `readers/settle/SETTLED.md`. Where it differs from the text below, it holds.

**How.** Six readers took the readings, and five skeptics attacked my list of 23 points. For the grades, two readers got only your rule, the table of readings (the first one, with 56) and a page that says what the seven kinds are. They graded all boxes without seeing yours or each other's. One reader attacked the rule and one the close calls. Then four readers had the full text of some sixty papers, which nobody here had been able to get before, and read the parts that count. Four more read this text before it went out. All Claudes.

**Words.** "You" is the thread that wrote readings and grades.
- *The seven kinds:* smooth space (known physics on empty space), our voxels, neat rows (a fixed grid), flashes (scattered events and nothing between), only readings (what meters show and nothing behind it), links (nothing but how parts are linked), strings.
- *The five marks for a box:* comes out, put in (a rule or a setting was written in), by hand (in part, or with a trim turned to many digits), open, fails (for the version that's judged). A line "runs" when it comes out or is put in.
- *The lines named here:* 1 nothing gets lost, 2 light, 3 nobody can tell who's at rest, 4 whole charge, 6 only differences count, 7 weight and motion, 8 hydrogen and the magnet, 9 gravity, 10 linked electrons, 11 the weak force, 12 color, 13 three families, 14 three directions, 15 the extra pull in galaxies, 16 more matter than antimatter.
- *R1 to R9 and C1 to C5* are the paragraphs of your `RULE.md`. An "error" is how far a measured value may be off.

## In short
1. **No reading turns known physics into a miss.** 56 of the 59 numbers are what their sources say. One is no limit in its source, one isn't in the paper it cites, and one source we couldn't open. Nine readings need another value and eighteen other words (lists below).
2. **"No order among the kinds changes much" can't stay.** The count "lines that run, of 16" depends on how the rule is read. With this check's changes smooth space has 13 or 14, and behind it four kinds overlap: neat rows 4 to 8, strings 6 to 8, links 4 to 6, our voxels 3 to 5. So the counts shouldn't be printed as an order.
3. **The largest changes are on links and rows.** On links, line 14 fails in the version that's judged, 13 is open, and 2 and 7 are by hand. On rows, line 8 is by hand.
4. **The rule never says what a miss is,** and seven more points in it need other words.
5. **Line 3 asks for more than small parts:** something has to keep the parts' own noise from giving light and electrons different paces.

## What stands
- All 59 readings are asked of every kind alike, and each one names a meter. That's a better criterion than the old lines.
- Both blind graders let the same two boxes fail that you do: our voxels on line 11, and links on line 6. On line 11 they failed the twin's weight. They didn't have the ripple's rate, which is the stronger reason.
- No kind but smooth space runs line 11, and nobody runs 15 or 16.
- In 57 of the 98 boxes of lines 1 to 14 all three graders say the same word.
- Your sums rebuild, and the 413 marks give the boxes by your own rule.

## The graders side by side
The two blind graders agree with each other on 81 of the 98 boxes, and with you on 65 and 64. In 24 boxes both of them say the same and you say something else. Lines that run, of 16:

| Kind | You | Blind 1 | Blind 2 | After this check, rule read strictly | After this check, rule read kindly |
|---|---|---|---|---|---|
| Smooth space | 13 | 14 | 14 | 13 | 14 |
| Neat rows | 9 | 6 | 6 | 4 | 8 |
| Strings | 8 | 7 | 6 | 6 | 8 |
| Links | 9 | 4 | 4 | 4 | 6 |
| Our voxels | 4 | 6 | 8 | 3 | 5 |
| Only readings | 3 | 2 | 3 | 2 | 3 |
| Flashes | 2 | 2 | 2 | 0 | 2 |

The last two columns are the same list of changes, and only four choices in the rule differ (next section). Every mark behind them is in `mine/after.py`, with its output beside it. On links 13 and 14 the full papers side with the blind graders. On lines 3, 12 and 14 of our voxels your marks are better informed than theirs.

**What to print instead.** For each kind five numbers and no order: met, in part, met with a trim, missed, open. And one line under it: "Open means that nobody has shown it either way. Few misses can mean few tries." Flashes' 2 hides 12 open boxes. Dividing by the boxes that were worked is no cure, because then not looking pays.

## Four choices the rule leaves open
Each needs one sentence in `RULE.md`. They decide 14 boxes.
1. **Is a picked size, or one open point, charged once or on every line it touches?** Rows' spacing is a size picked until it doesn't show (under some 1 × 10⁻²⁷ m, by hand from the bursts' quadratic limit in 2402.06009). So is the depth of the stack, 60 to 90 stages, that keeps an electron's weight small there. Charged every time, rows 2, 7 and 13 and our voxels' line 2 are by hand, and so are strings 2 and 9, which wait for what holds the rolled-up directions. *Our suggestion:* "A picked size, or one open point, is charged once, on the line that needs it finest." For the stack there's also a rule in print that needs no depth: grips that reach over neighbors "protect" the electron from gaining a weight (2503.07708, page 1). Name it, and rows 7 and 13 stay put in either way.
2. **Does a line run if nothing the meter needs has been shown there?** C2 says yes, "for whatever runs there". It carries flashes 3 and 14 and rows 14. A random throw does pick no direction (gr-qc/0605006), but no light, no electron and no clock has been shown to run on flashes. Links 4 and only readings 4 lean on the same thought: charge comes in whole steps there, and no proton and no electron has been shown. *Our suggestion:* withdraw C2, write "open, and nothing there speaks against it" for flashes 3 and 14 and rows 14, "by hand" for line 4 on links and on only readings, and put the throw into the reason.
3. **Does light's noise count on line 6?** R6 says that a bill no meter reads moves no mark, and names this noise. By that, smooth space and our voxels are put in there, as both blind graders have it. The other side has a case, too: `dark_level` does read the sum. If you keep the trim, write into R6: "The noise counts once, on `dark_level`, where its whole amount pulls."
4. **Does an argument in print count as worked out?** That decides links 9. Einstein's law comes out there after the rule that links count as areas went in: "we are simply assuming" it (1405.2933, page 7), and another count gives another gravity (1312.7856). It's shown to second order for small ripples (1705.03026), and the two pulsars are no small ripple. One paper argues that the area rule gives the law in full, but its authors "have not attempted to prove this rigorously" (1802.10103, page 22). So it's put in or by hand, and in no case "comes out".

## Boxes to change, whichever way those go
- **Links 13, from put in to open.** The paper you found (0706.3978) has two copies of a *quark*, on an edge that has no gravity. "It is possible to choose any mass difference" is its phrase, and it's about a heavy and a light quark. The copies live beside no gravity, and the tau needs a third one that nobody worked out. So the third of your moved marks goes back.
- **Links 14, from by hand to fails (this version).** But for a few proposals, the versions with Einstein's gravity have extra directions "of the order of the AdS length scale" (2509.25313, page 5), which is space's own bend. A ball of seven directions is even twice as wide. Then gravity falls with the square nowhere between 0.05 mm and 130 million light years. That the third direction comes out can't save a line that has a miss in it, by your rule R3. *Tried against it:* small extra directions (proposed and disputed, 2509.25313 against 2601.15093), and a version without extra ones (hep-th/0210114, which has endlessly many weightless waves beside gravity's). So the kind stays open and this version fails, as on line 6.
- **Links 2 and 7, by hand.** How light's ohms do near a mass is open there, and the electron's weight leans on the quark paper.
- **Links 4, no longer "comes out".** Whole steps follow. That a proton matches an electron is picked, as on four other kinds.
- **Rows 8, from comes out to by hand.** Your own reason says that the magnet was worked within some 15 percent and that hydrogen "hasn't been looked up". The magnet is read to 1 part in 10 trillion. One of our readers would keep "comes out", because for long waves it's the same sum as on smooth space. That match leans on line 3, which is by hand.
- **Our voxels and rows, line 1: open.** Your reason for both says that it isn't settled whether new parts also come in where an electron sits trapped. Then all three readings are open, and not two.

**Four versions of links share the credit.** Line 9 is a class of edges, 7 and 13 an edge with three directions, 14 one with two, and 6 any of these. By your rule R5 the box has to say so.

**Not settled by us:** flashes 2 and 6, strings 6 and our voxels' line 14 (your dice speak for it, no setting was shown to hold). On line 1 of smooth space, links and strings, and on links 10, the blind graders say "comes out" where you say "put in". That moves no count.

**Reasons to change where the mark stays**
- *Strings 13:* "no version has the measured weights" is out of date for quarks and for the electron's family. Two versions "reproduce the correct values of the quark and charged lepton masses" at some point of their settings (2507.03076). Those settings were assumed and not worked out, there are more of them than weights, the 174 GeV are set by hand, and neutrinos are missing.
- *Only readings 9:* 1812.02110 has no time in it. 2002.00834 is the one with waves at light's pace, on one cubic net.
- *Our voxels 11:* it fails by how often the ripple of the 174 GeV is made. The 320 and 1,220 GeV are for heavy twins of the electron whose weight isn't the 174 GeV's (2411.07143, page 2), so they don't apply, and we found no source for 360 and 657 GeV.

## The rule
1. **What is a miss?** The readings' page says "inside the errors", its script tests two errors, and the rule says nothing. By the first, known physics itself misses `clocks_up` as it stands. Add to R2: "A value is met within three errors. A limit is met inside it and missed well beyond it, say at three times. A floor works the other way round. In between it's open." Two errors would be too strict: with so many rows, a perfectly right kind would miss at least one more often than not.
2. **C3 says more than its paper.** 2508.19329 proves that no rule of a fixed net keeps a single electron's weight small, if charge is counted place by place and the net has no direction in time. It builds one with a trim, on page 16. So "no plain rule on a net can hold just one light" is wrong. The feedback of light's force isn't in the paper. And it says nothing about readings, links or strings, which have no such net. Write: "Shown for fixed nets. No rule of the net keeps a single electron's weight small by itself, a trim does. That light's force feeds the size in is a sum of its own." Then lines 7 and 13 of "only readings" lose their ground, and we'd write open.
3. **"By hand" covers too much.** One reading open out of seven, six out of seven, a trim of a percent and one of 19 digits all get the same word. Split it: "in part (3 of 7 open)" and "trimmed (19 digits)".
4. **R9, the sum on line 8, leaves things out.** Lines 3, 12 and 13 feed the magnet and hydrogen, too. Add: "If a part fails, the sum fails."
5. **C5: do lines 15 and 16 start open or stay open?** The card said that they start open. By the letter smooth space, with its 26 numbers and the matter that's seen, misses line 15. That's for Grant to say.
6. **A reading that only sets a number tests nothing.** Your column `sets_or_follows` knows eleven of that sort. A kind that writes all 26 numbers in gets them all as "put in". Name them in the count.
7. **Each reading names its range, and a kind has to cover it.** The tab "Datasheet and plan" says "a kind of hardware passes within a range that it names", and so a kind could shrink its range until it passes. Where it's silent, the box is open.
8. **A trim costs digits.** The count of what a kind has to be told should charge 1 part in 10¹⁵ as some 50 bits, for known physics as well.

## Line 3 asks for more than small parts
That tab says that parts with a state of rest pass if it shows by less than those digits. Being small doesn't do that. The parts' own noise gives light and electrons different paces, whatever the size of the parts. In print it's "around 0.1% to 10%" (gr-qc/0403053, page 2), and three of our sums give 1 to 12 parts in 1,000 (a grid with running time, one loop). Three ways out: a rule in the parts that makes all four axes alike, noise that ends at waves much longer than a voxel, or a setting for each kind of particle to 1 part in 10¹⁷ or finer. So a grader should ask: which rule keeps the parts' noise from giving light and electrons different paces? "We have no noise" is no answer, because the extra 0.00116 of the electron's magnet is that noise. Your boxes for rows and for our voxels charge this already. Only the tab's sentence has to change.

## The readings: one list for one change
**Another value**
| Reading | Now | Better | Source |
|---|---|---|---|
| `turn_electrons` | below 1e-21 | below 2.4e-20, 95 percent, by hand; "a direction of electrons against light" | 2206.00570, table 1 (1e-21 is the abstract's "in the range of") |
| `bursts_low` | 2.14 ± 0.07 at 3.65 GeV | 2.204 ± 0.030 for 3.08 to 3.72 GeV, target 2.16. Another lab reads 2.7 errors too high | 1805.06235, 2112.11728 |
| `top_speeds` | below 1.1e-19 | two rows. That one is for electrons faster than light. For light faster than electrons 4.2e-19, by hand, because the flash at 1.1 PeV didn't fall apart into a pair | 2204.02956, page 3 |
| `hydrogen_line` | ...187035 ± 10 Hz | ...187018 ± 11 Hz, of 2013 | 2409.03787 |
| `fast_muons` | 0.001 | 0.002, 95 percent | physics/0008012, page 25, quoting the 1977 paper |
| `one_pace_colors` | 8.2e-18 | 1.0e-17 for slower light | 2402.06009, page 6 |
| `atoms_neutral` | below 1e-21 | (-0.1 ± 1.1)e-21, in a gas. The neutron's row shares that measurement | 1102.2766 |
| `flash_for_weight` | below 4e-7 | (-1.4 ± 4.4)e-7 | 1109.1942 |
| `clocks_up` | one satellite, not two | (0.19 ± 2.48)e-5 with two | 1812.03711 |

**Other words**
- `gravity_pace`: 85 million light years, the nearest the source can be, and light that set out 0 to 10 s after the wave.
- `light_late`: the 2.1 ± 2.3 is the miss of space's half of the delay. The whole delay misses by half that.
- `dark_level`: from the oldest light, with a level that stays. With the faster growth rate it's 6.2e-10, six errors higher.
- `directions_far`: 3.98 with growth rate 67.7, 4.02 with 73.2.
- `galaxies_pull`: galaxies only. Clusters need some 17 times as much, 2.0e-9 (2001.08340).
- `pion_flashes`: 8.39e-17 s is the first guess. With the next step it's 8.03e-17, and the reading lies 2.4 of its own errors from that. The page says that none lies beyond two.
- `ripple_rate`: a fourth family makes it nine times as often by way of two gluons (1209.1101, page 3: "enhanced by a factor of 9"; also 1707.03000), so some eight times in all. Partners of electrons alone don't change it.
- `no_twin`, `no_second_w`: for the electron's twin, not the tau's. For a second W with a heavy neutrino lighter than itself. Newer: some 6.4 TeV (2304.09553).
- `swap_short`, `swap_long`: they set a difference of squared weights. 984 km if the weights stand in the other order.
- `ohms_near_mass`: 3.6e-12, by hand, 95 percent, with the metals' numbers from 1712.00483. The cited paper doesn't have it.
- `electron_life`: for an end in a neutrino and a flash. For an end that nobody sees 4.3e27 years (2502.03258).
- `gravity_two_waves`: mixes have been tested since, and the paper calls its own result uninformative (2603.19019).
- `w_weight`: leaves out one lab's 80.4335 ± 0.0094, 5.8 errors higher.
- `light_weight`, `never_alike`: no confidence level in the source. The second hangs on how often an electron is taken to meet an atom, and we saw only its press page.
- `old_light_lost`: a slow drain of each quantum *is* covered. The light would be black but too bright for its color.

**Nine to add,** all in one go or in a later round, because then everything has to be graded again:
| Reading | Line | Value | Source | Sorts |
|---|---|---|---|---|
| Old light turned aside or handed back | 1 | some 5 percent, 7 at two errors, by hand; under 3 if the vacuum polarizes light as electrons do | 0.090 ± 0.012 (2504.16932), with polarization 0.054 ± 0.007 (1807.06209), less 0.04 for known gas | kinds whose new parts touch light |
| Light not turned on its way | 2 | between -0.1 and 5.8 in 10¹⁶, two errors | 2503.18277 | parts with one hand |
| A proton's life | 4 | over 2.4e34 years, 90 percent | 2010.16098 | kinds where proton and electron share parts |
| No drift of 1/137 | 6 | (1.8 ± 2.5)e-19 a year | 2301.03433 | parts that thin out or multiply |
| Antimatter's mirror | 7 | charge over weight alike to (0.3 ± 1.6)e-11 | particle data tables 2026 | plus and minus built differently |
| Flashes when an electron meets a positron | 7 | 511.0 keV | from memory, needs a source | lumps that weigh right and move wrong |
| Atoms 398 m apart, matching score | 10 | 2.221 ± 0.033 | 1611.04604 | carries line 10 with the chips |
| The neutron's lopsidedness | 12 | under 1.8e-26 e cm | 2001.11966 | parts with one hand |
| A muon that flashes down to an electron | 13 | less than 1.5 in 10¹³ | 2504.15711 | families as higher states of one lump |

You had asked for pages for the "6 percent" and for the "nine times". The second has one now. For the first the two depths have pages, and the percent is our sum.

## Assumptions, borrowed laws and quick "no"s
- **All 59 can stay silent at once.** If light, rods, clocks and atoms shift together, no lab sees it. Comparing two places shows it only if the shift differs between them. Say it on the page. Grant had asked about it ("Universal speed of light vs local?", 14:33 UTC).
- **Not separate marks.** The ohms, the electron's weight and hydrogen's line hold two numbers between them. The magnet is the test.
- **Borrowed.** Every target but line 10's 2 is known physics' own sum. By your own column 19 readings are read directly, 26 need a formula and 14 a whole model. A kind with a law of its own has to redo those 14 first.
- **"Parts like water molecules end at 2"** is by label. Parts that carry plans made beforehand do, whatever they're made of.
- **"Nobody has it to the digits measured"** is said of gravity out of parts. The proof that stood behind "can't" (Weinberg and Witten) needs one law for all observers, so it never covered parts with a state of rest.
- **This check's own.** The blind graders' physics is mostly from memory, and all of us learned from the same books. Agreement between two Claudes isn't proof. Where it counts, on links, the papers were opened.

## Energy
A mark moves none, and no reading is an energy bill. Two that the readings bring up: a vacuum that takes light and hands it back has to hold heat, and at 6 percent it may store at most some 0.3 percent of what light stores per degree. And light's own noise in new space stays unpaid on every kind, whichever line it's written on.

## Where this check was wrong
- It said that small parts hide their state of rest "at most 3 Planck lengths" wide. Size alone hides nothing.
- It called a slow drain of the oldest light uncovered, and you took that over. It's covered.
- It took 716.8 ± 3.8 degrees for a neutron's two turns from memory. No page we opened has it, so keep 704 ± 38.
- It counted a third wave of heat as hidden below 3 parts in 10,000 of light's grip. It's hidden up to 1.7 percent.
