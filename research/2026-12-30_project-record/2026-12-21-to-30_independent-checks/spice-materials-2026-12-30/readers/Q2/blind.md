# Q2 blind work (written before opening page, notes or scripts). Scripts: w/b1.py b2.py b3.py
Cube a = 1e-31 m, Z = 471.113 ohm, so C = 7.080e-43 F a wall, L = 1.5715e-37 H a seam. 13.8 Gyr = 4.355e17 s = 1.306e26 m = 1.306e57 voxels (fixed size; 4.3e57 if they stretch along).
FIRAS table and limits below are from memory; web check comes after, marked as such.

(a) LEAK across every wall: light's energy fades at G/C (half its energy is in walls, power G V^2). Oldest light, 13.8 Gyr.
 Equal loss at every beat = grey body, exp(-tau) B(T). Refit of the 43 FIRAS points (own fit: T, dust, grey share free): grey share = -0.7e-5 +- 4.6e-5, so < 1e-4 at 95 %. (Same fit gives mu +-3.4e-5, published 4e-5, so the fit is sound.) The dimming does NOT hide in the temperature: long waves want dT/T=-eps, short ones -eps/x.
 G/C < 2.3e-22 /s; R across a wall > 6e63 ohm; Q > 1.5e37 at green, > 4e33 at 160 GHz.
(b) RESISTANCE in every seam: same with R/L: R < 3.6e-59 ohm. (a)+(b) share ONE budget: G/C + R/L < 2.3e-22 /s.
 Conditions: resistors COLD. Resistor at the light's own temperature gives back what it takes: no limit from FIRAS, then only dimming of far lamps (supernovae against BAO, few % over ~8 Gyr, some 500 times weaker). Resistor warmer than the light: glow, a stronger limit. Resistors at one fixed temperature lose/give at other times.
 Heat: 1e-4 of 4.2e-14 J/m^3 = 4e-18 J/m^3 = 4e-111 J a voxel. Trivial to store, if they've any heat capacity.
 History: rate fixed per second means nearly all loss is late (t before z=1100 is 3e-5 of total); a rate that grew faster than 1/t backwards would need rework. Before z~2e6 the spectrum is remade, no limit.
(c) COIL across every wall: floor beat w = 1/sqrt(Lw C). PDG 1e-18 eV (solar wind, Ryutov 2007) = 1.52e-3 rad/s, period 4100 s: Lw > 6e47 H. Galaxy field (Chibisov) 3e-27 eV: Lw > 7e64 H, model-dependent. Timing of bursts ~3e-15 eV: Lw> 7e40 H.
 CATCH: a coil across a wall is a PLASMA, not a photon mass. Own levels on a 4^3 cube net: all 66 curl-free patterns (charges' own fields) go from 0 to exactly the floor beat, at every wavelength. So a charge put on a voxel does not keep its field: it rings down/up at the floor beat. A massive photon keeps a charge's field out to c/w. So electric fields that stand still for longer than 1/w give a limit of their own (a charged body holding for days: w<1e-5), net at rest assumed. Magnetic limits carry over.
(d) TURN by a hand. Two different things:
 - turn equal at every wavelength: 0.2 to 0.35 degree hinted for the oldest light; 0.3 deg / 1.3e57 = 4e-60 rad a voxel.
 - a real hand in a reciprocal net of C, L, mutual L: k+- = k(1 +- g k a), turn = g k^2 a a meter, grows as beat squared. g = 1 at 1e-31 m: oldest light 129 rad, 200 keV burst light 1e19 rad. Burst polarization (xi ~1e-16) : g < 1.6e-20. The burst sets it, 15 powers stronger than oldest light (g<4e-5).
 - own levels: a turn equal at every beat (term k0*curl) makes the store NEGATIVE for waves longer than 2pi/k0 (lowest level -k0^2/4): no passive net of parts can do it. With g-type hand (curl^T(1+gS)curl) no level is negative.
 - hand in reciprocal net unwinds on way back; magnet (Faraday, gyrator) doubles. Equal-at-every-beat isotropic term also unwinds.
 - A turn of the axes shared by everything incl. matter can't be seen.
(e) BEND: C = C0(1+(V/V0)^2). LHC light by light: Born-Infeld scale >100 GeV: 1.5e28 V/m: 1.5 mV a voxel. CMS/TOTEM quartic 0.073 /TeV^4: 2e30 V/m: 0.2 V. BUT known physics itself bends: pairs give V0 = 1.3e20 V/m = 1.3e-11 V a voxel (slow fields only, below the pairs' energy). So limit is on EXTRA bend. Magnet experiments (PVLAS) test bend at some 7 times the pairs' value.
(f) SWING of ohms at 2x visible: photons made in pairs out of the zero-point: rate per volume w^2 g^2/(pi c^3), g = w d/2. Sky 7 nW/m2/sr spare: g<1.2e-10 /s: d < 7e-26. Gain alone: light redshifts out of the band, d < 9e-18 (10 % brighter); without redshift 7e-35 (for light that stays in band). So NOISE sets it if space grows, by 8 powers. All voxels in step assumed.
(g) CHANCE differences, share s a wall: 1/mfp = k^4 a^3 s^2/(6 pi) (walls only; twice with seams). 1 PeV, 10 %: 2.9e9 m. 1 PeV from 1.4 kpc: s < 8e-7; Cygnus X-3 3.7 PeV at 9 kpc (2025): s < 2.3e-8 (1.7e-8 with seams), 35 times stronger.
Rows I'd expect to be missing: slanted pace differences (two-way 1e-17/1e-18), two paces for two swings (1e-37/1e-38 from polarized bursts), slow drift place to place, grain's own lag (time of flight, quadratic), leaning (no two-way sign), long links, pump at other beats, noise of balanced supplies.
"Limit for one voxel": all are for a flaw shared by all 1e57 voxels in the row and adding up in step. Says nothing on one voxel: one odd voxel scatters k^4 a^6 s^2/6pi = 3.5e-101 s^2 m^2 at 1 PeV.

## Newest measurements, by web, still before opening the page
- Photon mass, PDG live (Dec 2026): headline still < 1e-18 eV (Ryutov 2007). Listed but not used: Luo 2003 7e-19, Tu 2006 1e-19, Chibisov 1976 3e-27, Adelberger 2007 1e-26 (Proca, galaxy field; "no limit feasible" if the mass comes from a Higgs), Yan 2024 (Jupiter, Juno) 2.5e-18.
- Turn: ACT + Planck, arXiv 2608.06480: 0.277 +- 0.057 deg (a hint of a turn, not only a limit): 3.7e-60 rad a voxel.
- FIRAS redone, arXiv 2206.02762: mu < 47e-6 (95 %).
- Cygnus X-3, arXiv 2512.16638: photons of 3.73 +- 0.41 and 3.08 +- 0.34 PeV.
- Burst polarization, arXiv 2503.18277: eta < 1e-15 to 1e-16 (95 %), same law as my g: g = eta x 1.6e-35/1e-31 < 1.6e-19 to 1.6e-20.
- Cyg X-3 distance, arXiv 2309.15027: 8.95 +- 0.96 kpc (or 9.67).
- 1301.1312 (Ellis, Poltis, Uzan, Weltman) read whole: 0.01 % is there, for a violated reciprocity (a GEOMETRY that dims every color alike), set by eye with T held at 2.725 K; it says photon loss is "usually chromatic" and that "such an achromatic effect can be confused with calibration errors". The number carries over to an equal loss, as my own refit (T free) confirms: 1e-4.
END OF BLIND PART, page not opened before this line.
CORRECTION after the comparison: the turn term in w/b3.py touched charges' own fields, so its negative levels proved nothing. Rebuilt in w/b3fix.py so that it leaves them alone: still negative (lowest -0.23 at k0 = 1 on 12^3), equal turn at 20 to 160 voxels a wave; a real hand stays at or above zero and its turn falls by 4 for each doubling of the wave.
