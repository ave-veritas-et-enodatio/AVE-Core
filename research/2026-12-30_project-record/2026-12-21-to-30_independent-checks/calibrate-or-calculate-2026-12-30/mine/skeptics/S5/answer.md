# S5 on D16, D17, D18

"L70" means line 70 of AVE-form-value.md. "Own setting" means the setting whose job is that number.

## D16: HOLDS WITH A CHANGE
The sweep's six rows match the page (L85, L86, L89, L90, L218, L219, L223), and so does the draft on 1/137.
Three changes:
1. "The reason for the last two rows is wrong" is true of result.md. For the yield field claims.py gives a right one as well: known physics has no such field.
2. Charge and the magnet aren't separate agreements on a value either. The page hangs both on 1/137. So the six rows hold two agreements on values (1/137, and the electron's weight next to gravity) and three on form (whole steps, a half, the 2).
3. Write: "They agree on what goes in. On 1/137 only the exact value agrees."

## D17: HOLDS WITH A CHANGE
Quotations are right word for word. "Every other Standard-Model quantity then follows" is L70, and it goes on: "as a geometric ratio of ℓ_node" (its own length). The three inputs are the electron's weight, 1/137 and G (L68). 2/9 is called forced twice (L135 and L434 to L435), the proton once (L136: "to −0.002%"). No dated correction on the page touches them, so it's fair to list them.

The draft leaves out what the page says against itself:
- L439 to L446: these forced ratios are "largely ν_vac = 2/7-rooted", and 2/7 is taken over from general relativity. Whether 2/9 is one of them, the page doesn't say.
- L487 to L489: a coupling or a weight that runs with energy "will systematically return FORM-forced / VALUE-imported". The weak share and the quarks' weights are of that sort. This is the strongest hedge, and it pulls against L70.
- L418 to L421: a match on any number with a unit "is built in, or is the SM's match re-derived". That covers the proton in kilograms, not its ratio to the electron.
- Of the 26, the page itself gives a forced value for one only, the weak share. It never mentions a muon, a quark or the Higgs.

Two faults in the draft's own sentence:
- THE PROTON ISN'T A PLAIN "DISAGREE". It isn't one of the 26. The sweep also says it follows. They differ on what it needs: color's strength, or the three inputs.
- 3 AGAINST 26 ISN'T COUNTED ALIKE. The sweep takes G as a unit. Counted its way AVE-Core puts in 2 pure numbers.

Sums, from thelist.py's values:
| Reading of the weak share | Value | 2/9 is low by | In reading errors |
|---|---|---|---|
| the sweep's | 0.23122 ± 0.00006 | 3.9 percent | 150 |
| one minus (W/Z) squared, 80.3625 and 91.1879 | 0.22334 ± 0.00015 | 0.50 percent | 7.3 |

The draft's figures are right. The page doesn't say which reading it means.

True sentence: "Missing is the page's widest claim: from three inputs (two, counted our way) 'every other Standard-Model quantity then follows'. Here 26 have to be measured. That and the weak share 2/9 are 'disagree', and the proton is 'differs on what it needs'. The page itself expects values that run with energy to be imported."

## D18: HOLDS WITH A CHANGE
The count, by my own program:
| Kind | Blue | Names another setting | Which one it names |
|---|---|---|---|
| Smooth | 26 | 15 | capacitor 11, color's loop 4 |
| Links laid on a space | 26 | 14 | trough's width 9, color's loop 4, links per square meter 1 |
| Neat rows | 14 | 0 | |
| Our voxels | 15 | 13 | voxel's width 8, color's loop 5 |
| Only readings | 13 | 13 | capacitor 9, color's loop 4 |
| Flashes | 1 | (1) | how the dice fell. No setting there has an `si` |
| Links, nothing under | 2 | 1 | capacitor 1 |
| Strings | 0 | 0 | |
| Together | 97 | 56, and flashes | |

So 56 is right without flashes. Four corrections:
1. "THE SIZE MOVES EVERYTHING" IS NOT THE WHOLE CAUSE. The size is named in 8 of the 56, color's loop in 17, the capacitor in 21. In those 21 the capacitor moves the number only because it changes light's speed, so the ruler. I turned coil up and capacitor down by 1 percent, as the panel's own text says ("light keeps its pace"). The electron's weight and dark energy moved by 0.0000 percent. So with the units held, the named setting doesn't move the number at all.
2. THE PANEL ISN'T ALL WRONG. Its first paragraph gives the number's right reason ("Double the tie, and this weight doubles"). Wrong are the rows "Setting" and "Why free" under it. On smooth space, readings and links "Why free" for the electron's weight even prints the text for 1/137.
3. "EACH HAS ONE, si" IS WRONG. Flashes have none. The exact numbers set by hand (an electron's top speed, gravity's pace, and those of the tricks) carry it in another field, `moves`. The cure has to read both.
4. "NEAT ROWS ARE RIGHT ALREADY" holds for blue boxes only. Grey boxes show a setting, too: another's in 3 of 12 on rows (dark energy, bias, Higgs), 2 of 13 on readings, 13 of 23 on links.

THE CURE WORKS with that change. I put "own setting by `si` or `moves`" into a copy and rebuilt: no mark moved, no test failed, all exact numbers kept their setting, and links laid on a space came out right. A second check without `si`, asking which settings turn when one number moves alone, put the same setting first for the electron's weight and for dark energy on every kind with a law for them.
Flashes need words by hand. Tagging the middle alone makes the panel say 0 J/m³ beside a measured 5.25e-10. Show both: "the middle, put at nought by hand, and how the dice fell, 0.081".
For 1/137 name the coil AND the capacitor. The coil alone changes light's speed.
On readings and links that tie is known physics' own, written in. Mark it so.

What the panel says for the electron's weight:
| Kind | Now | After the cure |
|---|---|---|
| Smooth | space's capacitor, 8.2512 pF/m | the tie behind the electron's weight, 2.7975e-6 |
| Links laid on a space | how wide the trough is, 3.9449e-8 J | the same tie |
| Neat rows | what a wave keeps at each stage, 0.49737 | the same as now |
| Our voxels | a voxel's width, 1e-31 m | what's left when two large amounts cancel, 3.7421e-20 |
| Only readings | space's capacitor | the same tie, written in from known physics |
| Flashes | not shown, no setting | not shown, no setting |
| Links, nothing under | space's capacitor | the same tie, written in |
| Strings | not shown, no setting | not shown, no setting |

## How sure
Quotations, counts, sums and the rebuild: sure, from files and my own runs (count.py, own.py, panel.js, cured/). I've seen only this one page of AVE-Core.
