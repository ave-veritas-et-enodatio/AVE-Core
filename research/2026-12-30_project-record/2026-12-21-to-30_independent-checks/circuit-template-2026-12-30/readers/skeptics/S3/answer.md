# S3. Points 9, 12, 13, 14, 29, 33

`three_coupled_lines.py` reran to the same output. My sums: `sums.py`, `twist.py`, `kaon.py` in `/home/user/audit66/sk/S3/`.

**Point 9 (T10). HOLDS.** I get 2.8e-55 (2.6 to 4.0e-55 over four twists and both orders; loop formula from memory), 5e41 times under the limit. "Nought" is right in size, wrong in reason. The draft misses that T10 can fail: a heavy extra neutral with a tie product above about 1.3e-5 would break the limit. So point 10 misfiles it under "no number from the circuit".
Sentence: "T10: the neutrals are tied. Three light lines give 2.8e-55, far under the limit, and the test would catch a heavy fourth one."

**Point 12 (T9). HOLDS IF "weak" means load against no load.** Chi2:

| Case | Borexino's four | With SNO |
|---|---|---|
| Computed load | 0.8 | 0.8 |
| No load | 6.7 (p 0.15) | 170 |
| Flat 0.50 | 4.0 (p 0.41) | 103 |
| Wrong sign | 14.9 (p 0.005) | 351 |
| On muon or tau line | 11.4, 13.1 (p 0.02, 0.01) | 285, 328 |

The draft misses a circle: the angle 0.3036 comes from a fit that includes the sun (from memory). With JUNO's angle alone (0.3092) chi2 is 0.9, against 164 without load, and the load set free is 1.12 (0.85 to 1.89). The typed densities move shares by 0.007 at most: petty.
Sentence: "T9: Borexino's four speak against a load of the wrong sign or on the wrong line, but not against no load. SNO's 0.317 +- 0.018 does that. Use JUNO's angle, so no solar reading goes in."

**Point 13. HOLDS IF it's an addition, not a correction.** "About 25" is one reader's hand count and includes the readings that set the six, so fewer than 20 are checks.
Sentence: "True: no setting is saved. Add that the load's size and the energy law had no setting to turn and came out right. Write 'at four energies'."

**Point 14. First half HOLDS IF; "a twist needs a one-way part" FALLS.**
- *Coils.* Tanks slip by plain weight only at their rest rates. Two tanks whose squared rates are p² + m² slip by m²/2p, so the page's coils are nearer to right than the draft says.
- *Cutoff lines.* The slip fc²/2f comes out: 7 % off at twice the cutoff, 0.06 % at 20 times. Two conditions are missing: one pace for all lines, and the tie in the shunt coils that make the cutoff. Tied through shunt capacitors, the slip grows with the tone, the wrong energy law.
- *Twist, counter-case.* I solved a ladder of six lines, two for each kind, fed a quarter beat apart, plain coils and capacitors only. Its network matrix is symmetric (no one-way part) and its coil matrix positive (passive). At 212 degrees it gives muon to electron 0.0478 and electron to muon 0.0348, in both directions of travel, as the neutrino formula does. The other turning sense swaps the numbers, as antineutrinos do. Three single lines do need gyrators, or ties that change along the way (then the way back shows the opposite twist).
- *Where one is needed.* The sun's load has the opposite sign for antineutrinos (from memory). Plain coils give 0.0382 where the formula gives 0.0315; a gyrator inside the electron's pair of wires gives 0.0315.

Sentence: "Lines with slightly different cutoffs and one pace, tied through the coils that make the cutoff, swap exactly like this along their length. A twist needs two wires for each kind, not a one-way part. The load's opposite sign for antineutrinos does need one."

**Point 29. HOLDS IF "four gave way" becomes one.**
- Transformer (1006.5754): yes, but a proposal without a size.
- Coupled coils (1703.07785, abstract): needs a second, supposed gravity field, so it isn't known physics.
- Breakdown (2305.18521): not opened. A published comment (2306.07628) says its formula can give negative rates. The authors' reply is unread.
- Gyrator (1903.00223): about light, never mentions one-way behavior, and the effect depends on the chart chosen. The measured drag around a turning mass is better (from memory).

The two empty boxes, by title only: triangle diagrams in gravity (1705.10262) may fill star and delta; three-phase light has only man-made copies. Six boxes were never tried. Two of those are plainly wrong: ferrites and gyrators, under "light and electrons", are made of electrons.

"Exact", eleven rows. As mathematics: Smith chart, FFT. In a limit the row names: small signal, tank, Thevenin, passive and causal. In a limit it doesn't name: L′ and C′, coupled coils, noise. Not exact: damping, and star and delta beyond the electron.
Sentence: "'None found' means 'not looked for' in most boxes; one of six tried gave way, on paper. Two rows marked exact aren't: damping, and star and delta beyond the electron."

**Point 33. HOLDS IF limited to neutrinos.** Quarks do need three copies, so page line 454 stands there.
Sentence: "If neutrinos are their own opposites, their slot has nine numbers, not seven, and two copies are enough for a twist. Swapping can't see the extra two."

**Nobody has this.** The toolbox files kaons under Gyrator. Two tanks tied by a plain coil, with losses on other axes, do it without one: reading a kind as a turning sense, the two ways differ by 8 % (asymmetry), and by nothing without losses. Read the papers on kaon circuits first (hep-ph/0012381, hep-ph/9912506); my fetch budget ran out.
