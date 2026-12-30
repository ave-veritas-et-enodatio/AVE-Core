# M1. METER and LEANS

Reproduced: 73 / 134 / 1 / 0 (calibrate / not worked out / no place / calculated).

**1. "The pick decides many of the 134": FALLS.** At most 14 hang on it. On our voxels: five quarks and four quark mixings. On neat rows: the top and the same four. The other 120 stay under every reading with a claim. The picks weigh on the 73: 37 rest on an own reading, 36 on a leaning one (30 of them on known physics itself). `result.md` point 2, add: "Of the 73, 37 have a reading of their own among the 70. The other 36 have a setting that none of the 70 sets."

**2. 83 calibrates sit under "not worked out",** so the materials look more open than they are. With every meter met the table reads 157 / 51 / 0 / 0. The page gives no total. Add: "Of the 134, 83 would say calibrate if their meter ran, 77 of them on borrowed law. Strings hold 26, and 25 have no sum." The reverse: the lightest neutrino says calibrate on two kinds, though nobody has read it.

**3. LEANS for mixing: BY LABEL.** A swap's length moves with the weights, not the angles. A muon's life and the proton don't move with quark mixing either. These are gates, not readings. Replace all eight texts with: "None of the 70 reads it. This only has to run first."

**4. Top: FALLS.** The bursts are read at 3 and 10.5 GeV, where no top is made. Its leavings need color to bind, as the five quarks do. Replace with `'top': ['proton_weight', 'w_weight']`. Voxels lose one.

**5. Charm and bottom: FALLS.** Their weights are read from burst counts (arXiv 0709.2020), with no proton needed. Replace with `'charm': ['bursts_low', 'bursts_high'], 'bottom': ['bursts_high']`. Voxels gain two. These bursts only bound the weights. With point 4: 74 / 133 / 1 / 0, rebuilt.

**6. Circular.** The map says the Z sets the weak share and the proton sets color, yet FCLASS calls both a "check". Replace `'z': ('check', ...)` with `'z': ('again', "This reading set the weak share, so it checks nothing.")`. The proton checks only where bursts set color. The W stays.

**7. Nothing tests METER.** My blind picks moved 23 boxes and no test result count. An empty entry counts as met. In `judge.py`, `meter`, add first: `if k in GROUPS and not GROUPS[k]: return 'open'`.

**The 26, blind against theirs** (I had seen the color pick)

| Number | Mine | Result |
|---|---|---|
| alpha | magnet | differ, 2 fewer; map backs theirs |
| dark | same | agree |
| me | same | agree |
| bias | same | agree |
| weak | W | differ, 0 |
| higgs | same | agree |
| color | same | agree |
| mu | same | agree |
| tau | same | agree |
| up | pion's life | differ, 0 |
| down | pion's life | differ, 0 |
| strange | same | agree |
| charm | bursts | differ, 1 more |
| bottom | ripple's rate | differ, 1 fewer and 1 more no place; mine was worse |
| top | W and Z | differ, 0 |
| nu1 | none | no fair pick |
| nu2 | same | agree, given nu1 |
| nu3 | same | agree, given nu1 |
| q12 | none | no fair pick |
| q23 | none | no fair pick |
| q13 | none | no fair pick |
| qd | none | no fair pick |
| n12 | none | no fair pick |
| n23 | none | no fair pick |
| n13 | none | no fair pick |
| nd | none | no fair pick |

**Rivals**

| Rule | Boxes |
|---|---|
| (i) mine, blind | 53 / 153 / 2 / 0 |
| (ii) all readings it enters | 43 / 157 / 8 / 0 |
| (iii) leaning is not worked out | 37 / 170 / 1 / 0 |
| (iv) whole line, by today's line marks | 83 / 113 / 12 / 0 |
| (iv) every reading on the line met | 57 / 139 / 12 / 0 |

I rebuilt (i) in full. The others ran through the author's judge alone.

**Standing section.** Assumed: the map's marks. "Enters" means over 1 percent when doubled, partly by my hand. Borrowed: known physics' sums for the W, Z, muon and proton. "None calculated" STANDS: 70 single picks and all meters met gave none, because METER only gates. Strings' "calculate if it ran" is BY LABEL, typed in `judge.py`. "Eleven have their own" STANDS ONLY IF nu1 is given: setting it to nought moves the long swap 1.3 percent, inside its 2.1 percent error.

**Not checked:** the map's marks, METER for the exact and following numbers beyond point 6, the tricks.
