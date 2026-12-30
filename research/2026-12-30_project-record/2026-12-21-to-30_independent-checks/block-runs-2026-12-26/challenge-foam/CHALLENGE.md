# Challenge of the check on the foam run (Q2235 to Q2243, section 9ZC)

Own code: own.py (foam by scipy; rule as in the test note; and an exact reduction of the one-tick matrix to K y = F(omega) y on the voxels, K Hermitian, checked against one application of the rule to 1e-14), c1/c2 (levels, dial, both quarter turns), s0 (wall area per room, foams of 15,625), fog, fog2 to fog5 (hits read from exact levels of a box), slide, astray, crab, rest. Outputs beside them. No cloud was stepped, no saved script rerun. The saved outputs were read.

## FOAM-1 / ST-C3: the fog limit stands
Derivation. With w = sqrt(area)(A + n.sigma B) the long-wave equation is  S(x) omega psi = S(x) mu beta psi + 2 V alpha.p psi, S = wall area in a given room. So the only long-wave unevenness is S per room, V = -(omega - mu beta) delta. Golden rule: share per length s0 k^4 d^3/(2 pi), for any weight; angle (1+cos)/2 exactly.
- s0 from own foams: 0.0085 to 0.0091 (+-0.0007). Second way: S goes with the cube root of the number of middles, so s0 = (spread of number)/9 = 0.0096.
- Hits, new way: 12 levels of the six longest waves of a box are alike on an even medium. Spread from exact levels over first order from S: 1.05 (weightless, kd 0.63 to 0.35), 0.93 to 1.00 (mu 0.127). Root(voxels) x relative spread stays 0.13 to 0.14 from kd 0.8 to 0.35: that is the k^4 law.
- The runs' own reading (hits further than 5/6 mc), nothing fitted: law 0.183 to 0.207 per cent, runs 0.164 to 0.192; finer 0.062 to 0.070, run 0.062.
- Crab (2.3 PeV, 112 microgauss, rate 0.16 of the limit; arXiv 2111.06545 opened): one round 4.3e15 m, gain 4.3e15, cooling 2.7 to 4.1e15. d under 2.1 to 2.5e-34 m; for one gyroradius 3.9e-34; hits weighed by how far they turn: 2.4 to 4.4e-34. At 4.0e-32 m a hit every 6e8 m.
Tried against it: random walk instead of a straight way (would need a longer way than the cooling way allows); a real foam evened out by moving middles to the bubbles' centres (long waves of S stay, 0.006 to 0.012 at q 0.25 after 1 to 20 rounds).
In the note's favour: 4.0e-32 is a right upper bound by pace, and "Section 9UB had the same" is said of "makes no room for larger voxels", which stays true. Wrong are the size left, "to a factor of about two", and 9UB's own pointer "costs the electron nothing ... since, as a run: the same". 9UB's fog goes with k^6 (0.00013 in front, row 211), this one with k^4.

## FOAM-2 / ST-C5 / ST-C8
Speed off Einstein's at 1.73 mc, same room: four contacts -2.1 (worst -3.9), six -3.3, twelve -4.0, fourteen -4.1, foam -4.2 to -4.5. +90: foam -2.0 to -2.4, fourteen -1.4, four -1.3. Finer: -1.0, -1.9, foam -2.0 to -2.2. Same tick (0.127): four contacts -3.4 mean, -6.0 worst.
Sentence in the note is true of the two blocks compared. Result note omits the sign; test note has it.
Dial on foam: at -100 degrees the electron is within 0.5 per cent at 0.5, 1 and 1.73 mc, and the antiparticle 7, 9 and 13 per cent slow. Fine voxels: B 0.074 with either sign.

## FOAM-3 / ST-C1
Slow dial = top speed of a fast electron: 1.10928 and 1.10928 at mu 0.127; 1.0104 at 0.01. So no two top speeds for ONE particle. Shift 1.035 mu, first power, in proportion to weight. At 4.0e-32 m: electron 3.9e-20, muon 8.0e-18 (not 9), proton weight 7.1e-17 (not 8). At 2.1e-34 m: 2e-22 and 4e-20. Both notes do give two values (10.9, 7.9).

## FOAM-4 / ST-C4
Identity checked on a foam squeezed five times one way: wall areas face unevenly (0.315, 0.318, 0.367), speed alike to 6e-6. Test note's table shows 0.9897 three times beforehand. Of the 0.31 per cent in end speed 0.20 is Dirac's own (0.8567, 0.8559, 0.8550); 0.14 is left for the throw.

## FOAM-5 / ST-C2
Slide miss, one wave: mu 0.127 four contacts 24.6, fourteen 24.8, foam 25.7; 0.086: 18.1, 18.2, 19.0; 0.05: 11.3, 11.4, 11.9; 0.025: 6.0, 6.1, 6.3. Goes to nought with the first power. Turning moment, closed form (c0/c)^2 mu tan(45deg - mu/2)/sin mu = 0.717, 0.788, 0.865.
## FOAM-6, FOAM-7: as stated. 3.30 x 1.1547 = 3.81. Saved 'raised' 5.69 and 5.41 per cent, 0.035 and 0.030 of the whole; no word in either note.
## ST-C6
(8 sin w - sin 2w)/6 = w - w^5/30, by hand. End gaps 0.118, 0.122, 0.122, 0.023 become -0.015, -0.011, -0.011, -0.006. The dip while the push sets in, -0.09 (finer -0.04), stays, and the note says so.
## NEXT
2 tested: a self-closed stub at each voxel so that wall area plus stub goes with the room. Root(voxels) x spread then falls 0.052, 0.042, 0.034, 0.021 at kd 0.79, 0.63, 0.45, 0.31 (area rule 0.13 to 0.14 throughout): fog k^6. B 0.046. Pace would then set the size again, about 5e-32 m. Price: own speed 0.24 in place of 0.36 of a spacing a tick. Rest stays exact.
5: 0.02 of a spacing 0.31 per cent, 0.05 1.8 per cent.
## NEW1
0.76 along x holds the flash's sideways push; the finer run had no flash. Foreseen without it 0.311 lengths, run 0.3175. Like for like 0.745 to 0.812 (rows alone 0.795 and 0.886).
