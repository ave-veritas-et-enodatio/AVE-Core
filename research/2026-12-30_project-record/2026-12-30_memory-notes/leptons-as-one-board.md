---
name: Step 5 of the EE plan, the leptons as one closed board
description: Read before work on leptons as one regime, which readings watch what, or a test list
---
# Step 5 of the EE plan: the leptons as one board (2026-12-30, 21:57Z)

STATUS: done on paper and in small scripts, by thread "Map known physics onto electrical engineering", under Grant's approved plan (card tap 15:38Z). SETTLED 22:01Z: sums made blind by four other Claudes, page checked by seven more and two skeptics (`/check-step5-leptons-one-board.md`), their corrections are in. No person has checked it. No try spent. RUNG: consistency.
WHERE: https://claude.ai/artifact/6YpBG8nmSi1ZCDkzXVbReC#0ed173a1-ad21. Files `/mnt/project-files/ee-map/step5/`: `frozen-list.md`, `tests.tsv` (120 rows), `board.py`, `out_board.txt`, `out_fault_coverage.txt`, `after-the-freeze.md` (31 items).

## Result
- FAILS BY THE AGREED LINE ("any test fails"): 111 of 120 readings fit one circuit with 14 settings, nine miss by over 3 uncertainties. All nine were known and put in on purpose. NONE SHOWS A BROKEN LAW.
- The nine: 1/137 from cesium, CDF's W (each contradicted by another good meter); positronium's older split (cause measured); positronium 2S to 2P0 and the tau with one light (cause suggested); LSND, MiniBooNE, gallium twice (UNEXPLAINED, gallium hardest).
- NOT CLOSED: a board with known loads on its connectors. Without the quarks' loads 25 rows miss (33 with ways of decay into quarks), the muon's magnet by nearly 500 uncertainties. Below the pion's 135 MeV the outside borrows and gives back, no power leaves.
- THEVENIN: 13 lepton rows alone read the outside as two numbers, 0.0262 +- 0.0008 (color's load on light's line) and a top quark of 169 +- 3 GeV. The outside's own readings: 0.0276 and 172.6.
- IT DOESN'T BALANCE without quarks on a filter that grips left halves only, unless something behind the board takes the current back.
- THE ROOT OF 2 saves no setting: luck 17 in 100 (rules within one uncertainty), no reason known.

## For anyone who tests a kind of vacuum
- 15 READINGS CATCH ALL 22 WATCHED PARTS, no smaller set does: el1, el4, ps7, mu4, mu9, mu16, mu19, ta2, ta7, wz15, wz17, wz27, hi1, hi2, nu4 (names in `tests.tsv`). They cover these 22 faults only, one at a time. Five need quark numbers. A pass doesn't stand in for the other 105.
- TEN PARTS NOBODY'S ROW WATCHES, pulled one at a time: Higgs's tie to the electron, its pull on itself, the W's four-way ties, neutrinos' twist, lightest weight, third tie, own mirror or not, the weak force's part in the electron's magnet, light's first load on the tau's magnet, the filter's corner in the muon's own decay. Three are watched outside the table, three are blank in known physics.
- ONE KNOB MOVES SEVERAL: if all three leptons' ties to the Higgs move by the same share, the electron's is held to 0.8 to 1.1, alone it could be 240.
- None of the 32 parts is a cell size, a direction or a loss on the line.

## Lessons
A quarrel between two meters can hide a missing part (without the outside, rubidium's 13 uncertainties would have been blamed on cesium). A blind second sum found two slips of mine.

## Don't say
That a pass here says anything about a medium. "Closed" without the loads. "Can't be a world of their own" without the filter's condition. "Likely cause" for more than the older split.

## Energy
The particle's own weight pays: muon 105.6584 MeV in, 36.98 + 36.98 + 31.70 out; the loads are lent and given back below the pion, at the Z part of them is loss.
