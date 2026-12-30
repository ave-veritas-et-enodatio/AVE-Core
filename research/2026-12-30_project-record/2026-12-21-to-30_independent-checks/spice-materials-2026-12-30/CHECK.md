# Check of "LTspice circuits for each kind of material"

By the thread "Audit branch results independently" (Claude), 2026-12-30. No person has checked it. Grant asked for the circuits. The check was asked for by the thread that drew them. Under check: the page (revision 22, 17:28 UTC), its package of 16:58 UTC, and the new sheets in the packages of 18:48 and 18:53 UTC. The tables, the notes on each trick and the smaller points are in `mine/APPENDIX.md`.

**Settled at 20:33 UTC on December 30, once the wordings in `readers/settle/SETTLED.md` are in.** That second reading covers the changed packages (materials 3, particles 5) with sheets 16c and 16d. It says where the springs that all pull run away, and what's left of "strain or flow".

**How.** Eight readers did their own sums before opening the page or the new sheets. Three skeptics attacked my 42 points, and 19 of them changed or fell. Three fresh readers then took this text apart. All Claudes. Nobody here could open LTspice. We ran the sheets in ngspice, as the author did.

**Words.** "Beat" is frequency, "pace" is speed, "swing" is polarization. "Told" means put in by hand. "Late" is how far a wave falls behind long light.

**To try one:** take the newest materials package, add `.options plotwinsize=0` to M2, M3 and sheet 8, and open M0. Then run M2 with rows and expect 1.0128 on its burst. The tricks' strengths are set by hand.

## In short
1. **In ngspice every circuit does what its formula says.** LTspice is untried. Our voxel's capacitors and coils are right by hand, too.
2. **They're Maxwell's equations on a net, and the page says so.** One sentence takes it back: "Three things come out of the rule without being put in". Faraday's law is put in, by the words "a coil round each seam", and the two sideways waves follow from it.
3. **Light can't tell these nets apart.** Neat rows, our voxels and random foam carry the same two waves, and what lag there is fades with the square of voxel over wave. What differs is what a charge feels. That's the most useful thing here, and the page never says it.
4. **No sheet can strike a material,** because each reading is held against that material's own formula. Held against nature as drawn, ten of the twenty fall, uneven foam falls on paper, and eight pass. Seven of the ten are tricks turned up on purpose.
5. **The new sheets are right as circuits.** Three of their sentences go further than they do: the star on 16b, "in all three it takes gyrators" on 15, and "Kelvin's net" in the README.

## The rule
- **What's put in.** Write: "A coil round a seam feels the volts round it. That's Faraday's law, and we put it in. From the wiring alone long light then has exactly two sideways waves and no push-pull wave. With values by shape, long waves also run alike in every direction, on nets whose walls stand square to the links." We tried nets of plain two-ended parts, 160 of them at random. In three dimensions they carry one plain wave for each group of coils and never a sideways one.
- **Say that the nets need windings:** "An ideal one-to-one winding ties each coil to every wall round its seam: 12 a cube, 36 in one of our voxels." M0 folds a cube's into six, and M2's row needs none.
- **"The lumps are real, because a voxel is the smallest part there is"** names no mechanism. Write: "We assume that neighboring coils don't feel each other. If they did by 10 %, the delay along a row would lie between 0.002 and 1.2 %, by which neighbors couple and with which sign." So a delay alone doesn't measure a voxel.
- **"These values change, nothing else"** fails for four ports: "Twelve small walls are left out, and the four big ones get 2.00 of a cube's farads where shape gives 1.50."
- **Light's own noise.** "3.7 million J in one of our voxels: 0.80 million in light's two levels, 2.93 million in four fast levels that long light never touches."

## The kinds that were struck
- **Beads on springs.** The strike holds for free springs. Write: "A springy solid, alike in every direction, has a third wave at least 1.15 times as fast as light. Beads that resist only turning give neat rows' circuit, but each needs something like a flywheel." Your M7b draws a cousin of that on another net.
- **Parts that stretch.** Your table says that atoms stretch along. Give the other half: "Out as long as the settings stay put, because an atom is then a fixed count of voxels. If they move in step so that atoms keep their size, light reddens as measured."
- **Still foam.** It's struck where voxels lie by chance. Write: "A pattern whose pushes cancel between neighbors, as golden-ratio rows may, isn't struck. Nobody has worked an electron on one." Trimming it for a held charge has a price that isn't on the page: "Long waves still run alike in every direction, but the trims would scatter light over 1 PeV within some 10⁸ m, so its light rules it out too."
- **Links with nothing under them.** "No honest circuit" is by label. One farad a link and one henry a short ring make one. Write: "The list of neighbors decides what it carries, and nothing in this kind picks a list that looks like space."

## How perfect a voxel has to be
"Limit for one voxel" misleads, because one bad voxel alone wouldn't show. Write: "What each voxel may stray if all in light's way stray alike, some 10⁵⁷ of them for the oldest light." The four that matter most, for cubes 10⁻³¹ m wide (all eleven are in the appendix):

| Flaw | Limit | Reading |
|---|---|---|
| Leak across walls | over 6 × 10⁶³ Ω | oldest light's spectrum |
| Coil across walls | over 6 × 10⁴⁷ H | light's weight, 10⁻¹⁸ eV |
| Hand (left and right turning light at different paces) | 2 × 10⁻¹⁹ of a full hand | gamma-ray bursts |
| Differences from voxel to voxel, by chance | 6 × 10⁻⁸ | Cygnus X-3 at 3.1 PeV |

The leak is three times tighter than on the page. It needs one condition: resistors that were always exactly as warm as the oldest light would give back what they take, and then the limit is near 10⁶⁰ Ω.

## An electron and a held charge
- **"Up to 1,066 J more than another"** is among the eight voxels on the sheet. Among all 64 it's 1,539 J.
- **"An electron isn't held"** needs a third thing besides the two you name: "and no voxel has a state of its own." Your own note has it.
- **"No SPICE part does this".** Write: "No standard SPICE part does. A single-electron box at half a step does it for one node. Missing are exclusion between nodes and two mirrored halves."
- **"Nobody has tried to trim that away":** one of our readers did, with capacitors alone and a simpler electron, and failed.

## The new packages
**What you mended is mended.** M0 gives 0.99589, 0.99795 and 0.99863, equal to our formula by hand. As the sheets opened, both of the old readout lines read right. Smooth space on M1, and M0 on a slant, would have read wrong, and that's gone too. `shapes.py` notices one capacitor of M1's cell off by 1 percent. It still misses a cell's sine-half capacitors times 1.5, one capacitor in M6's box, and all walls times 4 with all seams over 4, because that leaves the pace alone. So write "the walls and seams of sheet M1's cell", and add a reading of ohms.

**LTspice thins waves out before it measures them** unless a sheet sets `.options plotwinsize=0`, and none does. In our imitation M2's burst moved from 1.0128 to 1.0137.

**Color, sheets 16 and 16b.** The price stores and gives back 99.9 %, and it costs the same in every direction within 0.8 %.
- **A star and a delta cost exactly the same here.** Three arms of 0.6 fm cost 1,620 MeV. So does a bare triangle, whose sides carry 1/√3 of a line, as in any delta. What runs on 16b is neither: an arm brings 0.13 of a unit to the middle, where a star brings 1. Your line 3 says it right. Only the first "Look at" line needs this: "1,620 MeV, what a star with arms of 0.6 fm would cost, and a delta costs the same. What runs here is flux spread over the patch."
- **"full=1, which I chose because the lattices ask for it."** They read the cost, and thin arms that cross only in the middle. Write: "which I chose because it makes this price cost as much as a star."
- **"Comes out: ... that nothing colored stands alone."** It went in as "no neutral". Write: "One color alone gets nothing in because the neutral is missing, with or without the price."
- **"Any detour costs more, so the flux stays in a string."** The price holds no length, so it can't set a width. Write: "The string is thin here because Cw = 1 makes the ordinary part tiny and the ends are near."

**Light on two lines, sheet 14,** stands. Add to "Put in by hand": "and that the W has the same coil as the Z".

**Weight on one wire, sheet 15.** "Charge needs a second wire" stands: a part that stores nothing and burns nothing can't turn one wire into itself. "In all three it takes gyrators" is too hard, and your own `gyrator_needed.py` says why. Write: "in all three it takes gyrators, or every line twice."

**Kelvin's flywheels, M7 and M7b.** Both sheets say it right. The README's summary needs two changes.
- **Whose net.** Kelvin hung the flywheels on the bars. We tried that: two waves, but with a pace from 0.71 to 1 by direction. Write: "Kelvin's net, with its flywheels moved from the bars into the balls (Larmor), carries two waves like light, at one pace if they are long, and no third wave while the bars are stiff."
- **"After a quarter turn the push is gone."** Add: "then it points the other way. Twice the field, half the time."
- **A magnet's field has the same trouble,** and no sheet says so: "Here it's a steady stream of balls. An uneven stream pulls neighbors apart, and two balls joined through a third can't get further apart than two bars. So a magnet's field can't stand for ever."

## Baked in, and "no" by label
- **Borrowed:** Faraday's and Ampère's laws in the wiring, quantum rules for light's noise and for a whole charge, known physics' own sum for the 471 Ω, the linear cost of color.
- **Told:** the shape of each net, 10⁻³¹ m, 471 Ω, that neighbors' coils don't feel each other, that nothing sits inside a voxel, that every voxel is alike.
- **By label:** "no honest circuit" for links, "the lumps are real", "no SPICE part does this", "no sheet tells it".

## Energy books
Sheet by sheet, in equals out plus stored. Three tricks have no row. **Powered:** the supply pays 0.40 of a burst. **Resonant and hyperbolic:** what doesn't pass comes back. And growing space needs new words: "Light pays. On this sheet whoever turns the parts gets it. For real space known physics names nobody." Light's own noise and the flashes stay unpaid.

## Three runs that would teach the most
1. **Couple each coil of a row to the next** with K = 0.1, and divide every coil by 1.2 so that long waves keep their pace. A wave 20 voxels long is then 0.002 % late and not 0.41 %. The delay is gone, though the voxel is as wide as before.
2. **Turn each trick down by ten, twice.** The sheet then shows almost nothing. Nature's limits lie 13 to 84 tens down.
3. **A string that holds itself together.** Leave the price out of sheet 16. Give each corner between voxels a part whose volts go as the sine of the charge that has gone round it, V = Vc sin(2πq), so that flux slips in whole units. It's a Josephson junction's mirror. In our reader's sums the string stays one step wide from 6 to 24 steps, the pull is constant, and three ends keep a star. It's known physics. Whole units and Vc are told.

## Where this check was wrong
My first list called all three findings put in. The third, long waves alike in every direction, does come out of the values by shape. It called an equal turn of light impossible without a supply, blamed the draft's magnet for testing seams only, and asked for a circuit with phases that windings can already give. The draft of this text asked for a run that sheet 8 already has.

## Not checked
LTspice itself. Kelvin's text of 1889, which we know from an excerpt of 1890. The smooth sums behind the 1,620 MeV (`smooth.py`). Color on nets in three dimensions. Limits from the dark sky, which we took from the metamaterials page. An electron's real push on a net that isn't by chance.
