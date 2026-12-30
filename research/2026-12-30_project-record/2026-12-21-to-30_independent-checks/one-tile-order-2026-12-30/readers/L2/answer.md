# L2. Turning hides a direction, not the lack of repeats

Own reader and nets, blind sum first. Numbers are shares of the squared pace unless I say "pace".

**1. "Every repeating order keeps a skew at (ks)^2": FALLS.** Mechanism: cubic symmetry allows one skew number and one split number there. It forces neither away from nought.
- Kelvin's cells, walls 2 to 1, equal coils: both nought (below 1e-6), lag 0.0220. As recorded.
- That setting is picked by hand. Area over gap gives 3 to 1 (skew 0.0055, split 0.0083). One percent off 2 to 1 leaves 0.00015 and 0.0002.
- Without any setting: the voltage wave on Kelvin's corners joined by equal seams (-0.0363992 in four directions).

**2. A repeating order with none at (ks)^2 and none at (ks)^4: YES.**
- Voltage wave, cube lattice, positive links to neighbors (100), (110), (111), (200) at 16:8:2:1. Exact. The lag stays.
- Light on plain cubes, if coils and links also feel the next two in their line (positive, lossless): no skew, no split and no lag through (ks)^4.
- Light with plain links, 15 cells a box, 13 strengths: skew gone at both powers to about 1e-6. With the split asked to go too, 8e-5 is left; nought is open.

**3. Icosahedral, no skew at (ks)^2: STANDS ONLY IF** strengths follow the surroundings (not the direction) and the order isn't strained. By symmetry the split is nought too; both are allowed at (ks)^4. I get 0.000089 for 2,440 parts, against their 8.8e-5. The "evenly spaced" version doesn't fall steadily: 0.0086, 0.0108, 0.0009, at least 0.0017 for 26, 81, 305, 1,350 parts. result.md leaves the rise out.

**4. "Turning hides a direction, not the lack of repeats": STANDS for very long waves, ONLY IF** the turns are balanced as in a cube. Rows with axis = (x+y+z) mod 3 stay 2 percent uneven.
- **Random turning does it too.** Unevenness at 4, 8, 16, 32 cubes wide: random corners 0.044, 0.015, 0.006, 0.0016 (box to the power -3/2); my chair net 0.0042 to 0.000007. The rule is faster.
- **"Rows of the same parts turned by hand": BY LABEL.** chair_rows.py turns a different part, a 24th of a 64-cube block. For the chair with six unlike sides on every cube, exact evenness in rows is closed (own argument): every cubic repeating order has three-fold axes, on a cube grid each runs through middles of cubes and would have to leave them unchanged. A repeating box of chairs keeps a leftover: from their figures, 1e-18 needs a box about 1e9 wide. So here not repeating does do a job.

**5. Does turning hold for the split and the lag at (ks)^2? NO.**
- Split: quarter turns allow one. On the face diagonal, with inside links 4 times stronger: chair rule 0.0098, turned rows 0.046, random corners below 0.001. "Up to 0.003" is what their draws gave, not a ceiling. Plain cubes have none, so here the one-shape order is WORSE than cubes. At 0.0098 the burst limit, scaled from Kelvin's 1.9e-31 m, is 1.75e-31 m a cube.
- Lag: it has no direction, so turning can't touch it. Lopsided links raise it (0.067 to 0.147 against 0.050).

**6. "0.055 to 0.059 against 0.0556, as good as cubes": STANDS ONLY IF** counted per cube, for links drawn between a half and two. Mine: 0.059 and 0.069 (chair rule), 0.051 to 0.054 (random). Mechanism: parts still on a cube lattice. Two labels are wrong:
- questions.md defines s by one part's room. chair_skew.py uses the side of one cube, and a part is seven. Per part: skew 0.015 to 0.016, lag 0.018 to 0.022.
- In the pace all these are half (cubes: 0.028 and 0.025). nets3d.py says so, result.md doesn't.

**7. Worth.** At 1e-31 m the cubes' skew for green light is 4e-50 of the pace, against a measured 1e-18. Only the split matters there.

**Borrowed:** Maxwell's law cut into links. **Assumed:** lumped, lossless, small signal. **Not checked:** chair_skew.py wasn't run (no output in out/); my chair net has my own doubling rule, not the preprint's keys.

## Words to change in result.md
- Line 2: "Balanced turning hides a direction for very long waves, by a rule or at random. At (ks)^2 the order has the skew of cubes, and a split that cubes don't have."
- D2: "Icosahedral: nought by symmetry. Crystals: allowed, not forced; Kelvin's cells lose it at exactly two to one, set by hand."
- D2 to D4, add: "Shares of the squared pace; in the pace, half. One-shape numbers per cube, not per part of seven."
- D3: "up to 0.003 in our draws; 0.01 seen with stronger links."
- Files, rows.json: "with another part, a 24th of a block, not the chair."
