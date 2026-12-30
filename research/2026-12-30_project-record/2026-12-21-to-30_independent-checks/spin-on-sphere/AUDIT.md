# Independent audit — "A spin on each sphere, in two readings" (key spin-on-sphere)

Auditor's folder: `/home/user/audit/run2/spin-on-sphere/`
Frozen note: `research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_prereg.md` (commit `1d65bcbd`, 21:16:15Z)
Result note: `research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_result.md` (commit `bedb1826`, 21:46:03Z)
Saved scripts and outputs: `/home/user/audit/saved/contact-pattern/spin-sphere/`

## Bottom line

Both headline lines of the result hold in my own, separately written work.

- Reading A ("a spin on each sphere gives the sign rule exactly and adds only idle states"): all six tests A1-A6
  hold, on both blocks, with my own net and my own operator algebra. Most of these passes are mathematical
  identities of this class of model, not tests that could have failed; A1 and A6 are the two that carry information.
- Reading B ("a two-state unit that turns at each contact does not leave only points at the top of a filled sea"):
  the checks B1-B4 hold; the claim test B5 fails. I reached "B5 fails" on my own, for the same reason the result
  gives, before opening the result: at half filling, for 28 turning angles, the meeting points sit at two different
  levels, +e and -e, so the filled level stands above the empty one; at the 29th angle the meeting points are not isolated.

The result is honest about the one awkward point: its own sea script decides "surface" on the grid only, so the
stored verdicts for those 28 angles read "meet, isolated points only", and by that script alone B5 would pass. The
result says so in plain words, gives both summary lines, and counts B5 as failed. That agrees with my reading.

Three small discrepancies, none of which changes a verdict (D1-D3 below).

## What I did, in the order the audit required

### Step 1. Read the frozen note
In full. For definitions only I also read the earlier frozen notes: the-sign-that-gives-exclusion (sign rule, star of
four, markings), ring-signs-other-than-rest (the sea rules this note incorporates by reference), one-angle-on-each-sphere,
small-cluster-exact-levels (star of four, exchange identity), wave-and-charge-count (net, rings, cells).
I did not open the result, the saved scripts or the saved outputs at this stage.

### Step 2. My own work (folder `own/`)
Everything was written from scratch. Nothing was imported from the repository; the repository engine, solvers and test
suite were not run.

| file | what it is |
|---|---|
| `own/mynet.py` | srs net from textbook coordinates (Wyckoff 8a of I4_132), contacts by nearest-neighbour search, all ten-rings of the infinite net, cells as triples of rings whose contacts cancel in pairs; closed blocks of L^3 body-centred repeats; both hands |
| `own/readA.py`, `own/readA_log.txt`, `own/readA_out.json` | exact algebra for A1-A4 and A6 (sign power of i, whole-number powers of X_c, Pauli string as bit masks); all 6 axis assignments x 2 hands x 2 blocks = 24 runs |
| `own/optest.py` | unit test of that algebra against dense matrices (6000 comparisons, 0 mismatches) |
| `own/a5_star.py`, `own/a5_out.json` | star of four: 10-level sign-rule matrix (two markings), 160-level matrix with spins (6 axis orders), and the map V as an explicit matrix |
| `own/readB.py` | 8x8 level matrix of reading B |
| `own/seaB.py`, `own/seaB_grid.json` | 240 angles x 13,824 grid points: B1, B2, B4 and the grid overlaps for n = 1..7 |
| `own/b3.py` | B3 on both hands, quarter turns about all three cube edges |
| `own/seaB_refine.py`, `own/seaB_refine.json` | off-grid search for the top of level 4, bottom of level 5 and least difference at the 29 grid-clean angles |
| `own/explore2.py` | direct evaluation at the found wave vectors, line scans along the body diagonal, uniform grids of 48 and 72 a side |
| `own/meetB.py`, `own/meetB.json` | the frozen point tests (isolated / straight / one speed) at every meeting point of the 29 angles |
| `own/extras_check.py`, `own/lowest_check.py`, `own/extraB.py` | my check of the result's "extra" statements (after step 4) |
| `own/a6_more_blocks.py` | extension beyond the frozen scope: A-tests on blocks of 3 and 6 repeats a side |

My verdicts on all thirteen frozen tests were written to `own_verdict.md` before step 3 (one count in it, "23 angles",
was corrected to 24 from my own tally, still before step 3).

### Step 3. Rerun of the saved scripts (folder `rerun/`)
Copied and run unmodified. Fresh output against saved output, every number, relative tolerance 1e-9:

| script | runs | fresh vs saved | time |
|---|---|---|---|
| `sp_a.py` -> `sp_a.json` | yes | 0 differences | 13 s |
| `sp_b.py` -> `sp_b_levels.json` | yes | 0 differences | 48 s |
| `sp_b_sea.py` -> `sp_b_sea.json` | yes | 0 differences | 4 min 22 s |
| `sp_b_extra.py` -> `sp_b_extra.json` | yes | 0 differences | 35 s |
| `sp_b_extra2.py` -> `sp_b_extra2.json` | yes | 0 differences | 16 s |
| `sg_algebra.py`, `br_dress.py` | helper modules, imported by the above; not run on their own | - | - |
| `sp_b_extra3.json`, `sp_b_extra4.json` | **no saved script writes these** | cannot be rerun | - |

`sp_b.py` also writes a 212 MB array `sp_E.npy` that `sp_b_sea.py` reads; I regenerated it, used it and deleted it from
my folder afterwards. None of the scripts of this item imports `corpus_loader.py`; the net comes from `br_dress.build`,
which uses the same coordinates and the same hand as my builder, so turning angles carry the same sign in both.

Reading the code critically:

- `sp_a.py` computes what A1-A6 ask. All pairs are checked, not samples (through 0/1 matrices, spot-checked against
  the operator class). No tolerance is loosened, nothing is hard-coded, no exception is caught. The exchange test is
  run for one ordering per sphere (I ran all six). The cell product is built chain by chain, which cancels by
  construction; see step 5.
- `sp_b.py` computes B1-B4 as frozen. B3 uses the quarter turn about one cube edge only and four angles drawn by a
  seeded generator (178.5, 123, -171, -1.5 deg); it includes a control turn that is not one of the net's (levels differ by 1.24).
- `sp_b_sea.py` is where care is needed. Line 15 returns "surface" only on the grid overlap. In the "meet" branch it
  never refines the top of the filled level or the bottom of the empty one. The ring-sign rules, which this frozen note
  says apply, do call for that ("the highest n-th and lowest (n+1)-th levels are sought the same way"). So the stored
  field `isolated_points_only: true` at 28 half-filling angles is not the physical verdict. The stored `meeting_level`
  values do show the problem (two values of opposite sign at every angle), and `sp_b_extra2.py` tabulates it
  (`filled_above_empty_by`). The result uses that table. See D1.

### Step 4. The result, claim by claim
See the table in "Verdicts" below. Every figure I checked in sections 0-6 of the result is the figure in the saved
outputs. The thirteen frozen test lines in the result's section 1 are character-for-character those of the frozen note
(checked by script), the thresholds are the frozen ones, and the frozen note is unchanged since commit `1d65bcbd`
(`git diff` empty). The three summary lines used are the frozen ones.

### Step 5. Which passes could have failed
| test | kind of pass |
|---|---|
| A1 | Real but small. It asks whether an assignment of axes exists that repeats with the net. It does: exactly 6, all one pairing of the six kinds of contact with the axes relabelled. "A contact carries one axis at both ends" is true by construction. |
| A2 | Identity once A1 holds: two products of the same Pauli axis on two spheres anticommute exactly when the contacts share one sphere with different axes. Any three-valent net with such an assignment gives this. Checks bookkeeping only. |
| A3 | Identity once A2 holds (ring product commutes with every contact term; three mutually anticommuting hops give (-1)^3). |
| A4 | By construction: the three ring variables are built so that shared chains cancel. |
| A5 | Forced by the frozen pencil map V, which I re-derived by hand and confirmed as an explicit 160x160 matrix (V H_sign V^-1 - H_A = 0 exactly). The numerical comparison can fail (against the unsigned levels it differs by 1.0e-3), so it does test the code. |
| A6 | Real test. The sign over a wrapping sheet is fixed by the net and the block but was not known in advance. It is + in all 168 products I formed (7 classes x 2 blocks x 2 hands x 6 assignments), and also on blocks of 3 and 6 repeats a side (my extension). |
| B1, B2, B4 | True by construction for any hop of this form (unit 2x2 turn per contact, three contacts per sphere, time reversal kept). Code checks. |
| B3 | True for any hop built from n.sigma on a net that has these turns. Code and symmetry check; the saved script's control shows it can fail. |
| B5 | Real test, and it fails. |

Is the result honest about this? Largely yes. The frozen note says in advance that A1-A5 "follow from the pencil map"
and that B1-B4 "are checks"; the result says the checks "bear out and do not prove" the general statement, and calls
the idle spins "a debt, not a gain". It does not spell out that A2-A4 could not have failed once A1 holds; a reader
could take "all six tests hold on blocks of 256 and 500 spheres" as six independent confirmations. I record that as a
remark, not as a discrepancy.

### Step 6. Numbers recomputed
No physical constants enter this note. Arithmetic checked: 384x383/2 = 73,536; 750x749/2 = 280,875; 384^2 = 147,456;
750^2 = 562,500; 24^3 = 13,824; 240x7 = 1,680; 1,680 - 29 = 1,651; arccos(-1/3) = 109.4712 deg; twice that less a
full turn = -141.0576 deg; less half a turn = -70.5288 deg; -(1+sqrt 3) = -2.73205; cube edge 2 sqrt 2 d.
e per degree squared: 0.000308/1.5288^2 = 1.318e-4, 0.002702/4.5288^2 = 1.317e-4, 0.01452/10.5288^2 = 1.310e-4
(result: 1.32, 1.32, 1.31). Slow speed per degree: 0.0203, 0.0199, 0.0191 (result: "about 0.02"). Share of states near
zero at -70.53 deg grows by 2.87-3.00 per doubling in the saved numbers, 2.87-2.97 in my own sample (result: 2.9).

## Verdicts

### Reading A

| test | result says | my own work | verdict |
|---|---|---|---|
| A1 | holds | 6 proper assignments; 2 kinds per axis; 3 different axes at all 256 / 500 spheres | confirmed |
| A2 | holds; 73,536 and 280,875 pairs, 0 wrong | same counts (768 / 1,500 sharing pairs), 0 wrong | confirmed |
| A3 | holds; 0 of 73,536 / 280,875 ring pairs, 0 of 147,456 / 562,500 ring-hop pairs; exchange -1 at 256 / 500 | same, and exchange -1 for all six orderings at every sphere | confirmed |
| A4 | holds; 256 / 500 cells | same | confirmed |
| A5 | holds; 1.3e-14 | 8.0e-15 (same ten levels to 12 figures) | confirmed |
| A6 | holds; + over 3 sheets and all 7 combinations on both blocks | + in all cases; closed sets 2^258 / 2^502, cells 2^255 / 2^499, as quoted | confirmed |

Extra in section 2: ring spin parts touch ten spheres and square to +1 (mine: yes); 2^126 / 2^248 independent sign
patterns (mine: rank of rings-to-contacts 126 / 248, and I showed by hand that the two ranks are the same thing).

### Reading B

| test | result says | my own work | verdict |
|---|---|---|---|
| B1 | holds; 6.2e-15 | 5.3e-15 | confirmed |
| B2 | holds; 4.4e-15 | 4.9e-15 | confirmed |
| B3 | holds; 4.0e-15, 4.9e-15 | 4.4e-15 (third turn), 4.9e-15 to 5.8e-15 (quarter turns about x, y, z), other angles and wave vectors | confirmed |
| B4 | holds; 1.1e-17, 3.0e-16 | 1.0e-17, 2.2e-16 | confirmed |
| B5 | fails "on its own words" | fails; same reason, found independently | confirmed |
| B6 | not reached; reported: two levels at every point, straight at 24 of 28 angles | not reached; same tallies (24 of 28; not straight at 106.5, 108, 111, 112.5) | confirmed |
| B7 | not reached; reported: fails at all 28, slowest 0.03-0.35, fastest 1.63 | not reached; 0.0296-0.350 and 1.632-1.633 | confirmed |

Sea figures: surface on the grid at 1,651 of 1,680 pairs; least overlaps 0.449925 (n = 1, 7 at -70.5), 0.107471
(n = 2, 6 at 180), 0.874467 (n = 3, 5 at -70.5); 29 grid-clean pairs, all n = 4, 88.5 to 130.5 deg; no gap anywhere.
All identical in my scan. A positive grid overlap is a rigorous lower bound on the true overlap, so the 1,651 are safe.

Half filling, the 29 angles: my table of e (level of the meeting points), overlap 2e, least slope, slowest and
fastest speed agrees with the result's table in every one of its eleven rows to the digits printed, and with the
saved 29 rows. At 120 deg I find the same sixteen points: eight at +0.0145206 at 0.3287 (2 pi/a) along the eight
diagonal directions, eight at -0.0145206 at 0.6713. I confirmed the overlap without any optimiser by evaluating
the levels at the two wave vectors, and at 90 deg by uniform grids of 48 and 72 a side (+0.065 t, +0.061 t where
the 24 grid shows -0.049 t).

Extras (section 5 and 6), my own checks after reading the result:

- Turn of the label once round a ring: none at 0, at arccos(-1/3) and at twice that; cos of half-angle 0.7366 at three
  times; a third of a turn at -70.53 and at 180. Confirmed with my own rings (384 of 384 alike).
- Levels at arccos(-1/3) = plain levels at k+P and k-P: 6.2e-15. Levels at -141.06 = plain levels at k+H, each
  twice: 5.8e-15 (result quotes 6.7e-15 from an output with no script; my figure differs only in round-off).
- -70.53 deg: lowest level -(1+sqrt 3) at six grid points; half-filling overlap zero to 1e-15; levels 4 and 5 are zero
  to 1e-15 all along the body diagonal through the centre and along the threefold line through H; four levels at zero
  at the centre and at H. Confirmed: lines, not points.
- Geometry: neighbouring contact planes 70.53 deg apart; a turn of +70.53 or of -109.47 about the contact carries one
  plane into the next. Confirmed.
- Small turning: at 3 deg the lowest level is 3.428e-4 below the centre's at distance 0.02619. Confirmed (this figure
  comes from `sp_b_extra3.json`, which has no script).
- Lone unit: lowest level never below -3 on the list; highest at -70.5 (-2.7320511 by search; the grid values at -69
  and -72 are a hair higher, but a search brings them to -2.7330 and -2.7329). Confirmed.
- Multiplicities: 2+2+4 at the centre and at H at 239 angles (2+6 at zero turning); 1+1+3+3 at P at 239 angles (4+4 at zero).
- Level tables of section 6: every entry equals the saved output; I recomputed the rows for 30, 90, 109.5 and 180 deg myself.

## Discrepancies

**D1 (low). The saved sea script does not do the band-edge search that the incorporated rules call for, and the result
attributes the gap to the frozen procedure.** `sp_b_sea.py` calls a sea a surface on grid values only and, when the
levels meet, never searches for the top of the filled level or the bottom of the empty one. The ring-sign rules, which
this frozen note adopts ("the rules are those frozen for the ring-sign step"), say those two "are sought the same way",
by local search. My own local search from the twenty highest grid points finds the top of level 4 at +e at all 29
angles, so the rules as incorporated would have returned "surface" for 28 of them. `sp_b_sea.json` therefore stores
`verdict: meet`, `isolated_points_only: true` for 28 pairs that have a surface, and `counts: surface 1651, meet 29`.
The result does not hide this: it explains it, tabulates the overlap, counts B5 as failed and gives the other summary
line too. But its sentences "by the letter of the frozen procedure 28 angles would have passed B5" and "the flaw in the
frozen procedure" are arguable: on the text of this note alone they are right, on the rules it incorporates they are
not; the shortfall is at least partly in the script. No verdict changes.

**D2 (low). "One of the speeds across the lines is only 0.021" (result section 5) is a sampling artefact, not a speed
across the lines.** The 0.0209 in `sp_b_extra.json` is the slope of the inner level at the centre along the one of the
400 sampled directions that lies nearest a body diagonal (0.018 rad from it). The slope is 1.155 x that angle; it is
exactly 0 along the line, and across a line at a generic point (0.2 of the way along the diagonal) I find 1.11. The
statement it supports (the levels meet along lines, not at points) is right and I confirmed it directly.

**D3 (low). Two saved outputs have no saved script, and the count of outputs does not match.** `sp_b_extra3.json` and
`sp_b_extra4.json` are not written by any script in the folder. The result quotes from them (section 5: the row for
twice arccos(-1/3), "to 6.7e-15", and the statement about three times; section 6: "at 3 deg, lower by 0.00034 at a
distance of 0.026"). I reproduced all of these with my own code, so the figures stand, but they cannot be rerun from
saved code. The result's section 12 says "five scripts and eight output files"; the folder holds five scripts for
this step (plus two helper modules from earlier steps) and seven output files. The eighth is presumably the 212 MB
array `sp_E.npy` that `sp_b.py` writes and that was not saved.

Remarks that I do not count as discrepancies:

- The result's reading-A headline is exact, but it is a restatement of a known construction (contact terms of one
  Pauli axis on a three-coloured three-valent net); A2-A5 could not have failed once A1 and the pencil map hold.
  The frozen note says this in advance; the result could say it more plainly.
- "Four levels share one value at the centre and at H at every angle on the list": at zero turning it is six (the
  result's own table shows this).
- "No half turn is forced through a closed block" was tested, as frozen, on two blocks of one shape. In my extension it
  also holds at 3 and 6 repeats a side. Blocks with unequal sides were not tried by anyone.
- The result's remark that from 91.5 to 127.5 deg the highest filled level on the grid equals -e "to twelve figures":
  I see the same thing (my grid overlap and refined overlap are equal and opposite there) and also cannot account for it.

## What I verified directly, and what I only inferred

Verified directly, by my own code or by hand:

- the net, its counts, rings, cells and the three wrapping sheets (GF(2) algebra);
- A1-A6 on both blocks, both hands, all six axis assignments; the pencil map V by hand and as a matrix;
- B1-B4; the full grid scan of 240 angles and 7 fillings; the off-grid overlap and the meeting points at the 29
  half-filling angles; the frozen isolated / straight / one-speed measurements there;
- the result's extras listed above, including those whose saved output has no script;
- that the frozen test lines in the result are verbatim and the frozen note is unchanged since its commit (read-only git).

Inferred only, from rerunning the saved code or from reading:

- the particular sheets the result quotes (16, 16, 32 rings and 25, 25, 50): mine are different representatives of the
  same three classes, so those ring counts rest on the rerun;
- the 123 deg random-sample shares (0.018 %, 0.0225 %): rerun reproduces them exactly; my own sample with another seed
  gives 0.014 % and 0.0205 %, the same within counting noise;
- level-table rows of section 6 that I did not recompute myself (-150, -90, -30, 60, 120 deg): they equal the rerun;
- everything in the result's sections 7-11 that is interpretation ("why the miss looks structural", "half filling is the
  one filling a whole-number background allows", what follows): not tested, by me or by the scripts.

## Limits of this audit

- "Nowhere above" and "no gap" for the 29 half-filling angles rest on local searches, mine and the saved ones. A
  positive overlap, once found, is rigorous; the absence of a higher top of level 4 at 109.5 deg (overlap 2.2e-7 t,
  below the 1e-6 threshold) is supported by local search and by uniform grids of 48 and 72 a side, not proved.
- My isolated / straight / one-speed measurements use my own 400 directions; the saved script uses a different
  ordering of the same construction. The tallies agree.
- Two of my own commands overran the 8-minute guideline (the 24-run reading-A sweep at about 9 minutes and the
  point tests at about 14 minutes; one thread each, small memory). Nothing else ran alongside them from me.
- I did not test blocks with unequal sides, hops beyond nearest neighbours, or anything the frozen note lists as not attempted.
- I did not read other result notes; statements in this result about "the last step" or "the sign step" are unchecked
  except where they are plain arithmetic of this step (for example the rank 126 on the block of 256).
