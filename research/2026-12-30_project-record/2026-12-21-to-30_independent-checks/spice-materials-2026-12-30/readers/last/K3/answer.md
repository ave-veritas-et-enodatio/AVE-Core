# K3. As a stranger who builds circuits

Fair on the first package, too hard on 16b, M7 and M7b.

1. **Contradicts your table.** "Held against nature, ten of the twenty fall." Nine pass. Write: "Ten of the twenty fall on their readings, uneven foam on paper, and none passes the linked pairs."
2. **Your own first run breaks it.** "the delay along a row would lie between 0.06 and 1.2 %". That's four neighbors. Along the row alone I get 0.002 %. Write: "between 0.002 and 1.2 %, by which neighbors couple and with which sign".
3. **"Couple each coil of a row to the next."** As written, light slows by a tenth. Write: "Put K = 0.1 between neighboring coils and divide each coil by 1.2. One wave's delay drops from 0.41 to 0.002 %."
4. **"Limits for all 10⁵⁷ voxels in light's way, shared out evenly."** Cygnus X-3's light crosses 3 × 10⁵¹. Write: "Limits on what all voxels do together. Where a flaw adds up along the oldest light's way, it's shared out over 10⁵⁷."
5. **"The first two are put in"** fights your replacement. Write: "The first two follow from Faraday's law, and 'a coil round each seam' puts that in."
6. **"The circuits are right."** Too kind. Write: "In ngspice the circuits do what the page says. LTspice is untried."
7. **16b** already says "Not thin strings" and "the cost, not the shape". Add to your star bullet: "Only the first 'Look at' line needs this."
8. **M7 and M7b** already say "flywheels in the balls" and "then it points the other way". Add: "Only the README's summary needs this."
9. **"The table misses three rows."** Growing space has one. Write: "Powered, resonant and hyperbolic have no row, and growing space needs new words."
10. **"SPICE models of it exist."** Add "(known to us by title only)".
11. **Dropped, though it held:** "nets of any shape" becomes "nets whose walls stand square to the links".
12. **Words.** Add: "Beat is frequency, pace is speed, swing is polarization. A full hand turns light by (2π × voxel/wave)² radians a voxel."

**Missing: what to do first.** "Take the newest package, add `.options plotwinsize=0` to M2, M3 and 8, run M0, then M2 with rows: expect 1.0128. Trick strengths are set by hand."

**Reworked, all stand:** the table's leak, seam, coil, equal turn and wall bend, M0's three paces, 1.09, 1.50, 2.00, 1,620 MeV both ways, 14.7 tonnes, 391 Ω.

## Could go
- Appendix: the voxel table and notes (400 words), tricks (210), files (90), color's "Smaller" and superconductor sheet (130).
- Away: "By label" and "Not drawn" (40), "Where this check was wrong" (70), M7's repeats (100).
