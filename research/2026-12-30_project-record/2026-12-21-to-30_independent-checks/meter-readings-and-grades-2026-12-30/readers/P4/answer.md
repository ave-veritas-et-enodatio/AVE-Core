# P4. The numbers on lines 9 to 16

**Of 33 readings, 32 carry the number their source gives.** The pion's source I couldn't open. Eleven need other words, and one, bursts_low, needs another reading. (The file has 33 here and 26 on lines 1 to 8, not 31 and 28.) `table.md` beside this has every id with the source's words.

## What to change, most important first

**1. bursts_low (line 12): swap it.** 2.14 is what 0903.0900 says ("2.14 ± 0.01 ± 0.07 at 3.65 GeV"). But a newer reading at the same energy has "2.352 ± 0.009 ± 0.067" (2112.11728), 2.7 errors above our 2.17 (my sum). That paper says its average from 3.4 to 3.6 GeV is larger than the KEDR lab's result "and theoretical expectation by 1.9 and 2.7 standard deviations". So "No reading lies more than two errors from its target" holds only because we picked the older one.
New words: "2.204 ± 0.030, 3.08 to 3.72 GeV, target 2.16 ± 0.01 (1805.06235). Another lab reads 2.7 errors too high (2112.11728)." If that lab's number were the pass mark, known physics itself would miss line 12.

**2. clocks_up (line 9): one satellite, not two.** 1812.09161 uses three clocks, then decides "to take our final result from this clock only".
New words: "0.19 ± 2.48 in 100,000, two satellites (1812.03711)".

**3. gravity_pace (line 9): wrong distance.** The limits rest on "D = 26 Mpc", which is 85 million light years, and on light that set out 0 to 10 s after the wave. Light from before the merger "is also possible".
New words: "85 million light years, the nearest the source can be; if the light set out 0 to 10 s after the wave".

**4. light_late (line 9): off by a factor of two in words.** The source's 2.1 ± 2.3 in 100,000 is the miss of gamma from one (quoted in 1403.7377). The lateness goes as one plus gamma, so twice the offset misses by 1.05 ± 1.15 in 100,000.
New words: "miss of the second half of the two".

**5. ripple_rate (line 11): the note claims too much.** 1.023 (+0.056, -0.053) and 1.014 (+0.055, -0.053) are right (particle data review; 2602.18611).
- "Three times" I read as three errors: 0.86 to 1.19, and 0.86 to 1.18. A tripled rate would be 35 errors out.
- The nine is for one way of making it, "via gluon fusion ... due to the additional heavy quarks in the loop" (1209.1101). That way alone reads 0.99 (+0.08, -0.07) in 2602.18611.
- New words: "counts heavy things with color that get their weight from the bias". Heavy partners of electrons alone wouldn't raise the making.

**6. pion_flashes (line 12): the target is the first guess only.** 7.750 eV is the leading-order width. With the next order it's "8.10 ± 0.08 eV" (hep-ph/0206007) or "8.09 ± 0.11" (0901.4688), so the reading lies 2.1 or 1.8 errors below.
New words: "against 8.39e-17 s at first order and 8.03e-17 s at the next".

**7. no_twin and no_second_w (line 11): name the conditions.**
- 320 and 1,220 GeV are for the electron's twin, 400 and 1,270 for the muon's. The tau's single twin is out only from 125 to 150 GeV (2202.08676).
- 4.7 to 5.4 TeV needs a heavy neutrino lighter than that W. Newer: about 6.4 TeV, if that neutrino is under 1 TeV (2304.09553).

**8. gravity_two_waves (line 9): mixes have been tested since.** 2603.19019 tried them on all events, and "their results remain uninformative". Pure kinds are out by 14.7 and 5.3 powers of ten there. Our 20.81 stands.

**9. swap_short and swap_long (line 13):** they set a difference of squared weights, not "a neutrino's weight". The first is 984 km for the other order of weights. The second is sharper now: 33,060 ± 530 km (2511.14593).

**10. w_weight (line 11):** add "leaves out one lab's 80.4335 ± 0.0094, which lies 5.8 errors higher".

## The extra numbers

- **2.221 ± 0.033, atoms 398 m apart: RIGHT** (1611.04604, 10,000 events). A public run gave 2.134 and 2.057, each ± 0.048.
- **Clusters, 2.0e-9: RIGHT.** "(2.02 ± 0.11) × 10−9 m s−2" for 20 heavy clusters, 17 times the galaxies' threshold. The paper says "there is no universal RAR that holds on all scales from galaxies to clusters". Line 15 should say "galaxies only".
- **Directions: RIGHT, both.** 4.02 (+0.07, -0.10) with growth 73.24, and 3.98 (+0.07, -0.09) with 67.74. With growth left free, a later fit gets 4.5 (+0.3, -0.4 at 95 percent, 2010.04047). So the count leans on the growth rate.
- **716.8 ± 3.8 degrees: NOT FOUND.** The paper is Rauch and others, Z. Phys. B 29, 281 (1978), and no page I opened gives it. 1407.2526 has only 704 ± 38. My memory offers 715.87 ± 3.8, which is no evidence. Don't print either before somebody reads the open book by Rauch and Werner (library.oapen.org).

## Sharper, not needed

- Dragging: 0.991 ± 0.02 to 0.04 of the law, from satellites' orbits (1910.09908). A 2026 result in Nature I couldn't open.
- Electrons' matching score, both runs: 2.38 ± 0.14 (1603.05705).

## Limits

- The particle data tables and the two chips came through a page reader.
- Not opened: the pion paper, the proton entry in the 2026 tables (I used 2409.03787), the 2003 spacecraft paper.
- I redid the hand sums in a script, and they agree with the file.
- Borrowed: every target here but line 10's 2 is known physics' own.
