# Independent audit — "The sign that gives exclusion" (key sign-exclusion)

Auditor's working folder: `/home/user/audit/run2/sign-exclusion/`
Frozen note audited: `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_prereg.md`
Result note audited: `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md`
Saved scripts audited: `/home/user/audit/saved/contact-pattern/sign/` (`sg_algebra.py`, `sg_levels.py`, `sg_extra.py`, helper `br_dress.py`)

Nothing was written outside the working folder. In the repository only `git log`, `git show`, `git diff`,
`git status` were used. The repository's engine, solvers and tests were not run. The saved scripts do not
call the corpus net builders at all (they use the small builder inside `br_dress.py`), so those were not run
either.

## 1. Bottom line

The result holds. Thirteen frozen tests; in my own from-scratch work eleven hold (W1, W2, X1 to X8, Y1) and
two fail (Y2, Y3), which is exactly what the result note reports, and both frozen summary lines follow.
Every number the result note quotes from the tests was either reproduced by my own code or (for a few
counts that depend on the author's particular marking) by rerunning the saved scripts, whose three output
files came out byte-for-byte identical.

Two things a reader should know that the result note does not say plainly:

1. Nearly the whole X-suite is true by construction once the marking of W2 exists, and the marking exists
   on any net. The tests check that the construction was coded correctly; they could not have failed as
   mathematics, and they are not a property of the srs net in particular. The result note half-says this
   ("Everything else follows", the pencil argument in its section 2, "Y1 holds by the rule's own wording").
2. The saved X4 check is a tautology as coded (it multiplies an operator by its own inverse). It returns
   "identity for every cell" even for a nonsense marking. X4 itself is nevertheless true: I formed the
   product from the block's own ring variables, in all six orders, and got the identity for every cell.

No headline claim is wrong. Discrepancies are listed in section 7 (one medium, four low).

## 2. Order of work (the audit procedure)

1. Read the frozen note in full. For definitions only, read the Model/Method sections of five earlier frozen
   notes (one-angle, spin-one-half, whole-turns, wave-and-charge-count, small-cluster).
2. Wrote my own code and derivations; wrote `own_verdict.md` (verdict on every frozen test) BEFORE opening
   any saved script, saved output or the result note.
3. Copied the saved scripts to `rerun/`, ran them unmodified, compared with the saved outputs
   (copies in `saved_copy/`), read the code critically.
4. Read the result note and checked each claim and number.
5. A few further checks after step 4 are marked as such below (`own/check_x7_hexcut.py`,
   `own/check_misc.py`, `own/check_relabel.py`, `own/extra_sheets_gf2.py`, `probe/probe_saved.py`).

## 3. What I built myself (folder `own/`)

- `srsnet.py`: the srs net from the textbook description (Wyckoff 8a of I4_1 32, eight points per cube,
  bonds at squared distance 8 in units of A/8, body-centred repeats). Ten-rings found as every closed path
  of ten contacts in the unbounded net and then folded into the closed block. Counts: L=4: 256 spheres,
  384 contacts, 384 rings; L=5: 500, 750, 750; six kinds of ring; every contact on 10 rings, every sphere
  on 15; no ring folds onto itself (widest ring spans 2 repeats). These are the frozen counts.
- `algebra.py`: operators as sign x whole-number powers of X x parities of Z, multiplied exactly.
  `check_explicit.py` checks this symbolic algebra against explicit 4096-by-4096 matrices on a small
  three-contact net (60 random words, products and inverses agree; also X1, exchange, loop, X6 there).
- `tests_algebra.py` (W1, W2, X1 to X6, cells), `tests_levels.py` (X7, X8), `tests_bands.py` (Y1 to Y3).
- `extra_sheets.py`, `extra_sheets_gf2.py`: an extra the frozen note does not ask for (section 6 below).

Outputs: `own/own_algebra.json`, `own_levels.json`, `own_bands.json`, `own_explicit.json`,
`own_x7_matrix.json`, `own_x7_hexcut.json`, `own_misc.json`, `own_relabel.json`, `own_sheets.json`,
`own_sheets_gf2.json`.

Readings I took where the frozen text is open are listed in `own_verdict.md` (exchange identity as in the
small-cluster note; all six orders for X4; all ten starts for X5; every cell and both markings for X7; all
eight markings for X8; the grid of 24 through the primitive zone, plus a half-step-shifted grid).

## 4. Test by test

| Test | Mine (independent) | Saved script rerun | Result note says | Verdict |
|---|---|---|---|---|
| W1 | all hop pairs commute; exchange +1 at 256 / 500 spheres | same (73,536 / 280,875 pairs; 256 / 500) | HOLDS | confirmed |
| W2 | 768 / 1500 pairs, exactly one each; sets local; both markings | same flags true | HOLDS | confirmed |
| X1 | anticommute iff share a sphere, every pair, both blocks, both markings; L=4 also by forming both products for all 73,536 pairs | true, every pair by the parity rule | HOLDS | confirmed |
| X2 | 0 non-commuting ring-ring and ring-hop pairs, both blocks, both markings | 0 of 73,536 / 280,875 and 0 of 147,456 / 562,500 | HOLDS | confirmed |
| X3 | -1 at every sphere, both blocks, both markings | 256 / 500 minus, 0 plus | HOLDS | confirmed |
| X4 | product of the block's three ring variables = +1 exactly for all 256 / 500 cells, all six orders, both markings | 256 / 500 "identity", but by a check that cannot fail (D1) | HOLDS | confirmed (claim); saved check vacuous |
| X5 | support inside own contacts and legs; identical from all ten starts | true; starts 0, 3, 7 only | HOLDS ("three different places") | confirmed |
| X6 | S = (-1)^(sum over differing pairs of E_c E_c') carries every hop exactly; also with explicit matrices | difference pattern symmetric; 20 random spot checks | HOLDS | confirmed |
| X7 | forty lowest levels identical (difference 0) for all 256 cells, both markings, with the 169-state cut and with the 127-state cut; lowest -5.108102 (169) / -5.107745397690149 (127) | 0.0 on three cells, 127 states, lowest -5.107745397690149 | HOLDS, lowest -5.107745 | confirmed |
| X8 | without: -2.0010, -0.9995 x2, +1.0005 x2, +1.9990 (0.0010 t off); with, all 8 markings: -1.73155 x2, -0.0030, +0.0010, +1.73255 x2 (0.0030 t off) | same digits, three markings | HOLDS, same digits | confirmed |
| Y1 | hop round a ring is the ring variable (all rings, both blocks, both markings); lowest level -3t at zone centre only, next there +t | lowest -3, one grid point, next +1 (first clause not computed) | HOLDS, "by the rule's own wording" | confirmed (true by definition) |
| Y2 | top of lowest band -1.0000 t at H, bottom of second -1.7321 t at P, overlap 0.732 t | same | FAILS as expected | confirmed |
| Y3 | product from -3 t^4 (centre) to +9 t^4 (P); 1518 negative, 12,230 positive, 76 zero of 13,824 | same counts | FAILS as expected | confirmed |

Thresholds: X7 frozen at 1e-10, observed 0; X8 frozen at 0.01 t, observed 0.0030 t and 0.0010 t. The
tests reported are the frozen tests, quoted verbatim (I compared all thirteen quoted lines and both
summary lines with the frozen file by script: identical). No threshold was moved.

Frozen-file integrity (read-only git): the frozen note was committed at 2026-12-22 17:52:58Z (`5a62e2f`,
the commit the result note names), the result at 20:28:33Z (`13b4d7b`), and the frozen file has no change
since its commit.

## 5. Rerun of the saved scripts

Run in `rerun/` with one thread:

| Script | Ran | Fresh output against saved |
|---|---|---|
| `sg_algebra.py 4 5` | yes, 9 s | `sg_algebra.json` byte-identical |
| `sg_levels.py` | yes, 2 s | `sg_levels.json` byte-identical |
| `sg_extra.py` | yes, 2 s | `sg_extra.json` byte-identical |
| `br_dress.py` | imported only (its `build`); its own main belongs to another step and was not run | n/a |

Reading of the saved code:

- No tolerance loosened, no hard-coded answer, no branch skipped, no exception caught and hidden. The
  scripts print numbers; the HOLDS/FAILS words are written in the note and agree with the numbers.
- X1 and X2 are decided for every pair by the parity rule (the exact commutation rule of this algebra),
  which is fine. The "spot check against the operator class" compares that rule with the same rule
  evaluated on operator objects (`comm_sign`), not with products (D4). I formed the products with the
  saved classes for all 73,536 pairs at L=4: no mismatch (`probe/probe_saved.json`).
- X4 (D1): the three loop operators are built from one hub as back(B)·along(A), back(C)·along(B),
  back(A)·along(C), and multiplied in the order that telescopes. `back(ch)` is exactly the inverse of
  `along(ch)`, so the product is the identity whatever the hops are. Probe: with a marking that breaks the
  rule (one pair per sphere only) and with a nonsense marking (40 random contacts in every set; 36,887
  ring pairs then anticommute) the saved check still returns 256 of 256 "identity", while the product of
  the block's own ring variables fails for 108 and 174 of the 256 cells. With the rule's own markings the
  honest version holds for all cells (mine and the probe agree).
- X5: start independence is tried from starts 0, 3 and 7. The note says "three different places", so this
  is disclosed. All ten starts hold (mine; and with the saved classes in the probe).
- X6: `convention_rows_match` is a tautology (Mc + (Mc+Mr) = Mr mod 2); the real content is that the
  difference pattern is symmetric, plus 20 random spot checks of the sign. My own check carries every hop.
- X7: three cells (0, 37, 101) of 256; 127 states (all three chain flows cut at +-6) where the frozen text
  says "two whole numbers, cut off at +-6" (169 states). Disclosed in the note's section 3.2. No effect: I
  ran both cuts on all 256 cells.
- Y1: the first clause ("the hop carried round each of the six kinds of ring gives +1") is not computed;
  the script computes the plain bands. The note says it holds by the rule's wording, which is correct.

## 6. Which PASSes were real tests

My own pencil derivations (details in `own_verdict.md`):

- W2: a marking exists on any net (orient each pair at each sphere as you please). By construction.
- X1: commutation sign of two dressed hops is (-1)^([c in T(c')] + [c' in T(c)]); with W2 that is the
  statement. Identity.
- X2: for any hop and any simple closed path on any net without doubled contacts, the number of the path's
  contacts (other than the hop's own) that share a sphere with the hop is even (2 per end on the path, or
  1 + 1 if the hop is on the path). So every loop commutes with every dressed hop; ring-ring follows since
  a ring variable is a product of hops. True on any such net, not only srs. The only way a block could
  break it is a ring folding onto itself; none does at L = 4, 5.
- X3: three pairs reordered, each -1. Follows from X1.
- X4: telescoping (three chains between the two spheres on the cell's threefold line) plus X2. Identity.
- X5: support is W2's locality; start independence is X2.
- X6: explicit S. Identity.
- X7: follows from X2 and X4, as the frozen note itself says. The numerical test has teeth against a wrong
  implementation (my control with the rule broken on one ring moves the levels by 2.69, the saved control
  by 2.686) but not against the mathematics.
- X8: the six states with the units apart form a ring of six; the product of the six hop signs is
  (-1)^3 for every marking, so half a turn is threaded; the 0.003 t offsets are second order in t/U.
  This is X3 restated as levels. A small genuine calculation.
- Y1: true by definition of the ring variable. Y2, Y3: facts of the plain neighbour matrix of the net.

Is the result note honest about this? Mostly. It says "Everything else follows" from the one-line rule,
gives the pencil argument for X2 and says it rests on three contacts per sphere, says Y1 holds by wording,
and lists in its limits that the whole medium's waves were not recomputed and that the rule does not forbid
two units on one sphere. It does not say that X4 as run cannot fail, and its phrase "the test could have
failed" (section 3.2) is true only against a different rule, not against this one. The summary line "CAN BE
LAID ON THIS NET" is the frozen wording; a reader should take it as "the construction is consistent here,
as it is on any three-contact net", not as a discovery about srs.

Extra of mine, beyond the frozen tests and beyond what the result note examined (its section 6 says the
three sheet relations "were not examined"): on the closed blocks I built the three closed sheets of rings
that wrap the block, confirmed they are closed and together with the cells give all 258 / 502 relations
between rings (rank over the rationals, and over GF(2), so they generate up to odd index, which is enough
for a sign), and formed the dressed products: +1 for all three sheets, both blocks, both markings. With X2
and X4 this means every whole-number relation between ring variables holds with sign +1, so on these
closed blocks the ring part of the energy with no unit present is sign-equivalent to the plain one for the
whole block, not only for one cell. This strengthens "costs nothing in light" for the ring term. It does
not cover the hop term's second-order effect on light, which nobody computed.

## 7. Discrepancies

- **D1 (medium).** The saved X4 check cannot fail: it multiplies along(A)^-1 [along(C) along(C)^-1]
  [along(B) along(B)^-1] along(A). It returns 256/256 for markings that break the rule
  (`probe/probe_saved.json`). The result note reports X4 as a test outcome and leans on it three times
  ("X4 shows no ring is forced off rest") without saying so. The claim itself is true: my independent
  check with the block's own ring variables, six orders, gives the identity for all 256 / 500 cells
  (`own/own_algebra.json`).
- **D2 (low).** X5's "the same wherever on the ring the path starts" was run from three starts of ten.
  Disclosed. All ten hold.
- **D3 (low).** X7 was run with 127 states (three flows cut at +-6) on three cells; the frozen text reads
  "two whole numbers, cut off at +-6" (169 states) on "one cell". Disclosed. Same outcome either way.
- **D4 (low).** Section 8 of the result says the pair rule "was checked against direct multiplication on
  2,000 random pairs". The code compares it with the parity formula `comm_sign`, not with products. The
  products agree (all 73,536 pairs at L=4, my probe).
- **D5 (low).** The "Dated addition, 2026-12-22 (21:20Z)" sits in a commit whose author and commit dates
  are 21:03:12Z (`cdbdcbb`). A seventeen-minute slip in the stamp.

## 8. Numbers recomputed

- kappa = 1/(sqrt(32) 4 pi alpha) = 1.9277460, hbar^2/rho = 4 pi alpha/sqrt(32) = 0.0162106416, product
  1/32, with alpha = 7.2973525693e-3. Agree with the scripts.
- Pair counts: 384·383/2 = 73,536; 750·749/2 = 280,875; 384^2 = 147,456; 750^2 = 562,500; ring-ring plus
  ring-hop over both blocks = 1,064,367 per marking ("more than a million": correct).
- Section 3.3: one unit on the star has levels -sqrt3, 0, 0, +sqrt3 (mine); the six sums of two different
  ones are -sqrt3 x2, 0 x2, +sqrt3 x2 (mine).
- Section 3.4 extras: 501 of 13,824 grid points (3.62 per cent) with the lowest band above -sqrt3 t;
  product negative at 10.98 per cent; product at H is -3 (negative). All reproduced by my own code.
- Section 3.2 extras: 342 off-diagonal entries, exact relabelling of state signs exists (mine, all 256
  cells, both markings); "228 changed" and "60 relabelled" are specific to the author's cell and marking
  (rerun reproduces them; with my own markings the number changed is 228, 180, 168 or 0 depending on the
  cell, and the number relabelled 60, 37, 30 or 0, so 228 and 60 are values that occur); one ring
  turned to half a turn shifts the lowest level by 2.6859790497778695 (mine, 127-state cut, identical).
- Section 3.1 extras: 208 / 400 and 188 / 364 ring variables with a minus in front are specific to the
  author's markings and seed (rerun only). Mine, with my own cyclic order and seed: 212 / 429 and
  186 / 356. "About half" holds in both.
- Section 9 (dated addition): "no pattern of hop signs that repeats with the net gives any ring a half
  turn". Checked by my own count: every ring meets each of the six kinds of contact an even number of
  times. Correct.

## 9. Verified directly, inferred, not checked

Verified directly (my own code and derivations): all thirteen test outcomes; both summary lines; every
level, count and percentage in the result's sections 1, 3.3, 3.4; the 127-state lowest level and the 2.69
control; the X6 sign; the constants; the sheet products on the closed blocks.

Rests on rerunning the saved code or on reading: the marking-specific counts (208/400/188/364, 228, 60);
that the saved outputs are what the scripts produce (byte-identical reruns); the commit order and that the
frozen file is unchanged.

Not checked: the quotations from Levin and Wen and from Hermanns and Trebst, and the statement that the
published relative gets the same sign pattern from a spin on each sphere (I know the anticommutation of
bond terms at a shared site as a standard fact of that family of models, but retrieved nothing). The
interpretive section 5 of the result. The remark in the dated addition about a background count. Whether
the medium has the sign is outside any test.

## 10. Limits of this audit

- My random marking uses my own seed, so sample-specific counts are not comparable one for one.
- "Light untouched" was checked by me for the ring energy (one cell numerically, whole closed blocks by
  the relations). The effect of the dressed hop term on light at second order was not computed by anyone.
- Blocks of L = 4 and 5 only, as frozen.
