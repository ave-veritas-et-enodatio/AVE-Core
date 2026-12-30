# The particle circuit template, version 0.2.1

STATUS: a draft of 2026-12-30 by the thread "Map known physics onto electrical engineering". Grant approved the plan it belongs to (2026-12-30, 15:38Z), not its details. The thread "Audit branch results independently" rebuilt the tables and checked 119 cells of version 0.1 the same day; its six slips are put right in 0.2 (list at the end).
WHAT IT IS: the same slots for every particle, with units, so that the SPICE circuits and the sweep of materials work from one list.
WHAT IT IS NOT: evidence for any kind of vacuum. It's known physics in circuit words. Nothing in it is fitted.

> BORROWED LAW: known physics in circuit words, settings in, readings out. A pass says nothing about a material. Alone it can only answer "calibrate", so don't count that against one. A material calculates a number only with a function of its own in front: parts in, setting out, fewer parts than settings. It can be struck where it puts a shape of its own in place of one here, such as the leak's curve. A material that breaks something taken for granted needs its own test. Settings aren't wired to the sweep's list yet. No function for motion, gravity, color's string, exclusion or the sun's shares. Taken for granted: one top speed, every direction alike, small signal, light without weight, charge never lost, waves that add, half units, three wires, three copies, neutrinos that aren't their own opposites (if they are, they need nine numbers, not seven).

## What scales
ONE LAW HOLDS ON EVERY ROW: beat^2 = rest beat^2 + (pace / wavelength)^2, the line with a stop band. Divide by the rest beat and all rows with weight lie on one curve: one prototype, scaled in frequency, as filter designers scale one low-pass. Light has no rest beat to divide by: it is the line that curve runs into. L and C both go as 1/rate, so the ohms stay (that is why 4,108 comes out on every row with one whole charge; six rows have it, ten have no port on light's line at all). What sets each rest beat is told: one number for each row, except W and Z, which follow from bias and weak, and the proton, which color grows.

## Files
| File | What is in it |
|---|---|
| `slots.tsv` | every slot: unit, whether it's measured, counted or worked out, and how |
| `particles.tsv` | 18 particles, the stable ones first (light, electron, neutrinos, proton), and one row kept open for a tank with a port on gravity only |
| `lines.tsv` | the lines a particle can have a port on: light, weak (W and Z), color, bias, gravity, and the neutrals' three coupled lines |
| `unit_tests.tsv` | 22 tests with the measured value, what the circuit gives, the rung, what each test is worth (11 could have been struck by a reading) and the script that works it out |
| `circuit_law.py` | the law as functions: settings in, circuit out. Only the standard library. Run it and it tests itself |
| `build_tables.py` | writes the four tables again (needs the python package `particle`) |
| `../project-instructions-2026-12-30.md` | the project's instructions as they stand today |

## The law in five lines
1. TANK. Every particle with weight stores one h for each beat: weight = h x f0. One charge crosses for each beat. So V0 = weight / charge (the rms volts across C), and the current that swings in L is V0 / 4,108.236 ohm = 2 pi x charge x f0: 511 kV and 124.4 A for the electron. The slot `I0_A` = charge x f0 = 19.8 A is a COUNT, one charge handed on each beat, not a current in the coil; V0 over that count is h / charge^2 = 25,812.807 ohm, V0 over the coil's current is sqrt(L/C) = 4,108.236 ohm, for one whole charge, whatever it weighs. All of that is algebra. What is not algebra: behavior follows the rate alone (test T2; T3 is a circle since muon weight and magnet come from one adjustment).
2. LIGHT. A distributed line, 376.730 ohm = 2 alpha h/e^2. Each kind of charge adds a loss step alpha/3 x charge^2 (three times that for quarks) above twice its rest rate.
3. LEAK. One second-order high-pass filter with its corner at the W, 1.943e25 Hz. Below the corner only strength over corner squared counts (one constant, set by the muon) and the slope, so the slow leaks show too little of the corner: moved from 80 to 60 GeV it would shift the tau by 0.02 % and the bottom quark by 0.2 %. The W's own door shows it, and the top quark. For one pair of loads 1/Q = (a^2 / 384 pi) x (f0 / corner)^4, with a = 1/29.5. One over the life = 2 pi f0 / Q, so it goes as the fifth power of the rate: that needs the load over the tank's ohms to be the same for every row, a pick that the muon and the tau test (measured power 5.0007 +- 0.0010). Above the corner (only the top quark) the same filter holds, but not for a single tone: the leak is spread over all pair weights and goes through the filter's own peak, so it climbs as the cube (`leak_rate_full`, test T6b).
4. NEUTRALS. Three coupled lines. Each mode slips by weight^2 / (2 x energy). Matter loads the electron's line only. The ties between the lines are real: they also let a muon fall to an electron and light, with a share of some 3e-55, because a kick that short leaves the lines no length to beat over.
5. COUNTS. Whole charge, half unit, swap sign, three phases, three copies, left halves only: put in by hand, on every row.

## What makes the weight (new in 0.2)
The tank gives the weight, it doesn't make it. Three kinds of part do, slot `weight_part`:
- A CONSTANT REACTANCE between a particle's two halves, a part whose ohms don't change with frequency, with opposite signs in the line's series and shunt arms (as hardware: a gyrator between two phases a quarter turn apart). Electron, muon, tau, the quarks. Not a plain coil to ground alone: hydrogen's second shell then comes out 29.2 GHz wide against 10.97 measured. With a part that turns the spin in step the coil passes too, and hydrogen can't tell the two apart. `../step1/weight_as_a_part.py`, 18 checks.
- A COIL TO GROUND, all along the line. W, Z, and light inside a superconductor.
- A LINE THAT LOADS ITSELF. Color, so the proton and everything else made of quarks.
The first two hang on the 174.1 GeV bias (light in a superconductor hangs on the metal's own). `tie_to_bias` is weight over bias and `tie_dB` the same in decibels: electron -110.6 dB, top quark -0.1 dB, W -6.7 dB. Each tie is told, one number for each particle. That's where the settings are.

## The common part (new in 0.2)
`common_part` is the zero sequence: what all halves or phases of a particle, or both wires of a line, share. For the electron it's a voltage (half the SUM of the two offsets; half the DIFFERENCE is the weight). Light's common part is Coulomb's static field: bound to its charge, no wave. W and Z have one that travels, the lengthwise wave. Color has none: three phases without a neutral wire. Gravity's is Newton's pull. The bias itself is a common level. One scalar can't be both the bias and gravity: `../step1/one_scalar_two_jobs.py`, 8 checks.

## What is a setting
The column `settings` uses the ids of `/mnt/project-files/calibrate-or-calculate/thelist.py`. It's a label: nothing here reads that file yet, so a setting turned there moves nothing by itself. Give the new value to the functions of `circuit_law.py`. They take the bias and the W's weight (`mw_gev`), not `weak`: strength = g^2/4pi with g = 2 MW/(sqrt2 bias), so a change of bias at fixed strength moves MW with it. Setting the names `BIAS` or `MW` anew after the import does nothing. Tanks: me, mu, tau. Light's ohms: alpha. The corner: bias and weak. The leak's strength: bias alone. Neutrals: nu1 nu2 nu3 n12 n23 n13 nd.

## For SPICE
- Real values are out of range (1e-25 F, 1e20 Hz). Slow everything down by one factor, for example 1e20: multiply every L and C by 1e20 and keep every ohm. The electron's tank is then 529.2 H and 31.35 uF at 1.2356 Hz.
- Don't type the loss resistor `R_series_ohm`: it's only the life written a second time. Let the leak come out: the tank with one end on ground, a series capacitor from its live end, then a coil to ground with the load R across it. Corner = 1/(2 pi sqrt(L C)) of that pair, Q = (R / 4,108 ohm) x (corner / rest rate)^4 (`leak_ladder`). Keep that pair's sqrt(L/C) at least 5 times the tank's ohms and R 10 times that again, and it holds to 5 %; with equal ohms Q comes out 25 % over the formula at a corner of 10 times the rest rate and 87 % over at 3 times. Not for neutrals.
- A Q of 3.5e17 can't be run in time. Move the corner close instead (3, 5, 10, 30 times the rest rate), read Q, and check the slope: Q goes as (corner / rest rate)^4. That's test T17.
- The tank is lumped and right only from outside: signals slower than f0, places further than `width_m`. For the proton it's a Thevenin equivalent and says nothing about the inside.
- Neutrals have no volts and no amperes on light's line. Leave those slots blank, don't put nought ohms.

## For the sweep
- `circuit_law.py` takes settings and gives observables, so it can stand where a law is needed. It's KNOWN PHYSICS' OWN LAW written as circuits: with it alone a sweep can only say "calibrate" again. To say anything new a kind of material has to replace one of its functions with something of its own.
- Three relations are compression candidates (`ring_of_three` in it, and tests T14b and T15). Don't use them as law.

## Rungs
CONSISTENCY: it agrees and doesn't clash. COMPRESSION: a measured number comes out by itself, with one setting less. PREDICTION: a number or effect nobody has measured, from a regime where every test passes. Everything here is consistency, except T14, T14b and T15 (compression candidates). There is no prediction in it.

## What it rests on
One top speed for everything, the same everywhere when read on the spot (tests: 1 part in 10^19 for electrons, 3 in 10^15 for gravity's waves). Quantum rules as they are. Three copies. Weights and lives as the Particle Data Group gives them in 2026. Local or bulk: at voxels of 1e-31 m every row is a bulk pattern, 1e13 to 4e25 voxels wide, so nothing here says what one part does.

## Energy
At rest a particle's whole weight is stored, half in L and half in C on average. In: at least that much (twice that for the ones that are only made with their opposite). Out: nothing while it lasts, all of it when it goes. No gap in any row. Not on the books: light's own noise, an open bill on every kind of vacuum.

## What this template takes for granted (added 2026-12-30, 15:45Z; no number changed)
- BORROWED FROM KNOWN PHYSICS, so a pass says nothing about any kind of vacuum: one h for each beat, one top speed for everything, the weak force's law and its turns ratios, color's string and its self-loading, gravity loading by energy, charge in whole steps and thirds, the half unit, the swap sign. If a sweep uses this template as its law, it has borrowed all of these. Say so in the result.
- MY OWN CHOICE: the charge passes once a beat. Twice a beat gives 12,906 ohm instead of 25,813. The figure is a way of counting; that it is the same for every weight holds either way.
- TAKEN FOR GRANTED: small signal, no loss except the decays, every direction alike.
- THE OPPOSITE, TRIED (`../scripts/counter_cases.py`, `../scripts/mirror_ringing.py`):
  - "A linear circuit can't make a weight" GAVE WAY. One tank can't (its L and C are the weight written twice), but a row of stages, Grant's isolation transformer, can: 110.6 dB from the 174 GeV bias down to the electron is 22 to 28 stages of 5 to 4 dB. It gives the size, not the digits (1 dB = 12 %).
  - "A reflection of -1 at a black hole conflicts with measurement" GAVE WAY for a mirror exactly at the edge: its echo never comes back, so it can't be told from a matched load. Only for parts that fall in, swallow the wave or are overtaken by the edge, though: see the last section.
  - "Light's line is too weak to make the electron's weight by loading itself" HOLDS SO FAR: 1/110 at a voxel's own rate against about 1 (how much it takes depends on the hardware), if no unknown charged waves sit in between.
  - "One tone through the weak filter can't give the top quark's life" HOLDS: 570 times off. The spread over all pair weights lands within 7 %.

## What changed from 0.1 to 0.2 (2026-12-30, 16:15Z)
The first six were found by the thread "Audit branch results independently".
1. 19.8 A was called the tank's current. It's a count; 124.4 A swings in the coil. New slot `I_coil_A`. No old cell changed.
2. `R_series_ohm` is the life written twice. The ladder (`leak_ladder`, test T18) lets the leak come out.
3. Hyperons: a 12/7 stood inside the factor 3 where 4/7 belongs (arXiv hep-ph/0307298, eq. 40). Lambda 0.917, Sigma- 0.891, Xi- 0.845 of the measured rate. The pion's line now carries every recoil term and its 3.3 % of loops (hep-ex/0312030, eq. 1): 1.001.
4. T10 said the neutrals aren't tied, against line 4. They are, at 3e-55 for that leak.
5. The first quark angle: 0.2242 is the tangent, the sine is 0.2188 +- 0.0018 against 0.2243 measured (T14b).
6. "Turn one there and every row moves" was wrong, nothing reads the list yet.
Added by me: `weight_part`, `tie_to_bias`, `tie_dB`, `common_part`, the column `common part` in `lines.tsv`, tests T18, T19 and T14b. New slots stand at the end, so nothing that reads by position moves.

Second round, from the audit's full check (`/mnt/project-files/independent-audit/circuit-template-2026-12-30/CHECK.md`, 16:10Z; numbers worked out again in `../scripts/audit_points.py` before I took them over): the box above, "what scales" named as the one law with a stop band, the W's corner, its Q and the sun's load now follow from the bias and the W's weight instead of typed numbers, the top quark 1,461 and 1,324 MeV (was 1,432 and 1,310: measured width below the line, summed width above it), test T6c, what each test is worth, two tanks a quarter beat apart.

Third round, 0.2.1 (16:35Z), the audit's settling notes (`readers/settle/`): the error on the measured power, T2 (220 MHz, 22 uncertainties), T10 (mixing shares), T19 (which levels), the corner that the slow leaks do show a little, when the ladder holds, which settings go together. No cell of `particles.tsv` changed.
- A ROW OF STAGES (Grant's isolation transformer) makes the electron's size on paper, and more speaks against it than 0.1 told: a small uneven push on the stages moves the weight by factors, all three families come out alike unless they mix, and its unseen waves at the inner ends need something else to make them heavy, or light from the Higgs comes out at 0.6 of the known rate. Step 4 takes these up.
- THE MIRROR AT A BLACK HOLE: "0.4 to 0.6 of the pitch" is for a mirror in Einstein's empty space, no spin. AVE-Core's books have a medium there with ringings of their own, 0.98 (their rule 18/49) and 0.71 (their wave equation), so that sum doesn't strike them. "Exactly at the edge" helps only a vacuum whose parts fall in, swallow the wave or are overtaken by the edge; for parts of 1e-31 m that stand still the echo is due after 0.21 to 0.27 s, inside what was searched.
