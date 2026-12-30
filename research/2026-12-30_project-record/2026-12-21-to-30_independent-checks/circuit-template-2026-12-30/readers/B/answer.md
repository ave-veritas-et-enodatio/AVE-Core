# B. Neutrinos as three coupled lines
The sums rerun to the digit and stand. The wording of T10, "nothing is saved" and "two coils" needs mending, and the law file lacks the function T9 needs.

**1. T10 contradicts law line 4. DOESN'T HOLD as worded.**
Said: "nought: the two neutrals are not tied" (unit_tests.tsv:12). But: "Three coupled lines" (README.md:22).
Found: they are tied; T2K and SNO read the tie. The circuit then gives 2.8e-55 for muon to electron and light, 5e41 times under the limit of 1.5e-13. The leak is some 2.5e-18 m wide and the beat hundreds of km, so the tie has no length to work over. With three equal weights it would be exactly nought. Sure. Rests on M (settings, limit), B (loop formula, from memory).
Mend: "2.8e-55: the neutrals are tied, but the tie has no length to work over."

**2. "Swapping reads six numbers ... Nothing is saved" (PLAN.txt:363). STANDS ONLY IF it means where the six come from.**
Six settings and one sign (the order) face about 25 headline readings (my count) and over 1,100 data points in NuFIT 6.0. Tested with no setting left:
- The load's size, set free: 1.05 of the computed one (0.82 to 1.62), from five solar shares.
- Counter-cases, chi2 on those five: law 0.9, no load 170, other sign 348, load on another line 282 or 324.
- Slip as 1/energy^n, reactor against beams: n = 1.003 +- 0.006 (blind.md has this sign turned).
- sin^2 th12: 0.306 +- 0.013 from solar data, 0.3092 +- 0.0087 from JUNO.

"Six" is generous: 180 degrees, which is no twist, lies within one uncertainty (212 +26 -41).
Consistency, well tested. Rests on M (shares), R (weight differences, through this law), B (weak constant, solar model).
Strikes: a third independent beat, shares not adding to one, a wrong day-night size, JUNO and the beams disagreeing on the order. Gallium source tests already lean against it: about 0.8 where this gives 1 (from memory, not looked up).
Mend: "The six are read, not explained. But some 25 readings hang on them, and the load's size and the energy law had no setting to turn."

**3. T9 is right but weak, and the law file can't make it.**
0.33 at 8.1 MeV and 0.318 at 10 MeV agree: the script's formula gives 0.332 and 0.318. No script or output prints the 8.1 value.
Counter-case: without any load the four Borexino shares still pass (chi2 6.7 on 4, p = 0.15). SNO's 0.317 +- 0.018 at 10 MeV decides, and both tables omit it.
circuit_law.py section 4 has only beat length and load: no angles, twist or share, though README.md:35 says it "takes settings and gives observables". The load also needs a minus sign for antineutrinos.
Mend: add the SNO row and the functions `share`, `kept_from_sun`, `muon_to_e_light` from `/home/user/audit66/run/B/section4_patch.py` (needs numpy).

**4. Typed-in densities. The shares STAND, the densities have no source.**

| Kind | Typed | Mean where made (hep-ph/0404042) | Share, typed / mean |
|---|---|---|---|
| pp | 68 | 61.3 | 0.546 / 0.547 |
| Be7 | 87 | 80.7 | 0.526 / 0.528 |
| pep | 80 | 67.2 | 0.511 / 0.518 |
| B8, 8.1 MeV | 93 | 89.3 | 0.332 / 0.337 |
| B8, 10 MeV | 93 | 89.3 | 0.318 / 0.321 |

They are 4 to 19 % high; the shares move by 0.007 at most.
"at 2.0 MeV that load cancels the detuning at the center": 93 isn't the center. With 102.6 there (from memory) it is 1.90 MeV, and 2.18 where B8 is made. Rests on B (solar model).
Mend: use the means, name the source, write "near 2 MeV".

**5. "Your two coils with slightly different cores are how neutrinos swap" (PLAN.txt:321). STANDS ONLY IF the coils are lines read along their length.**
The mixing is the same mathematics: two real tied tanks keep at least 0.1543, as the neutrino formula says. Three things differ:
- Tanks slip by the difference of weight, in time. Neutrinos slip by the difference of weight squared over 2E, per length.
- Ordinary EE has the right part: a line with a cut-off (a waveguide). Its phase per length is sqrt(f^2 - fc^2), so fc^2/2f comes by itself (exact 0.0012508, formula 0.00125 at E = 20 weights). T, given one top speed.
- Plain coils work alike both ways. At 212 degrees, in empty space, muon to electron is 0.048 and electron to muon 0.035. That needs a one-way part, such as a gyrator. No measurement demands it yet.

Mend: "Two lines with slightly different cut-offs, tied together, swap exactly like this along their length."

**6. "Its electrons load only the electron's coil" (PLAN.txt:362). STANDS ONLY IF differences are meant.**
Matter also loads all three alike through the Z, and a common load drops out (B). Counter-cases: point 2.
Mend: "load the electron's line more than the other two".

**7. "The response does depend on the frequency content of the kick" (PLAN.txt:362). The beat lengths STAND (988 and 33,564 km per GeV); the wording misleads.**
A pure tone swaps too. One exact 2 GeV tone keeps 1.00, 0.51, 0.007, 0.48, 1.00 as muon neutrino at 0, 500, 1,000, 1,500, 2,000 km, steady in time. A spread of tones blurs it: at 10 % only the average, a half, is left after 20 beats. A single mode never swaps. T, from the law.
Mend: "The beat's length grows with the frequency. One pure tone swaps too, along the way. A mixture blurs it."

**8. Ohms: "None" (PLAN.txt:132). STANDS ONLY IF it means light's line, at first order.**
There h/charge^2 has no value: blank is right, nought ohms wrong. Counter-case: on the weak lines a neutrino has a charge. Its h/charge^2 over the line's own ohms is 29.5 (W) and 45.8 (Z), against 68.5 for an electron on light's line. Weak volts and amperes apart are P. Rests on R (weak strength).
Mend: "None on light's line. On the weak lines 30 to 46 times the line's own ohms."

**9. "at every energy we can read" (PLAN.txt:321). BY LABEL.**
The table has four; SNO and Super-Kamiokande read more. Mend: "at four energies Borexino reads".

**10. What STANDS.**
- Blind against script: Daya Bay 0.930 both, JUNO 0.318 and 0.317, T2K muon to electron 0.052 both, NOvA 0.048 both.
- Against measurement: Daya Bay far over near 0.945, measured 0.940 +- 0.012. KamLAND 0.596 at a single 180 km, about 0.65 with my rough spread of distances, measured 0.658 +- 0.064. T2K and NOvA: joint fit, P-value 0.75; no event counts found (web budget ran out).
- "Fewer settings": the ring gives 0.00036 and 0.0591 eV, as said. 0.3182 is right, 2.3 uncertainties off 0.3036 +- 0.0064 (source not checked), 1.0 off JUNO alone.
- Fifth spot: 12 THz, "Three coupled lines, distributed" and "Seven numbers" stand. Swapping reads six of the seven, never the lightest weight.

**Energy.** What goes in comes out: the three shares add to 1. The sun's load, about 7e-12 eV, is given back on leaving.

Sources: arXiv 2105.13858, 1109.0763, 2312.12907, 2511.14593, 2211.14988, 1203.1669, hep-ex/0406035, 2410.05380; PMC12545204.
