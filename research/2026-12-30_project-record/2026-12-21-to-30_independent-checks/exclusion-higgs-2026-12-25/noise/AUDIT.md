# Independent audit of the step "the electron in the vacuum's noise" (Q860 to Q869)

Order kept: test note, own work, own_verdict.md, then scripts and saved outputs, then result note, then section 9HG. (The script index showed me the result note's file name, that is its title, just after own_verdict.md was written.)

## What I ran
- Own code (folder own/): flux noise on diamond and cubic nets (q860.py); pairs' charge noise (q862.py); one-loop electron in a weak magnetic field by ordered expansion in the kinetic momentum of old-fashioned perturbation theory, continuous time, any net or smooth vacuum, Feynman and Coulomb gauge (se.py, lat.py, lat_run.py); running sums (t2.py); closed forms by fit (fit.py); other cuts (cuts.py); light's own shift from the fermion loop (cgam.py); light faster or slower than the electron (mismatch.py); arithmetic (arith.py).
- Copies of all saved scripts except the picture and note makers (folder rerun/): ports, count, charge, shake, closed, check, net keeps, net turns, magnet. Comparison by own/cmp.py.

## Lines
| line | could fail? | own numbers | verdict |
|---|---|---|---|
| Q860 | only the dB band | 3.0505/2.7945 lines, -21.73/-20.97 dB; cubic 2.946/2.699, -24.95/-24.19 dB | holds; the exact sum is Gauss's law put in |
| Q861 | hardly | T^2 law to 3.7 %, 20 dB at 5.3 and 5.1 hops | holds |
| Q862 | hardly | 6.72e-23, 6.03e-22, 1.59e-21 s | holds; belongs to bell-curve windows; infinite without averaging in time |
| Q863 | yes (constant), slope no | slope 1.04 (10 to 20 hops), 13.47 % in all, 2.7e13 electrons | holds, but the 3 per cent only from 20 hops on; "two thirds" is Coulomb gauge |
| Q864 | yes | -0.932 %, -1.24 % | holds with light's line held fixed |
| Q865 | yes | halves kept apart: 1.0765, 1.0263, 1.00837, 1.00172, 1.000504 at 5, 10, 20, 50, 100 hops; links that turn: 1.0511, 1.3006, 1.3043, 1.2053, 1.1340 (own miss off) | holds in part, as the note says |
| Q866 | yes | 0.2039, 0.4325, 1.219, 15.5 GeV | two of four clauses fail, as the note says |
| Q867 | yes | 12 of 24 bands the other way round | fails, as the note says; last clause is true of the smooth cut, not of the net |
| Q868 | no | 7.31e-14 m, 1047.4, 1052.2 MHz, 4.57 | holds |
| Q869 | no | 1/115.0, 1.19, 7.1 to 7.3 | holds |

## What I derived
1. Sharp cut |k|<K in the rest frame, all rates kept, m=1, e=sqrt(1+K^2), densities times pi/alpha:
   rest energy K-e+2/e; inertia K-e+2/e-5/(3e^3)+2/e^5; moment 5(e-K)/3-7/(3e)+2/(3e^3); sum of the last two 2(e-K)/3-1/(3e)-1/e^3+2/e^5. Feynman and Coulomb gauge agree band by band to 1e-13. Integral: (alpha/2pi)*2[K(e-K)/3+K/e-(2/3)(K/e)^3], which is the note's formula with v=K/e.
2. A cut on the photon alone keeps the Ward identity, so each band's inertia and moment (bare mass fixed) are gauge invariant. It breaks the electron's Lorentz invariance: rest energy and inertia differ by alpha/(3 pi) however large K is; read with the rest mass the "excess" goes to 5/3 of alpha/2pi. The electron then comes out 0.039 per cent FASTER than light. So the sign in Q864 belongs to the net.
3. Without the diagrams with pairs only half of alpha/2pi is left.
4. Other cuts: Euclidean four-momentum: rises all the way, 0.5 at 0.348, 0.854 at 1, 0.9 at 1.216, miss 1.2/Q^4, so 1e-9 at 0.095 GeV. Regulator mass: 0.79 at 1, miss 2/3 m^2/L^2, 13 GeV. Proper time: 0.75 at 1. In all three nothing is "taken back" and a noise that ends at the own length leaves the excess 15 to 25 per cent SHORT, which is what Q866 and the P3 rule had fixed.
5. Steady share of the rest energy's logarithm: 2/3 in Coulomb gauge; the time-like share is 1/2 in Feynman gauge. Steady share of the INERTIA in Coulomb gauge: -2/9. Steady share of the excess: -2/3, moving 5/3.
6. On the first net, carried to 5e-28 m: weight +13.47, inertia +15.33, moment -15.22 per cent (also from the note's own stored rows). The note quotes 13.5 from the net beside 12.05 and 11.93 from a smooth sum cut at 1/a. 13.5 on the weight and 12.05 on the inertia together would make the electron faster than light by 0.7 per cent; the note finds it 0.94 slower.
7. Light's own shift from the same electron on the net: -0.30 % (first net), +0.04 % (second). A compact line (ring energy a cosine) slows light by a further 1.8 % at 1/137, more than the electron is slowed.
8. Excess with light's speed off the electron's by d: d ln a/dc = -2.33. An untuned 0.94 per cent changes the excess by 2 per cent (2.5e-5 of the magnet); agreement to 1e-9 of the excess asks for speeds equal to about 4e-10.

## Reruns
All nine stored outputs (ports, count, charge, shake, closed, check, net_keeps, net_turns, magnet) came back the same: no figure differs by more than 1 part in 1e7. The code computes what the lines say: no smooth stand-in, no tolerance and no small net does the work. nz_core.py and my se.py share no formula (closed frequency integrals and a vertex at finite q there, ordered kinetic momentum here) and agree to 5 or 6 digits. The picture maker and the note makers were not run.

## Faults
F1 (medium) Title, "In short", 9HG: "long waves add, short waves take back", "22 per cent too large" stated without condition; it is a property of the cut in |k| with the kinetic mass as yardstick (point 4). Section 13 only says that a moving observer sorts otherwise.
F2 (medium) "mine, as far as I know" / "not seen in print": Dupont-Roc and Cohen-Tannoudji, "Effective Hamiltonian approach to g-2 - relativistic calculation" (Les Houches 1982, printed 1984): three functions of hbar omega/mc^2 for rest energy, kinetic energy and moment, integral of f2-h equal to 1/2 (eq. 66), "the contribution of the domain x>1 to the integral is negative", and the rest/kinetic constant traced to the non-covariant cut. Same limits as mine (4/3 for slow, 3/2x for fast waves). The 1978 paper that the note quotes announces it in its section 5.3. The scan's formulas are garbled, so I compared limits, sign and total and not each symbol. The integrated form in v I did not find.
F3 (medium) 12.05/11.93 "down to a voxel" are not the net's figures (point 6).
F4 (medium) "So the best-known number is deaf ... It only asks for a fine grain" (9HG): it also asks for equal speeds to about 4e-10 after the pull (point 8). The result note names equal speeds as an input; 9HG's "put in" list does not.
F5 (medium) "It slows the electron ... against light" (9HG) without the condition that light's own line is left as it is; condition stands in the test note and in section 6 of the result.
F6 (medium) "asks for waves up to 15.5 GeV at least": belongs to the cut; 0.095 GeV with a four-momentum cut.
F7 (low) Title "One port of its voxel shows nothing" against Q861: from about two hop times on the port shows the charge, after 5.3 it stands 20 dB above. 9HG says "at a glance", which is right.
F8 (low) "two thirds from the steady field" is Coulomb gauge and the rest energy only; not said.
F9 (low) Q863's "to 3 per cent" is read from 20 hops on; 10 to 20 hops gives 1.040, 5 to 10 gives 1.12.
F10 (low) P3 is listed as out though its fixed rule does not strike; openly said in the result, not in 9HG.
F11 (low) Remark on the books, first page: "makes the excess 22 per cent too large" holds only for this cut. Both pages are quoted fairly (lines 31 and 74 found).
F12 (low) "the spin's own magnet gets weaker" is at fixed bare weight; in magnetons of the real electron the moment gains in every band. "The noise shakes / the noise lifts": the split between noise and own reaction depends on operator ordering (Dalibard, Dupont-Roc, Cohen-Tannoudji 1982), not said.

## Verified directly
All ten lines with own code; closed form; both nets in Feynman gauge at 3.3 to 100 hops (Coulomb gauge at 20 hops on the first net); other cuts; mismatch; book lines; abstracts and quotes of Fan 2023, Bourilkov 2000, Dupont-Roc 1978, Barut 1988.
## Only from the saved scripts
Rows finer than 100 hops, two-step running of the strengths, Bethe logarithms from scratch, 11.8/11.7 dB at a distance on the net.
## Not checked
Ceilings from section 9Z, 8.5 per cent of 9DD, NA63, Boyer, Kitano; that the magnet comes out the same on the four-port net (by head in the note); anything beyond first order apart from point 8.
