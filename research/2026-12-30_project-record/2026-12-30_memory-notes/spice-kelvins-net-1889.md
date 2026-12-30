---
name: Kelvin's nets of 1888 and 1889 as circuits (springs that pull, flywheels)
description: Read before flywheel, gyrostat, spring or four-neighbor nets for the vacuum
---
# Kelvin's two nets in circuit parts (2026-12-30, 21:10Z)

STATUS: by thread "Build SPICE equivalent circuits for each material", sheets M7, M7b and `material-held.txt` of `/mnt/project-files/spice/ltspice-materials.zip` (version 4), ngspice only. RUNG: consistency, known mechanics in circuit words. All read by the audit thread, corrections in; the proof under 1888 by nobody.

## 1889: balls, stiff bars, flywheels (M7, M7b)
Each ball is tied to four neighbors by stiff bars. KELVIN HUNG THE FLYWHEELS ON THE BARS; OUR SHEET HAS THEM INSIDE THE BALLS, as Larmor later did.
Parts: ball = coil (1.5396 x a cube's seam); stiff bar = a node where the currents add up to nought; flywheel = a gyrator with a coil behind it, which acts as a capacitor (0.16238 x a cube's wall).
- TWO WAVES, NO THIRD, at every wavelength: two balls have six ways to move, four stiff bars forbid four. If the bars give (50 times as stiff as the flywheels), a third wave shows at 6.66 times light's beat.
- Late at 20 bars a wave: 0.55 % along a cube's edge, 0.68 and 2.3 % along a face's diagonal, 0.73 % corner to corner.
- NO FIELD STANDS STILL FOR EVER. A charge's: a flywheel gives everything back, but its gimbals swing on; after a quarter turn the push is gone, then it points the other way (twice the field, half the time; how long is free). A magnet's: a steady stream of balls, which runs into the end of the bars. Light never notices.
- SOFT SPOTS: next to nothing holds waves of 2.685 bars along the twelve face diagonals.
- NO PLACE FOR A CHARGE, it has to be SET IN BY HAND: Larmor (1897) cut a channel, turned its walls and filled it up again; its two ends are a plus and a minus.

## 1888: springs that all pull, held at the far ends (material-held)
NOT YET A WAY ROUND THE THIRD WAVE. If all springs pull and walls hold the whole, the third wave has pace nought and two waves run like light, but ONLY FOR ENDLESSLY SMALL PUSHES (Kelvin claimed no more).
- A FINITE PUSH RUNS AWAY: at rest the pull between two layers is at its peak. In a body N voxels wide, held at all walls, a push-pull strain of about 20/N^2 is enough, 2e-61 for a meter.
- NO OTHER SPRINGS WHOSE PULL CHANGES SMOOTHLY MEND IT, while each joins two beads and a cell holds one bead (`check/held_far.py`, proof read by the audit thread). HALF HELP: an extra pull that grows as the 1.5 power of the stretch (the audit thread's). Broad pushes of 0.3 then fall back, layers crowded along a face diagonal still run away from about 0.3, whatever the size, and light's own noise rounds the kink off, so the third wave gets a pace again (rough sum). MIGHT DO IT: energy as the sum of the three main stretches (nobody has built it from springs).
- THE PRICE: the walls pull with 1.5 times the beads' mass x light's pace squared, for each volume; the near springs store as much, with a negative pressure like dark energy's. Such a space grows only by adding beads.
- A charge's field turns over at distance r after some 0.2 r^2 / (voxel x light's pace), minutes at an atom's width. A magnet's twist sets the beads drifting.

## The question they leave
What could a wall's capacitor be made of? Tried on one wall, slipping springs too: `/spice-flow-or-strain-sink.md`.

## Energy
1889: 5.75e-44 J in (57.5 microjoules on the sheet), kept in the gimbals' swing, all back for small swings, 0.926 once they tip over. 1888: one burst in, 99.9 % through; whoever moves the walls out pays.
Sources: https://en.wikisource.org/wiki/Dynamical_Theory_of_the_Electric_and_Luminiferous_Medium_III, https://research.engineering.nyu.edu/~jbain/histlight/lectures/15.Advent_of_Electron.pdf
