# The particle circuit template, version 0.3

STATUS: a draft of 2026-12-30 by the thread "Map known physics onto electrical engineering". Grant approved the plan it belongs to (2026-12-30, 15:38Z), not its details. The thread "Audit branch results independently" checked version 0.2 and the pages of steps 1 to 3 that 0.3 is written from; it hasn't read 0.3 itself yet. All Claudes, no person has checked any of it.
WHAT IT IS: the same slots for every particle, with units, so that the SPICE circuits and the sweep of materials work from one list.
WHAT IT IS NOT: evidence for any kind of vacuum. It's known physics in circuit words. Nothing in it is fitted.
COMING FROM 0.2.1? Every call still works and gives the same numbers, and every old cell of `particles.tsv` is the same but for the words in `weight_part`. What's new is in the last section.

> BORROWED LAW: known physics in circuit words, settings in, readings out. A pass says nothing about a material. Alone it can only answer "calibrate", so don't count that against one. A material calculates a number only with a function of its own in front: parts in, setting out, fewer parts than settings. It can be struck where it puts a shape of its own in place of one here, such as the leak's curve. A material that breaks something taken for granted needs its own test. Settings aren't wired to the sweep's list yet.
> NO FUNCTION FOR: what makes a weight, strong gravity, exclusion in three directions, linked pairs (their joint lines are told), when one particle goes (chance), the inside of a proton.
> TAKEN FOR GRANTED: one top speed, every direction alike, small signal, light without weight, charge never lost, waves that add, half units, three wires, three copies, neutrinos that aren't their own opposites (if they are, they need nine numbers, not seven).

## What scales
ONE LAW HOLDS ON EVERY ROW, the power triangle: beat^2 = rest beat^2 + (pace / wavelength)^2, or apparent^2 = reactive^2 + real^2. The weight is the reactive side, what travels is the real side (`on_the_move`). Divide by the rest beat and all rows with weight lie on one curve: one prototype, scaled in frequency, as filter designers scale one low-pass. Light has no reactive side: it is the line that curve runs into. It couldn't have failed, any free wave fits it. L and C both go as 1/rate, so the ohms stay (that is why 4,108 comes out on every row with one whole charge; six rows have it, ten have no port on light's line at all). What sets each rest beat is told: one number for each row, except W and Z, which follow from bias and weak, and the proton, which color grows.

## Files
| File | What is in it |
|---|---|
| `slots.tsv` | every slot: unit, whether it's measured, counted or worked out, and how |
| `particles.tsv` | 18 particles, the stable ones first (light, electron, neutrinos, proton), and one row kept open for a tank with a port on gravity only |
| `lines.tsv` | the lines a particle can have a port on: light, weak (W and Z), color, bias, gravity, and the neutrals' three coupled lines |
| `unit_tests.tsv` | 27 tests with the measured value, what the circuit gives, the rung, what each test is worth (15 could have been struck by a reading, and T23 is) and the script that works it out |
| `circuit_law.py` | the law as functions: settings in, circuit out. Only the standard library. Run it and it tests itself |
| `build_tables.py` | writes the four tables again (needs the python package `particle`) |
| `older/0.2.1/` | the last version, for anything built on it |
| `../project-instructions-2026-12-30.md` | the project's instructions as they stand today |

## The law in six lines
1. TANK. Every particle with weight stores one h for each beat: weight = h x f0. One charge crosses for each beat. So V0 = weight / charge (the rms volts across C), and the current that swings in L is V0 / 4,108.236 ohm = 2 pi x charge x f0: 511 kV and 124.4 A for the electron. The slot `I0_A` = charge x f0 = 19.8 A is a COUNT, one charge handed on each beat, not a current in the coil; V0 over that count is h / charge^2 = 25,812.807 ohm, V0 over the coil's current is sqrt(L/C) = 4,108.236 ohm, for one whole charge, whatever it weighs. All of that is algebra. What is not algebra: behavior follows the rate alone (test T2; T3 is a circle since muon weight and magnet come from one adjustment).
2. LIGHT. A distributed line, 376.730 ohm = 2 alpha h/e^2. Each kind of charge adds a loss step alpha/3 x charge^2 (three times that for quarks) above twice its rest rate.
3. LEAK. One second-order high-pass filter with its corner at the W, 1.943e25 Hz. Below the corner the slow leaks fix strength over corner squared (one constant, set by the muon) and the slope, and the corner only faintly: through light's load on quark decays, 0.32 % for each halving. The corner shows in the W's own door (T6c), in electrons fired at protons (T22) and in the top quark. For one pair of loads 1/Q = (a^2 / 384 pi) x (f0 / corner)^4, with a = 1/29.5. One over the life = 2 pi f0 / Q, so it goes as the fifth power of the rate: that needs the load over the tank's ohms to be the same for every row, a pick that the muon and the tau test (measured power 5.0007 +- 0.0010). Two short antennas have the fifth power, too, so it isn't the filter's mark. How far down the barrier is goes with the energy that CROSSES (`barrier_db`): -115 dB muon, -66 tau, -192 neutron. Above the corner (only the top quark) the same filter holds, but not for a single tone: the leak is spread over all pair weights and goes through the filter's own peak, so it climbs as the cube (`leak_rate_full`, T6b).
4. NEUTRALS. Three coupled lines. Each mode slips by weight^2 / (2 x energy). Matter loads the electron's line only (`sun_share`). The ties between the lines are real: they also let a muon fall to an electron and light, with a share of some 3e-55, because a kick that short leaves the lines no length to beat over.
5. NEAR A MASS (weak field). L' and C' of every line rise together: the ohms stay, the pace drops by 2GM/(r c^2), every beat at rest by half of that (`near_a_mass`).
6. COUNTS. Whole charge, half unit, swap sign, three phases, three copies, left halves only, joint lines for a linked pair: put in by hand, on every row.

## Weight, charge, and the second phase
- WEIGHT IS A CUTOFF: below the rest beat nothing travels on the particle's line. What does it is A MISMATCH THAT LOSES NOTHING, spread along the line. On one wire it's an ideal transformer in every cell, 0.26 % up for each femtometer of electron. With a second phase it can also be a constant reactance (ohms that don't change with frequency) of opposite signs in the series and the shunt arm. Not a plain coil to ground alone: hydrogen's second shell then comes out 29.2 GHz wide against 10.97 measured, because a coil has no spin. With a part that turns the spin in step the coil passes too. `../step1/weight_as_a_part.py`, `phases.py`.
- W and Z: a coil to ground, all along the line (so does light inside a superconductor). Color: a line that loads itself, so the proton and everything else made of quarks.
- CHARGE NEEDS THE SECOND PHASE, a quarter turn on, and light's tap on it. One real wire has every tone twice, plus and minus, so no voltage can shift it. New slot `phases`: 1 for a particle that is its own opposite, 2 for one that isn't. Nobody knows which for the neutrinos.
- LIGHT'S PORT IS A MIXER: it sees products of two amplitudes, joules (charge) and watts (current), so an atom's lines are differences of two beats.
- The first two kinds hang on the 174.1 GeV bias (light in a superconductor hangs on the metal's own). `tie_to_bias` is weight over bias and `tie_dB` the same in decibels: electron -110.6 dB, top quark -0.1 dB, W -6.7 dB. Each tie is told, one number for each particle. That's where the settings are, and nothing here says what sets them.

## The common part
`common_part` is the zero sequence: what all halves or phases of a particle, or both wires of a line, share. For the electron it's a voltage (half the SUM of the two offsets; half the DIFFERENCE is the weight). Light's common part is Coulomb's static field: bound to its charge, no wave. W and Z have one that travels, the lengthwise wave. Color has none: three phases without a neutral wire. Gravity's is Newton's pull. The bias itself is a common level. One number at each point can't be both the bias and ALL of gravity (`../step1/one_scalar_two_jobs.py`, 8 checks). A medium with a level, a flow and a stretch of its own at each point isn't ruled out, and nobody here has worked one out.

## What is a setting
A number that could have any value and has to be read. A typed plain number (a half, 2/3) isn't one, but picking it costs luck. The column `settings` uses the ids of `/mnt/project-files/calibrate-or-calculate/thelist.py`. It's a label: nothing here reads that file yet, so a setting turned there moves nothing by itself. Give the new value to the functions of `circuit_law.py`. They take the bias and the W's weight (`mw_gev`), not `weak`: strength = g^2/4pi with g = 2 MW/(sqrt2 bias), so a change of bias at fixed strength moves MW with it. Setting the names `BIAS` or `MW` anew after the import does nothing. Tanks: me, mu, tau. Light's ohms: alpha. The corner: bias and weak. The leak's strength: bias alone. Neutrals: nu1 nu2 nu3 n12 n23 n13 nd.

## For SPICE
- Real values are out of range (1e-25 F, 1e20 Hz). Slow everything down by one factor, for example 1e20: multiply every L and C by 1e20 and keep every ohm. The electron's tank is then 529.2 H and 31.35 uF at 1.2356 Hz.
- Don't type the loss resistor `R_series_ohm`: it's only the life written a second time. Let the leak come out: the tank with one end on ground, a series capacitor from its live end, then a coil to ground with the load R across it. Corner = 1/(2 pi sqrt(L C)) of that pair, Q = (R / 4,108 ohm) x (corner / rest rate)^4 (`leak_ladder`). Keep that pair's sqrt(L/C) at least 5 times the tank's ohms and R 10 times that again, and it holds to 5 %; with equal ohms Q comes out 25 % over the formula at a corner of 10 times the rest rate and 87 % over at 3 times. Not for neutrals.
- A Q of 3.5e17 can't be run in time. Move the corner close instead (3, 5, 10, 30 times the rest rate), read Q, and check the slope: Q goes as (corner / rest rate)^4. That's test T17.
- The tank is lumped and right only from outside: signals slower than f0, places further than `width_m`. For the proton it's a Thevenin equivalent and says nothing about the inside.
- Neutrals have no volts and no amperes on light's line. Leave those slots blank, don't put nought ohms.
- On a line you draw, `on_the_move` gives what to look for: power factor = pace over light's, standing-wave ratio, the share that runs back.
- A linked pair can't be laid out as a circuit in space: it stops at 2 where 2.83 is read (T24). Its joint lines are told, and they aren't places.

## For the sweep
- `circuit_law.py` takes settings and gives observables, so it can stand where a law is needed. It's KNOWN PHYSICS' OWN LAW written as circuits: with it alone a sweep can only say "calibrate" again. To say anything new a kind of material has to replace one of its functions with something of its own.
- Three relations are compression candidates (`ring_of_three` in it, and tests T14b and T15). Don't use them as law. By step 3's frozen lines none of them saves a setting: the ring fits but has no reason yet, the two angles are 3.6 and 2.3 uncertainties off. Whether a fit counts without a reason is Grant's call.

## Rungs
CONSISTENCY: it agrees and doesn't clash. COMPRESSION: a measured number comes out by itself, with one setting less. PREDICTION: a number or effect nobody has measured, from a regime where every test passes. Everything here is consistency, except T14, T14b and T15 (compression candidates). There is no prediction in it.
IT DOESN'T PASS EVERYTHING. Kaons that go to a pion are 1.8 % off (T23, 2.8 uncertainties), because one told setting reads two ways. Known physics has the same gap.

## What it rests on
One top speed for everything, the same everywhere when read on the spot (tests: 1 part in 10^19 for electrons, 3 in 10^15 for gravity's waves). Quantum rules as they are. Three copies. Weights and lives as the Particle Data Group gives them in 2026. Local or bulk: at voxels of 1e-31 m every row is a bulk pattern, 1e13 to 4e25 voxels wide, so nothing here says what one part does.

BORROWED FROM KNOWN PHYSICS, so a pass says nothing about any kind of vacuum: one h for each beat, one top speed for everything, the weak force's law and its turns ratios, color's string and its self-loading, gravity loading by energy, charge in whole steps and thirds, the half unit, the swap sign, light's published loads. If a sweep uses this template as its law, it has borrowed all of these. Say so in the result.

MY OWN CHOICE: the charge passes once a beat. Twice a beat gives 12,906 ohm instead of 25,813. The figure is a way of counting; that it is the same for every weight holds either way.

THE OPPOSITE, TRIED (`../scripts/counter_cases.py`, `../scripts/mirror_ringing.py`):
- "A linear circuit can't make a weight" GAVE WAY. One tank can't (its L and C are the weight written twice), but a row of stages, Grant's isolation transformer, can: 110.6 dB from the 174 GeV bias down to the electron is 22 to 28 stages of 5 to 4 dB. It gives the size, not the digits (1 dB = 12 %), and the 5 dB has no source yet. A push that differs by 3 % from stage to stage moves the weight by up to 2 %, at 10 % by up to 20 or 30 %. All three families come out alike unless they mix, and the unseen waves at the inner ends need something else to make them heavy, or light from the Higgs comes out at 0.63 of the known rate where 1.10 is read. Step 4 takes these up.
- "A reflection of -1 at a black hole conflicts with measurement" GAVE WAY for a mirror exactly at the edge: its echo never comes back. That helps only a vacuum whose parts fall in, swallow the wave or are overtaken by the edge; for parts of 1e-31 m that stand still the echo is due after 0.21 to 0.27 s, inside what was searched. "0.4 to 0.6 of the pitch" is for a mirror at 7 GM/c^2 in Einstein's empty space, no spin. AVE-Core's books have a medium there with ringings of their own, 0.98 (their rule 18/49) and 0.71 (their wave equation), so that sum doesn't strike them.
- "Light's line is too weak to make the electron's weight by loading itself" HOLDS SO FAR: 1/110 at a voxel's own rate against about 1 (how much it takes depends on the hardware), if no unknown charged waves sit in between.
- "One tone through the weak filter can't give the top quark's life" HOLDS: 570 times off. The spread over all pair weights lands within 7 %.
- "Weight needs two phases" GAVE WAY: it fits on one wire. Charge needs the second.

## Energy
At rest a particle's whole weight is stored, half in L and half in C on average. In: at least that much (twice that for the ones that are only made with their opposite). Out: nothing while it lasts, all of it when it goes. On the move the real side of the triangle comes on top, paid by whatever pushed. A leak burns nothing in the barrier: the muon's 105.66 MeV all go to what comes out. No gap in any row. Not on the books: light's own noise, an open bill on every kind of vacuum.

## What changed
0.3 (2026-12-30, 19:21Z), from steps 1 to 3 and the audit's checks of them:
1. Section 6 of `circuit_law.py`: `on_the_move`, `near_a_mass`, `mirror_levels`, `barrier_db`, `bend`, `hipot`, `door_ratio`, `sun_share`, `string_step`, each with a self-test.
2. New last slot `phases`. New words in `weight_part`: weight is a mismatch that loses nothing and fits on one wire. 0.2 said two halves and a second phase, which is what CHARGE needs.
3. "One scalar can't be both the bias and gravity" now says ALL of gravity.
4. The slow leaks do show the corner, faintly (0.2 said they can't).
5. Tests T20 to T24. T14, T14b and T15 as step 3 left them: the first quark angle is 0.2194 +- 0.0011, 3.6 uncertainties off (0.2 took the tables' 90 % ranges for one uncertainty and said 2.8).
6. T23 is a miss, and it's shown as one.
7. (2026-12-30, later the same day; words only, no number or function changed) T14b said "2.3 to 4.8 by source". Step 3's check made it 2.0 to 6.6.

0.2.1 (16:35Z), 0.2 (16:15Z): the audit's six slips of 0.1 and its settling notes. The full list is in `older/0.2.1/README.md`.
