# Provenance audit (slice: provenance)

## Pair table (UTC, December 2026). "later" = number of later commits touching the file
| note | freeze commit, day time | result commit | min | prereg later | result later | earliest saved script/output (copy time, upper bound) | own expectation |
|---|---|---|---|---|---|---|---|
| 12-21 contact-pattern-medium-lock-and-mass | 5a1d04d7 22 00:23:50 | 52d6a90d 22 00:45:08 | 21 | 0 | 0 | lock/ 12-22 00:45:09 | 8/8 met |
| 12-21 contact-pattern-medium-wave-and-charge-count | 54e6b0ec 22 00:01:01 | 5a96f218 22 00:17:09 | 16 | 0 | 1 | contact-pattern/ root 12-22 00:12:08 | 6/7; E5 wrong |
| 12-21 derivation-01-attempt-2-non-handed-nets | 18c9e3a5 21 21:00:06 | 68221ef9 21 21:15:55 | 16 | 0 | 0 | derivation-01/d1b* 12-21 21:10:30 | 4/5; E1 wrong |
| 12-21 derivation-01-small-signal-wave-equation | 9740d9a2 21 18:29:18 | d059689f 21 20:57:09 | 148 | 0 | 1 | derivation-01/ 12-21 20:56:05 | E2 partly wrong, E4 wrong in part |
| 12-21 derivation-02-first-nonlinearity | 8d179eda 21 21:25:16 | 71bb4a91 21 21:34:03 | 9 | 0 | 0 | derivation-02/ 12-21 21:30:35 | E3 wrong, E5 partly |
| 12-21 derivation-03-far-field-of-a-winding | e5b4f7b8 21 21:39:53 | 085df3c9 21 21:59:33 | 20 | 0 | 0 | derivation-03/ 12-21 21:53:53 | E3 wrong, E4 partly |
| 12-21 derivation-04-turning-lock-run | 9fa47ea3 21 22:43:43 | 09eda82c 21 23:10:51 | 27 | 0 | 0 | derivation-04/run/ 12-21 23:04:30 | X3 partly, X5 wrong, X1 partly |
| 12-21 derivation-04-turning-lock | a1169abc 21 22:04:40 | f4da07c6 21 22:12:44 | 8 | 0 | 0 | derivation-04/ 12-21 22:10:34 | E1 wrong |
| 12-22 contact-pattern-medium-a-spin-on-each-sphere | 1d65bcbd 22 21:16:15 | bedb1826 22 21:46:03 | 30 | 0 | 0 | spin-sphere/ 12-22 21:37:46 | met; B5 failed not the way foreseen |
| 12-22 contact-pattern-medium-back-reaction-of-light-on-the-moving-unit | ce9c7ec3 22 17:17:10 | 38f2e008 22 17:28:57 | 12 | 0 | 0 | backreact/ 12-22 17:20:19 | third expectation missed (B4 failed) |
| 12-22 contact-pattern-medium-one-angle-on-each-sphere | 0d648e1f 22 13:44:20 | 58348c1d 22 13:57:37 | 13 | 0 | 0 | sphere-angle/ 12-22 13:57:11 | outcomes met; s value wrong |
| 12-22 contact-pattern-medium-ring-signs-other-than-rest | 3deeb3d1 22 20:39:47 | cdbdcbb4 22 21:03:12 | 23 | 0 | 0 | rings/ 12-22 21:00:33 | as leaned; one thing unforeseen |
| 12-22 contact-pattern-medium-small-cluster-exact-levels | 56bf681c 22 16:35:19 | dd1266b5 22 16:44:15 | 9 | 0 | 0 | cluster/ 12-22 16:41:21 | R8 missed (and R1 by letter) |
| 12-22 contact-pattern-medium-spin-one-half-two-places | 51f349bf 22 14:28:52 | 0fa4a5ef 22 14:38:34 | 10 | 0 | 0 | spin/ 12-22 14:33:47 | 9/9 met |
| 12-22 contact-pattern-medium-the-sign-that-gives-exclusion | 5a62e2f0 22 17:52:58 | 13b4d7b1 22 20:28:33 | 156 | 0 | 1 | sign/ 12-22 17:55:12 | all met |
| 12-22 contact-pattern-medium-whole-turns-and-h | 306896f2 22 10:26:13 | 716be53b 22 10:35:17 | 9 | 0 | 0 | whole-turns/ 12-22 10:35:08 | 7/7 met |
| 12-22 published-results-for-media-of-this-kind | 25fe1103 22 16:47:17 | a2071412 22 17:13:15 | 26 | 0 | 1 | survey/ 12-22 17:05:42 | S5 one of two parts wrong, S6 partly wrong |
| 12-22 what-law-gives-the-big-ratio | afd77960 22 23:27:39 | 2d38d86e 22 23:38:03 | 10 | 0 | 0 | big-ratio/ 12-22 23:33:45 | all outcomes met (many declared known); 2 figures wrong |
| 12-23 a-ring-that-can-slip-alone | 262e501e 23 00:48:08 | 2c228c73 23 01:03:12 | 15 | 0 | 0 | ring-alone/ 12-23 00:59:16 | outcomes met; C3 figure x1.9 and G4 band wrong |

## Checks done
- All 19 preregs: one commit each; all 19 contain a written expectation section. Later result commits (4 files) are pure additions.
- Every quoted frozen test in every prereg reappears verbatim in its result (cmp.py, lab.py); no test dropped, added, renumbered or re-thresholded. Label sets match.
- Verdicts against tables: consistent except small-cluster (F2). Spin-on-each-sphere B5 was failed against the letter of the frozen procedure (disclosed, goes against the claim). derivation-04 run reports the frozen label "stands" and says it does not believe it (disclosed).
- No saved script or output is older than its freeze commit.
- Reruns in WORK/rr (copies): sign sg_algebra (args 4 5), sg_levels, sg_extra: identical JSON. big-ratio br_tests identical; br_extra differs in the sign of one tied pattern. ring_tests: fails as saved; after adding br_dress.py and changing paths, verdicts and costs reproduce, minor counts and tied patterns differ.

## Findings
F1 (medium, unverifiable): "before anything was computed" cannot be shown. Commit times are the session's own clock; reflog holds only a clone; file times are batch copies (upper bound only). derivation-01 attempt 2 result line 12 says "before anything was computed" while prereg line 49 and result line 66 disclose geometry checks run before freezing.
F2 (medium): small-cluster verdict. Prereg line 186: all of R1-R5,Y1,Y2,M1-M3 must hold, otherwise NOT ALL STAND. R1 failed by 2.8e-9 against 1e-9. Result (title, line 32, line 91) and CHARTER line 274 report THE EARLIER NUMBERS STAND; expectations section says "R1, R2, R3: as expected". Disclosed; substance is a rounding slip.
F3 (medium): saved outputs with no saved script: spin-sphere/sp_b_extra3.json, sp_b_extra4.json (their figures are in result §5 table and §6 "lower by 0.00034 at 0.026"); rings/rs_table.json (sole saved source of the §3.1 row 0.033 0.013 0.021 0.045 0.007 0.027).
F4 (medium): scripts not rerunnable as saved. ring-alone/ring_tests.py imports br_dress from /tmp/calc/eom (not in ring-alone or eom folders) -> ModuleNotFoundError; ring_extra*.py, cl_hub.py, d4r_{show,static,tip,valid}.py also hard-code /tmp/calc.
F5 (low): ring_tests minor test not reproducible: stored B1_500 gcd 1 after 7 minors; rerun gcd 2 after 12, passes by fallback. C2/D1/E2/F2 minor counts differ. All "holds" unchanged.
F6 (low): 7 of 19 result notes name no script file (spin-on-sphere, back-reaction, ring-signs, small-cluster, sign, big-ratio [folder only], ring-alone); several non-result notes cite "one short script" without name.
F7 (low): derivation-01 and derivation-02 folders hold scripts only, no saved outputs.

## Expectation tally
4 of 19 pairs with no miss at all (lock-and-mass, spin one-half, sign, whole turns); the other 15 record at least a partial miss, wrong figure or unforeseen feature. In big-ratio and ring-alone many "expected" outcomes were declared already known before freezing (prereg §6), so their match carries little weight.

## Limits
Did not rerun most scripts (those loading the repository's operators were deliberately not run; derivation and toy scripts not run). Did not check result numbers against outputs beyond those above. Did not list derivation-04/run/runs originals. Timestamp check used originals in the listed folders only.
