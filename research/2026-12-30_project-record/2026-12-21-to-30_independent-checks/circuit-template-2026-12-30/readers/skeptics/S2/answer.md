# S2. Tank, port, tests, wiring
Sums: `tank.py`, `tests.py`.

## 7. HOLDS IF called a missing label, not a wrong number
One tank holding the electron's weight: 510,999 V rms, 722,662 peak; 124.4 A rms, 175.9 peak; charge on C 1 q rms, 1.414 peak; energy half and half. L and C are right.
V0/I0 = h/q² is legitimate and needs no mending: one h/q and one q for each beat. The README says "a way of counting". Only "rest current" misleads: as rms it fills L to 1/39.5 of its share.
Too mild: "That fixes its volts, amperes and ohms" is false. One h stored and one charge through the wire each beat, taken literally, give sqrt(L/C) = 32 or 8 times ħ/q² (both ways or one way counted).
Sentence: "19.8 A is charge per beat; the coil carries 124.4 A rms. The 4,108 ohm rests on a second, unsaid pick: one charge rms on C."

## 8. First half HOLDS, last sentence FALLS
Q 10.9 in series and 0.09 in parallel are right. Poles confirm Q = (R/Zc)(corner/rate)^4: within 1.3 % at a corner three times the rate (filter Q 0.7, R/Zc from 1,000). The file's filter Q of 38.5 makes it 18 to 21 % off there.
But the fifth power comes from the RATIO R/Zc staying the same:

| Zc, R grow as | Leak, parallel | Leak, series |
|---|---|---|
| f^0, f^0 | 5 | 5 |
| f^1, f^0 | 6 | 4 |
| f^0, f^1 | 4 | 6 |
| f^1, f^1 | 5 | 5 |

So R was chosen. A bare load falling as f^-4, no filter, also gives 5.000.
Nor are the ohms in that ratio the 4,108. Neutron, Lambda, D0 and B0 have none on light's line, yet follow the law. With ħ/q² and one R, a quark with a third of a charge would leak 9 times too fast; bottom lands within 3 % with color's correction (reader A).
Testable: muon and tau load the weak line alike. Their lives give 5.0006 ± 0.0010 (electron door) and 5.0018 ± 0.0010 (muon door).
Sentence: "No port is drawn; what keeps light's port shut at rest is borrowed. With a load behind the filter the fifth power comes out if load over tank ohms is the same for every particle. That is a pick, and tau against muon tests it: 5.001 ± 0.001. Light's 4,108 ohm has no part in it."

## 10. HOLDS IF re-sorted

| Heap | Tests |
|---|---|
| A reading could strike it, and wasn't put in | T2, T4, T6, T6b, T7, T8, T9, T10, T13 |
| Same, yes-or-no law put in | T11, T16 |
| No test | T1 identity, T3 circle, T5 sets, T12 no number, T17 itself |
| Candidates | T14, T15 |

- T5, T14, T15, T17 already admit it.
- T8 belongs with T7: both put in a count and work out the load. T10 and T13 do give a number, nought.
- T3: weight ratio times the two loads gives 206.7669881, every digit: a circle. That the weight comes from muonium's magnet splitting is from memory (web budget ran out before CODATA's text). The muonium paper (hep-ex/9907013) gives 206.76838(17) from the tick, so loads of 6.7 ± 0.8 ppm. That is T2 again: count once.
- T2: 220 MHz over, 22 uncertainties; the paper's full sum leaves 5.6 ± 9.9.
- T6b: its lengthwise share, 0.693 ± 0.014, puts the W at 81 ± 3 GeV (lowest order); 60 would give 0.805. Point 1's "even the top can't tell 60 from 80" is true of the width only.

Worse: "what the circuit gives" is typed text in `build_tables.py`, without pass lines. Only T1, T5 and T6b are asserted in code (`circuit_law.py`).
Sentence: "Of 18 rows, 11 could be struck by a reading, all through borrowed laws; none tells one vacuum from another. The results are typed in; code checks three."

## 11. HOLDS
No file reads the list, though functions take weight, alpha and bias as arguments.
Sentence: "The names are labels. The functions turn by hand; the tables and tests don't."

## 25. HOLDS IF the start is named; minor
From light alone, electron and proton do need twice their weight; the muon needs 106 MeV, not 211. The page's ledger says "made as a pair" and is right.
Sentence: "Rename the column 'energy in, made as a pair'."

## 31. HOLDS, incomplete
"Corner hard-coded in one function" misses two. `load_of_matter_ev2` has the weak constant inside 1.52588e-4, so turning the bias leaves the sun's load still. `weak_filter` types Q 38.5.

| Function | A material must supply |
|---|---|
| `tank` | each pattern's rate, charge step, one h for all |
| `light_line_ohm` | L′, C′ against h/q² |
| `pair_step` | charged patterns, half units |
| `weak_filter`, `corner_factor` | a gapped line's lowest rate, loss |
| `weak_strength` | bias, grip |
| `leak_rate`, `muon_shape` | light one-handed products, turns ratios |
| `w_width_gev` | count of loads, color's strength |
| Neutrals | weights, angles, sign |
| Missing | shares, color's drift and string, gravity, swap sign |

Sentence: "A material can put its own function in front (parts in, setting out, fewer parts than settings) or replace a shape, such as the corner's. The first can calculate; the second can be struck."

## Nobody has this
One LC tank swings its charge from +1.41 q to -1.41 q each beat; an electron's charge is steady. Two such tanks a quarter beat apart, half the weight each, hold one q, 511 kV, 124.4 A and the stored energy constant, with the same L, C and pitch. Draw that.

Energy: the weight sits in the tank and ends in R. No gap.
