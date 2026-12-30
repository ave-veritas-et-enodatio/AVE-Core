# P3. Every number, lines 1 to 8

The sheet says 28 readings, but the file has 26 on these lines. I read 20 in arXiv papers. The other 6 I have second hand: two_waves, fast_muons and flash_for_weight from papers that quote them, light_weight and dark_level from the data tables, never_alike from a press page (web pages through a summarizer). **17 stand as written, 9 need a change.** No reading turns into a miss. table.md has every row, sums.py every sum.

## The nine to change, most important first

**1. turn_electrons: 1e-21 is no limit.** It's the abstract's "in the range of". That paper's Table 2 (1809.10742) has errors of 0.8 to 1.6 in 10^20, at one error. A newer paper is twice as sharp (2206.00570, Table 1): the worst of four is 6.3 +- 8.9 in 10^21, again one error.
- Write: value 2.4e-20, "95 percent, by hand from 2206.00570".
- It also compares electrons with light: "differential electron-photon anisotropies". Write: "a favored direction of electrons against light".
- The two clocks agree to 2.8(4.2)e-18.

**2. top_speeds: the sum is right, but it covers one side only.** The paper says its limits are "only applicable to the superluminal" case (2204.02956, p. 3). So 1.1e-19 forbids electrons faster than light. Faster light would still pass.
- The other side comes from the same flash: it didn't fall apart into a pair. By hand that's twice the weight squared over the energy squared, 4.2e-19 at 1.12e15 eV.
- Write: "electrons faster by under 1.1e-19, light faster by under 4.2e-19, by hand, if electrons made that light". The paper assumes that.

**3. hydrogen_line: a newer reading exists.** The 2022 constants (2409.03787) list 2011 with ...187035(10) Hz and 2013 with ...187018(11) Hz.
- Write: 2466061413187018 +- 11, the older one in the note.
- A paper of July 2026 (2607.21097) finds that the line's lopsided shape can shift it "at the level of modern experimental accuracy".

**4. fast_muons: 0.001 has no confidence level.** The source is a short note that says "a precision of 0.1 %". The 1977 paper's abstract, quoted in physics/0008012 (p. 25), has "a fractional error of 2 x 10^-3 at 95% confidence".
- Write: value 0.002, 95 percent, and that source.

**5. one_pace_colors: 1.0e-17, not 8.2e-18.** "10 times" is the abstract's rounding. The result is 1.0e20 GeV for slower and 1.1e20 GeV for faster light (2402.06009, p. 6), which is 8.2 and 9.0 Planck energies.

**6. atoms_neutral and neutron_neutral share one measurement.** The gas experiment found "(-0.1 +- 1.1) 10^-21" and assumed the neutron's charge to be the same number (1102.2766). The data tables say so, too: "it assumes qn = qp + qe".
- Write for atoms: -1e-22 +- 1.1e-21, "SF6 gas". It's one error and no limit.
- Write for the neutron: "slow neutrons and SF6 gas" (my sum, with the 1988 value from memory).

**7. flash_for_weight: it has a value.** 1109.1942 quotes the 2005 paper with (-1.4 +- 4.4) x 10^-7. Write that, compared within 0.

**8. dark_level: number right, range wrong.** 5.83(16)e-30 g/cm3 comes from a six-number fit to the oldest light, so write "from the oldest light, with a level that stays" instead of "the last 10 billion years or so".
- With the faster growth on the same page, 0.730(10), it would be 6.2e-10 J/m3 by hand, 6 errors higher.
- 2503.14738 prefers a level that changes, at 2.8 to 4.2 errors by the set of data.

## Right, but the note should say more

- **never_alike:** I couldn't open the paper (Scientific Reports 15, 41544). The [press page](https://www.eurekalert.org/news-releases/1115304) has "two parts in 10^43" and no confidence level. An earlier run of the same experiment had 3.4e-29 (1804.04446), counting plain scatterings. I think most of the 14 powers of ten hang on how often an electron is taken to meet an atom. Say so in the note.
- **electron_life:** it holds for an end in a neutrino and a flash, 90 percent. For an end nobody sees, it's 4.34e27 years, 90 percent (2502.03258).
- **ohms_near_mass:** 4e-12 isn't in the cited paper. I get 3.6e-12 at 95 percent with the metals' numbers from 1712.00483, if only 1/137 moves. Mark it "by hand". Since the ohms go with 1/137, it asks the same as sun_depth, some 2,000 times sharper.
- **light_weight:** the [data tables](https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf) give no confidence level. 1302.6168 says of the solar wind work: "there is no error analysis, nor data presentation". Its own limit is 1.9e-15 eV at best (by hand).
- **gravity_rest_2:** 95 percent, but "a probabilistic constraint" from two stars. One star alone gives 1.5e-8.
- **loose_thirds:** 95 percent, for charges from 0.18 to 0.82.
- **old_light_lost:** no confidence level. My sum gives 2.8e-4, or 3.0e-4 with dust left free, so 3e-4 holds.

## Right as they stand

old_light_curve, lone_electron (90 percent), ohms (printed, so not "by hand"), two_waves (1.9998 +- 0.0003 again), turn_light_clock (95 percent), fast_ions, two_turns, sun_depth, electron_weight, magnet. Where I name no percentage I take it as one error (two_turns and sun_depth don't say). old_light_curve has no level.

## What I didn't find

Nothing sharper from 2025 or 2026 for the turned light clock, 1/137 in the Sun's pull, the resting frame of gravity or the electron's magnet. That was one search each, titles only, so it's weak evidence. I also searched on hydrogen, copper, the electron's life and flash for weight, and on no other row.
