# N1. Color with two and three ends

**1. Sheet 16b shows no star. FALLS, too kind.** On its net a thin star and a bare triangle (sides carrying 1/√3) both cost 1620 MeV. In my sums each arm brings 0.13 of a unit to the middle (the ngspice replay's middle voxel agrees), where a star brings 1. The 46 % STANDS.
Change "1620 MeV for a star with arms of 0.6 fm, 180 MeV a step on every arm: each arm pulls as hard as the string between two ends." to "1620 MeV, what a star with arms of 0.6 fm would cost. A bare triangle costs the same. What runs here is neither: flux spread over the patch."

**2. "full=1, which I chose because the lattices ask for it." FALLS, too kind.** Lattices read the cost (1.02(1) against 1.025(4) GeV/fm) and separate arms, which cross only at the middle. That speaks against the plain root, not for a crossing rule.
Replace: "full=1, which I chose because it makes this price cost as much as a star."

**3. "Comes out: ... that nothing colored stands alone." FALLS, too kind.** It was put in as "no neutral". With price=0 a lone end also gets nothing in.
Replace: "Comes out: the pull on three ends. One color alone gets nothing in because the neutral is missing, with or without the price." Drop "passes" from that row in results.tsv.

**4. Sheet 16, "Any detour costs more, so the flux stays in a string." STANDS ONLY IF the ordinary part is tiny and the ends are near.** The price contains no length. My sums with its rule: at Cw=0.1 half has left the row at 12 steps; at Cw=0.01 the row carries 0.36 at 6.
Replace: "The string is thin here because Cw=1 makes the ordinary part tiny (0.5 MeV a step against 180) and the ends are near. The price alone sets no width." Strike "a string" from "Comes out".

**5. Smaller**
- "one unit gets in, for 540 MeV" FALLS. Write "0.89 of a unit gets in, for 478 MeV".
- color.lib, "burns under a thousandth" STANDS ONLY IF full=1. Add "(0.8 % stays behind with full=0)".
- "0.98 to 1.00" becomes "0.985 to 1.006".
- "Lattices see thin arms when the ends are far apart": too hard on this sheet. The cited tube radius is 0.38 fm. Write "Lattices see arms about 0.8 fm across once the ends are over 0.5 fm from the middle".

**STANDS.** The price element stores: 99.96 % (16) and 99.90 % (16b) comes back. Cost is price x distance within 0.8 % in every direction I tried. 0.9 GeV/fm is 14.7 tonnes.

**Wrong lesson:** that this explains confinement. It is 't Hooft's linear energy put in by hand: a drawing, not a reason. "Color" is three phases, without gluons that carry color.

**The sheet to add.** Ordinary walls, no price. At each corner between voxels, a part with V = Vc sin(2πq), q being the charge gone round it, lets flux slip in whole units. That is a phase-slip junction, the Josephson junction's mirror (Mooij and Nazarov); the net is a dual superconductor. Known physics. My sums: width 0.99 steps from 6 to 24 steps, constant pull; three ends keep a star, 85 % of the joules in the arms' voxels, arm pull over string pull 1.000. ngspice's .op agrees for two ends. Told: whole units and Vc.

**Standing section**
- Rests on: flat nets, slow, told price.
- Borrowed: linear energy, lattice tension.
- "No net can do it for less": moments add up. The triangle I tried ties.
- "Could not split up": BY LABEL on the sheet; my slip net kept its arms.
- Lattice tubes widen: width squared is 0.148 + 0.076 ln(R/fm) fm².

**Not checked:** LTspice, smooth.py, smooth2.py (no clarabel), nets in three dimensions, uneven nets.
