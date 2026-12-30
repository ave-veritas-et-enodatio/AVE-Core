---
name: LTspice circuits for each kind of vacuum material
description: Read before work on a material's circuit, a voxel's C and L, or a held charge
---
# Material circuits (2026-12-30, version 6, 22:25Z)

STATUS: by thread "Build SPICE equivalent circuits for each material". NGSPICE ONLY; nobody has opened them in LTspice (asked of Grant: `M0-one-voxel-drawn-open.asc`, pace should read 0.99589). RUNG: consistency. No try spent, nothing changed in AVE-Core. The audit thread read all of it, M9 and M9b too (`independent-audit/strain-or-flow-2026-12-30/CHECK.md`): the circuits are right, sentences were corrected.
WHOSE: Grant, typed 14:48Z. "Each type" = the kinds on the Hardware map plus the metamaterial tricks is the coordinator's reading.
WHERE: guide https://claude.ai/artifact/BwaokKwNMejLimCkPaYKdL, tab "Materials"; `/mnt/project-files/spice/ltspice-materials.zip` (README.txt first). 728 readings agree with formulas (about 130 different ones, not blind). Kelvin's nets: `/spice-kelvins-net-1889.md`. Flow or strain, the sink, what stands behind a wall: `/spice-flow-or-strain-sink.md`.

## The rule (known math, borrowed)
Wall: C = eps x area / distance. Seam: L = mu x area of the loop round it / its length. PUT IN: Faraday's law, the shapes, 1e-31 m, 471 ohm, nothing inside a voxel, neighboring coils don't feel each other. OUT COMES: two sideways waves and no push-pull wave, alike in all directions if long. So the two waves are Maxwell's, not found.
LIGHT CAN'T TELL rows, our foam and random foam apart, A CHARGE CAN.
Late at 20 voxels a wave: rows 0.14 to 0.41 %, ours 0.10 to 0.14, uneven 0.22 to 0.37, four ports 0.41 to 0.55. Falls with the square. Coils that feel their neighbors can cancel the delay along a row (M2b); coils and capacitors both tied cancel it in every direction (sums). A delay alone doesn't measure a voxel.

## Links with nothing under them HAVE a circuit (M8)
Same parts, two lists of neighbors: one rings at nine clean tones like a room, the other (a tenth of the links tied anew by dice) at a heap of unlike ones. A list, WITH A RULE FOR ITS RINGS, can make a room. Nothing in this kind picks the list. Only readings: no file, the weights aren't known.

## A HELD CHARGE IS NOT AN ELECTRON
M6: a whole charge that something holds on one voxel costs 4,604 J (rows), 5,126 J (ours), in uneven foam up to 1,539 J more in one place than in another. An electron isn't held and doesn't owe these joules (`/own-field-of-the-lock.md`).

## Held against nature, as drawn
Of 22 kinds (Kelvin's flywheels included) NINE FALL, six of them tricks turned up on purpose: swinging on free springs, stretch if settings stay put, flashes; resonant, hyperbolic, leaking, pumped with swinging ohms, handed, leaning. Bending falls only by its light. Uneven foam and the springs that all pull fall ON PAPER. Eight pass all but the linked pairs (2.000 on every net that is only a circuit), powered only without its noise. Open: golden-ratio rows, Kelvin's flywheels.

## How perfect a voxel has to be (sums by hand, all alike, 1e-31 m)
Leak over 6e63 ohm, coil's resistance under 3.6e-59 ohm, coil across a wall over 6.1e47 H, chance differences under 6e-8 of a wall's value, a hand under 2e-19 of a full one.

## Energy
Burst: 1.88e-41 J in, 99.9 % through, the rest back. Pumped: the pump pays 0.79 of a burst. Leaky: 0.33 burnt. Space grows by a tenth: light pays 0.091. Light's noise, 755,000 J a cube and 3.7 million J in ours, is an open bill.
