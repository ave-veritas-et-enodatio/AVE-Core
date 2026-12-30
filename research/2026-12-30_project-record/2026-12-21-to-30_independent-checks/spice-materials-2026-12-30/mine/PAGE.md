
# LTspice circuits for each kind of material

2026-12-30 · 

A vacuum made of parts gets its circuit from its shape alone: a capacitor on each wall between two voxels, a coil round each seam where walls meet, and nothing inside a voxel. Twenty materials swap in and out of the same five test sheets by changing one line. Two kinds have no honest circuit. All of it is a consistency check. Nobody has opened these files in LTspice yet: each drawing was read back and run in a second program, ngspice.

## One rule gives every circuit

[FIGURE: The rule behind every net on this page. Sheet M0 shows one whole cube drawn this way.]
Swap the shape and these values change, nothing else. For voxels of the same volume, 10⁻³¹ m wide:

| Per voxel

 | Cube (neat rows)

 | Our voxel (Kelvin’s cell)

 | 
| Walls

 | 3

 | 7: four six-sided, three square

 | 
| Capacitor on a wall

 | 7.08 × 10⁻⁴³ F

 | 3.35 × 10⁻⁴³ F and 1.12 × 10⁻⁴³ F

 | 
| Seams

 | 3, four walls meet at each

 | 12, three walls meet at each

 | 
| Coil round a seam

 | 1.57 × 10⁻³⁷ H

 | 1.98 × 10⁻³⁷ H

 | 
Three things come out of the rule without being put in. Light has exactly two sideways waves. There is no third wave that pushes and pulls. Long waves run alike in every direction. This holds for cubes, for our voxels, for parts with four ports and for a random foam.

## Each kind on the same sheets

“Late” means behind smooth space, for a wave 20 voxels long. In bold: where a kind misses what is measured.

| Kind

 | Its circuit

 | Lumps and loss

 | What the sheets show

 | 
| Smooth space

 | a plain line

 | distributed, no loss

 | one pace at every wavelength

 | 
| Links laid on a space

 | the same plain line

 | distributed, no loss

 | no sheet tells it from smooth space

 | 
| Strings

 | the same plain line. The string is a closed line of its own, and nobody knows its length

 | distributed, no loss

 | no sheet tells it from smooth space

 | 
| Flashes

 | the same plain line for light, jolts for the electron

 | distributed, the jolts pay in

 | a lone electron gains 6.4 × 10⁻²⁸ W. That is the most a trap allows, and it is put in

 | 
| Neat rows

 | capacitors and coils of a cube

 | lumped, no loss

 | 0.41 % late along a row, 0.14 % late from corner to corner

 | 
| Our voxels

 | capacitors and coils of Kelvin’s cell

 | lumped, no loss

 | 0.10 to 0.14 % late, whichever way light runs or swings

 | 
| Uneven foam that stands still, out

 | random voxels, the same rule

 | lumped, no loss

 | 0.22 to 0.37 % late, so light is fine. **A fast electron is knocked off course**, which no sheet here shows (next section)

 | 
| A fixed number of parts that stretch, out

 | neat rows, and atoms stretch along

 | lumped, no loss

 | **far light would not look redder**

 | 
| Light as the parts’ own swinging, out

 | beads on springs

 | lumped, no loss

 | **a third wave, push and pull**, 1.7 times as fast

 | 
| Parts like water molecules, out

 | any circuit on this page

 | any

 | linked pairs reach 2.000, **measured 2.0747 ± 0.0033 [https://pmc.ncbi.nlm.nih.gov/articles/PMC10172133/]**

 | 
The delay falls with the square of voxel over wave. For visible light on neat rows it would be 7 × 10⁻⁵⁰.

The last row holds for every net on this page as long as it is only a circuit. Neat rows and our voxels get past 2.000 only when quantum rules are put on the net, and those are put in by hand.

## What a charge held on one voxel costs

[FIGURE: Sheet M6 run in ngspice, 40 readings. The two uneven nets are one random foam and one piece of a net that never repeats.]
These joules belong to a charge that something **holds** on one voxel. In neat rows and in our voxels every place costs the same. In the uneven foam one voxel costs up to 1,066 J more than another.

**An electron is not held, and it does not owe these joules.** Tests 6 and 9 of our plan worked that out on paper. Pairs come and go, so a voxel is like a node that is always on one of two rails, and an electron only shifts its duty cycle. That needs two things: like keeps apart from like, and the electron’s two halves are kept apart. What is left is some 15 % of its weight, as known physics has it. No SPICE part does this, so the sheet compares nets and weighs no electron.

**What puts a still foam out is a smaller effect, from the same tests.** Where voxels differ, an electron’s own field lifts one of its halves against the other. At 10⁻³¹ m electrons of 2.3 PeV would be knocked off course within some centimeters (scaled by hand from 0.03 to 0.34 mm at 3.5 × 10⁻²⁹ m). In the Crab nebula they fly 7 × 10¹⁴ m. Light is not the trouble as long as each wall’s value goes by its shape: then it runs alike in every direction. Walls off by 10 % at random would scatter light over 1 PeV within some 3 × 10⁹ m, and it comes 4 × 10¹⁹ m to us.

**Can such a foam be trimmed?** For a held charge, yes, with matrices and not as a circuit. Six random foams out of six could be trimmed until it costs the same on every voxel. The walls change by 9 to 13 % typically, and light still runs alike in every direction. That alone does not rescue the foam, because the push on an electron’s halves is something else, and nobody has tried to trim that away.

## The metamaterial tricks, each with its new part

Each trick is neat rows plus one device from the new library. The device is made far stronger than any real vacuum could have it, so that it shows on forty voxels.

| Trick

 | New part

 | Loss or supply

 | What the sheets show

 | 
| 1 Leaning

 | a gyrator from each wall to its seam, as in a biased ferrite

 | none

 | a burst comes 10 % later one way and 10 % earlier the other

 | 
| 2 Pumped, ohms swing

 | walls and seams driven against each other

 | the pump pays 0.79 of a burst

 | 1.39 of the burst gets through and 0.40 comes back

 | 
| 2 Pumped, ohms hold still

 | walls and seams driven together

 | the pump, next to nothing

 | no wave grows. Growing space is such a line

 | 
| 3 Powered

 | a supply and a resistor by turns

 | the supply feeds the resistors

 | in balance, a burst notices nothing

 | 
| 4 Resonant

 | a coil across every wall

 | none

 | waves longer than 15 voxels come back whole: light has a weight

 | 
| 5 Bending

 | walls that hold more charge at high voltage

 | none

 | strong light runs 4 % later than weak light

 | 
| 6 Hyperbolic

 | a coil across the walls that face one way

 | none

 | one swing of light passes, the other comes back whole

 | 
| 7 Handed

 | windings between light’s two sideways lines

 | none

 | 15 % of a burst changes line

 | 
| 8 Long links

 | windings that also feel walls up to three voxels further out

 | none

 | no delay left, so the grain is out of sight

 | 
| 9 Graded

 | parts that grow towards the middle of the row and shrink again

 | none

 | 8 % later than plain rows and no echo, as past a mass

 | 
| 10 Squeeze-free

 | none

 | none

 | the same as neat rows

 | 
| 11 Depth

 | 61 stages of 6.1 dB, or two numbers that buck

 | none

 | with every part off by one in a million, the electron’s weight moves by 61 in a million, or a thousandfold

 | 
| 11b Four ports

 | four capacitors to a part, a coil round each ring of six

 | none

 | two waves, 0.41 to 0.55 % late

 | 
| 12 Rule-bound, leaking

 | a resistor across every wall

 | burns 0.33 of a burst

 | 0.67 of the burst gets through

 | 
| 13 Never repeats

 | long and short voxels by the golden ratio

 | none

 | light passes as on rows, a held charge costs more on some voxels

 | 
The thousandfold in row 11 holds for a ratio of 10⁻⁹. The electron’s own ratio is 2.6 × 10⁻¹⁹, and that is finer than the 16 digits SPICE counts with.

## How perfect one voxel has to be

Measured light sets how far one wall or one seam may stray. Sums by hand for cubes 10⁻³¹ m wide, checked by nobody else. All but the last row assume that every voxel has the same flaw.

| Flaw

 | Limit for one voxel

 | What it rests on

 | 
| Leak across a wall

 | over 2.0 × 10⁶³ Ω

 | the oldest light lost under 0.03 % on its way, from a limit of 0.01 % [https://export.arxiv.org/abs/1301.1312] on its spectrum

 | 
| Resistance in a seam’s coil

 | under 1.1 × 10⁻⁵⁸ Ω

 | the same

 | 
| Coil across a wall

 | over 6.1 × 10⁴⁷ H

 | light weighs under 10⁻¹⁸ eV [https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf]

 | 
| Turn by a hand

 | under 3.7 × 10⁻⁶⁰ rad

 | 0.277 ± 0.057° [https://arxiv.org/pdf/2608.06480] over the whole way, a new reading that may not hold

 | 
| Bend at high voltage

 | under 4.3 × 10⁻²² at 2.5 tesla

 | light’s pace changes by (12 ± 17) × 10⁻²³ [https://arxiv.org/abs/2005.12913]

 | 
| Swing of the ohms

 | under 8.5 × 10⁻²⁶ at twice visible light’s beat

 | the night sky is dark (metamaterials page [https://claude.ai/artifact/3endvYMrXQkZtXev2Bf5gm])

 | 
| Chance differences from wall to wall

 | under 8 × 10⁻⁷ of the value its shape gives

 | light over 1 PeV [https://arxiv.org/html/2310.10100v4] crosses 1.4 kpc without being scattered

 | 

## Two kinds have no honest circuit

- **Only readings.** Fix every size in one net and it has a circuit: an uneven foam whose walls come in whole steps. But this kind is a sum over all nets at once. How much each net counts in it has several proposals and no settled answer [https://arxiv.org/pdf/2007.01315]. A drawing would show one term of that sum and pass it off as the whole.
- **Links with nothing under them.** A link says who is next to whom. Nothing says how fast a link answers, so there is no henry and no farad to write down. We tried the room that the best-worked case makes, a hyperbolic one. Such a room has been built as a circuit board of 85 nodes [https://www.nature.com/articles/s41467-022-32042-4], with 1 nF and 10 µH parts. But that room pulls together where our space grows, so the board is not our vacuum.

## Units, lumps, loss, signal and energy

- **Units.** Volts, amperes and ohms are the real ones. Seconds, henries, farads and joules are the real ones times 10³⁹, and hertz are divided by it. The energy meters show real joules. Sheet M4 has units of its own and says so.
- **Lumped or distributed.** In a net the lumps are real, because a voxel is the smallest part there is. So the delay in the table is physics and not a shortcut. On the electron’s sheets the lumps are a shortcut.
- **Loss.** None, except in the resistors of tricks 3 and 12 and in the dummy loads at the ends.
- **Signal.** All small signal, except trick 5, which bends.
- **Local or bulk.** A capacitor belongs to one wall and a coil to one seam: that is local. Light’s pace, its two waves and its delay are bulk.

| Sheet

 | Energy in

 | Stored

 | Energy out

 | Who pays the difference

 | 
| Burst through 40 voxels, any net without loss

 | 1.88 × 10⁻⁴¹ J

 | half in the walls and half in the seams while it runs

 | 99.9 % through, the rest back

 | nothing to pay, the dummy loads take both

 | 
| Pumped, ohms swing

 | one burst

 | the same

 | 1.39 bursts through, 0.40 back

 | the pump, 0.79 of a burst

 | 
| Leaking

 | one burst

 | the same, shrinking

 | 0.67 through

 | the resistors turn 0.33 into heat

 | 
| Space grows by a tenth

 | one standing wave

 | 0.909 of it afterwards

 | 0.091

 | light pays, whoever stretches space gets it

 | 
| An electron alone, flashes

 | none

 | 6.4 × 10⁻²⁸ J more each second

 | none

 | **unpaid**, this kind names nobody

 | 
| A charge held on one voxel

 | 4,604 J in rows, 5,126 J in ours

 | all of it, in the walls

 | the same, when it is let go

 | whoever holds it there. An electron is not held and does not owe it

 | 
| Light’s own noise, not on the sheets

 | none

 | 755,000 J a cube, 3.7 million J in one of our voxels

 | none

 | **open bill** for every net

 | 

## What is put in, and the questions that leaves

- **Put in:** light’s pace, 471 Ω for one voxel, and the width 10⁻³¹ m. The 471 Ω is today’s strength of a charge, 1/137, carried down to that size by known physics’ law, where it is 1/109.6. The width is a limit we quote, not a measurement. Other values rescale every part and change none of the shares and delays above.
- **Borrowed:** Maxwell’s equations on a net. That is why all of this is consistency. No measured number comes out by itself, and nothing here is a prediction.
- **Assumed:** nothing inside a voxel, a charge that something holds on one voxel (sheet M6), and parts that are linear and give nothing away unless their trick says so.
- **Not blind:** all 630 readings agree with formulas and matrices worked out without a circuit program. But those were written after the first trial runs, so they check the sums and no more.
Three questions are left:

- What gives one voxel its 471 Ω? Shape turns that number into capacitors and coils. It does not supply it.
- Can a still foam’s walls be trimmed until its own field pushes neither half of an electron, on every voxel? So far the walls outnumber the conditions almost two to one, so there may be room.
- Which circuit part does what pairs do, a node that flickers between two rails so that one more charge stores nothing extra? Without it no net can weigh an electron.

## Opening the files in LTspice

- Unzip `ltspice-materials.zip` into one folder and keep it together. The drawings use symbols of their own from that folder.
- Open `M0-one-voxel-drawn-open.asc` and run it. It is one cube: a capacitor on each wall, a coil round each seam.
- Go through M1 to M6. Each sheet says what to click.
- To test another material, change the one line `.include material-rows.txt`. The README says which material runs on which sheet.
**Run so far:** every sheet in ngspice 42, with the netlist read back from the drawing itself. **Not run:** anything in LTspice. ngspice skips the `.meas` and `.step` lines, so those are the least sure. If a drawing refuses to open, the `.cir` file of the same name is the same circuit as text.

## What others have built

- Gabriel Kron, 1944: coils and capacitors that follow Maxwell’s equations [https://www.scilit.com/publications/f896ce5023dc9f1bf0b685b58297a520], the first such net we found.
- Yee, 1966: the same net of walls and seams as a computer grid [https://eecs.wsu.edu/~schneidj/FDTD/survey-html/node36.html].
- Weiland, 1977: sums over walls and edges in place of fields [https://cecas.clemson.edu/cvel/modeling/tutorials/techniques/fit/finite_integration.html], the form used here.
- Christ, Friedberg and Lee, 1982: a net with its points thrown at random [https://scilit.com/publications/20ddf9e8fe733aee05512c556acc409b]. Each face counts by the area across it over its own area [https://arxiv.org/pdf/hep-lat/0602021], the same idea as in our uneven foam.
- Gillette and Bajaj, 2010: area over distance as a rule for nets of any shape [https://arxiv.org/pdf/1012.3929.pdf].
- Lenggenhager and others, 2022: a room that bends, on a circuit board [https://www.nature.com/articles/s41467-022-32042-4].
