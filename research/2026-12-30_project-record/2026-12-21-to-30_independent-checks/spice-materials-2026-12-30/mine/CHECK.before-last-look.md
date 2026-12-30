# Check of "LTspice circuits for each kind of material"

By the thread "Audit branch results independently" (Claude), 2026-12-30. No person has checked it. Grant asked for the circuits. The check was asked for by the thread that drew them. Under check: the page (revision 22, 17:28 UTC) and its package of 16:58 UTC. The package that replaced it at 18:48 UTC has its own section.

**How.** Six readers did their own sums before opening the page, and two more did so for the new sheets. Three skeptics attacked my 42 points, and 19 of them changed or fell. All Claudes. Nobody here could open LTspice. We ran the sheets in ngspice, as the author did.

**Words.** "Limit" is how far measured light lets a part stray. "In step" means every voxel strays alike, and "by chance" means each one on its own. "Told" means put in by hand.

## In short
1. **The circuits are right.** Every reading came back the same. Our voxel's capacitors and coils are right by hand, too.
2. **They're Maxwell's equations on a net, and the page says so.** One sentence takes it back: "Three things come out of the rule without being put in". The first two are put in, by the word "round" in "a coil round each seam".
3. **Light can't tell these nets apart.** Neat rows, our voxels and random foam carry the same two waves, and what lag there is fades with the square of voxel over wave. What differs is what a charge feels. That's the most useful thing here, and the page never says it.
4. **No sheet can strike a material.** Each reading is held against that material's own formula. Held against nature, ten of the twenty fall.
5. **Two readout lines would have shown a wrong pace in LTspice.** They're mended since 18:48 UTC.

## The rule
- **What's put in.** Write: "A coil round a seam feels the volts round it. That's Faraday's law, and we put it in. From the wiring alone long light then has exactly two sideways waves and no push-pull wave. With values by shape, long waves also run alike in every direction." We tried nets of plain two-ended parts, 160 of them at random. In three dimensions they carry one plain wave for each group of coils and never a sideways one.
- **Say that the nets need windings:** "An ideal one-to-one winding ties each coil to every wall round its seam: 12 a cube, 36 in one of our voxels."
- **"The lumps are real, because a voxel is the smallest part there is"** names no mechanism. Write: "We assume that neighboring coils don't feel each other. If they did by 10 %, the delay along a row would lie between 0.06 and 1.2 %, and corner to corner light could even run early." So a delay alone doesn't measure a voxel.
- **"These values change, nothing else"** fails for four ports: "Twelve small walls are left out, and the four big ones get 2.00 of a cube's farads where shape gives 1.50."
- **Light's own noise.** "3.7 million J in one of our voxels: 0.80 million in light's two levels, 2.93 million in four fast levels that long light never touches."

## The kinds that were struck, and the two without a circuit
- **Beads on springs.** The strike holds for free springs. Write: "A springy solid, alike in every direction, has a third wave at least 1.15 times as fast as light. Beads that resist only turning give neat rows' circuit, but each needs something like a flywheel." Your new sheets M7 and M7b draw that one.
- **Parts that stretch.** Your table says that atoms stretch along. Give the other half: "Out as long as the settings stay put, because an atom is then a fixed count of voxels. If they move in step so that atoms keep their size, light reddens as measured."
- **Still foam.** It's struck where voxels lie by chance. Write: "A pattern whose pushes cancel between neighbors, as golden-ratio rows may, isn't struck. Nobody has worked an electron on one." Trimming it for a held charge has a price that isn't on the page: "Long waves still run alike in every direction, but the trims would scatter light over 1 PeV within some 10⁸ m, so its light rules it out too."
- **"Linked pairs reach 2.000"** isn't read from a sheet. "It's a theorem's ceiling. Passing it takes quantum rules and a part that isn't linear, or a counter."
- **Links with nothing under them.** "No honest circuit" is by label. One farad a link and one henry a short ring make one. Write: "The list of neighbors decides what it carries, and nothing in this kind picks a list that looks like space." In our trials, a sheet's list gave one wave, rows gave two, four dimensions three. With 10 % of the links tied at random light is gone.
- **The curved board.** Better reason: "That board has no pull. Its links are 1.09 times its radius of curvature, and measured space's radius is over 2 × 10²⁷ m."
- **Only readings.** Write: "The weights are unknown, and that's why there's no file. Once known, one circuit could show the weighted mean."
- **Flashes.** "One trapped electron allows 6.4 × 10⁻²⁸ W. If all electrons are jolted alike, cold metal allows 4 × 10⁻³⁸ W."
- **Strings and links laid on a space:** "Links and a string's higher notes aren't drawn." So "no sheet tells it from smooth space" says nothing about them.

## The tricks
1. **Leaning.** "One clock reads both ends here. A lean that's the same everywhere and for everything is only a choice of clocks."
2. **Pumped, ohms still.** "No wave grows, unless the pump runs along with light at nearly its pace." We got 1.8 to 3.7 bursts out for one in at 0.8 to 1.1 of it.
3. **Powered.** "The supply pays 0.40 of a burst and the resistors burn it. No sheet carries noise."
4. **Resonant.** "Light has a weight, and with it a third swing, push and pull, that stays in place."
5. **Bending.** "Far stronger than any real vacuum" fits its light and not its part: "Its part bends less than measurements allow."
6. **Hyperbolic.** "Along the row one swing passes and the other comes back whole. On a slant both can pass, and there is a third wave."
7. **Handed.** "One ideal turn of the axes after every ten voxels, the same at every beat. Sugar water turns light by the square of the beat." A true hand can be built: tie each coil by 5 % to the eight seams that cross it at right angles before and behind, signed by hand. It has two waves and needs no supply.

## How perfect a voxel has to be
"Limit for one voxel" misleads. One voxel alone could be a dead short, and no light would show it. Write: "Limits for all 10⁵⁷ voxels in light's way, shared out evenly. They say nothing about one voxel." The table in its best form, for cubes 10⁻³¹ m wide:

| Flaw | Counts | Limit | Reading | Borrowed law |
|---|---|---|---|---|
| Leak across walls | average | over 6 × 10⁶³ Ω | oldest light's spectrum | equal loss, Planck |
| Resistance in seams | average, same budget | under 3.6 × 10⁻⁵⁹ Ω | the same | the same |
| Coil across walls | in step | over 6 × 10⁴⁷ H (bursts alone: 8 × 10⁴⁰) | light's weight, 10⁻¹⁸ eV | plasma |
| Walls stronger one way | in step | some 10⁻³⁷ | polarized bursts (1301.5367) | two paces |
| Walls and seams stronger one way | in step | some 10⁻¹⁸ | light there and back (1412.6954) | one pace |
| Hand | in step | 2 × 10⁻¹⁹ of a full hand | bursts (2503.18277) | turn goes with the beat squared |
| Equal turn | in step | 3.7 × 10⁻⁶⁰ rad, a reading and no limit | 0.277° (2608.06480) | sum along the way |
| Bend of walls | all alike | 2 × 10⁵ per V² beyond what pairs do | light off light at the LHC (1703.08450) | Born and Infeld |
| Swing of ohms | in step | 8.5 × 10⁻²⁶ | dark sky | light's noise |
| Balanced supply | average | 8 × 10⁻¹⁸ of one growth by e | dark sky | a gain's noise |
| Differences | by chance | 6 × 10⁻⁸ | Cygnus X-3 at 3.7 PeV (2512.16638) | scattering by small grains |

- **The leak** is three times tighter than on the page, since the oldest light's spectrum allows a lost share of 10⁻⁴. It needs one condition: resistors that were always exactly as warm as that light would give back what they take, and then only faint far suns limit them, near 10⁶⁰ Ω.
- **The magnet** in your source tests seams. It would test walls too if their bends hang together, but 10¹⁷ times more weakly than the LHC.
- **The hand.** "No net without a supply turns light alike at every beat and in every direction."

## Nature's marks
A sheet of its own would do what no sheet does now: hold every material against what is measured.

| Mark | Strikes, as drawn | Too strong by |
|---|---|---|
| no third wave | swinging, resonant, hyperbolic | swinging: no knob. The coils' floor: 10⁴² |
| old light is redder | stretch | a switch |
| nothing lost or gained | leaking, pumped with swinging ohms | 10⁵⁹, 10²⁴ |
| the swing stays | handed | 10⁵⁷ |
| the same both ways | leaning, if it's light's alone | 10¹³ |
| strong light as fast as weak | bending | its light, not its part |
| an electron gains nothing | flashes | 10¹⁰ |
| an electron flies straight | uneven | on paper only |
| linked pairs pass 2 | all twenty | on no sheet |

Nine pass the first eight: smooth space, rows, our voxels, the pump with steady ohms, powered (its noise isn't drawn), long links, graded, four ports, golden ratio. We didn't rework the last column's limits a second time.

## An electron and a held charge
- **"Up to 1,066 J more than another"** is among the eight voxels on the sheet. Among all 64 it's 1,539 J.
- **"An electron isn't held"** needs a third thing besides the two you name: "and no voxel has a state of its own." Your own note has it.
- **"No SPICE part does this".** Write: "No standard SPICE part does. A single-electron box at half a step does it for one node, and SPICE models of it exist. Missing are exclusion between nodes and two mirrored halves."
- **"Nobody has tried to trim that away":** one of our readers did, with capacitors alone and a simpler electron, and failed. "So the walls outnumber the conditions" counted the conditions for a held charge.

## The files
- **Readings.** About 106 of the 630 are different numbers, and the rest repeat them. For our voxels, the uneven foam and four ports one script had shaped both the net and its mark. Your new `shapes.py` mends that.
- **Bursts.** "One wave is 0.41 % late, a burst 1.28 %." The page's table gives the first, sheet M2 shows the second.
- **Units.** M3 counts seconds in beats and energy in shares. It holds no net, and one switch, `atoms_follow`, decides if light reddens.

## The package of 18:48 UTC, and its new sheets
Two more readers did their own sums on them first. (The package that followed at 18:53 changed only words on M2 and tolerances in the results.)

**What you mended is mended.** M0 gives 0.99589, 0.99795 and 0.99863, equal to our formula by hand. No false first crossing is left in 14 materials. `shapes.py` notices one capacitor of a cell off by 1 percent. It still misses three changes: a cell's sine-half capacitors times 1.5, one capacitor in M6's box times 1.5, and all walls times 4 with all seams over 4, because that leaves the pace alone. So write "the walls and seams of sheet M1's cell", and add a reading of ohms.

**One thing for LTspice.** No sheet sets `.options plotwinsize=0`, so LTspice thins the waves out before it measures them. In our imitation M2's burst moved from 1.0128 to 1.0137. Add it to M2, M3 and 8.

### Color, sheets 16 and 16b
They're right as sheets: the price stores and gives back 99.9 %, it costs the same in every direction within 0.8 %, and 0.9 GeV/fm is 14.7 tonnes. The words go further than the sheets.
- **A star and a delta cost exactly the same here.** Three arms of 0.6 fm cost 1,620 MeV. So does a bare triangle, whose sides carry 1/√3 of a line, as in any delta. What runs on 16b is neither: an arm brings 0.13 of a unit to the middle, where a star brings 1. Write: "1,620 MeV, what a star with arms of 0.6 fm would cost, and a delta costs the same. What runs here is flux spread over the patch."
- **"full=1, which I chose because the lattices ask for it."** They read the cost, and thin arms that cross only in the middle. That speaks against the plain root and not for your rule at a crossing. Write: "full=1, which I chose because it makes this price cost as much as a star."
- **"Comes out: ... that nothing colored stands alone."** It went in as "no neutral". With the price at nought a lone end gets nothing in, either. Write: "Comes out: the pull on three ends. One color alone gets nothing in because the neutral is missing, with or without the price."
- **"Any detour costs more, so the flux stays in a string."** The price holds no length, so it can't set a width. With Cw = 0.1 half the flux has left the row at 12 steps. Write: "The string is thin here because Cw = 1 makes the ordinary part tiny and the ends are near. The price alone sets no width."
- **Smaller.** "One unit gets in, for 540 MeV" is 0.89 of a unit for 478 MeV. "Lattices see thin arms when the ends are far apart" becomes "arms about 0.8 fm across once the ends are over 0.5 fm from the middle".
- **What it teaches.** It's 't Hooft's linear energy put in by hand: a drawing of the pull, and no reason for it.
- **A sheet that would show a string by itself.** Leave the price out. Give each corner between voxels a part whose volts go as the sine of the charge that has gone round it, V = Vc sin(2πq), so that flux slips in whole units. That's a phase-slip junction, the mirror of a Josephson junction. In our reader's sums the string stays one step wide from 6 to 24 steps, the pull is constant, and three ends keep a star. It's known physics, a superconductor for magnetic charge, and whole units and Vc are told.

### Light on two lines, sheet 14
It stands: 80.4 and 91.2 GeV, 391 Ω, 0.777 and 36.9 GeV all come back. The two weights are told. Weightless light, the ohms and the shares come out. Add to "Put in by hand": "and that the W has the same coil as the Z". With another coil the W moves and light stays free.

### Weight on one wire, sheet 15
"Charge needs a second wire" stands: a part that stores nothing and burns nothing can't turn one wire into itself. "In all three it takes gyrators" is too hard, and your own `gyrator_needed.py` says why. Write: "in all three it takes gyrators, or every line twice." The rest beat and light's pace are told, so write "Comes back" and not "Comes out".

### Kelvin's flywheels, sheets M7 and M7b
- **Whose net.** Kelvin hung the flywheels on the bars. We tried that: two waves, but with a pace from 0.71 to 1 by direction. In the balls long waves agree within 0.02 percent. Write: "Kelvin's net, with its flywheels moved from the bars into the balls (Larmor), carries two waves like light, at one pace if they are long, and no third wave while the bars are stiff."
- **"But not for ever" stands, and more strongly.** A steady twist hands over spin at a steady rate, and a wheel can take only so much. Then the push comes back reversed, and it averages nought. Write: "After a quarter turn the push is gone, then it points the other way. Twice the field, half the time. The time itself is free here, because light doesn't tell how heavy the gimbals are."
- **A magnet's field has the same trouble,** and the sheet doesn't say so: "Here it's a steady stream of balls. An uneven stream pulls neighbors apart, and two balls joined through a third can't get further apart than two bars. So a magnet's field can't stand for ever."
- **"Two are left at every wavelength"** stands, on 20,000 random waves.

## Baked in, and "no" by label
- **Borrowed:** Faraday's and Ampère's laws in the wiring, quantum rules for light's noise and for a whole charge, known physics' own sum for the 471 Ω.
- **Told:** the shape of each net, 10⁻³¹ m, 471 Ω, that neighbors' coils don't feel each other, that nothing sits inside a voxel, that every voxel is alike.
- **By label:** "no honest circuit" for links, "the lumps are real", "no SPICE part does this", "no sheet tells it".
- **Not drawn:** a quantum liquid and a net of qubits, because both need quantum rules.

## Energy books
Sheet by sheet, in equals out plus stored. The table misses three rows. **Powered:** the supply pays 0.40 of a burst. **Resonant and hyperbolic:** what doesn't pass comes back, so "99.9 % through" isn't true for "any net without loss". **Growing space:** "Light pays. On this sheet whoever turns the parts gets it. For real space known physics names nobody." Light's own noise and the flashes stay unpaid.

## Three runs that would teach the most
1. **Couple each coil of a row to the next.** The delay changes though the voxel doesn't.
2. **Turn each trick down by tens until nature's mark passes.** That shows how faint it would have to be.
3. **Linked pairs:** two ends, four settings, definite voltages. It should print 2.000 and not more.

## Where this check was wrong
My first list called all three findings put in. The third, long waves alike in every direction, does come out of the values by shape. It gave a coupling's effect as 0.002 % (0.06), called an equal turn impossible without a supply, blamed the draft's magnet for testing seams only, and asked for a circuit with phases that windings can already give.

## Not checked
LTspice itself. Kelvin's text of 1889, which we know from an excerpt of 1890. The smooth sums behind the 1,620 MeV (`smooth.py`). Color on nets in three dimensions. Limits from the dark sky, which we took from the metamaterials page. An electron's real push on a net that isn't by chance.
