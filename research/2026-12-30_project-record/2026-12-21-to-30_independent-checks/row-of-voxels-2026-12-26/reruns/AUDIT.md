# Rerun and trace audit: seams, row-end, 9PJ result note, section 9CU

## Reruns

| Set | Script | Ran | Matches saved |
|---|---|---|---|
| seams | all 18 calls of sm_all.sh, one after another | 18 of 18, no errors | 18 of 18 byte-identical |
| seams | sm_picture.py | no (picture) | - |
| row-end | ledger, swap, match x3, cross x4, light x11, seam x10, half x33 (incl. three 48s), both x9, rule pairs/star/free x22, brink x22 | all, rc=0 | byte-identical |
| row-end | re_short.py x20 | 4 of 20 (kelvin 0, 1; flat 0, 1), then stopped for time | the 4 identical; 16 not rerun |
| row-end | re_picture.py | no (picture) | - |
| row-end | re_sum.py on the SAVED outputs | yes (re_sum_saved.txt) | gives 13 hold, 6 fail as the note says |

In all 122 rerun row-end JSON files are byte-identical.

## Q2079 to Q2097

The 19 quoted lines in the result note are word for word those of the test note (script comparison). Each verdict follows clause by clause from the saved numbers.
Could it have failed: Q2079 yes; Q2080 yes, but the rule for reading a row was settled after the numbers (by the film sign alone, 9 of 10 Kelvin rows and 8 of 10 others would count as half a unit and the line would FAIL; the note does say the reading came after); Q2081 failed; Q2082 yes; Q2083 failed; Q2084 yes; Q2085 hardly; Q2086 yes; Q2087, Q2088, Q2089 hardly; Q2090-Q2093 failed; Q2094 yes with contacts, hardly without; Q2095 yes on foams without order (Kelvin's value was already known from the second reader); Q2096 yes; Q2097 hardly.

Order in git: 47b4f5411 04:50:48 (Q2079-86), 80810c53f 05:21:27 (Q2087-89), scripts and outputs 5d6b3609 05:43:55, 8112ff91f 05:58:37 (Q2090-93), e279681d7 06:12:45 (Q2094-97; also rewrites one by-hand paragraph, a sign corrected), new scripts and outputs first committed in f82e1974 06:43:39. So each test note was committed before the outputs it fixes. Git cannot show that nothing was run uncommitted beforehand. Q2090 restates a finding of the second reader that was in hand when it was fixed.

## Faults

| # | Sev | Where | Fault | What the files say |
|---|---|---|---|---|
| 1 | medium | 9PJ s.4 table, "three units ... with exclusion: add" (also 9CU table) | Not so on lopsided seams. The 3 in 100 caveat is given for the other column only | rings.txt part 2: with exclusion 0.10 to 1.0 of the sizes. Recount (s3.py): 13 of 100 seams under 0.9, 6 under 0.5, median 1.0 |
| 2 | medium | 9CU "Why (by hand)": "something left only if S odd and exclude, or S even and don't", "each order cancels against the same walls in reverse" | For S=3 the cancelling is not exact, though the rows are those of 1987 | rings.txt: without exclusion up to 0.028 (all 100 seams above 1e-9). The table says "to 3 in 100"; the argument does not state a condition. "Exact it is for rows of 1987" holds for one unit (and 2, 4), not 3 |
| 3 | medium | 9CU "By numbers": "the six orders add up in full where they should ... Rings of five do the same" | Rings of five do not add up in full, and fail badly for three units | rings.txt: one unit, exclusion 0.92 to 0.936 (not 1); two units without exclusion 0.43 to 0.79; three units with exclusion 0.0017 to 0.34 |
| 4 | medium | 9PJ s.5: "on any whole voxel exclusion wins (Q2094)" | Needs move strength squared proportional to wall area (and weak moves, two-wall loops, no contacts). With walls alike it does not follow | Counterexample by hand: a shallow square pyramid (faces at 20 degrees plus base). Area-weighted normals add to zero, unweighted cosines over pairs add to +1.31, so equal strengths favor NO exclusion. Numerics show it only for the voxels of the 21 foams tested |
| 5 | medium | 9PJ s.5: "Mine has two kinds and gives 0.17 to 0.18" (Kelvin) | True for walls alike only | rule_free_kelvin_alike 0.184 (finer mesh 0.174); rule_free_kelvin_area 0.134 (0.128) |
| 6 | medium | 9PJ s.5: "the second reader gets 0.096 steps" | Cannot be traced in the saved outputs of these sets | Nearest: seams/out/vacuum.txt 0.0922 at price 14 |
| 7 | medium | 9PJ s.9: "first eleven lines: all 9,089 numbers" | Count cannot be reproduced; no second-run files saved | Saved JSON for those lines: 8,904 numbers (8,966 counting true/false). 7,009 and 2,420 do reproduce |
| 8 | medium | 9PJ s.4/s.11, Li and others (1312.3922): "rows of whole units on a net with triangles need every bond to be given a direction" | Quote is right (sec. II A); the triangle condition is not in the source | The paper says it for square and honeycomb (no triangles) as well as kagome |
| 9 | medium | 9CU "Not new": Wang, Nahum, Senthil: ties "need a direction on a net with odd rings" | Source orients fcc links because the singlet is antisymmetric; it does not tie this to odd rings | As read through a page reader; fcc does have odd rings |
| 10 | low | 9PJ s.4: Normand and Nussinov, "loose halves come out as things that exclude" | Unstated condition: their model is made of electrons, so exclusion goes in at the start | Authors: follows from electron statistics / dimer background |
| 11 | low | 9PJ s.4: "at least 2.4 steps there, 461 J" | Lower bound rounded upward | 2.381 steps (461 J is right for 2.381) |
| 12 | low | 9CU ledger: "644 J at each wall" | Rounding; 9PJ says 645 | ledger.json 644.53 |
| 13 | low | 9CU "to 1 part in 100 or better"; 9PJ s.8 "within 1 in 100" | Widest window is 1.3 in 100 | balance.txt "lower from 0.9868 to 1" |
| 14 | low | 9PJ s.9: "same size to 1 in 200 for gentle moves" | "Gentle" means moves of 0.1 only; at 0.3 they differ by up to 5 in 100. Worst at 0.1 is 0.55 in 100 | rule_star.json |
| 15 | low | 9PJ s.7: "What stands 28 steps up in Q2088" | Q2088's ten foams give 29.3 to 31.5; 28 is Kelvin's foam | match_count.json |
| 16 | low | 9PJ s.2 Q2080: "on one a film run backwards twice says plus" | Film says plus on three of the twenty rows; two of them are filed under "two minds" | half_flat_4_4, 7_7, kelvin_6 |
| 17 | medium | 9PJ Tags: "fades over some six voxels" | Not traced in the saved outputs of this step (may come from the note of 24 December; not checked) | - |

No high-severity fault found: no headline number differs from its output.

## Sources opened

| Source | Says what the note takes from it? |
|---|---|
| arXiv 0909.4059 | Yes. Section III.B "Inversion symmetry of a ring", quoted sentence present; even S is even |
| arXiv 1501.01047 | Partly (fault 9) |
| arXiv 1312.3922 | Quote yes; "net with triangles" no (fault 8) |
| arXiv 1503.07271 | "spinons are fermions" yes; condition omitted (fault 10) |
| arXiv 1505.03520 | Yes: Table 1 has Kramers-doublet boson and Kramers-doublet fermion charges (E_bT, E_fT) in U(1) liquids. "Half unit" there means Kramers doublet |
| cond-mat/0302460 | Yes: equation 4 is the hopping-operator test of exchange statistics |

All read through WebFetch's page reader, not by eye.

## Not checked
Pauli 1940 and the PDG page; 16 of 20 re_short runs; the second reader's scripts and "I ran five of them"; "found twice" times and the third lane's files; figures 9CU takes from section 9CL by hand; the pictures; figures in 9PJ s.10 taken from section 9CN.
