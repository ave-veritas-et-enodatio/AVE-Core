# S4: D13, D14, D15, D22

Marked (sum) for what I ran, (file) for what I read, (memory) for what I know from papers. My rebuild gave the same boxes.tsv.

## D13. The proton: HOLDS WITH A CHANGE
- **The 2.78** is typed in engine/software.py line 252 with no source, and neither the page nor result.md names it (file). 938.27 over 338 MeV is 2.776 (sum). The 338 is the usual published size (memory).
- **"A fit by rule 5" is too hard.** Computers have worked the proton out from color and the quarks' weights without using the measured proton, to some 3 or 4 percent (memory, sure). That gives about 2.77 as well (reader P3 has 2.77 give or take 0.07). And it wasn't tuned to this program, whose own color size is 333 MeV: a hit would need 2.816 (sum). The file doesn't say which way it came.
- **It isn't "from color alone" either.** With weightless light quarks the proton would be some 80 to 120 MeV lighter (memory, fairly sure). So 2.78 has the up, down and strange weights inside it.
- **"Not shown" is the wrong mark.** The rule keeps that for "nobody knows the law". Here the law is known and others have done the sum.

How far the proton moves when a weight doubles:

| Quark | In this program (sum) | In nature (memory) | Over 1 percent? |
|---|---|---|---|
| up | 0 | 1.3 to 2 percent | yes, fairly sure |
| down | 0 | 2.4 to 4 percent | yes, sure |
| strange | 0 | 4 to 6 percent (oldest low sums: 2) | yes, sure |
| charm | 7.7 percent | 5 to 8, by where its weight is read | yes, sure |
| bottom | 6.4 percent | 5 to 7, the same | yes, sure |
| top | 0 | 0, if color is held at the Z | no |

So the list is color and five quarks: up, down, strange, charm, bottom.

**True sentence:** "The 2.78 has no source. It equals the measured proton over the published size of color, and computers' sums give the same to a few percent. Name the source, write 'follows, by others' sum, good to some 3 percent', and add the up, down and strange quarks to what it needs."

## D14. Misses: numbers HOLD, one sentence says far too little

| Number | Worked out less measured | In errors |
|---|---|---|
| W | -0.121 GeV (0.15 percent) | 15.7 |
| Z | -0.096 GeV (0.11 percent) | 48.0 |
| Proton | -12.1 MeV (1.3 percent) | no use, 2.78 is good to 3 percent |
| Muon's life | +5.6 parts in a million | 5.6 |
| Electron's magnet | -1.7 parts in 10 billion | 1.7 |
| Hydrogen's 13.6 eV | -5.6 parts in 10^12 | 5.1, far inside the electron weight's own error |
| 377 ohm, capacitance, inductance, hydrogen's size, electron's wave, scattered light | under 1 in 10^11 | under 0.1 |
| Push over pull | 2 in a million | 0.1 |
| Pace of empty space | 0.04 percent | 0.02 |
| Field for pairs | 6 in 10^8 | never read |
| Flux count, Hall step | 0 | exact |

**The draft misses this: the muon's life isn't the only one that is no check. Most of them are none.**
- 377 ohm, capacitance and inductance are 1/137 written another way. Their "measured" values carry the same share of error as 1/137 (1.5 to 1.6 parts in 10 billion, sum from thelist.py).
- Hydrogen's size, the electron's wave, the scattered light and push over pull are sums from the same tables, not readings.
- The electron's weight is itself taken from hydrogen's line and 1/137 (memory, sure). Its error is twice that of 1/137, as that asks.
- Dark energy's 5.25e-10 comes from the same 67.4 and 0.685 as the pace it's checked against. I get 5.25e-10 from them (sum).

That leaves four with a reading of their own: the magnet, the W, the Z and the proton. Two of these are partly tied: the best 1/137 leans on the magnet, and 0.23122 comes from a fit that has the Z in it (memory, fairly sure).

**Add:** "Of the 17, two need only the units and ten more repeat their inputs. One was never read. Four are real checks: the magnet hits, the W and Z are off by 16 and 48 errors, the proton by 1.3 percent." To be fair to the author: the page does write "units only" for the two.

## D15. The table: sum 17 HOLDS, two lines need a change
Made from the law on smooth space, all 2,952 sets of none to three inputs (sum):

| Inputs | By the program's straight line | By a real doubling |
|---|---|---|
| Units alone | 2 | 2 |
| 1/137 | 4 | 4 |
| Electron's weight | 2 | 2 |
| Dark energy | 1 | 1 |
| Each of the other 23 alone | 0 | 0 |
| 1/137 and electron's weight | 4 | 4 |
| Bias and muon | 1 | 1 |
| 1/137, bias, weak share | 2 (W, Z) | **1 (W)** |
| The same with the top quark | | **1 (Z)** |
| Color, charm, bottom | 1 | 1 (in nature with up, down, strange) |
| Sum | 17 | 17 |

**The Z needs the top quark.** The rule says "doubling the setting moves the number by more than 1 percent". Doubling the top moves the Z by 1.36 percent. The program nudges by one part in 10,000 and draws a straight line, which gives 0.64 percent. It's the only one of the 17 where the two ways differ. So "the W and the Z from three" is wrong by the sweep's own rule, and so is the draft.

**"The page never lists" is unfair.** The page has a "Needs" column for each of the 17, and ticking an input shows what follows. Only the table from the input's side is missing.

**The draft doesn't say that this holds on two kinds only.** On the others, with the units' two counted: neat rows 13, ours 14, only readings 5, flashes 1, links with nothing under them 8, strings 0 (file).

## D22. Small ones

| Claim | Verdict |
|---|---|
| Coil 1 percent, 1/137 by half a percent | HOLDS. 0.47 percent (sum), with both turned 0.93 |
| "No mark or value typed in" is false | HOLDS, and it's wider: all measured values are typed into thelist.py, and 2.78, 0.3372 and 0.9757 into software.py. |
| "Rebuilt whenever": by a person | Drop it. The next sentence on the page says "One command" |
| Eight claims, seven in criterion.md | True, and no fault. That line is the forecast and has to stay |
| Phone panel | HOLDS (read from the style sheet, not tried). True under 900 pixels. Nothing scrolls to it |

False or loose sentences that the draft misses:
1. Page, facts: "A hit: within 3 errors". The W passes at 16 and the Z at 48, because each of the 17 has its own room typed in without a source.
2. Page, facts: the rule is "version 1, written 5:34 am, before any vacuum was graded". criterion.md has a section added by 14:45 UTC, after boxes had been seen, and it changed how "follows" is asked. The README says to raise the version. The file is open about it, the page isn't.
3. The 0.3372 says "see thelist.py", and nothing is there. The W and Z lean on it, by 0.11 percent when it doubles.
4. The sketch says "always one half" beside a capacitor. That's true for a steady supply. At the corner frequency next to it, it's 0.35.
5. "Charge comes in whole steps, the same for all" doesn't give proton over electron as one. It gives a whole number. By rule 4 that's a pick (fairly sure).
6. First Higgs claim: "about 2 errors" is 2.4 to 3.0 by its own digits.

Right, leave alone: "the proton gets some 6 percent heavier" (6.2, sum), and the tau at 1,776.97 MeV.
