# Reader D: the review held against AVE-Core's files at f16a83ea

**Verdict.** The review reads AVE-Core correctly on nearly every point, and its quotations match word for word. But one statement overlooks a ruling, one sentence on July is wrong, and AVE-Core's own current explanation is missing. The outcome, "missed", stays. The proposed wording must change.

## Must change

1. **"AVE-Core never says what counts" is too strong, and the proposed text repeats it.** Volume 3 itself, `06_solar_system.tex` lines 169 to 170, records a ruling of August 4, 2026: "the Axiom-4 kernel keys on the TOTAL LOCAL FIELD". Line 183 adds that the kernel "never sees the solar field in isolation". The knowledge base says the same (`oort-cloud-saturation-boundary.md` line 38).
   - Taken at its word, this selects "all visible matter", which lands on the gas. It speaks against a separate halo for every galaxy, and against Volume 3 line 212 and both scripts, which treat each body alone.
   - Two limits: line 48 of that leaf says the ruling's own record is still owed, and the ruling names the saturation factor, not the square root in front of it.
   - I tried that loophole on the 72 listed galaxies, with own square roots and the saturation read from the total pull. The strengths are 0.33 and 0.18, and the small cluster stays level (0.229 at the galaxies, 0.220 at the gas). With each galaxy alone I get 0.35 and 0.19. The nearest miss stays a miss.
   - The proposed sentence would contradict the next chapter of the same volume.

2. **"The one way out it leaves, gas at 0.8 times the stars" misreads the July note.** The way out it names is a halo made by the stars only (lines 24 to 30, 32 and 50), which it calls underived. Its table (lines 154 to 160) also passes at a gas ratio of 2.0.

3. **"30 to 40 times too heavy" holds only inside 100 kpc.** I get 30 and 41 there. At the note's own radius of 250 kpc, with the review's star model, it is 13 to 18. The bullet gas's factor 12 is for 100 kpc, too.

## Left out, and it speaks for AVE-Core

- **Its current explanation.** Since May 17 the knowledge base says the halo "co-moves with stars because stars are what generates the strain" (`bullet-cluster.md` line 23). That is the "stars only" row, but the page never says so. In the review's own `results.json` this row passes the place line fixed before the first run: the peaks lie 2.5 and 29 kpc from the galaxies. "Level" is a later, stricter criterion. It is fair (0.104 against 0.103), but the page should say so. The strength fails either way.
- **A separate operator.** `dm-mechanism-unification.md` lines 14 to 22 and 121 say clusters use a different operator from galaxies. The page should name and answer this defense: I found no formula for that operator, line 179 lists its size as open, and `bullet-cluster.md` line 10, the scripts and the July run all use the galaxy rule. The review's choice of rule stands.
- **Its own honesty.** The script's header has said since May 17 that the name "FDTD" is misleading. The knowledge base grades this claim 0.40, "do not build on", and calls the offset "matched-by-construction" (`vol1/claim-quality.md` lines 479 to 480).
- **Its success elsewhere.** The same rule is reported within 11.5% on the 87 best galaxies. The page only says "not rerun".
- **Its testable claim.** One halo-to-matter relation for all merging clusters (`bullet-cluster.md` lines 56 to 58).

## Claim by claim

- **Vol 1 lines 412 and 432:** stands. The distance argument is AVE-Core's own (May prereg, line 32: 46 Mpc in 150 million years).
- **"Retired on May 17":** true for the main leaf (line 10). Seven other lines, listed below, still tell the shockwave story.
- **Vol 3 lines 210, 212 and 217:** stand. The best defense, "far below saturation" (`bullet-cluster.md` line 28), fails, because far below saturation the rule is a pure square root.
- **Vol 3 lines 226 to 230:** stand. I get 109.4 and 12,024 ampere-turns. The folders I had hold no tank test, only the archived script. I did not check the maker's 2.64.
- **Vol 3 line 245:** the verdict stands, but the claim is not judged on its own terms. The line credits this offset to "ponderomotive substrate-strain halos", not to ν_kin. The right answer: their source and size are not derived. "The halo rule never uses ν_kin" is true of the printed formula, and 600 km is right (607).
- **Line 221 and the knowledge base's line 154:** quoted correctly. The files here carry no date for "since June".

## The scripts and July

What the page says the scripts compute stands. The holes are 360.6 and 114.0 kpc, the ceiling is 0.620 a₀, and 0.36 against 11.4 a₀ is right. The arrow tip sits 150 kpc from the big core, inside its hole.

July's 11%, "DORMANT" and the miss are reported correctly. The ledger books the miss as Grant's ruling of July 13 (`program-arc-map.md` lines 405 to 406). "Dormant" fails even with July's own masses: its main gas cloud stays below 0.8 a₀. What the 11% means in the source paper I did not check. The missing data file is confirmed (`sparc_catalog_ingest.py` line 57), but that catalog is public.

## The proposed wording

It is fair in tone but incomplete. Replace the "one body" sentence with: "AVE's ruling of August 2026 lets the rule see the total pull, which puts the lens on the gas. Separate halos for every galaxy come nearest, but gas and galaxies still come out level." Add that the stars-only source is AVE's own current reading and is not derived.

The fourth fix changes one line of many:
- **Shockwave still told:** `appendix-experiments.md` 30, `vol1/.../ch4-continuum-electrodynamics/index.md` 39, `multi-galaxy-validation.md` 58, `claim-quality-closure-roadmap.md` 114 and 282, `divergence-test-substrate-map.md` 678, `vol1/claim-quality.md` 436.
- **Match still claimed:** `dm-mechanism-unification.md` 19, 62, 64, 154 and 157 (the July note itself asked for 19, 62 and 154), `bullet-cluster.md` 35, `divergence-test-substrate-map.md` 294, 305, 307, 308, 552, 553 and 638, `claim-quality-closure-roadmap.md` 284 ("RESOLVED"), `vol3/claim-quality.md` 1080 ("independently-validated").
- **"Dormant":** `program-arc-map.md` 406.
- **Script header:** `simulate_bullet_cluster_fdtd.py` 20 and 44 ("CORRECT", "does not need changing").
- **Figure:** "Offset halo" and "Stalled gas" are drawn into the picture (`extract_bullet_stills.py` 116 to 130), so a new caption is not enough.

**What this rests on.** The files' own text, plus my arithmetic in `checks.py` and `total_field.py`. I ran no AVE-Core program. `galactic_rotation.py` is not in the folder, so I took the rule from Volume 3.
