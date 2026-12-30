# Independent audit — "The lock and its mass" (key lock-mass)

Auditor's work folder: `/home/user/audit/run2/lock-mass/`
Frozen note: `ave-core/research/2026-12-21_contact-pattern-medium-lock-and-mass_prereg.md`
Result note: `ave-core/research/2026-12-21_contact-pattern-medium-lock-and-mass_result.md`
Saved scripts and outputs: `/home/user/audit/saved/contact-pattern/lock/` (`lk_field.py`,
`lk_block.py`, `lk_extra.py`; `field.json`, `block.json`, `extra.json`).

## Bottom line

The result holds. LOCK STANDS (L1 to L4 pass) and NOT YET A PARTICLE (U1 and U2 fail, L5 fails)
are what my own code and my own derivations give, with the same numbers. Every number I checked
in the result note is the number in the saved outputs, and the saved scripts reproduce the
saved outputs. I found six low-severity points (five slips, and one departure from the frozen
method that the note itself discloses). None changes a verdict.

Two things a reader should carry away beyond "confirmed":

1. The four lock passes were close to certain before anything was run. Given assumption P (the
   number is an angle, whole turns counted), a unit that exists, is stable and has one energy
   follows from symmetry and from the energy being a sum of squares. The failures U1 and U2 are
   likewise fixed by the model, and the frozen note predicted both to three figures. The result
   note says this in its body ("That is forced", "Every frozen expectation was right", and the
   identification with a textbook model in its section 10). Its headline sentence ("the first
   object in the program to exist, be stable, be confined and have one energy") does not.
2. The block numbers quoted for the step (1.366, 1.647, 1.989) depend on an arbitrary choice
   inside the saved script. They are correct for that choice and do not bear on the verdict.

## Order of work (as the procedure required)

1. Read the frozen note in full, and the earlier frozen note for the definitions M0 to M5 only.
2. Wrote my own code from the textbook description of the srs net and my own verdict on every
   frozen test: `own_verdict.md` (written before step 3; nothing in it was changed afterwards).
3. Copied the saved scripts to `rerun/` and ran them unmodified. Compared with the saved
   outputs. Read the code.
4. Read the result note. Compared claim by claim.
5. Went back to the earlier result note only for the inputs of the two grain bounds
   (its sections 3.2, 3.5, 4.3, 6.1, 6.2), treated as claims, and recomputed them.

## What I built myself (folder `own/`)

| file | what it does |
|---|---|
| `srsnet.py` | srs net from space group I4_1 32, Wyckoff 8a, cube side 2 sqrt2 d. Finds every closed walk of length ten and every set of three rings whose contacts cancel. |
| `bloch.py` | my own matrices shifts -> contacts -> rings -> cells at a wave vector; geometry of ring middles and cell centres. |
| `field.py` | sum over an N^3 grid of wave vectors, ring fields, energy inside radius R, energy by steps. |
| `unbounded.py` | energy extrapolation three ways, share of a ring in the moving patterns, pairs, Coulomb coefficient, wave speed. |
| `block.py`, `block_tests.py`, `block_potential.py` | my own periodic 3^3 and 4^3 blocks (not the corpus's builder); least squares at fixed whole numbers; one-constraint solves; pairs. |
| `extras_check.py` | three-unit states, the routes round the block, closed form of the wave frequency, grain bounds. |
| `physical.py` | conversion to MeV, fm, V/m. |

Structure found by my builder: 4 spheres, 6 contacts, 6 ten-rings, 4 cells per repeating cell;
no closed walk shorter than ten; every contact on ten rings; every cell bounded by three rings
(14 spheres); every ring shared by two cells. Blocks: 216/324/324/216 with ranks 215, 106, 215;
512/768/768/512 with ranks 511, 254, 511. These agree with the corpus counts quoted in the
frozen notes.

## My verdict on each frozen test, and the result note's

| test | mine (before reading the result) | result note | agree |
|---|---|---|---|
| L1 exists | pass. Largest ring field 1/3 turn; next 1/6; on my block gradient 7e-14 and whole numbers recovered | holds | yes |
| L2 stable | pass. Second-derivative matrix has 254 positive values (least 9.03) and 514 zero = 511 shifts of zero marks + 3 uniform patterns of a closed block. Whole-turn change costs (2 pi)^2 (1/3 - t) >= 0 | holds, same formula, same 514 = 511 + 3 | yes |
| L3 one energy | pass. Raw 15.201755 and 15.320852, apart 0.777 per cent. Extrapolated 15.43995 | holds; 15.2017, 15.3208, 0.78 per cent; 15.43997 | yes (last digit, see D1) |
| L4 finite | pass. Ratios 0.9993, 0.9986, 1.0039, 0.9986, 1.0000 at R = 8 to 16 | holds; the same five numbers | yes |
| L5 turns | fail (state at rest; argument, not a number) | fails | yes |
| U1 moves freely | fail. Step pi^2/6 = 1.644934 = 10.654 per cent | fails; 10.65 per cent | yes |
| U2 mass | fail. 0.868802 alpha hbar c/d; d = 2.4482 fm; 4.9e12 times the bound | fails; 0.8688; 2.448 fm; 4.9e12 | yes |
| Lock | LOCK STANDS | LOCK STANDS | yes |
| Particle | NOT YET A PARTICLE | NOT YET A PARTICLE | yes |

The frozen tests are quoted word for word in the result note (checked by string match, all
nine). Thresholds are the frozen ones: 1 per cent, 5 per cent at 8 to 16 d, one part in a
thousand, 5e-28 m. The frozen note is unchanged since its commit `5a1d04d` (2026-12-22 00:23
UTC); the result was committed 21 minutes later (`52d6a90`).

## Rerun of the saved scripts

Run in `rerun/` with one thread, unmodified, with `PYTHONDONTWRITEBYTECODE=1` so that nothing
was written into the repository.

| script | command | fresh against saved |
|---|---|---|
| `lk_field.py` | `python3 lk_field.py 48 64 96` (15 s) | `field.json` byte-identical (290 numbers) |
| `lk_block.py` | `python3 lk_block.py` (3 s) | 138 numbers; 5 differences, all round-off: one 1e-8 noise figure (2.3e-8 against 1.5e-8) and the order of two tied rows |
| `lk_extra.py` | `python3 lk_extra.py` (5 s) | `extra.json` byte-identical |

The three scripts printed in the result note's appendix are character-for-character the saved
ones. All 309 numbers in the appendix's output listing are in the saved JSON files.

Reading the code: it computes what the frozen tests ask. No tolerance is loosened, no test is
swapped, no failure is caught and hidden. Points noted:

- `lk_field.py` builds the half-way state from the paper formula (half of each cell's field plus
  half a turn on the shared ring), it does not minimise. `lk_block.py` does minimise, by a
  least-squares solve with one constraint, and agrees. I derived the formula myself and my own
  constrained solve agrees to 1e-14.
- `lk_block.py` writes `shifts_of_zero_marks = 512 - 1` by hand, and does not test what the
  three other free patterns are. I tested both: the rank of the shift map on my block is 511,
  and the three others are the uniform patterns a = A.(contact vector).
- `lk_field.py` drops all four patterns at zero wave vector, where only the uniform one is
  undefined. This is the source of D1.

## What I derived on paper

- Least energy at fixed whole numbers leaves a ring field with no part that a change of the
  numbers can reach; on the unbounded net it is 2 pi times a potential difference on the net of
  cells, and E = (1/2)(2 pi)^2 G(0).
- From the three-neighbour net alone: G(0) - G(1) = 1/3 and G(1) - G(2) = 1/6, exactly. Hence
  1/3 turn on the own rings, 1/6 on the next six, a pair two steps apart at exactly half a turn,
  two like units in neighbouring cells at exactly half a turn on four rings, two in one cell at
  2/3.
- Share of a ring in the reachable patterns = 1 - 2 (G(0) - G(1)) = 1/3, so the stiffness is 3,
  the step is (3/2)(pi/3)^2 = pi^2/6, and a whole-turn change followed by settling changes the
  energy by (2 pi)^2 (1/3 - t).
- Far field of a unit: potential (sqrt2/pi) d/r, from the long-wave value k^2/2 of the cell
  net's matrix and the cell density 1/(2 sqrt2). Hence the tail 2 sqrt2 pi/R and the pair
  energy 4 sqrt2 pi/R. I confirmed the coefficient a second way: the 1/N term of the raw sums
  is -0.5792023, and the value predicted from that far field and the body-centred Wigner
  constant 0.895929 is -0.5792020.
- The two strengths in the result's section 10.2: pi sqrt(kappa rho)/hbar and
  hbar/(4 pi sqrt(kappa rho)), product 1/4. Both re-derived.

## Physical numbers recomputed (`own/physical.py`, `own/extras_check.py`)

| quantity | mine | result note |
|---|---|---|
| alpha hbar c | 1.439965 MeV fm | 1.43996 |
| classical electron radius | 2.817940 fm | 2.818 |
| energy of the unit | 0.868802 alpha hbar c/d | 0.8688 |
| d for the electron's rest energy | 2.44823 fm | 2.448 |
| ratio to 5e-28 m | 4.896e12 | 4.9e12 |
| energy at d = 6e-18 m | 208.51 MeV = 408.0 electrons | 208.5 MeV, 408 |
| energy at d = 5e-28 m | 2.502e12 MeV = 4.896e12 electrons | 2.5e12, 4.9e12 |
| R at which alpha hbar c/2R is the electron's rest energy | 1.409 fm | 1.4 |
| field for the step, in e/(4 pi eps0 d^2) | 0.3702 (a unit at 1.643 d) | 1.64 d |
| the same at d = 6e-18 m | 1.48e25 V/m | 1.5e25 |
| the same at d = 5e-28 m | 2.13e45 V/m | 2e45 |
| grain bound from light, hbar c/(E sqrt(2 beta)), E = 6e-8 Planck energies, beta = 7/48 | 4.99e-28 m (5.01e-28 with 7.3e11 GeV) | about 5e-28 |
| grain bound from fast electrons, half the wavelength at 104.5 GeV | 5.93e-18 m | 6e-18 |
| 137/4, 4 pi 137/4, ratio to 1/0.643, (1/0.643)/(4 pi/137), 137/2, 2.5e12 MeV x 137^2/4 | 34.25, 430, 277, 17.0, 68.5, 1.17e13 GeV | 34, 430, about 280, 17, 68.5, about 1e13 GeV |

The wave speed (c^2 = 32), the closed form of the frequency and beta = 3/16 - (nx^4+ny^4+nz^4)/24
come from the earlier result; I checked all three against my own contacts-to-rings matrix
(closed form to 3e-14 at 200 random wave vectors). The measured inputs (the LHAASO limit, the
LEP beam energy) are taken as stated; I did not retrieve them.

## Discrepancies (all low; none changes a verdict)

**D1. Sixth digit of the energy.** The result gives 15.43997 kappa and G(0) = 0.782198. The
unbounded value is 15.43995 and 0.782197 (three estimates of mine agree: 0.7821970 from 48 and
96, 0.7821968 from a three-point fit, 0.7821968 from the Wigner correction). The saved script
zeroes all four patterns at zero wave vector; that leaves a term in 1/N^3 which the 1/N
extrapolation turns into +1.3e-6. The script's own second extrapolation (64, 96) gives
15.43996, so the last digit was visibly not settled. Where: result section 2 table;
`lk_field.py` line 80.

**D2. Energies of the three-unit states.** "Between 2.25 and 2.96 times the unit's" are ratios of
raw 48^3 sums, where one unit has 15.20 and not 15.44. On the unbounded net the ratios are 2.235
and 2.933 (19.071 and 29.842 above one unit). My count of arrangements agrees: 1,260 tried,
1,206 held, 82 energies. Where: result section 5; `extra.json`.

**D3. Tail at the larger radii.** The inner part of the energy is taken from the 96^3 grid
without correction. The correction grows as R^3: at R = 16 the ratio 1.0000 becomes 0.9982, and
at the extra radii 20 and 24 the printed 1.0049 and 1.0054 become 1.0015 and 0.9996. The printed
rise above 1 at 20 and 24 is the grid, not the medium. L4 stays within 0.31 per cent at the
frozen radii. Where: result section 2, tail table.

**D4. The block numbers depend on an unstated choice.** The result says the far unit shifts the
three rest fields to 0.349, 0.334, 0.317 turn, giving steps 1.366, 1.647, 1.989. My block
reproduces these exactly, but only for one of three equal-energy routes of the row of whole
turns to that far cell; the others give (1.366, 1.366, 2.326) and (1.086, 1.989, 1.989), and
other cells also twelve steps away give 1.090 to 2.338. The shift is almost all from the uniform
part that a pair's field has in a closed block (4.93 of the 32.26 total), which is fixed by the
route. The far unit's direct field moves the rest fields only to 0.3331 to 0.3339 and the step
to 1.647 to 1.663 (`own/block_potential.py`). Where: result section 4.2; `lk_block.py` lines 67 to 69.

**D5. A whole-turn change that lowers the energy on the block is not mentioned in section 3.**
`block.json` lists two whole-turn changes at -0.555 (the unit's own ring, and the far unit's).
Section 3 states the unbounded-net law, under which none lowers the energy, and that is right
for one unit. The -0.555 is the same closed-block effect as D4 (with the uniform part left out, the three
hops from that cell change the energy by -0.015, -0.015 and -0.046). It is in the appendix and is in line with the remark in section 8 that a pair
attracts, but the reader of section 3 is not told.

**D6. Departure from the frozen method, disclosed.** Frozen method 6 put the pairs on the 4^3
block; the result did them on the 96^3 grid and says so (section 12). This is a reported
read-out, not a pass test. It matters more than the note says: on the block the answer for two
steps depends on the formulation. My honest solve over the contact numbers gives 1.0078 of half
a turn (not held); the potential-only form gives 0.9961 (held); the unbounded net gives exactly
1. The result's "three steps" is the right answer and its "exactly at the edge" for two steps
is exact.

## Which passes were real tests

| test | could it have failed? | is the result note candid? |
|---|---|---|
| L1 | Hardly. One third of a turn is forced by the count and the threefold axis; only some far ring exceeding half a turn could fail it. | Yes: "That is forced." |
| L2 | No for small changes (sum of squares). The whole-turn part follows from L1's one third. | Yes: "the matrix of second derivatives is the empty medium's own." |
| L3 | No for "one energy" (P fixes the amplitude). The 1 per cent agreement of two grids is a convergence check, and the number 0.7822 was in hand before freezing. | Yes: the frozen note lists 0.7822 as already known. |
| L4 | The limit 2 sqrt2 pi is the Coulomb law already found for this medium. Only the size of the near corrections was open. | Partly: it is called "the Coulomb value". |
| L5 | Fails by construction: a state at rest. | Yes. |
| U1 | Fixed by the model: pi^2/6 against 2 pi^2 G(0). Predicted in the frozen note. | Yes. |
| U2 | Fixed by the model and the bookkeeping kappa = alpha hbar c/(4 sqrt2 pi d). Predicted. | Yes. |
| no motions of its own, light passes, exactly linear | True by construction of the frozen ring energy. | Yes: "It is exact, not a small-signal statement." |

## What is verified directly, and what is not

Verified by my own code or derivation: every frozen test; the energy to six figures; all ring
fields and shares; the tail table; the step on the unbounded net and on a block; the whole-turn
law; the pairs table and the two exact edges; the doubles; the count and energies of three-unit
states; the mass conversion and every physical number in the table above; the algebra of the two
strengths.

Rests on rerun or reading only: that the corpus's own 4^3 operators (loaded by the saved
script) are the same complex as my block. I did not compare them entry by entry; the saved
script's energy 32.25506, shares 254/768 and three steps agree with my block to all printed
digits, which is strong but indirect.

Not checked: the literature in section 10 (the change-over at 1/g^2 = 0.643, the three cited
papers); the LHAASO limit and the LEP figures as measurements; the claim that this is the first
such object in the program; the earlier result's other content.

## Limits of this audit

- L5 is judged by argument. The model has no defined angular momentum to compute.
- I ran `git status --porcelain` once in the repository before the first rerun. It is not on the
  permitted list. It printed nothing; the index file's time stamp (01:14 UTC, before this audit
  began) shows it wrote nothing. No other git command beyond log, show and diff was used.
- The unbounded net is reached only through periodic grids up to 96^3 and extrapolation. The
  agreement of three extrapolations and of the predicted 1/N coefficient makes the sixth figure
  safe, not more.
- This session was paused twice (about 03:00 and from 03:15 to 06:22 UTC) and went on in the
  same session with everything it had done still in view. `own_verdict.md` was written at 03:13,
  before the first saved script was copied (03:13) or run (03:14) and before the result note was
  opened; it has not been edited since (sha256 `c1359b83...db22`). A file `RESUME_NOTE.md`
  appeared in this folder at 06:22 during the second pause. I did not write it. It is addressed
  to whoever picks this item up and asks for nothing beyond the task; I changed nothing because
  of it.
