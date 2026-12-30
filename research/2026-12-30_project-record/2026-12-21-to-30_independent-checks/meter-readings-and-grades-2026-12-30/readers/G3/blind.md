# G3, blind part. Written before opening src/. Only RULE.md, KINDS.md and lines-as-measured.tsv were read.
Made-up kinds were put through R3 with cases.py (own script). Statements marked (memory) are not looked up yet.

1. Not looking is rewarded in one count and punished in the other. A kind that was never worked gives 16 open, 0 fails.
   A kind that was worked and missed one reading in each line gives 16 fails even if the other 40 readings came out.
   So "fails" counts looking, and a count of lines met counts looking as well. Neither says how good a kind is.
2. "By hand" holds four different things: one of seven met and six open; six of seven met and one open; all met with a trim
   of a percent; all met with a trim of 1 in 10^18. In my test the kind with 16 readings met and the kind with 42 readings met
   both give "by hand" 14 times. An unknown and a known trim must not share a word.
3. A kind that writes in all 26 numbers and has no law of its own gets "put in" on all 16 lines and never fails. R2 says "a value is met if the
   kind has a setting for it", so a setting for every value is a pass for every value. Ten of the 56 readings set a number
   (ohms, dark_level, electron_weight, muon_life, z_weight, proton_weight, muon_electron, tau_electron, swap_short, swap_long)
   and no kind with a setting can miss them. Line 13 is four settings and one count. Line 7 is one setting and one form.
4. Trim size isn't recorded. Hand should carry the number of digits.
5. Lines have 1 to 7 readings. A line with 7 has seven chances to fail and to hold an open one, a line with 1 has one. "Comes out" is far
   harder on line 9 than on line 15.
6. R4 lets a kind that lacks something skip readings. Without gravity these fall away: ohms_near_mass (2), gravity_rest_2 (3),
   sun_depth and dark_level (6), the two on line 14. So a kind without gravity can get a better word on line 3 than a kind with it.
   The number of readings asked must be printed with the mark.
7. R9 has gaps. It doesn't say what happens if a summand fails. Its list of summands is short: the magnet at 1.3e-13 needs the muon's loop
   and the strongly held particles' loop, each some 2e-12 (memory), so lines 12 and 13. Hydrogen at 10 Hz of 2.5e15 needs the proton's reach (some 1e6 Hz,
   memory) and its weight, so line 12. Both sums use line 3. And R9 counts a miss on line 2 again on line 8, against R4 "one miss, one line".
8. ohms and magnet are not two readings: the CODATA value of 1/137 that ohms rests on is fed by the electron's magnet (memory, to check).
9. No rule says how many errors make a miss. one_sided sits 2.6 errors from its target, clocks_up 1.5, sun_depth 1.3.
   With a cut at two errors every kind that says "one" fails line 11.
10. Versions mixed (R5). A kind whose version for line 9 can't have line 6 gets both marks in one column. Nothing in nature is that kind. "The box says so"
   doesn't reach the count. A count of lines needs one version, or the largest set of lines that one version holds together.
11. Lines 15 and 16. By R2 known physics as it stands fails line 15 (seen matter plus Einstein's law pulls too little) and, unless the start value is a
   setting, line 16. By R2 with a start value it's "put in". Either way it isn't open. dark_level is the same sort of number and does get a setting.
12. R1 says a line asks for nothing a meter doesn't show, but 12 readings are "fit" and lean on the smooth kind's own theory (dark_level says so).
   This favors kind 1.
13. R6: the noise of space growth has a bill in energy. old_light_lost and old_light_curve read light, dark_level reads energy. If noise carries
   energy, dark_level reads it, so R6 is not free of a meter by its own wording.
