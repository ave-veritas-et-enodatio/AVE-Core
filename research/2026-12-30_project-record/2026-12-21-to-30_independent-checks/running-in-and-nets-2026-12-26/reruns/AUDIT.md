# Rerun and trace check of handing/ (Q1777-Q1799) and netlist/ (Q970-Q982)

## Reruns
All 8 handing runs and all 29 netlist runs (15 scripts, counting seeds and settings) ended with code 0.
Every saved JSON is byte-identical; every saved text output is identical, or differs only in the "[N s]" timing stamps.
Picture scripts left out. Script copies are under tree/ (rerun/ is a link to it); untouched copies are in saved/; logs in logs/.
Not in the package as handed over, taken read-only from ave-core commit 31302e4a: yield/yi_common.py, src/ave/core/constants.py
(yi_common imports it; only constants were loaded, no engine code), alike/beats.py. Without them the handing scripts and nl_phases cannot start.
The saved scripts and outputs equal the ones in commit 31302e4a; both result notes and both test notes equal the committed files.
Test notes: one commit each (00d2b465 00:22Z, 77ba2ec4 00:25Z), not changed later; scripts first appear in 1328307c (00:42Z) and c2a0da7b (00:51Z).
Git shows commit order only; it cannot show that nothing was run before. All 23 quoted "Frozen" lines equal the test note letter for letter.

## Faults
| id | severity | where | what the note says | what the outputs or scripts show |
|---|---|---|---|---|
| F1 | high | nets.md s8, Q979 | "Fails in its last words. The three shares hold for two ways of turning back out of three." | The fixed line asks "to 1 part in 10^4 for slow waves". In the two passing ways light is off by up to 29 parts in 10^4 (0.498529 against 0.5), also 7, 1.3, 1.2; the half by 1.2 and 1.05. nl_verdicts.py accepts 40 parts (4e-3). |
| F2 | medium | rule.md Q1787 | "of all nows with the same far time the one with the most room has this strength, off by at most 7e-12" | 7e-12 is the relative error of the RADIUS (r[1]/r[0]-1 in hd_lines.py). Strengths in second.json differ by up to 4.9e-11. The check is on single shells (strengths 2.50, 1.80, 1.50, 1.36), not on the second-shell flow. |
| F3 | medium | rule.md Q1787 and s4 | second shell with a tenth brings the strength to 1.2100 times, Holds | hd_shell.py takes the final strength to be the full one and divides by FULL*M1^2: the ratio is 1/M1^2 by algebra and could not fail. |
| F4 | medium | rule.md Q1789 | "stars at rest and the whirl come out at every setting but nought" judged Holds | hd_lines.py checks only strengths. dial_output shows the drift beside a moving mass changes with the setting (4.0 u v at light speed, 53.5 at 0.1 c, against 3.5); the note does not say so. |
| F5 | medium | rule.md Q1789 | "each found in two ways" (includes 1.299 without end of speed) | hd_dial.py: for cs >= 50 (200 c and no end) the "second way" is a copy of the first. |
| F6 | medium | rule.md Q1783 and s3 | "At six places taken by chance ... down to 3/4 of the edge's radius" | The six places are at r = 2.63 to 7.77 m. None is inside the edge (2 m), so 1.5-2.6 m was not tried. |
| F7 | medium | rule.md s6 | "clocks see none to 14 parts in a billion" | Source: 14(11)e-9, so 14 is the central value. hd_dial.py uses 14+2*11 = 36e-9 for 8.5 millionths, 199, 1e4-1e5. The text never says 36. With 14 the limits would be 2.6 times tighter. |
| F8 | medium | rule.md Q1778, Q1799 | "the rate of swelling obeys the same equation, whatever its price"; "at every place tried the numbers are the standard theory's, to 1 part in 1e6" | Q1778 second clause is a literal True in hd_lines.py, with no derivation in any output. Q1799 check is one star pace and five bending places. |
| F9 | medium | rule.md Q1793 | Holds | Last clause ("for real holes they pile up before it") is not worked by any script; the note says it rests on an argument and a paper that leaves it open. |
| F10 | medium | rule.md s1 | "Whatever falls, the drain ends at one strength"; strength is distance times inward momentum | True for round, non-turning collapse, which is all that was tried. s4 says "exact in round shapes"; s1 does not. |
| F11 | medium | nets.md s1, s3 | "At rest a voxel still finds its own last and next beat 95 times in 100"; "No setting hides it either" | 95 is at a beat of 1.0 spacing only. nl_tell2.txt has a beat of 1.9 where the plain rule finds 4 in 100 (chance 6); the note's table stops at 1.5. The fitted rule was not run at 1.9. |
| F12 | low | rule.md s5 | "From the edge to there a voxel's own clock runs 1.187" | Only for voxels passing the edge late. shell_output: 1.153 for one that stood at 2 m, 1.182 at 3 m. |
| F13 | low | rule.md Tags | "near a hole up to a third of light's speed" | Only once settled. Strength at the edge passage reaches 1.99 (0.99 c shell), that is 0.50 c. |
| F14 | low | rule.md Q1785 | "those let go close by come to it from below" Holds | The ball let go at 5 m comes from above. "Close by" was not defined in the line; the boundary (shells at 2.5 and 3 m) was set in the check. |
| F15 | low | rule.md Q1780 | line says up to 8/9, Holds | Tested up to 0.88 (said in the note). |
| F16 | low | nets.md s6 | "87 to 308 further waves stand still" | 87 to 308 are totals; without the 2, 4 or 6 uniform fields it is 85 to 302. |
| F17 | low | nets.md s4, Q973 | tie through three "is 0.0052 x^3" | At small swing. nl_phases: 0.00497 at swing 1.0, 0.00470 at 1.6. |
| F18 | low | nets.md title and s1 | "Three nets in good order can not tell" | The table's column says any wire can become any other on all six (and four ports). The three are those that also give light one number and are their own mirror image. |

## Traced
All other figures in the short parts, tables and verdict lines of both notes are in a saved output or follow by simple arithmetic
(0.325 = 1.299/4; 0.904 = 1.299/1.4375; +-0.348; 2 per cent = 0.029/1.5; 1,800 J = 2 x 903) or are quoted from earlier sections,
found in living/WHERE-IT-STANDS.md (2,000-2,900; 62.6 MJ; 3.3e19 J; 36 m; 0.07-0.13; 0.32; 1.14-1.19; 0.21; 5.4e-30; 1.3e-32; 1.96) and,
for the 0.92 fold, in running_in/lines.json of ave-core (0.9186). eq_axiom_5.tex:98 has "owed, not held".

## Published sources (WebFetch, stored copies)
- 0804.1145: quoted sentence is there.
- hep-ph/0311312: quoted sentence is there.
- 2603.19020: no sentence quoted; 1.92e-23 eV at 90 per cent is there.
- hep-th/0105267: both sentences there (the first one continues past the quoted part).
- 2103.00929 (ar5iv): "perfect agreement with general relativity" and "regular universal horizon" are there.
- 2010.06620: no sentence quoted; 14(11)e-9 is there (see F7).
- Also checked: 2508.03106 ("evolution becomes indeterminate"), pos.sissa.it/043/006 ("send information from inside a black hole"),
  hep-th/0609150 (soap films), gr-qc/0605006 ("locally or globally"), 1310.4143 (1.5M, from above): all there.
- 2609.30482 Lemma 5.2 lists nine groups credited to Dade; "six in one piece" not seen on the part read.

## Could each line have failed?
"Yes": a computed number could have come out otherwise. "Little": a closed or published formula known beforehand. "No": identity, hard-coded, or only cited.

- Q1777 little. Q1778 no (second clause hard-coded). Q1779 little (arithmetic; first clause not judged by any check).
- Q1780 little (v = 0 part cannot fail). Q1781 little (3.5 and 4 known). Q1782 little. Q1783 little (failure possible in principle; test note calls it mostly identity).
- Q1784 yes (the 5-12 time). Q1785 yes for balls and side; the common end value little. Q1786 yes for balls; for shells strength and pace folds come from the same data.
- Q1787 no for 1.21 (F3); existence of the approach could fail. Q1788 yes (it did). Q1789 little (4.00, 1.299 known; 1146 open). Q1790 yes (it did).
- Q1791 little. Q1792 little (balance and mass are by construction). Q1793 yes for the sizes, barely; last clause not worked.
- Q1794 no. Q1795 no (hard-coded; rests on letters for slow stars and print). Q1796 no (cited). Q1797 no (cited and identity). Q1798 little (only three numbers checked; "light speed passes stars, whirl, holes" and "count and beat passes all" not checked). Q1799 little.
- Q970, Q971 little (known group theory). Q972 little. Q973 yes (failed in one number). Q974 yes for the odd-side shares; 7 of 10 is a count. Q975 yes.
- Q976 little. Q977 no (arithmetic). Q978 yes (lengthwise clause). Q979 yes (failed). Q980 yes. Q981 little. Q982 yes in principle, but a judgment from a table with unworked cells; no script.

## Not checked
The physics. Picture scripts and pictures (only the text of nl_picture.py was seen). Figures inside the two PNGs. Whether the earlier sections the notes quote are right.
