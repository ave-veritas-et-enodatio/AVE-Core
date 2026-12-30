# Audit: survey of published results (lit-survey)

Audited: research/2026-12-22_published-results-for-media-of-this-kind_{prereg,result}.md (read only).
Web pages were read through WebFetch, which answers through a small summarising model. Quoted fragments are as reliable as that tool; no paper was read in full.

## Findings

F1 (high) S6 "reproduces the exact ring of ten to 3 per cent" (result 0.6, 2.6 table and text, 5.4).
- The "formula" column is 2N nu0 divided by the CLASSICAL flux energy (0.4894 J). The "exact" column (lock.json slip_ratio) is the splitting divided by the QUANTUM energy difference dE, which is 53% (J/U=1) and 72% (J/U=2) of classical.
- Splittings themselves, cut 2: J/U=1 formula 0.1875 vs exact 0.1032 (1.82x); J/U=2 0.0303 vs 0.0209 (1.45x).
- The exact numbers are also not converged in the count cut (the small-cluster result 2.3 says so). Own momentum-zero code ring_k0.py reproduces cuts 1 and 2 to all printed digits; cut 3 gives ratio 0.3704 (J/U=1), 0.0211 (J/U=2); splitting 0.0985 and 0.0155, so formula/exact splitting = 1.9 and 1.95.
- Even the ratio columns as printed differ by 3.3% and 4.3%, not 3%.
- What survives: E_C = U/4 as the two-island conversion; using U was off by 4; the frozen test R8 still fails.
- Not computed: cut 4.

F2 (high) 2.4 "They name as open: 'the emergent electrons are massless'"; 3 "their own stated limits"; 5.2 "stated by its authors: ... no weight, a tuned speed".
- Levin and Wen section IV.D (https://www.arxiv.org/pdf/hep-th/0507118): the massless electrons are a difficulty that "can also be overcome" (with emergent non-Abelian gauge bosons, finite mass much below cut-off without fine tuning, ref. Wen 2003). Speed: "we can tune the value of t". Three queries of the PDF agree; ar5iv did not reach the passage.
- "we do not know how to obtain chiral fermions" is correct (conclusion).

F3 (medium) 4 table S5: "second is wrong classically (no lower limit)".
- Kusenko hep-th/9704073 is GLOBAL U(1), derived with a cubic-plus-quartic potential; its footnote says local symmetry gives an upper limit.
- The gauged source the note itself cites, Heeck et al. 2103.06905 section VI, says Q and E "inherit both a minimal and a maximal value"; stability E < m Q implies a minimal radius. The note reports only the maximum.

F4 (medium) 2.2 "At this branch's strength of charge ... The open-angle result is then the nearer neighbour".
- Baig et al. finite-size scaling is at e^2 = 5.0 (about 55 times the branch's 4 pi alpha = 0.092). Not stated. The abstract does claim a second-order Higgs-Coulomb line; no statement about weak coupling was found in the part read.
- Cruz et al. also say that for fixed modulus a perturbative relation points to a possible first-order transition (with caveat); omitted, though "not settled" is stated.

F5 (low) 2.3 "grain's value must be larger by ... 5.3 per cent (spin one half)". 7.274/(137.036-7.274) = 5.6%. 5.3% is the fraction of the measured 1/alpha. Spinless 1.34% ok.

F6 (low) 8: "its loop variables commute with all of them ... (the second is in the text quoted in the sign step's frozen note)". That note (lines 41-45) quotes loop operators "commute with each other"; the paper says with H and each other.

## Confirmed
- Fradkin-Shenker PRD 19 3682 (1979): "smoothly connected"; fixed length; massless gauge bosons for continuous groups (link.aps.org, osti.gov/biblio/6248890).
- Cruz et al. hep-lat/9708011: all four quotes; lambda=infinity not simulated (arxiv.org/html).
- Baig, Fort, Kogut, Kim hep-lat/9407017: fixed length, noncompact, second order, nu=0.50(2), log-improved mean field, zero charge, compact first-order line (ar5iv).
- Levin-Wen: model, eq 9, fermions, 4 Dirac fermions, speeds, chiral quote.
- Tsuchiizu 1609.09762 (PRB 94 195426): levels, isotropy, slopes 1/2 and 1/(2 sqrt3). Factor 2 explained: paper's Bloch phases are k.v/2; script's matrix with a=1 gives 0.2887 and 0.5000.
- Yoshida, Takahashi, Wakabayashi 2601.13011: +-2 (middle 0), +-1; matches branch table.
- Hermanns-Trebst 1401.7678: chiral, length ten, 6 loops, 4 constraints, surface.
- Heeck et al.: maximal size and charge; Coleman condition. Kusenko quote verbatim.
- Rastelli-Pop-Hekking 1201.0539: eq 1, eq 13, N^-alpha, 3.24, 4.16, 128/pi^2, abstract sentence.
- Matveev-Larkin-Glazman PRL 89 096802.
- E_C = U/4, E_0 = U/8 algebra; frozen small-cluster estimate did use U.
- Arithmetic: 1.7e-30, 1.82, 7.27, 2583, 0.52, 1.62, R = 0.10/0.53/0.72.
- Saved sv_checks.py rerun (lock.json path redirected to copy): no differences from sv_checks.json.
- Frozen expectations S1-S4, S6 reported faithfully (S5 see F3).

## Not checked
- The searches in section 6 (whether run; "not found" claims).
- Coleman-Weinberg 1973 statement and the running-coupling formula (memory in the note; the latter matches the standard one-loop coefficient from my own knowledge, not retrieved).
- 29.8 pole weight, the branch's other numbers, spin-model commutation statement in section 8.
- Cut 4 of the ring. Full text of any paper.

## Note on the script
sv_checks.json holds alpha_exponent_at_JU (pi sqrt(J/U)) that the note does not report. Rastelli derive that power law for junction capacitance much larger than ground capacitance, which is not this branch's case, so no finding.
