# S2: R4 (line 1) and R5 (line 2)

**Sources.** The satellite's 43 rows are from my memory; the web showed me four, and they agree. The page budget ran out, so rerun it on the real file. My error on mu matches the published one (3.7 against 4 in 100,000), on y it's too small (0.39 against 0.6). [mem] = from memory.

## R4: HOLDS IF the vacuum also cools along with the light. MOVES A MARK, both ways.

**My fit** (temperature and dust free): share gone -1.2 ± 5.0 in 100,000, so under 0.9 in 10,000 at 95 percent, or 1.4 if my errors are 1.5 times too small. R4's 1.1 holds, "1 to 3" is safe but loose, and `by_hand.py` does take scatter for a limit.

**Give-back, attacked:**
- **The energy books close.** At equal temperature a 6 percent share means 5.7 × 10⁻³³ W/m³ in and the same out. "Would hold it as heat" is wrong here.
- **Temperature is the weak spot.** A vacuum that stays at 2.725 K may take only 1.5 in 10,000, and one at 10 K only 8 in a million. At a 6 percent share it has to match the light within 2.3 percent on average.
- **Scattering without loss** leaves the light black at any share, too. None of the 56 readings sees it.
- **Spots.** Fits without the large-scale polarization give a depth of 0.080 or 0.090 ± 0.012, the polarization gives 0.054 ± 0.007 [mem]. That leaves 5 to 6 percent for a vacuum that adds no polarization. One that polarizes as electrons do gets under 3, because known gas already uses 0.038.
- **`lone_electron`** tests giving, but it's blind here: a 6 percent swap makes some 10⁻²⁵ jumps a second (rough; limit 4 × 10⁻⁶).

**Dropped from the list:** a slow drain of each quantum is covered (reader B, and I confirm it). The light stays black but too bright by three times the drain, so that's under 3.5 in 100,000. The README's "would look like growth and is not covered" FALLS.

**Marks.** Failing by mistake: a swap of up to 6 percent that cools along. Passing by mistake: more scatter than that, and a drain. Add a row `old_light_spots`: swapped or turned aside, below 0.06, "fit".

**Sentence:** "At most 1 to 2 parts in 10,000 of the oldest light can be gone, if a loss takes all colors alike and gives nothing back. Some 6 percent may be turned aside, or taken and given back by a vacuum that cools along with the light to within 2 percent."

## R5: HOLDS IF two of its own claims are mended. MOVES A MARK.

- **"Only if the miss grows in step with energy" is too strict.** If it grows with the square, the same burst gives 3 in 10¹⁸ (sharper), so "at least in step" is right. If it doesn't grow at all, only the wait of some 230 s is left [mem]: 4 in 10¹⁵.
- **"Less than some 3 in 10,000" is wrong.** The lamp has to give the third wave off and the cold meter has to take it, so its grip counts twice. The reading hides a grip of up to 1.7 percent.
- **"At any frequency" did get lost, and that moves the mark.** Light of 3.7 × 10¹⁵ eV tests uneven voxels. By my sum, voxels of 1 × 10⁻³¹ m that stand still may differ by 2 parts in 100 million, the same as the datasheet's own sum. Without this row an uneven foam passes.
- **"Nothing comes back"** is the spots' 6 percent, for millimeter waves.

**Sentence:** "A warm black body gives off as much heat as two waves carry that matter grips: 1.9998, give or take 0.0003 (by hand). Light of 10¹² eV keeps pace with soft light to 8 parts in 10¹⁸, if a miss grows at least in step with energy, and light of 3.7 × 10¹⁵ eV comes straight to us over 29,000 light years."

## What all of us missed

**1. How much heat a vacuum that gives back may hold. MOVES A MARK.** At a 6 percent share the light cools it only weakly. If its heat doesn't thin out with growth, it may store at most 0.3 percent of what the light stores per degree: 2 × 10⁻¹⁶ J/K in a cubic meter, or some 14 million loose parts. Voxels of 1 × 10⁻³¹ m number 10⁹³ there, so nearly all must be frozen. A bath that cools by itself counts as extra light, at most some 6 percent [mem]. So such a kind has to name its stored heat.

**2. The Sun closes the third wave. MOVES A MARK.** Say it grips hot gas by a share g of light's grip. Free to leave, it carries off g × 6 × 10²³ times the Sun's light, so g has to stay under some 2 × 10⁻²⁵. Trapped (g above some 2 × 10⁻¹³), it carries 1/(2g) times what light carries inside, which spoils the Sun as well (its profile [mem], rough). So a solid's push-pull wave can't pass by "it hardly grips".
