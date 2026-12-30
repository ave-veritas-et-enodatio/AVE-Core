# Sheet A, reader A1
From memory; I haven't seen the answers being checked. Programs: loss.py, signs.py, poles.py. Cell width a, wavenumber k.

| Line | A1 one part? | A2 grows? | A3 told by name? | Reason |
|---|---|---|---|---|
| 1 lossless | yes (closed quantum part) | nearly | no, only an energy count | Friction in parts never sums to exactly zero; long waves come close (A5) |
| 2 light | piece: 377 ohms, a no-loose-ends rule | under conditions; shown on computers (pyrochlore spin ice) | no | Told: a price on open ends, three dimensions. Rule may be sloppy. Fails near cell frequency |
| 3 no rest | no, bulk by nature | nearly, with trim | open | A lasting part has a rest state; each wave kind gets its own top speed. 1e-19 never shown |
| 4 whole charge | yes (phase on a circle) | yes, in spin models with no conserved count | no | Told: discrete labels |
| 5 two turns | piece: two turns yes, exchange sign no | yes (toric code, string nets) | no | Told: a sign rule (A6) |
| 6 differences | charge: yes, a link. Gravity: no | charge yes; gravity nobody knows | charge no; gravity open | For charge it follows from 2, 4 |
| 7 weight, motion | piece: a rest beat, 1.24e20 Hz | nearly | curve no, 511 keV yes | Two tied halves give the curve; miss about (ka)^2/24 = 3e-39. "Every observer" needs 3 |
| 8 hydrogen | no, bulk | nearly, follows from 2, 4, 5, 7 | only light's strength | Not an independent line |
| 9 gravity | no, bulk | nobody knows; weak waves only (Gu-Wen), or holography | open | Weinberg-Witten forbids it if parts already obey line 3 with an ordinary local energy flow |
| 10 linked | no, needs two; piece: being quantum | no from local classical parts (Bell); yes from quantum ones | yes: "be quantum" | A proof |
| 11 weak | no, bulk | nobody knows in 3+1 with a live force | open | Plain nets give twins (Nielsen-Ninomiya); shown in 1+1 |
| 12 color | piece: three labels, thirds | under conditions; lattice computers show binding | "three" yes; eight and binding no | 8 = 3x3 - 1 |
| 13 families | yes, as a bare label | nobody knows | so far always | A winding of three gives three, but is told |

Sure: 1, 2, 4, 5, 8, 10, 12. Less sure: 9, 11, 13. A working 3+1 lattice for 11, or one untrimmed speed for 3, would change them.

**A4.** Can't sit in one lasting part: 3, 8, 9, 10, 11 wholly; 2, 7, 12, the exchange sign of 5 and the gravity half of 6 in part.
Linking gives 5's sign exactly, 12's binding as far as computers can tell, 2, 7, 8 nearly. Stacking gives 11 nearly: the twin sits on the far face, overlap exp(-thickness), but it still feels the force, so stacking alone fails.
No help: 10; 3's rest state (hidden, not removed; only passing flashes strewn by dice lack one); full 9; 13 (the three stays told); 1 if each part drains to ground.

**A5.** Model: coils between nodes, capacitors to ground, beat = a/c = 3.3e-40 s, no cosmic stretching, visible = 500 nm. Not always the sum (eigenvalues checked).
- (a) Drain: energy loss rate = G/C, same at every wavelength: the sum. Limit: ln2 a/(cT) = **5.3e-58 per beat** (2.7e-33 per light cycle). It also breaks line 4.
- (b) Friction e per beat between neighbors: loss per beat = e(ka)^2, falling as 1/length^2. (ka)^2 = 1.6e-48, so **e < 3.4e-10**. But 10 TeV gamma rays from about 4.5e24 m away need e < 6e-34.
- Trap: "sees only differences" isn't enough. A resistor across the coil gives k^2; one in series sees only differences too, yet drains like (a). Both charge and magnetic flux must be kept.
- (c) Hard gap, cold: zero, until about 8e23 light quanta act together. If gapped parts have their own friction, a tail remains: k^2 when driven by the field, k^4 when driven by differences. Random parts scatter as k^4.
- (d) Whole-number information: loss falls exponentially with block width; at a tenth of threshold, blocks about 110 wide meet (a)'s limit. A smooth wave isn't protected so: a small false ripple looks like real light; I guess k^2. Correction needs power, a clock and a heat dump.

**A6.** Not "nothing".
- Line 5: toric-code parts are told that two operations on one link anticommute, plus two closing rules. No part is told "fermion". Checked: string end +1, flux end +1, bound pair -1. In 3D someone picks the minus from two allowed rules. Half spin needs a further choice, or line 3. One-handedness doesn't come.
- Line 12: parts are told three alike colors and the gluing rule. Eight and binding follow. I know no model where three comes untold.
- Line 4: told a circle or whole labels, and a price on loose ends. Conservation then comes free. The fairest "not told".

**A7.** Not always.
- Yes, at finite energy (near cell scale), if parts are independent, have finitely many levels and follow local rules: they can't keep both electric and magnetic lines unbroken exactly. If charge ends are strictly forbidden, poles must exist; if charges exist, poles are still expected (strong argument, not a full proof).
- No, if links hold real numbers (ordinary coils and capacitors): my dice gave zero poles, against 236 in 512 cubes for angles. But then whole charge isn't explained. Also no if a rule bans poles outright (modified Villain lattices), even with whole charge.
- Poles must be costly: if they flood space, light dies.
