# E. The tank, the slots, the tests

**Short.** The arithmetic is clean. The words around the tank are not: its amperes belong to another picture, no port is drawn, and "18 tests" is really six that could fail. The good news: the leak filter does work as a circuit, once a load is drawn.

## 1. One tank, two different currents. STANDS ONLY IF I0 is called a counting current
Said (PLAN.txt 75): "It stores one h of energy for each beat and passes its charge once a beat. That fixes its volts, amperes and ohms".
Found, for the electron's tank holding its whole weight:

| | rms | peak | table |
|---|---|---|---|
| Volts on C | 510,999 | 722,662 | V0 = 510,999 |
| Amperes in L | 124.4 | 175.9 | I0 = 19.80 |
| Charge on C | 1 q | 1.414 q | |

V0 is exactly the rms voltage. I0 is 2 pi too small. With I0 as rms, L holds 1/39.5 of its share. The ringing tank moves 5.66 q per beat, not one. I0 fits one charge going round a ring. Starting SPICE at 511 kV with an empty coil stores half the weight.
Sure (algebra). Rests on: T (E = hf, lossless LC), P (once a beat).
Mend: add slots `Vrms = V0`, `Irms = 2 pi q f0`, and write: "I0 is q per beat, not the coil's current. V0/I0 is 2 pi times sqrt(L/C)."

The ohms, volts, L, C and Q = 2 pi f0 tau hold for any weight. A measurement could strike only E = hf, a single exponential decay, or width = 1/life. Nobody has measured a particle's L or C (N).

## 2. For SPICE: right values, not buildable as written
- 529.2 H, 31.35 uF, 1.2356 Hz and "keep every ohm": STANDS (T). Q and R also stay. Not said: with V0 kept, the slowed tank holds 8.2 MJ, 1e20 times too much. Mend: "choose any level; joules are not to scale".
- Missing: series or parallel, a port, a source, a load, a coupling ratio. Counter-case tried: wire the electron straight to light's line. Q = 1/(4 pi alpha) = 10.9 in series, 0.09 in parallel: the "lossless" electron is gone in under two beats. Say what keeps that port shut at rest; it is borrowed (B), not in the circuit.
- `weak_filter` is tied to nothing. It is only printed (circuit_law.py 66); the life comes from the formula in `leak_rate`. The W's Q appears as 38.5, 37.6 and 37.55.
- T17 names circuit_law.py as source, but no such run is there.

**I tried it, and it works.** Parallel tank, series C1, shunt L1 across a load R (poles, no time stepping). Q = (R/Zc) x (corner / rest rate)^4 by itself; the slope settles at 4.00, and levels off above the corner. Two conditions:
1. The load sits behind the filter. The table's `R_series_ohm` can't do it: it is the life written again, and using both halves Q.
2. Every tank has the same ohms. Then the leak goes as rate^5.00. With equal C it is 4.0, with equal L 6.0. So the "algebra" ohms carry the fifth power.

Bench values: R 41.08 kohm, L1 2,495 H, C1 0.739 uF, corner 3 times: Q = 875. For the muon, R = (384 pi/a^2) Zc = 4.3e9 ohm gives Q 3.51e17 (put in, not found).
Warning: with filter Q 38.5 the slope between corners 3 and 5 reads 4.3, not 4. Use filter Q 0.7, or compare with 1/|weak_filter|^2.
Energy: the weight goes in, sits in the tank, ends in R. No gap. Rung CONSISTENCY (B: weak law; P: load value).

## 3. The 18 tests, sorted

| Heap | Tests | Count |
|---|---|---|
| Could fail, independent | T2, T4, T6, T6b, T7, T9 | 6 |
| Identity or circular | T1, T3 | 2 |
| Sets a setting | T5 | 1 |
| Put in by hand | T8, T11, T16 | 3 |
| No number from the circuit | T10, T12, T13 | 3 |
| Tests itself | T17 | 1 |
| Compression candidate | T14, T15 | 2 |

T8, T10, T11, T13 and T16 could fail too, but would strike a hand-put value.

- **T1**: alpha defines it.
- **T3**: CODATA's magnet ratio is its weight ratio times the two loads. I get 206.7669881, every digit. So PLAN 232, "The same to all these digits", is no check. Strike it, or use a muon weight not read from muonium.
- **T2**: "from weights alone" misses by 220 MHz, 22 uncertainties (9.8 MHz). Textbook recoil (174) and Lamb shift (60) close nearly all of it. CODATA's muon weight comes mainly from another muonium line, so it is only partly independent.
- **T4**: the numerator is "from the spin algebra" (tools_on_known_physics.py 21), so borrowed, first order only.
- **T6**: tau (0.2 and 0.5 %), neutron and pion are honest. Kaon and bottom partly circular: their turns ratios are read from such decays. Below the corner only the bias counts, so these decays hardly see where the corner is.
- **T6b**: the measured width is uncertain by some 13 %, not stated. "0.698 lengthwise" is right but not in circuit_law.py.
- **T7**: nine equal loads give 11.11 %, 2.8 uncertainties off. Color's correction makes it 10.84.
- **T9**: a flat 0.50 also passes (chi2 4.0 for 4 points, circuit 0.8). Weak test.
- **T10** says the neutrals "are not tied"; T9 ties them. Known physics gives about 1e-54, not nought.
- **T16**: 1.000021 is gamma. Against twice Newton's half it is 1.0000105 +- 0.0000115.

"18 tests" is no fair headline for a sweep. Fair: "six checks that could fail, all with borrowed laws; none tells one vacuum from another" (README 48 agrees). circuit_law.py itself asserts only tank algebra, T1, T5 (circular) and T6b.

## 4. Tables
- circuit_law.py runs "ok" and matches the tables. build_tables.py and four scripts reproduce byte for byte. 119 cells recomputed: none off. W, Z and Higgs agree with PDG 2026's page; the rest with its data package. STANDS (M, T).
- "One circuit for every particle" has an L and C for 8 of 18. Light and nine neutral rows have none.
- README 26: "Turn one there and every row that names it moves." DOESN'T HOLD. No code here reads thelist.py; weights and lives come from the PDG package, and no function grows the proton's weight. For a sweep this matters most. Mend: "names only; nothing is wired yet".
- `in_J`, "least energy in to make it", is wrong for Delta++, charged pion, W, kaons, top, muon and tau. Counter-case: a pion on a proton makes one Delta++ with 1,232 MeV, not 2,464. Mend: "energy in if made as a pair".
- slots.tsv 22 allows half units "0, 1 or 2"; Delta++ has 3. Units are right.

## 5. PLAN.txt numbers
- "One circuit for every particle": every number STANDS. But light's 376.730 ohm is like sqrt(L/C), not like h/q^2 in the same row.
- "What scales": STANDS, except: "over 26 powers of ten" (line 8) should be 27.3 by the script's own output, 16.5 below the corner. "3.1 %" is first order; the ohms rise 3.24 %.
- Energy ledger: every number STANDS (0.06^2 is 0.36 %, they write 0.35). The isolation row pays for one electron, 8.19e-14 J, while the electron row pays for a pair. Mend: say where the opposite is.

## Not checked
The sources of T13, T14, T15; the 9.8 MHz (from PLAN 605); PDG pages other than the bosons'. Where T2, T3 and T6 read their weights and ratios: from memory, not looked up.
Files: `/home/user/audit66/run/E/` (circuits.py, last.py, recompute.py). Source: https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf
