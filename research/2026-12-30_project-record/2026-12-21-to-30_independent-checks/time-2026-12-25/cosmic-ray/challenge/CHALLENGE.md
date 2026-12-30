# Challenge of the check on the cosmic-ray limit (time.md sections 5, 8, 9; flash.md; Q2035, Q2037, Q2038, Q2044)

Own code here: iron_rate.py, iron_xi.py (stopped by me after the 3.2e20 rows), disp24.py, pdf.py, foam_c.py, misc.py, gl.py.
Saved scripts be_bundle, fl_level, fl_equal rerun from copies in rerun/: output identical to the saved one.

## The decisive point: what may an iron nucleus shed?
Shedding a slow wave (Q2 = k^2 - E^2 > 0) is deep scattering read backward. With w = push of the quantum in units of one nucleon's push p = E/A and
Lam = 2c(dp/hc)^2 p^2/m^2: Bjorken x = w/(1 - 1/(Lam w^2)). One nucleon on its own: x <= 1, Lam >= 6.75, d = 3.6e-35 (edge), 4.4e-35 (body). Whole nucleus: x <= 56, 6.4e-37 (the note).
Between the two the nucleus can use several nucleons at a time. That is rare, but the ray has 1e19 m and more of way.
For a Planck length on 8 grips at 3.2e20 eV: least x 2.2 (edge), 2.7 (body), e.g. w 1.15, x 2.6, Q2 2.1 GeV^2. Electron scattering on iron has been MEASURED there
(nucl-ex/0508026: 1 < x < 3, Q2 1.4 to 2.6). Rate in the scaling measured (arXiv 1008.2713: exp(-14..15 xi), Q2 2.8 to 7.4): 1e-4 to 4 hard quanta a meter. With a much
harsher fall (16 for each unit of x): 5e-12 to 2e-8 a meter. Way at least 1e19 m. So a Planck length is out for iron at that energy by 7 powers of ten and more in the rate.
Largest size left for iron, 8 grips: scaling in xi 3.5e-36 to 6.8e-36 m; harshest fall 1.0 to 1.4e-35; gentlest (slope 7, cumulative pions) 1.8 to 3.5e-36.
So 2e-36 to 1.4e-35 m, 0.1 to 0.9 Planck lengths. The note is 3 to 19 times too strict; the checker's upper figure (3.6 to 4.5e-35) is no limit, as no nucleon is alone;
its whole-nucleus figure (1.0 to 1.3e-35) agrees with my harshest case.
Ray one error lower (2.27e20): sizes double. Scaling in xi still excludes a Planck length (0.4 to 0.85), the harshest fall does not (1.0 to 1.7).
Pairs of the simplest electron (slowed 4 times, the one section 5's table uses): least x 1.3 to 1.6 at 3.2e20, 2.6 to 3.2 at 2.27e20. Size limit about 1.4 times smaller again.
The second reader's correction (1.4 to 3.7e-36) lets all 56 nucleons take the recoil for every quantum; it lies at the strict end.

## 24 ties
Script's net: 0 ties to a voxel's own past, 12 at the same moment, 6 to each neighboring layer. Net of the words (Z^4 and Z^4 + 1/2): 2 ties to own past and future. Fourth-power terms: same size, opposite sign (disp24.out).
Mirror test there (N = 160, 60 waves): phase clean, simplest electron fails in 43 of 60, down to -1 in 100.
Fifth-power share by my own evolution from another start (Les Houches toy densities): 0.0004 to 0.0008 at the net's scale. Bounds 5.4e-30 (iron), 1.1e-31 (helium), 1.3e-32 m (proton). Own-rate quarks: 1.1e-29 for iron. 3.5e-29 stays out.
Iron escapes only within 0.74 degrees of an edge, 2.5e-4 of the sky; the galaxy's field turns it by some degrees on 300 pc, so hardly at all.

## Foams whose voxels last (foam_c.out), smooth time, unit = cube root of a voxel's size
Light's slowing c: 0.025 to 0.035 (strewn by chance), 0.013 to 0.014 (evened), 0.010 to 0.0145 (Kelvin), against 0.083 on 8 grips. be_foam's own printout (0.999997 at 0.01) agrees. The second reader's values are 2 to 5 times lower.
Limits go with c^(-1/2): iron then allows 0.2 to 2 Planck lengths. So section 9's figure does not carry over to foams.

## Text checked
"beats without order" is the table's header in section 5, and section 6 says "For beats without any order (flashes)". So F5 is mostly answered by the text.
Section 10 calls the cosmic limits rough and names the quarks' shares and the rate. It does not name the energy's error, nor that a nucleus was let radiate as one thing.
Fly's Eye table: 320 +35 -40 (stat) +-85 (syst), combined +92 -94 EeV; type "not identified". Auger: heavier and purer up to 100 EeV. Gagnon and Moore: the lower bounds on K_1 and K_gamma "apply even if the cosmic rays are nuclei rather than individual hadrons", no reason given.

## Not certain
The fall of iron's structure function beyond x of about 3 is extrapolated. F2 at x = 1 is put at 0.001 for each nucleon from memory. Tree level only.
