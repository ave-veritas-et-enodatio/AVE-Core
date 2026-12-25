# Light runs free through voxels that are each at one potential, at one speed on any foam, and at the same ohms everywhere if every wall is as thick as a fixed share of its spacing. The cells lock in step and mirror light once a voxel's couplings together pass the cost of one charge on it. 377 ohms does not keep them apart: what does is that electrons share no place, or walls that hold charge back

**Date:** 2026-12-25, 19:50Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited. Paper only: waves of fixed foams, one wave number at a time, steady fields, sums and arithmetic. No engine, nothing stepped in time, nothing weighed by chance (the foams without order are drawn by chance and then only solved), no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-25_if-each-voxel-is-one-material-at-one-potential-as-a-cell-of-foam-does-light-still-run-free-at-377-ohms-or-do-the-cells-lock-in-step-and-mirror-it-and-what-decides-definitions-and-tests_prereg.md`
Prereg-commit: `e7134d0` (twelve lines, Q1917 to Q1928, before any script).

**Corrected, 2026-12-25, 22:04Z, after an independent check** (the audit thread, 21:41Z: two readers with foams and code of their own, another Claude session and not a person). The proof of two waves stands and is stronger than it had to be. What was worded too wide, and I agree on all of it. Points 1, 2, 3 and 5 I have tested again with my own code (`version2/v2_check.py`):

1. *Not "any foam".* One speed asks for flat walls that stand square, halfway between the two points that generate them. "Middle" means that point everywhere below. With centers of mass instead, light's speed differs by direction by 1.4 per cent on thrown foams and 0.2 on evened ones, and the fog is back. *Mine:* 1.0 to 1.5 and 0.17 to 0.22, and nought to $10^{-15}$ with the generating points.
2. *The coil's size was not said:* $\mu_0$ times the area of the triangle of the three middles, over the seam's length. With all coils alike the speed differs by direction by 3 to 8 per cent. *Mine:* 8 to 20 on boxes of 20 voxels.
3. *"At one potential" can only mean no field inside a voxel.* If each wall's voltage were the difference of two voxels' potentials there would be no light at all. Light is the part of the wall voltages that goes round the seams. *Mine:* less than $2\times10^{-17}$ of light's store is such a difference.
4. *The share has to be exact from wall to wall:* to 5 parts in $10^{12}$ at $3.5\times10^{-29}$ m, 3 in $10^8$ at $10^{-31}$ m.
5. *Good order has a price.* Its two waves part a little, and for one crystal through all of space gamma-ray bursts allow a spacing of 2 to $10\times10^{-31}$ m at most. *Mine:* on Kelvin's foam they part by up to 0.0031 of the square of wave number times spacing, along a face diagonal, which gives 2 to $16\times10^{-31}$ m.
6. *That electrons share no place does not keep light free by itself.* Their waves also have to be full with a gap, or empty. Half full they are a metal, and a metal mirrors light.

Also: 0.61 is where a locked state can first stand, and not an edge.

**Tags.** *Kind:* light on voxels that have nothing inside, and the state in which their phases go together. *Where:* rules at one voxel, one wall, one seam; the waves, the speed and the lock are bulk. *How fast:* from rest to light's end at the voxel's own beat. *How strong:* light is small signal, whole charges on a voxel are large signal. *Depends on our net:* no, on purpose. Every number names its foam.
**Inputs, named as Grant's ruling asks.** Light's speed and 377 ohms. **Planck's constant and the electron's charge,** which make charges whole and tie a voltage to the pace of a phase: so 1/137 is put in. The spacing $3.5\times10^{-29}$ m only where a number needs a scale. It was the most that four ports allow, and no limit for foam is worked here.
**Put in by hand:** voxels that fill space as foam (*Grant's* lean, not a ruling), each at one potential throughout at every beat that light uses (*Grant's* picture, 18:56Z); what a wall is made of, that is its own speed, its own ohms and its thickness; no losses.
**Working assumption** (*Grant*, 2026-12-25: no voxel has a state of its own, only the whole vacuum has one). On the free side every voxel here has a sharp count, nought, and what the vacuum shares is how many lines cross each wall. In step it shares one phase. The ways of finding the edge let neighbors act by their averages, so there they go against it.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Identity*, *arithmetic*: could hardly have failed. *Added after*: not among the fixed lines.

*Grant*, 2026-12-25, 18:56Z: "And the voxels creating this sponge, where each voxel is a material at the same potential is starting to feel like the missing piece". **The step is the coordinator's pick from that, not Grant's:** does light still run free at 377 ohms and one speed, or do the cells lock in step and reflect it like a superconductor, and what decides? An hour earlier the step on Volume 9 (not on this branch) had found two light waves at one speed on five foams, with a capacitor on each wall and a coil round each seam. This step starts there and does what that one left open: walls that are thin with the potential even right up to them, when the cells lock, and 377 ohms.

## 1. In short

- **Light runs free.** With no field inside a voxel both halves of light sit in the walls, the electric one across them and the magnetic one along them. Two waves start from 0 Hz, both at one speed, and nothing else does. That holds on cubes, on Kelvin's foam, on Weaire and Phelan's and on ten foams without order.
- **377 ohms asks one thing of the walls: each has to be as thick as a fixed share of the distance between its two voxels' middles.** That is what comes out if every voxel shrinks toward its own middle by the same share. Then speed and ohms are the same everywhere to the last digit, and no order is needed. With walls all equally thick the ohms differ from place to place, and the fastest light from our own galaxy would fog unless voxels were closer than a quarter of Planck's length.
- **Why 377 is not explained.** It is 1.41 times that share times the wall's own ohms, a ratio of lengths times a number of the wall's stuff. And that stuff has to carry waves faster than light, by up to 1.41 times.
- **The cells can lock.** If charge can cross a wall as one shared wave, the wall gets a coil beside its capacitor. Every wave is then lifted by one and the same floor, and light under it comes back in full, as from a superconductor.
- **What decides is one sum against one cost.** Add up the couplings of all walls of a voxel. If the sum passes the cost of one charge on the voxel, 1.5 to 1.8 times 1/137 of $\hbar c$ over the spacing, the cells go into step. By three ways of working it the edge lies at 0.61 to 1.03 of that cost. No free number of the voxel is in it.
- **By that rule 377 ohms does not keep the vacuum free.** Charges that may share a place and cross walls as freely as an electron would put the sum 400 to 850 times over the edge. Light's line would need 150,000 to 320,000 ohms to hold them apart by itself. **Light is free because electrons never share a place, or because the walls hold such charge back, by 52 to 59 dB.** Section 9CE found the same on other nets, by another way.
- **There is no middle way.** A lock weak enough to have escaped measurement would have to sit within 1 part in $10^{76}$ of the edge.
- **Of twelve fixed lines eight hold in full. Four fail in one clause each:** Q1918, Q1919, Q1920 and Q1922. None of them changes the answer.
- **It is no support for voxels.** Metal grains in an insulator do all of this (*published*), and long waves are the known ones because the walls were chosen so.

![A slice of foam with a light wave in its walls, one seam as a circuit, and what decides between free and locked](2026-12-23_spherical-voxel-working-scripts/foamcell/voxel_at_one_potential.png)

**Words** are those of the test note's section 2. *Coupling* of a wall: the most energy it can hold while the voxels on its two sides stay in step. *Loose*: each voxel holds a whole count of charges and its phase is undefined. *In step*: neighbors hold a fixed phase to each other. *Edge*: where the two change places. *Plain charge*: one that may share its place with others.

## 2. Energy in, energy stored, energy out

| Case | In | Stored | Out | What pays |
|---|---|---|---|---|
| (a) Light in the loose foam | what is sent in | half across the walls, half along them, to 1e-11, and nothing in the voxels | the store times the pulse's speed | no gap, to 9e-5 on the finer mesh |
| (b) Light under the floor of a locked foam | what is sent in | in the walls' coils and capacitors, down to about 100 to 130 voxels deep just past the edge | all of it comes back | no gap, to 2e-14 |
| (c) The cells going into step | nothing from outside | the couplings give, the voxels' capacitors take | nothing at the edge; past it whatever the couplings give more than they take | the couplings, which are put in |
| (d) One charge on one voxel | 1.79 times 1/137 of $\hbar c/d$ on Kelvin's foam, 11.8 J or $1.4\times10^{14}$ electron weights at $3.5\times10^{-29}$ m | the same, as field in the walls | the same, when it leaves | whoever puts it there |
| (e) **Light's own noise** | nothing | 2.4 to 2.6 $\hbar c/d$ a voxel for light's two waves, 2,200 to 2,300 J | nothing | **Nothing here pays for it** |
| (f) **The walls standing open** | nothing | two plates that conduct are pulled together by the noise between them (*standard*, Casimir): 0.036 to 0.058 $\hbar c/d$ over the cube of the share | nothing | **Nothing here pays for it.** Under a quarter of the spacing, 0.24 to 0.29, the pull holds more than all of light's noise. Something has to hold such walls open |

In (f) I had written "about a third" by head in the test note. I had used the noise of the four-port net, 0.74 in place of 2.4 to 2.6.

## 3. The fixed lines and what became of them

**Nothing crosses the walls**

- Frozen (Q1917): "if a voxel's inside is even and its walls are thin, each as thick as one fixed share k of the distance between the two middles, an even field sees eps_w/k across the walls and 2 k mu_w along them, alike in every direction, on cubes, Kelvin's foam, Weaire and Phelan's and ten foams without order; so two waves and no third start from nought, both at 1/sqrt 2 of the wall's own speed, to 1e-5 at a thousand voxels to a wave" **Holds.** The two steady tables are met to 2e-15 on fourteen foams. The waves give 2.0000000 to 2.0000033 for the square of the index, where 2 was said. Eight foams solved whole (up to 1,966 motions) have exactly one motion at rest for each voxel, which is a charge at rest, then light's two, and the next wave more than 19 times higher.
- Frozen (Q1918): "with walls all equally thick the square of the index lies between 1.9 and 2.2 on all of these foams; on Kelvin's foam settled to 120 degrees at its seams light's magnetic half is exactly two thirds of the walls' sum, to 1e-4, and the square is between 2.00 and 2.02" **Holds but for one clause.** Settled, the share of two thirds is met to 2e-10 and the square is 2.014. Flat: 2 on cubes and rhombic dodecahedra, 2.006 on Kelvin's, 2.007 on Weaire and Phelan's, 1.955 to 2.129 on the evened boxes. **On the thrown boxes it goes up to 2.252 once all directions are searched,** where I had said 2.2. In the script's own four directions it stays under 2.184.
- Frozen (Q1919): "with walls all equally thick a foam without order has one speed and not one number of ohms: from box to box the ohms spread at least three times as wide as the speed, and light of 3.3 PeV from 8 kpc would be fogged unless voxels were closer than the Planck length; with walls as thick as a share of the distance an even field is left with no spread at all" **Holds but for one clause.** The ohms spread $2.84\pm0.09$ times as wide as the speed on 900 thrown boxes of 40 voxels, so **not quite three;** 3.3 to 3.9 on evened ones. The cloudiness is 0.097 on thrown and 0.020 to 0.022 on evened foams, whatever the box, and that asks for voxels closer than 0.13 to 0.23 of Planck's length. With walls in proportion the spread is 4e-16.
- Frozen (Q1920): "light ends on cubes along an axis where sin(pi f a/c_w) = sin(ka/2)/sqrt 2 says, at 0.3536 c/a, and on Kelvin's foam between 0.30 and 0.65 c/d in all three main directions" **Holds but for one clause.** Cubes: 0.353556 against 0.353553. Kelvin: 0.450 and 0.472 along a face diagonal, 0.568 and 0.703 along a body diagonal, and **0.703 along an axis.** I had not seen that it could be that open there.
- Frozen (Q1921): "walls that are not thin: on cubes the square of the index is between 1.75 and 1.95 with walls of a tenth of the spacing and between 1.1 and 1.4 with walls of half of it; so whatever the thickness the wall's own speed lies between 1 and 1.414 times light's" **Holds.** 1.841 and 1.227. From walls of a hundredth to seven tenths of the spacing the wall's own speed goes from 1.408 to 1.026 times light's. The grid still moves these by up to 0.004.

**The cells in step**

- Frozen (Q1922): "a coil across every wall, in one fixed ratio to the wall's capacitor, lifts every wave of every foam by one and the same floor, f^2 = f0^2 + (the free wave's f)^2, to 1e-9, a charge at rest included; under the floor light comes back with -1" **Holds but for one clause.** The lift (*identity*) is met to 5e-12 for all waves of five foams, up to 708 on each. Under the floor all of the light comes back. **But its sign is −1 only far under the floor.** At a tenth of the floor the wave comes back turned by 169 degrees, at half of it by 120, at nine tenths by 52: 180 degrees less twice the arcsine of the beat over the floor. That is how any superconductor does it.
- Frozen (Q1923): "what one more charge on a voxel costs through its walls' capacitors is between 1.5 and 2.1 times e^2/(4 pi eps0 d) on all of these foams in the mean, so 1/137 and the spacing set it and no new number does; the cells go into step once the couplings of all walls of a voxel together pass 0.5 to 1.3 times that cost, by averages and by a second way" **Holds.** The cost: 1.588 on cubes, 1.786 on Kelvin's, 1.774 on rhombic dodecahedra, 1.792 on Weaire and Phelan's, 1.53 to 1.82 in the mean of boxes without order. Single voxels there run from 1.17 to 2.87. The edge by averages is 1 by its own rule. By swinging phases a state in step can stand from 0.61 to 0.70 of the cost on, and lies lower than the loose one from 0.90 to 1.03 on.
- Frozen (Q1924): "wall for wall the foam locks more easily than the older nets: one of its 14 walls needs a quarter to six tenths of the coupling that one of three contacts needs" **Holds.** 0.31 by averages and 0.54 by the second way. Against one of four ports 0.36 and 0.48.
- Frozen (Q1925): "on the free side the floor is nought, and charges that only try the walls add less than a fifth to light's store, right up to the edge" **Holds.** At the edge they add 9.6 per cent on cubes and 3.4 to 4 per cent on the others. On rows of voxels closed on themselves the loose state's answer to a steady twist falls to 0.19 with each voxel more at the edge, and to 0.10 at half of it. So in the bulk there is none, and no floor.
- Frozen (Q1926): "one plain charge to a voxel, as free to cross as an electron, puts the sum 300 to 1,000 times above the edge; so 377 ohms and 1/137 do not keep such cells out of step, and only a rule that keeps charges out of each other's place does" **Holds, for charge that crosses that freely.** 403 to 850 times. The sum is $\hbar c$ times a voxel's surface over its space, on any foam (*identity, mine*). Light's own noise swings the phase across a wall by 7 to 14 degrees and takes only 0.7 to 3 per cent off a coupling. *The other way out,* which the line's "only" leaves aside: walls that hold plain charge back 400 to 850 times.
- Frozen (Q1927): "the least floor that measurement still allows, 2.4e-4 Hz, would take a sum within one part in 1e70 of the edge, so a weak lock is out" **Holds** (*arithmetic*). 1 part in $10^{76}$ at $3.5\times10^{-29}$ m, 2 to 3 in $10^{89}$ at Planck's length. Just past the edge the floor is already 1.0 to $1.3\times10^{34}$ Hz.

**Energy**

- Frozen (Q1928): "a running wave on the walls has half its store across them and half along them and none in the voxels, and the power is the store times the pulse's speed to 1e-3, at a tenth, a half and nine tenths of light's end" **Holds.** Halves to 1e-11 in 36 waves. Power is met to 9e-5 on the finer mesh and 4e-4 on the coarser.

## 4. How this voxel differs from the two before it

| | Today's voxel (section 9YA) | One angle on each sphere (2026-12-22) | The foam voxel at one potential |
|---|---|---|---|
| Neighbors | 4 ports | 3 contacts | 14 walls on Kelvin's foam, 6 on cubes, 15 to 16 without order |
| Light's electric half | capacitor on each contact | capacitor on each contact | across the walls |
| Light's magnetic half | coil in each ring of 6 | coil in each ring of 10 | along the walls; as parts, a coil in the ring of 3 round each seam |
| Inside the voxel | a third of light's store, and a gyrator for two leftover patterns | an angle with a store of its own | nothing. Its phase is just its potential, wound up over time |
| Phase difference between voxels | on the contact | between two angles of their own | on the wall, and nowhere else |
| Free numbers | how light's delay is split | two: the store and the coupling | one: the coupling. The cost of a charge is set by 1/137 |
| When it locks | not asked | the 3 couplings together pass half the store's level | the 14 couplings together pass 1.8 times 1/137 of $\hbar c/d$ |
| Order needed for one speed | yes, the net's | yes, the net's | no, if walls go with the spacing |
| The electron | runs through the 4 ports | one whole charge, too heavy | **has no place inside.** Its two halves are not worked here |

**The rule for the lock is the same one as on 2026-12-22,** a voxel's couplings together against the cost of one charge. What is new is that the cost is no free number any more, because a voxel with nothing inside can have no store of its own.

## 5. How it was checked a second way

- **Cubes** along an axis have a closed form. The waves meet it to 7e-6 at light's end and to 1e-4 in the energy run. *(Corrected 2026-12-25, 23:04Z, after an independent rerun: "to 2e-7 or better" stood here and was wrong.)*
- **The square of the index** comes from waves and from two steady problems, by different code, on every foam.
- **The Volume 9 step's result** was worked again with my own code: capacitor on each wall, coil round each seam. It holds. Two waves at light's speed, square 0.999997 to 0.999999 at a thousand voxels to a wave, and one motion at rest for each voxel, on sixteen foams, twelve of them without order.
- **The two ways to the edge** were first tried on cubes with a store of their own, where the answer is published: 1.196 in these units. Averages give 1, swinging phases 0.88 and 1.30. So the true edge on foam should lie within some 20 or 30 per cent of the cost. That is a guess from one case.
- **The cost of a charge** on cubes is Watson's integral, 1.58795, met to 2e-5.
- **Thick walls** near the thin limit come back to 2, as they must: 1.984 at a hundredth.

## 6. What went wrong on the way

- The first run of the waves looked for the motions at rest with a solver that misses copies, and counted 24 to 40 for 40. The count now comes from boxes solved whole.
- The "three times" of Q1919 sat on the fence with 200 boxes (2.99 and 3.06). I ran 900 more, and it came out under.
- Q1918 passed in the four directions that the script takes. Searching all directions made it fail.
- The first drawing had the magnetic field the wrong way round for a wave that runs to the right.
- A third estimate of the edge, with the loose state's second-order gain counted in, does not close, and I left it out. It would move the second way's edge up.

## 7. Found on the way, without a fixed line (*added after*)

- **Shrinking does it.** "As thick as a share of the spacing" is what flat walls halfway between the middles become when every voxel shrinks toward its middle by one and the same share (*identity, by head*). Soap films left to settle do the opposite and come out all equally thick (*by head*).
- **If neighbors would rather be opposite,** as *Grant* asked at 18:59Z ("can it only be opposite of it's neighbors?"), foam gets in the way of a lock. Three voxels meet at a seam and can not all be opposite. By averages it then takes 2.3 times the coupling to lock Kelvin's foam, 3.0 for rhombic dodecahedra, 3.2 to 3.4 for the others, and no more than before for cubes. The best three can do is a third of a turn apart each (*standard* for three alike couplings). That is three-phase again.
- **Flux in a locked foam** gets through only in whole threads that run along seams, with the three voxels round a thread about a third of a turn apart each (*by head*). There *Grant's* two pictures, the foam's 120 degrees and three-phase power, are one.
- **No light, then.** Section 9TD finds that light itself stops existing above some 9,500 ohms. Holding plain charges apart would take 16 to 34 times more. If both stand, there is no vacuum with light in it whose own force keeps such charges apart.
- **A wall must not leak either.** If it conducted like a resistor, light would die out with the wall's own time constant. The sky's oldest light is $4.4\times10^{17}$ s old, so a wall needs some $10^{57}$ ohms at $3.5\times10^{-29}$ m (*arithmetic*).
- **A sharp front would run ahead of light,** at the wall's own speed, along a straight row of walls. On cubes it loses half its voltage at every seam, 6 dB a voxel (*by head*), so nothing of it is left after a few dozen voxels.
- **A price of thin walls.** If the wall's own ohms were Planck's constant over the electron's charge squared, 25,813, its thickness would be 1 part in 97 of the spacing. That is arithmetic and explains nothing: it turns "why 1/137" into "why so thin".

## 8. What it does not show

- That voxels exist, why 377 ohms, why 1/137, what a wall is made of, or what holds it open.
- **Where the electron's two halves sit.** A voxel at one potential has no inside for them. They could run along the walls or belong to the seams. Section 9GN puts whole units on seams, and says of itself that this pulls against one potential to a voxel.
- Whether the inside can stay even up to light's end. That is put in. It has to even out within about the time light takes to cross a voxel.
- What the coupling is. Nothing here gives a number for it, and only its sum over a voxel is limited.
- Whether voxels may swap neighbors while light runs through (section 9WB has that for an electron).
- The edge itself is known only by averages and by swinging phases, with light's own field left out but for its noise.

## 9. Sources and scripts

Metal cubes with thin gaps, index 1.4: Shin, Shen and Fan, <https://www.arxiv.org/pdf/0804.2226>. Metal grains in an insulator, loose or in step: Beloborodov, Efetov, Lopatin and Vinokur, <https://arxiv.org/abs/cond-mat/0603522>. The published edge used as a check: Teichmann, Hinrichs, Holthaus and Eckardt, limiting value 0.299 for cubes, <https://ar5iv.arxiv.org/html/0810.0643>. A net with whole charges has a side where light is free and a side where it is stopped: <https://ar5iv.arxiv.org/html/hep-lat/9605043>. Light's floor under $10^{-18}$ eV: Particle Data Group, <https://pdglive.lbl.gov/view/S000M>. The Volume 9 step: `volume-9-through-foam_note.md` in the project's own files, 2026-12-25, 19:10Z.

Scripts, in `research/2026-12-23_spherical-voxel-working-scripts/foamcell/`: `fc_lib.py` (foams, waves on walls, steady tables), `fc_light.py` (Q1917, Q1918, Q1920, Q1928), `fc_fog.py` (Q1919), `fc_thick.py` (Q1921), `fc_lock.py` (Q1922 to Q1927 and section 7), `fc_verdicts.py` (reads what the others stored and judges every line), `fc_picture.py`. Stored numbers in `out/`.

**Nothing here is a ruling.**
