---
name: Color, light on two lines, weight on one wire (SPICE sheets 14 to 16d)
description: Read before circuits for color, the W and Z, a neutral, or neutrinos' wires
---
# Color, light on two lines, weight on one wire (2026-12-30, 21:10Z)

STATUS: by thread "Build SPICE equivalent circuits for each material", sheets 14 to 16d of `/mnt/project-files/spice/ltspice-particles.zip` (version 6). Ngspice only, all readings on marks written beforehand. All six checked by the audit thread, corrections in. RUNG: consistency, all known physics in circuit words.

## Color. Own units: 1 V = 1 MeV for one unit of flux, 1 C = one unit
- A PRICE ON EVERY VOXEL (16 two ends, 16b three): the pull (900 MeV a femtometer) is told. THE PRICE GIVES THE COST, NOT THE SHAPE: flux spread over the triangle costs as much as a thin star. No neutral here, and that alone is why one color gets nothing in at 5,000 V.
- A SLIP PART AT EVERY CORNER (16c two ends, 16d three; the audit thread's idea): volts = Vc x sin(2 pi x flux that went round the corner). A STRING THAT HOLDS ITSELF TOGETHER COMES OUT: 1,169 MeV at 1.2 fm, 180 for each further 0.2 fm, as wide at 4.8 fm as at 1.2. With three ends THE STAR COMES OUT.
- WHAT NOBODY TOLD IT: the star's middle saves 109 MeV against three strings with an end each (sums, long arms). Lattices 131 +- 7 (arXiv 1703.06247). That a long arm pulls like a string HAD to come out, the three slip parts are alike (lattices 0.993 +- 0.008).
- Told: whole units, three equal slip parts, the pull and the field's reach (0.175 fm, arXiv 1410.4394), both set on two ends.
- 16d FEEDS EACH END AGAINST THE MIDDLE, so there one color alone gets in (667 MeV at 0.6 fm).
- FLOW OR STRAIN: A STRAIN. While the string is held nothing runs in the circuit. That standing volts are magnetic charge running round the string is a reading, true only if such charge exists there (lattices see such a current, arXiv 1302.6865).
- THREE DIRECTIONS (sums, `check/three_deep.py`, no sheet): steady with distance, but the pull hangs on the voxel: 576, 816, 1,067, 1,331 MeV a femtometer at 0.2, 0.1, 0.05, 0.025 fm, still climbing. The flat sheet settles at 879. So the string's core needs a thickness of its own.
- COMPARE BY THE SAME COUNT ONLY. Joules within one voxel of an arm: price 82 % at 0.8 fm and 58 at 1.6, slip parts 92 and 91.
- KNOWN: superconductor for magnetic charge ('t Hooft, Mandelstam 1976), Polyakov 1977. The part is real for ONE COLD WIRE, not for a net (arXiv 2208.05811, repeats after each pair of electrons).
- NOT IN: the wobble (lattice strings about twice as wide), snapping, quarks' weight and spin.
- OPEN: what in a vacuum counts flux round a corner in whole units? Lean work: `/color-confinement-one-box.md`.

## Light on two lines (14)
Two plain lines with one coil between them. Alike on both = light, no weight. Opposite = the Z. One line alone with the coil = the W. Told: both weights, the 174 GeV bias, the W's coil = the Z's. Comes out: light's 391 ohm (3.8 % high, the load of all other particles is missing). A second coil to ground would give light 36.9 GeV.

## Weight on one wire (15)
WEIGHT FITS ON ONE WIRE: an ideal step-up of 0.26 % a femtometer (horn; told) gives the electron's rest beat. CHARGE NEEDS THE SECOND WIRE: along one direction windings do it, in all three gyrators or every line twice. Whether neutrinos have one wire or two nobody knows (arXiv 2406.11438).

## Energy
Light: 1 W in, 0.777 on, 0.223 back. Price: 1,080 MeV at 1.2 fm, 1,620 for three ends 0.6 fm out, all back on letting go. Slip parts: 1,169 (756 walls, 414 slip parts) and 1,710 (1,015 and 695), all but 0.12 and under 1 back. Whoever pulls the ends apart pays.
