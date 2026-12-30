# Step 5: everything that changed after the freeze
The list and the lines were frozen at 20:42:25Z (frozen-list.sha256). Nothing in frozen-list.md or tests.tsv has changed since. Times are UTC, 2026-12-30.

## Before anybody else's sums came in
1. First run of the board, 20:45 to 20:53Z: out_board_first_run.txt, made by board_first_run.py. 9 misses loaded, 25 closed.
2. books.py: its first run didn't close (the two-body share was squared by mistake). Mended before any number of it was used.

## After the audit thread's four readers sent their sums (21:03Z). They had only the frozen list and hadn't seen mine
3. SLIP OF MINE, found by their sums: the pairs above the Z (wz32 to wz35), closed run. My script gave the Z's part of the pull four times too much strength. Closed over full at 200 GeV was 0.973, is 0.945 (theirs 0.944). The loaded run never used that number, because those rows are read as a share of the published sum. No row changed sides.
4. SLIP OF MINE, found by their sums: the W's weight, closed run. "Published sum minus my one-loop quarks" leaves color's higher loads in and wanders over 0.1 GeV. Built up from leptons and bosons instead (closed_w.py) it's 80.336 +- 0.005 GeV, was 80.307 +- 0.02 (theirs 80.339 +- 0.005). wz1 passes closed at +2.9 (was +2.6), wz2 misses at +9.1 (was +5.7). The outside as a whole moves the W by 20 MeV only, because two pieces of half a GeV nearly cancel.
   So the first line of section 2 of the list, "take the quarks' part off with my own one-loop sum", holds for the angle and the doors, but not for the W.
5. li4 is worked out in the script (2.484), it was typed in (2.48). The energy lines at the end of board.py are gone, books.py has them.
6. Rerun: the board (out_board.txt), outside_source.py, fault_coverage.py, opposites.py. Loaded run: every number the same as before. Closed run: only the rows above.

## Newer inputs that came in too late for the frozen run. Not put in, their effect is on the page
7. The electron magnet's fifth load, 5.891(61) by Volkov (2404.00649) instead of 5.873: rubidium +2.45 and cesium -3.65 instead of +2.53 and -3.61.
8. Positronium's split, sum with one more load 203.39191(22) (1402.0876) instead of 203.39169(41): the older reading misses by 4.6 instead of 3.9, the newer passes at +1.1.
9. Gallium with the newer capture chance (2610.22219): 0.81 and 0.78 instead of 0.79 and 0.77, each +- 0.04. Misses 4.6 and 5.3 instead of 3.9 and 4.3. The same paper: the Sun's neutrinos caught in gallium come at 0.980 +- 0.050 of the sum.
10. CDF's W with newer quark tables, 80.432(16) (2607.09861): 4.4 off the sum instead of 6.9, 3.9 from the others instead of 5.8.
11. wz30: the source says -0.041(15), the list has -0.040. Pull -0.09 instead of -0.03.
12. mu4: the published reading leans on a muon weight that itself leans on muonium's split. With the list's setting it is 116592072(20). It passes either way.

## What the list left open
13. The second look gave no number for "disagree". I take: more than 3 uncertainties apart. The audit's stricter line: so far apart that no law comes within 3 of both. Cesium and CDF's W meet both lines (CDF not the stricter one with item 10).
14. "14 settings" is right for the board. The loaded run adds seven that are named in section 2 (color's load on light's line, the top's weight, color's strength, color's parts of three magnets and of muonium's split), so 21, and some more sit unnamed inside borrowed sums (weights of the charm and bottom quarks, first quark angle, hadrons in light's bounce). The order of the neutral lines' weights is a hidden 15th.
15. "Outside: none" is too kind for ps1 and mu2: through 1/137 they move by 3.6 and 7.2 MHz if the electron is set in MeV, and not at all if it's set by the first tone of hydrogen. nu14 and nu16 to nu19 use nuclei as target.
16. Parts missing from my list of 32: the Higgs's ties to the W and the Z, the sign of the second split, where the neutrinos' weights come from. No row watches the last two.
17. Luck: an honest table of 98 values has at least one miss past 3 in 23 of 100 cases. But known misses were put in on purpose, so no luck sum applies to the nine.
18. Closed on its own, the board fails 25 rows that aren't doors. In that run the second look would excuse rubidium's 13 uncertainties as a quarrel with cesium, though a real part is missing. So a quarrel between readings can hide a missing part.

## After the page went up (21:18Z)
19. Two different color loads are in use: the lattices' for the muon's magnet (mu4), the older readings' at the Z (0.02760). With 0.02769 or 0.02783 at the Z: W 0.8 or 1.1 off, the nine lepton rows' angle -2.1 or -2.3, the leptons' own reading of the load -1.9 or -2.1. No row changes sides (last three lines of out_extra_checks.txt).
20. BaBar's reading of the tau's electron door with light, worked up anew by an outside estimate (1705.03782): +1.1 instead of +3.5. The page says so; the frozen row stays a miss.
21. The page's picture comes from figure_rows.py (rows straight from the board's loaded run) and figure.jsx.

## After the check of the page (audit thread's CHECK.md, 21:46Z, corrected 21:47Z). Taken in between 21:47Z and 21:53Z, page at rev 35. No sum and neither verdict changed
22. Rechecked by me before taking them in (recheck_after_audit.py): 12 rows without SLD's beams 0.0269 +- 0.0012 and 171.5 +- 4.0 GeV, odds 0.59 (13 rows: 0.11); one knob on all three leptons' ties to the Higgs, same share: 0.83 to 1.10 at three uncertainties; gallium against the Sun's neutrinos in the same metal 2.7 to 3.3 apart; lattices against older readings 2.8 apart. By hand from out_fault_coverage.txt: 15 readings catch all 22 watched parts, no smaller set does (nine parts have one row only: el4, ps7, mu9, ta7, wz27, mu4, hi1, hi2, mu16, and six more need one row each).
23. The nine: "open" is now "unexplained", gallium the hardest. "Likely cause" stays for positronium's older split only (measured), it's "possible" for 2S to 2P0 and for the tau. CDF: one law could come within 3 of both with the newer quark tables. The causes were looked up after the sums, and the page says so.
24. "25 rows miss" without quarks: 33 with the ways of decay into quarks, 35 with two Higgs rows that the printout leaves blank.
25. "78 rows need nothing from outside" was too wide: no quark load and no quark door of their own, but six lean on quarks in another way and ten on a nuclear rate.
26. "A vacuum model could differ there and still pass" was too wide: parts were pulled one at a time, three of the ten are watched outside my table (RENO 2412.18711, electrons on protons 1806.01176, W pairs out of light 2010.04019), three are blank in known physics too. New paragraph: a medium isn't a board of separate switches. New paragraph: 15 readings as a short acceptance test.
27. "Eight of 14 settings could be ten off" is now five either way, the Z's weight upward only, two not read at all.
28. "Charge leaks away" is the filter's charge, not light's. "Can't stand alone" holds on a filter that grips left halves only, with nothing behind the board that takes the current back.
29. How the luck line was read: 17 in 100 counts rules within one uncertainty. To the letter ("as close as the real rule does") it's 0.4 in 100, which would pass the 1 in 100 line. It still saves no setting, because nobody has a reason for the rule.
30. "Given back, nothing leaves" holds below the pion only. "At the most" (reactors) is "by the newest sum". Decibels are 20 log of the share. Five of the seven outside numbers weigh one and the same curve. The two sources of color's load lie 2.8 apart.
31. With 3.5 in place of 3 the same nine miss.

## The checker's last look (SETTLED.md, 22:01Z). All taken in, page settled. No sum and neither verdict changed
32. Of the 78 rows without a quark load or door some 28 lie above the pion, 50 below it. Eight of the 78, not six, lean on quarks in some other way: ATLAS read wz10 and wz11 from top-quark pairs (2007.14040, 2403.02133, both opened by me).
33. Of the 13 rows behind the Thevenin numbers FOUR lean on quark events, not one: wz17, and wz12 to wz14 through color's peak at the Z.
34. Four settings of 14, not five, could be ten uncertainties off unseen. The atoms' recoil (el1, el2) weighs the electron to 1.6 parts in 10^10, twice as finely as its setting. It hid only because those rows are written as 1/137.
35. The 15 rows as an acceptance test: they cover these 22 faults only, one at a time and as big as I made them, five need quark numbers, a pass doesn't stand in for the other 105.
36. If one knob adds EQUAL AMOUNTS to all three ties to the Higgs, the electron's could still be 100 times off. 0.8 to 1.1 holds for equal shares.
37. Root of 2, luck to the letter 0.4 in 100: a true rule would land that near only 1.6 times in 100 (0.02 of an uncertainty), so I don't count it.
38. Rubidium 2011 lies nearer to cesium, but it's eight times rougher, and its group names effects it had missed then (CODATA 2022, 2409.03787).
