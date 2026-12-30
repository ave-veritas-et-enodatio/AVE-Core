# Independent audit — "One number per contact: the waves" (cp-waves)

Auditor's report. Written after all six procedure steps were done in order. Scope: the wave part of the note only (structure K1 to K3, wave tests T1 to T5, speed, direction dependence, handedness, the bound on the grain). The charge part (F1 to F5, §4, §6 of the result) was not audited here.

- Frozen file: `/home/user/ave-veritas-et-enodatio/ave-core/research/2026-12-21_contact-pattern-medium-wave-and-charge-count_prereg.md`
- Result file: `/home/user/ave-veritas-et-enodatio/ave-core/research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`
- Saved scripts and outputs: `/home/user/audit/saved/contact-pattern/` (`cp_bloch.py`, `cp_struct.py`, `cp_waves.py`, `cp_waves2.py`, `corpus_loader.py`; `waves.json`, `waves2.json`, `struct_L3.json`, `struct_L4.json`)
- My folder: `/home/user/audit/run2/cp-waves/` — `own/` (my code and outputs), `own_verdict.md` (written before step 3), `rerun/` (copies of the saved scripts and fresh outputs), `appendix_extract/` (scripts cut out of the result note's appendix for comparison)

## Bottom line

The wave result holds. Every frozen structure and wave test passes in my own independent work, with numbers that agree with the saved outputs, and the saved scripts reproduce their saved outputs. The speed, the closed formula for the frequency, the first correction and the bound on the grain are all correct. The frozen tests were not altered.

Two things the reader should know that the result note does not make plain:

1. Of the five wave tests, three (T2 sideways, T3 no third wave, T4 one speed in all directions) could not have failed once the model was written down. Only T5 (no handedness) and the "exactly two at every wave vector" half of T1 were tests with a possible other outcome.
2. T5 passes exactly, but only for the frozen energy. I added the kind of term the model says it left out (a coupling between two different rings, symmetric under every symmetry of the net) and the handedness comes straight back, at first order in the wave vector, with a coefficient 1.4 to 4.2 times the relative size of the added term. The result note says honestly, in §3.4 and §7, that this was not tested. Its one-screen summary ("No handedness at all … This medium has none to hide") and its table of grain bounds do not carry that caveat. That is the one place where the words go further than the test.

## What I did, in order

### Step 1 — frozen file only
Read the frozen file in full. For definitions only, read the Model, Method and Pass-test sections of the derivation-1 frozen note (how T1 to T5 were first worded). Opened nothing else.

### Step 2 — my own work (all in `own/`), before opening any saved script, output or the result
- **Net from the textbook description** (`srs_own.py`): Laves graph, points (0,0,0), (1,2,3), (2,3,1), (3,1,2) plus the body-centred lattice of a cube of side 4, joined at distance √2. Both hands built (the second is the mirror image). Three joins per point, 4 points per primitive cell, no closed path shorter than 10.
- **Rings and cells on the infinite net** (`k_struct.py`, `chir.py`): all ten-rings by exhaustive search; cells by searching every set of three rings whose contacts cancel in pairs; the net of cells and its hand.
- **Periodic blocks of 3³ and 4³ cubes** (`block_ranks.py`): my own whole-number tables (shifts→contacts, contacts→rings, rings→cells), exact ranks.
- **Wave-vector matrices** (`bloch_own.py`): 6×4, 6×6, 4×6.
- **Exact algebra** (`exact_sym.py`, sympy): the matrices as polynomials in the three phase factors; the spectrum in closed form.
- **Frozen tests T1 to T5 as sampled in the frozen method** (`waves_own.py`): 16³ grid (three different shifts, since the frozen text does not say which), 1,000 random wave vectors, 25 long-wave directions at kd = 10⁻³ and 2×10⁻³ in 40-digit arithmetic.
- **Controls** (`byconstruction.py`, `mechanism.py`): which tests could have failed; why the two waves coincide.
- Verdicts written to `own_verdict.md` before step 3.

### Step 3 — saved scripts
Copied the five scripts to `rerun/` (checksums equal to the saved ones), read them, ran them unmodified with byte-code writing switched off so that nothing was created in the repository. Compared outputs number by number. Then compared the corpus builder's net with mine object by object (`own/compare_corpus.py`).

### Step 4 to 6 — result file
Read the result (wave part and appendix). Checked every quoted number against the saved outputs, the frozen strings against the frozen file, the commit order with read-only git, and recomputed the physical numbers (`own/bound.py`). Then one further probe (`own/probe_coupling.py`) of the point the result note says it did not test.

## Findings

### A. Structure (K1, K2, K3) — all confirmed by my own work

| Fact | Mine (own build) | Saved output / result |
|---|---|---|
| per primitive cell: spheres, contacts, ten-rings, cells | 4, 6, 6, 4 | 4, 6, 6, 4 |
| ten-rings through each contact / each sphere | 10 / 15 | 10 / — |
| distinct distance sets among rings | 1 (squared distances, d²: 1×10, 3×10, 5×6, 6×6, 7×8, 8×2, 9×3) | spread 2×10⁻¹⁵, 3×10⁻¹⁵ |
| pairs of rings that cancel | none | 0 |
| three-ring closed sets containing a given ring | 2, every ring | 2 |
| shape of a cell | two spheres √6 d apart joined by three 5-contact paths; 14 spheres, 15 contacts | 14 spheres |
| ring pairs by shared contacts (per ring) | 26, 16, 4, 4 sharing 1, 2, 3, 5 | 4212, 2592, 648, 648 at 3³ = the same per ring |
| 3³ block: spheres, contacts, rings, cells | 216, 324, 324, 216 | same |
| 3³ ranks: shifts→contacts, contacts→rings, rings→cells | 215, 106, 215 (float and mod-p) | 215, 106, 215 |
| 4³ block and ranks | 512, 768, 768, 512; 511, 254, 511 | same |
| ring surplus | 218, 514 = (cells − 1) + 3 | same |
| net of cells: joins per cell, join length | 3, exactly d | 3, 1.0000 d |
| cell centre to nearest sphere | √(3/2) d = 1.2247 d | 1.2247 d |
| net of cells vs net of spheres | inversion image plus a shift; NOT a proper image under any of the 24 cube rotations; handedness pseudoscalar (−48, +48) vs (+48, −48) | inversion: yes; pure shift: no |

The corpus builder's net is exactly my hand +1 net shifted: all 324 (768) contacts and all 324 (768) ten-rings are the same sets (`own/compare_corpus_stdout.txt`). So "the hand used throughout this branch" is the textbook Laves coordinates as written, and nothing in the wave results depends on the hand (I ran both).

One gap in the saved test, which does not change the verdict: for K3 the saved script shows the cells are a point-inversion image of the spheres and are not a pure shift of them. "Opposite hand" strictly needs every proper motion excluded, rotations included. My check excludes all 24 rotations, so the claim is right; the saved evidence alone was a little short of it.

### B. Waves (T1 to T5) — all confirmed by my own work

Exact results from my sympy derivation (both hands):

- H = (contacts→rings)†(contacts→rings) satisfies H² = (tr H/2)·H identically in k. So the six squared frequencies are 0, 0, 0, 0, tr H/2, tr H/2 at every wave vector: exactly two live branches, exactly equal to each other, everywhere.
- ω² = (κ/ρ)[30 − 24 cos X cos Y cos Z − 2(cos 2X + cos 2Y + cos 2Z)], X = √2 k_x d and so on. Identical to the result note's formula.
- It is zero only at reciprocal-lattice points; its maximum is 48 (ω = 4√3 = 1.2247 c/d).
- c² = 32 κd²/ρ exactly, in every direction. Cross-checked by a separate argument: every ten-ring has vector area 4√2 d² along a ⟨110⟩ direction, and c² = κ·(1/3)Σ|area|²/(2ρd²) = 32.
- ω = ck[1 − β(kd)²], β = 3/16 − (n_x⁴+n_y⁴+n_z⁴)/24 exactly (7/48, 1/6, 25/144 on [100], [110], [111]). Same for both waves.
- Why the two coincide: if each ring is labelled by the one contact that threads it, the 6×6 matrix is a diagonal phase times a complex antisymmetric matrix at every k (residual 6×10⁻¹⁴ over 200 random k). Antisymmetric matrices have their singular values in equal pairs. This supports the conclusion of the result note's own "why" paragraph, which its author marks as an unchecked argument.

Sampled tests, mine against the saved:

| Test | Mine | Saved | Threshold |
|---|---|---|---|
| T1/T3: wave vectors with exactly two nonzero branches | 4,096/4,096 for each of three grid shifts; 1,000/1,000 random | 5,096/5,096 | all |
| smallest and largest live frequency, half-shifted grid | 0.783195, 6.905873 | 0.783195, 6.905873 | — |
| largest "still" value | ω² ≤ 2.7×10⁻¹⁴ | ω ≤ 7.3×10⁻¹⁵ | — |
| T1: ω(2×10⁻³)/ω(10⁻³) | 1.99999896 to 1.99999913 | same from the saved speeds | linear in k |
| T2: worst squared along-k fraction | 5.0×10⁻¹⁸ | 7.5×10⁻¹⁸ | 10⁻⁶ |
| fit residual | 3.127×10⁻⁸ | 3.127×10⁻⁸ | — |
| T4: spread of leading-order speed, 25 directions × 2 | 6.8×10⁻¹⁴ in c² (2.5×10⁻¹³ from 32) | 3.0×10⁻¹⁴ in c | 10⁻⁹ |
| T5: \|g\| on [100], [111] | ≤ 1.7×10⁻³⁶ (40 digits); exactly 0 | ≤ 3.1×10⁻¹³ (double precision) | 10⁻⁶ |
| block check, 768 values | my 4³ block vs corpus table: 9×10⁻¹⁴ | 1.0×10⁻¹³ | — |

### C. Saved scripts: rerun and reading

| Script | Fresh vs saved output |
|---|---|
| `cp_struct.py 3` | byte-identical to `struct_L3.json` |
| `cp_struct.py 4` | byte-identical to `struct_L4.json` |
| `cp_waves2.py` | byte-identical to `waves2.json` |
| `cp_waves.py` | all leaves identical except one round-off figure (`block_vs_wavevector_form_max_diff` 7.8×10⁻¹⁴ fresh, 1.0×10⁻¹³ saved) |
| `cp_bloch.py` (self-check) | 6 contacts, 6 rings, 4 cells; identities to 5.6×10⁻¹⁵ and 5.3×10⁻¹⁵, as the result note's §9 says ("below 6×10⁻¹⁵"); no saved output file exists for it |

Reading the code: it computes what the frozen tests ask. The grid, the random sample, the directions, the two values of kd, the extrapolation, the fit and the definition of g are as frozen. The threshold for "nonzero" (10⁻¹⁰ of the largest) is the script's own choice, and harmless: the gap is fifteen orders. No tolerance was loosened, no branch skipped, nothing hard-coded, no failure caught and hidden. The eight scripts printed in the result note's appendix are character-for-character the saved files, and all 221 numbers in the appendix's four wave and structure output blocks occur verbatim in the saved outputs.

### D. Result note against the frozen file

- All fifteen frozen test strings are quoted identically in the result note; thresholds unchanged.
- Commit order (read-only git): frozen note `54e6b0e` at 2026-12-22 00:01:01 UTC, result `5a96f21` at 00:17:09, a later 8-line addition `52d6a90` at 00:45:08 that touches only §7. The frozen file has not changed since its commit. (Commit order shows the freeze came first in the history; it cannot show that nothing was computed beforehand.)
- Every wave-part number quoted in the text was checked against the saved outputs: 5,096; 7×10⁻¹⁵ / 8×10⁻¹⁵; 0.78; 6.91; 1×10⁻¹³; 34.3904; the six β values; 31.999999999997; 3.0×10⁻¹⁴; 7×10⁻¹⁸; 3×10⁻⁸; 4×10⁻¹³; 5×10⁻¹³; 1.3×10⁻¹⁵; 2×10⁻¹⁴; 0.0100 and 2.740567 → 2.750567; the whole §2 table. All agree.
- Things marked exact are exact in my work: c² = 32, the cosine formula, β, 4√3, the identities on the blocks, g = 0.
- The frozen expectation E5 (the two waves differ at order (kd)² away from the axes) was wrong, and the result note says so plainly in §0 and §5. Correct: they do not differ at all.

### E. Could each reported PASS have failed?

| Test | Real test or built in | Basis (mine) | Does the result note say so? |
|---|---|---|---|
| K1, K2, K3 | real, about the net | exhaustive searches could have found unequal counts, extra closed triples, or no mirror relation | n/a |
| T3 no third wave | built in | 6 numbers − 4 zero marks ≤ 2 for any energy made of loop sums; still exactly 2 with random unequal ring weights | yes (§3.1 and frozen E1) |
| T1 exactly two, linear in k | part real | adds that the ten-rings lose neither wave anywhere away from k = 0 | partly |
| T2 sideways | built in | follows from "no zero mark" alone, with no energy: 200 random patterns orthogonal to the zero-mark shifts have along-k fraction ≤ 5×10⁻¹⁸ | no. It says the waves need M2; it does not say T2 is M2 restated |
| T4 one speed, all directions | built in, given all rings alike | cubic symmetry leaves only second-rank tensors at long wavelength; with unequal ring weights the two speeds differ and depend on direction | no |
| T5 no handedness | real | a one-handed net allows a term linear in k; it is absent here only because of the cell structure and the truncated energy | yes, in §3.4 and §7; not in §0 |

### F. The point the result note left untested (my probe, outside the frozen tests)

Frozen M3 leaves out "terms that couple two different rings". The result note, §3.4: "Whether the equality survives them was not tested." I tested it (`own/probe_coupling.py`, output `own/probe_coupling_stdout.txt`). Extra energy: ε·κ times the product of the ring sums of two rings that share exactly n contacts, signed by whether they run the same way along the shared contacts. This is built from loop sums (so M2 holds) and is invariant under every symmetry of the net.

| Pairs coupled | Largest split of the two squared frequencies, 50 random k, ε = 0.05 | g at ε = 0.05 (same on [100], [111], [110]; same at kd = 0.01 and 0.02) | g/ε at ε = 10⁻⁴ |
|---|---|---|---|
| rings sharing 1 contact | 24 % | 0.35 | 4.246 |
| rings sharing 2 contacts | 26 % | 0.30 | 4.245 |
| rings sharing 3 contacts | 12 % | 0.071 | 1.414 |
| rings sharing 5 contacts (same cell) | 1×10⁻¹⁵ | below 10⁻¹³ | 0 |

Checks on the probe itself: the weighted sum A₁ + 2A₂ + 3A₃ + 5A₅ equals (contacts→rings)(contacts→rings)† − 10 to 10⁻¹⁴, and A₅ equals 2 − (rings→cells)†(rings→cells) to 2×10⁻¹⁶, both of which must leave the waves equal, and do; and the three g values obey the first-order identity that follows, g₁ + 3g₃ = 2g₂ (8.488 against 8.490 at ε = 10⁻⁴). With the first of these terms at ε = 0.05 the count stays two (third value 10⁻²⁰) and the leading-order speed is the same for both waves and in the three directions tried, 4.38178, to 2×10⁻⁷ (what is left is the (kd)² term that my two-point extrapolation does not remove here). So T1, T3 and T4 are untouched, as expected of tests that are built in, and T2 follows from M2 whatever the energy. T5 is the one that goes: the frozen mark |g| < 10⁻⁶ is passed only if ε is below about 2×10⁻⁷ (rings sharing one or two contacts) or 7×10⁻⁷ (three).

So the absence of handedness is a property of the nearest-term energy, not of the medium as a class. The result note's comparison "gear medium: about 10⁻⁵⁰ m; one number per contact: about 5×10⁻²⁸ m" holds only if such couplings are absent. If they are present at relative size ε, the same polarization measurement that bounded d for the gear medium bounds roughly ε·d here.

### G. Physical numbers recomputed (`own/bound.py`)

- Source figure: the arXiv abstract page for 2402.06009 (stored copy of 2026-10-07) gives E_QG,2 > 6×10⁻⁸ E_Pl at 95 % and DOI 10.1103/PhysRevLett.133.071501, as quoted.
- E_Pl = 1.2209×10¹⁹ GeV, so E_QG,2 > 7.33×10¹¹ GeV (note: 7.3×10¹¹). ħc = 1.97327×10⁻¹⁶ GeV m (note: 1.973×10⁻¹⁶).
- Convention E² = p²c²[1 − (E/E_QG,2)²] against ω = ck[1 − β(kd)²] gives d = ħc/(E_QG,2 √(2β)). Correct to leading order.
- d < 4.99×10⁻²⁸ m with β = 7/48 (the smallest, so the loosest bound); 4.67 and 4.57 ×10⁻²⁸ m for [110] and [111]. Note: "about 5×10⁻²⁸ m". Agrees.
- 2.4 fm / 5×10⁻²⁸ m = 4.8×10¹² ("about 5×10¹²"). Planck length 1.616×10⁻³⁵ m is 1.6×10¹⁵ times 10⁻⁵⁰ m ("fifteen orders"). Agree.
- For information, not in the note: the direction-dependent part of the speed is (kd)²/36 between [100] and [111]. Against isotropy at 10⁻¹⁸ at a wavelength of 1 µm that gives only d < 10⁻¹⁵ m, far weaker than the arrival-time bound, so leaving it out changes nothing.
- The figure "about 10⁻⁵⁰ m" for the gear medium comes from another note and was not checked.

## Discrepancies

| Id | Severity | What |
|---|---|---|
| D1 | medium | The one-screen summary (item 2: "No handedness at all … This medium has none to hide") and the §3.5 table of grain bounds state the absence of handedness, and the relaxed bound that follows from it, without the caveat that §3.4 and §7 carry. My probe (F above) shows the property is lost at first order when rings are coupled to each other, the term M3 declares left out: g ≈ 4.2ε, 4.2ε, 1.4ε. The frozen T5 itself is not affected. |
| D2 | low | T2 and T4 are reported as passes with very small numbers and no statement that they could not have failed (T2 follows from M2 alone; T4 from cubic symmetry with all rings alike). The note is open that everything rests on M2, and it does explain T3 as a count. |
| D3 | low | K3: the saved script rules out a pure shift only, not a rotated copy, before calling the net of cells "the other hand". My test rules out all 24 rotations; the claim is right. |

No number in the wave part of the result note is wrong. No frozen test was changed.

## What I verified directly, and what I only inferred

Verified directly by my own independent construction and derivation: every row of tables A and B; the exact formulas; the controls in E; the probe in F; the arithmetic in G; the identity of the corpus builder's contacts and ten-rings with the textbook net.

Rests on rerunning the saved code or on reading: that the saved scripts are the ones that produced the saved outputs (they reproduce them to the last digit bar one round-off figure); the saved script's own seeded sample of 1,000 wave vectors and 20 directions (mine are different samples, same verdict); the corpus's own whole-number tables as loaded by `corpus_loader.py` (I compared their contact and ring sets and their block spectrum with mine, not every matrix entry); the commit order as evidence the freeze came first.

## Limits of this audit

- The charge part was not audited.
- "Sampled" tests are samples; for T1, T3, T4 and T5 I also have exact algebra, so those do not rest on sampling. T2 rests on 25 directions plus the argument in E.
- The probe in F covers three families of ring-to-ring coupling at lowest order. It shows the equality of the two waves is not protected; it does not classify every possible added term.
- The LHAASO figure was read from the arXiv abstract page (a stored copy), not from the journal article; the sign convention for E_QG,2 is the standard one from memory, as in the note.
- The derivation-1 bound (10⁻⁵⁰ m) and anything else from other notes was taken as quoted, not checked.
- Nothing under the repository, `/home/user/audit/saved`, `/home/user/audit/reported` or `/mnt/project-files` was created or changed (checked by file times after the runs). The repository engine, solvers and tests were not run; only the two static builders were called, through the copied loader.
