---
name: LTspice circuits for particles
description: Read before work on SPICE, an electron as a circuit, or gyrators
---
# LTspice circuits for particles (2026-12-30, version 6, 21:10Z)

STATUS: by thread "Build SPICE equivalent circuits for each material". RUN ONLY IN NGSPICE 42, from the drawings. NOBODY HAS OPENED THEM IN LTSPICE YET (asked of Grant: `0b-one-stretch-drawn-open.asc`). The audit thread got the same 191 readings and held sheets 14 to 16d against its own sums. No try spent, nothing changed in AVE-Core. Materials: `/spice-materials.md`. Color, light on two lines, weight on one wire (sheets 14 to 16d): `/spice-color-weak-one-wire.md`. Flow or strain: `/spice-flow-or-strain-sink.md`.
WHOSE: Grant, typed 14:48Z ("equivalent circuits for each type of material and utilize ltspice", careful with units, lumped or distributed, lossy or lossless) and 14:51Z ("Does a LTspice model of an electron exist?"). Particles first is the coordinator's order, told to Grant.
WHERE: guide https://claude.ai/artifact/BwaokKwNMejLimCkPaYKdL, tab "Particles"; `/mnt/project-files/spice/ltspice-particles.zip` (README.txt, twenty drawings, `check/` = the scripts); older versions in `spice/older/`.

## The electron
Two lossless lines A and B. At each stretch A's capacitor feeds B's coil through an ideal winding, B's capacitor feeds A's coil through another. Ratio = weight plus or minus charge x light's volts. No windings = light, the two wires crossed = positron. It's Dirac's equation in one direction, borrowed. RUNG: consistency.
- COMES OUT: inertia = weight, g = 2, breakdown over 1.022 million volts (Klein), hydrogen's levels with 1/137 put in.
- PUT IN: weight, whole charge (a ring that closes after h/e), half turn, exclusion (a short where both sit).
- DOESN'T COME OUT: linked electrons (2.000 when each station has its own knob, measured 2.0747), the last 0.00116 of the magnet, the proton's magnet (1.000 against 2.793) and breakdown (its inside gives way first).
- 82 of 83 readings on marks written beforehand, 108 of 108 on sheets 13 to 16d. The miss: 95.3 % through a voltage step, mark 96.0 +- 0.5 (short burst and lumps).
- SHEET 13, two controls: 386 fm of line sends back 58, 50 and 25 % (beat nought, rest beat, twice it); a plain coil to ground 100, 20 and 2 %; a bare voltage nothing.
- HALF TURN: "alike in all directions" doesn't bring it (three amounts a hand turn by whole turns, their lengthwise part stays at the rest beat). It follows once every amount on the line has to run (`check/half_turn.py`).

## Three directions
Coils, capacitors, ideal windings only: one direction with a voltage works, three without a voltage work, THREE WITH A VOLTAGE DON'T. That takes gyrators (like a biased ferrite) or every line twice. Matrices only.

## Rules used
- Volts, amps, ohms real. Seconds, henries, farads, joules x SLOW (1e20 electron and light, 1e23 proton, 1e13 neutrino), hertz / SLOW.
- LTspice REFUSES RINGS OF IDEAL COILS AND SOURCES: every coil needs `Rser=1u Rpar=1e15`. No settings called q, C, L, step, at, nor named like a block (ngspice mixes them up).
- `.meas ... WHEN x=0` takes the FIRST change of sign, also where the curve jumps: use FALL=1. Write `AT=`. Every sheet over time needs `.options plotwinsize=0`, or LTspice thins the waves out before it measures. `check/meas.py` works .meas lines out by LTspice's rules.
- Netlists are read back from the drawing, never typed.
- Nothing published found for a whole electron in SPICE; nearest: Pomorski 2024, Kron 1945.

## Energy
Push: 638.7 keV in, 95.3 % out with 212.9 keV more each, the rest back; the supply that holds the step pays. Light's own noise is an open bill.
