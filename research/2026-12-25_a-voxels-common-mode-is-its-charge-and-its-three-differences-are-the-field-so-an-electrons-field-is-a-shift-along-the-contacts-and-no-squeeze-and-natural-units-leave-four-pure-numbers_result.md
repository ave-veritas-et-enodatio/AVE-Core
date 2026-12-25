# Voxel coordinates and wave coordinates. A voxel's common mode is its charge and its three differences are the field. So an electron's field is a shift along the contacts and no squeeze of the voxels. And natural units leave four pure numbers to explain

**Date:** 2026-12-25, 16:12Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited. Paper only: matrices of one cell, levels of fixed nets wave number by wave number, still fields summed over the waves of a net, and arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-25_voxel-coordinates-and-wave-coordinates-the-map-both-ways-natural-units-and-one-electron-placed-on-both-sides-definitions-and-tests_prereg.md`
Prereg-commit: `5448c8377` (twelve lines, Q1000 to Q1011, and five kinds of medium)

**Tags.** *Kind:* a translation between two ways of saying where something is and what is there, with one electron as the worked example. *Where:* one voxel's ports, and from there out to any distance. *How fast:* waves long against a hop, and where that stops. *How strong:* small signal throughout. Ropes, by published work, are the one case of large signal. *Depends on our net:* the rules of section 3 hold on three, four and six ports. The figures are for four, unless another number is named.
**Inputs, named as Grant's ruling asks.** **Planck's constant,** wherever a weight is turned into a length or a rate, and wherever a count is a whole number of turns. Light's speed, its 377 ohms, the electron's charge and the electron's weight. All are measured numbers put in. Nothing here explains any of them.
**Put in, not derived:** the net; four open ports (*Grant's* working assumption, not a ruling); the spacing $d$, for which $3.5\times10^{-29}$ m is the four-port ceiling, an estimate (section 9Z). *Working assumption (Grant, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one.* The map is the same without it. Its numbers are averages, and those exist either way. Only a contact's jitter, 3.05 units, is that of the whole medium at its lowest level.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*, *identity*: could hardly have failed. *Added after*: not among the fixed lines.

**Grant chose this step.** Typed, 15:23:31Z: "Do we need to do mapping when we go from em waves/solitons on the lattice to the voxel structure itself? We might have two different coordinate systems that need translation?", and 15:24:42Z: "Yes start it, think critically, use engineering fundamentals and first principles". The worked example is *Grant's* question of 15:29:31Z: "The knot of the electron might be on one voxel, but when we translate it to the lattice space, would the actual region of influence from that extend beyond a single voxel, meaning that the energy is stored through some sort of bulk compression or expansion of the voxels around it?" Section 6 follows *Grant's* remark of 15:52:05Z: "Sounds like we are describing a metamaterial".

## 1. In short

- **The answer to Grant's question is half yes.** The region of influence reaches every voxel out to the next opposite charge. But those voxels are neither compressed nor expanded. Each passes on exactly what it gets.
- **The map in one line, in circuit words.** Count a voxel's four ports outward. The common mode is the charge on the voxel. The three differential modes are the field along x, y and z. One table of signs does it, and the same table turns it back.
- **A squeeze would be a common mode too,** all four contacts of a voxel giving way alike. In an electron's field no voxel but its own has one.
- **Can any medium get around that?** I tried five. An ordinary solid reaches too short a way. Voxels that may change size freely reach far enough, but two alike then pull each other, and a third long wave runs beside light. Voxels that take up charge end the field at a set range. Ropes treat plus and minus differently. Only contacts that pass on a kept count do what is measured. *That was the expectation written down beforehand.*
- **What shifts along the contacts is not the voxels' own place.** An even field holds energy in every liter, and an even shift of all voxels holds none. It is something a contact holds, such as a twist or a slip.
- **A squeeze that reaches out does turn up on this branch, for gravity.** There two alike pull, as they should. Round one electron it is $1.75\times10^{-45}$ at the electron's own length.
- **Metamaterial is the right word** (*added after*). The map is what engineers call homogenization. And an electron's weight is the gap of a line whose series and shunt resonances are a little out of tune.
- **What the map cannot tell** is which cell is there. Many cells make the same bulk.
- **Natural units:** with the electron's own units and Planck's constant put in, four pure numbers are left. No choice of units explains any of them.
- **Of the twelve fixed lines six hold, five hold in part (Q1002, Q1006, Q1007, Q1008, Q1010), and one fails in one of its two clauses (Q1003).** No main result of the branch falls against the map. Nine statements need a correction or a label (section 10).
- **This is no support for voxels.** A dictionary between two descriptions tests neither.

In standard words: discrete exterior calculus on the diamond, srs and cubic nets, with 1-cochains on contacts and 2-cochains on rings; $T_d$ splits the four ports into $A_1\oplus T_2$; Gauss's law at a vertex against its transverse complement; a point dilatation in Eshelby's sense against a Coulomb flux; screening in Proca's and London's sense; and the lossless symmetric nodes of the transmission-line-matrix method.

![Energy per volume round the electron's voxel in three kinds of medium](2026-12-23_spherical-voxel-working-scripts/map/is_the_field_a_squeeze.png)

**Words and quantities.** **Common part** of the four numbers at a voxel: their sum over 2. **Differences:** $\frac12(+,+,-,-)$, $\frac12(+,-,+,-)$, $\frac12(+,-,-,+)$. **Outward:** every voxel counts its own ports as positive outward, so a contact reads plus at one end and minus at the other. **Squeeze:** the volume of a voxel and its share of the gaps changes; all its contacts give way alike. **Own length:** $\hbar/mc=3.86\times10^{-13}$ m. **Electron units:** $\hbar=c=m_e=e=1$. **Hop time:** what light needs for one spacing, $d/c$.

## 2. The fixed lines and what became of them

- Frozen (Q1000): "on the four-port net the field given back from one voxel's four contacts misses a wave of light by an amount that falls with the first power of wave number times spacing, 0.9 to 1.1, and the mean over a voxel and its neighbors of the other kind misses by the second power, 1.8 to 2.2; on the three-port net one voxel gives back two of the three directions only" **Holds.** One voxel misses by 0.29 of wave number times spacing, with the power 1.000. With its four neighbors it misses by 0.125 of the square, with the power 2.000. On three ports every voxel gives back two directions of three.
- Frozen (Q1001): "light's two waves have no common part at any voxel, at any wavelength, on six, four and three ports, to 1 part in 1e10, and no other wave is there that is neither light nor charge" **Holds** (*known by head*). At 400 wave numbers on each net the largest common part is $2\times10^{-15}$. Light's two waves and one, two and four patterns of charge make up the 3, 4 and 6 contacts of a cell on six, four and three ports.
- Frozen (Q1002): "with the capacitors and coils of section 3 long waves run at c in every direction to 1 part in 1e5 at a hundredth of a radian a hop on all three nets; on four ports the miss is even in the wave number and between 1/60 and 1/12 of its square" **Holds in part.** Six ports miss by up to 4.2 parts in a million and four ports by up to 7.4. Three ports miss by 14.6 to 17.4, so the first clause fails there. On four ports the miss is even and between 1/18 and 1/13.5 of the square.
- Frozen (Q1003): "waves of two crosswise parts that run along the contacts of the four-port net, with voxels that store nothing, travel at 1/2 of a contact's speed in every direction to 1 part in 1,000, as on six, eight and twelve ports, and the miss falls with the second power of the wave number" **Fails in its second clause.** The speed is a half, to 1 part in 8,000 at a thousandth of a radian a hop. But the miss falls with the first power, 1.008. The voxel taken over from section 9HA is the reason. Section 7 has the voxels that do it right.
- Frozen (Q1004): "the engine's written rule, S = 1/2 - delta, hops of (1,1,1) and its three partners, and a clock of dx/(c sqrt 2), makes long plain waves run at sqrt 2 times c in every direction to 1 part in 1e5; the clock that makes them run at c is dx/c; and its sharp front runs at sqrt 2, sqrt(8/3) and 2 times c along a cube axis, a contact and a diagonal of a cube's face" **Holds.** 1.41421348 to 1.41421356 of $c$ over all directions at a thousandth of a radian a step, and one running wave. With a clock of $dx/c$ it is $c$ to 6 parts in 1e8. The front runs at 1.41421, 1.63299 and 2.
- Frozen (Q1005): "the three speeds on record, 1.4505, 1.6330 and 1.3608, are whole numbers of steps over the recorded distances, and the first and the third are the long wave's and the second is the front's, each to one step; and the engine's grid holds two four-port nets that never touch" **Holds.** 1.4505 is 40 $dx$ in 39 steps, where the long wave needs 40. 1.6330 is 17.32 $dx$ in 15 steps, where the front needs 15. 1.3608 is 17.32 $dx$ in 18 steps, where the long wave needs 17.3. Of $16^3=4{,}096$ places 1,024 are in use, and they fall into two nets of 512 that never touch.
- Frozen (Q1006): "a whole unit held on one voxel of the four-port net leaves no common part on any other voxel, to 1 part in 1e10; its own four contacts hold 50 to 62 per cent of the still field's energy; from four hops on each contact's share is that of Coulomb's field to 3 per cent; and half of what lies outside a distance r lies within 2 r, to 5 per cent, from four hops on" **Holds in three of its four clauses.** On every other voxel the common part is under $10^{-16}$ of a unit. The voxel's own four contacts hold 55.8 per cent. Half of what lies outside a distance lies within twice that distance, to 1.6 per cent from three hops on. But the share is Coulomb's to 3 per cent only from five hops on. Between four and five it is off by 3.7.
- Frozen (Q1007): "M1: round a swollen voxel on a four-port net of springs the energy per volume falls with a power of distance between -5.5 and -6.5; the volume changes of all voxels in a shell add to nought, to a hundredth of the swelling, from the second neighbors on; less than a tenth of the energy out there is squeeze; and nine tenths of it lie within three hops" **Holds in part.** On the three sets of springs the powers are −6.39, −6.40 and −6.03, and 95 to 98 per cent of the energy outside the voxel lies within three hops. But the shells' volumes add to nought only from some five hops on, and not from the second neighbors. And squeeze is 3.1, 4.7 and 13.4 per cent of the energy out there, so it is under a tenth for two sets of three.
- Frozen (Q1008): "M1: two swollen voxels change each other's energy with a power of distance between -2.5 and -3.5 and with both signs, by direction, so there is no push between them that falls as Coulomb's does" **Holds in part.** Both signs are there at every distance, and nothing pushes as Coulomb's law does. But the powers are −3.62, −4.96 and −2.60, and only the last lies in the range.
- Frozen (Q1009): "M3: round a swollen voxel the size falls as one over distance and the energy per volume with a power between -3.7 and -4.3; but two alike voxels pull each other and two opposite ones push, and a third long wave runs beside light's two; and ropes, M5, by published work, carry a pull far but not a push" **Holds** (*known by head*). The size falls with the power −1.001 and the energy per volume with −4.04. Two alike pull, two opposite ones push, and the third long wave is there. Ropes stand by published work and were not run.
- Frozen (Q1010): "M4: if voxels can take up some of the count the field dies off by e over one length, light's lowest rate is c over the same length, and a push-pull wave appears, all three by one and the same part; the published limits then leave squeeze less than 1 part in 1e37 of the field's energy at the electron's own length" **Holds in part.** The field dies off by $e$ over 3.01 and 6.00 hops where 3 and 6 were set, light gets a lowest rate, and the push-pull wave appears. But it takes two parts and not one. A voxel's store sets the reach of a field at rest. The path by which the charge that was taken up flows on sets light's lowest rate. The limits leave a squeeze of less than 4 parts in 1e40, by the tests of Coulomb's law, and less than 4 in 1e48 by the best limit on light's weight.
- Frozen (Q1011): "at 3.5e-29 m an electron at rest spreads over more than 1e47 voxels; at one own length from it a contact's share of its field is under 1e-32 of a unit, where the contact's own jitter is about three; and what lies outside its own length holds 0.36 per cent of its weight" **Holds** (*arithmetic*). $8.7\times10^{47}$ voxels in a cube as wide as its own length, a largest share of $1.5\times10^{-33}$ of a unit against a jitter of 3.05, and 0.365 per cent.

*Could have gone otherwise:* Q1000 in its second clause, Q1002, Q1003, Q1005, Q1006, Q1007 and Q1008. The rest I knew by head to about the ranges given.

## 3. The map

**At one voxel.** Ports 1 to 4 point along $(1,1,1)$, $(1,-1,-1)$, $(-1,1,-1)$, $(-1,-1,1)$.

| | port 1 | port 2 | port 3 | port 4 |
|---|---|---|---|---|
| charge on the voxel | + | + | + | + |
| field along x | + | + | − | − |
| field along y | + | − | + | − |
| field along z | + | − | − | + |

The table is its own inverse, but for a factor 4. With $f_j$ the field's part along port $j$, $F_x=\frac{\sqrt3}4(f_1+f_2-f_3-f_4)$, and so on (*exact*). On a B voxel the ports point the other way, so the three field rows change sign. The split itself is AVE-Core's (`manuscript/ave-kb/vol1/operators-and-regimes/ch6-universal-operators/k4-port-irrep-decomposition.md`:11; the test note has :12). What each part *is* is read differently here (section 10).

**Everything else.**

| what | voxel side | wave side | how well it carries over |
|---|---|---|---|
| place | three whole numbers for the cell, and A or B | $x,y,z$ | to half a hop |
| time | hops of $d/c=1.17\times10^{-37}$ s | seconds | exactly |
| charge | a whole count $N$ on one voxel | density $eN/V$, $V=1.54\,d^3$ | exactly, as an average |
| electric field | the three differences | an arrow | one voxel to first order, a voxel and its four neighbors to second |
| magnetic field | the sum round a ring of six contacts | flux through the ring, area $2.31\,d^2$ | as an average over the ring |
| the bulk's two values | a capacitor of $\frac4{\sqrt3}\varepsilon_0d$ on each contact, $7.2\times10^{-40}$ F; a coil of $\frac4{\sqrt3}\mu_0d$ in each ring, $1.0\times10^{-34}$ H | $c$ and 377 ohms | light is slow by 1/18 to 1/13.5 of $(kd)^2$ |
| light | differences that run on, with no common part | two crosswise waves | two, at every wavelength |
| an electron's wave | a strength on each voxel for each way of its spin | $\sqrt V\,\psi$ | exactly, for waves longer than about two hops (*standard:* sampling) |

| hops to one wave | light is slow by | one voxel misreads the field by up to | with its four neighbors |
|---|---|---|---|
| 6 | 6 to 8 per cent | 31 per cent | 13 per cent |
| 10 | 2.2 to 2.9 per cent | 18 per cent | 4.9 per cent |
| 100 | 2 to 3 parts in 10,000 | 1.8 per cent | 5 parts in 10,000 |
| $3.5\times10^7$, light of 1 PeV at $3.5\times10^{-29}$ m | 2 parts in $10^{15}$ | 5 parts in $10^8$ | 4 parts in $10^{15}$ |

- **One voxel cannot tell a field along x from a shear between y and z.** Both read $(+,+,-,-)$. The neighbor settles it: there a field turns over and a shear does not. So the sign that flips between A and B is no trap. It is the information. A shear along the cube axes does not show at all.
- **Contacts less voxels is two for every cell.** That is why light has two waves, on every one of the three nets.
- **The numbers are averages.** One reading of one contact jitters by about three units (sections 9FB and 9HG). At its own length an electron gives a contact $1.5\times10^{-33}$ of a unit.
- **Two clocks.** A hop time $d/c$ is light's. A wave that runs along the contacts through voxels that store nothing needs contacts at least $\sqrt3$ times as fast as light, since its path zigzags; twice as fast if it is light itself, and three times for an electron's halves (section 9HA). A delay "of one contact" and "of one hop" are not the same time.

## 4. One electron on both sides

| | voxel side | wave side | how many voxels |
|---|---|---|---|
| its charge | one count on one voxel, whenever one looks | a point | 1 |
| its wave | a small strength on each of very many | at least its own length wide | more than $3.6\times10^{48}$ in a ball of that radius |
| its field | a share on every contact. The shares on any closed shell add to one | $1/r^2$ | all, out to the next opposite charge |

**Where the field's energy sits,** for a charge held on one voxel of the endless net:

| | share of the field's energy |
|---|---|
| on the voxel's own four contacts | 55.8 per cent |
| outside 2 hops | 23.0 |
| outside 4 hops | 10.3 |
| outside 10 hops | 4.1 |

- **Half of what lies outside any distance lies within twice that distance.**
- **Held like that the field alone would weigh $9.8\times10^{13}$ electrons.** So a real electron cannot be held on one voxel. Its wave spreads the charge over its own length.
- **What the field makes of the weight.** Down to $3.5\times10^{-29}$ m it is 14.4 per cent, two thirds of it from the field at rest (section 9HG, worked on a cubic net). Outside the electron's own length it is 0.365 per cent. The rest of the weight is the turning of the electron's two halves into each other, put in as one number (section 9HA). *The map does not say where that part sits.* As a rate it belongs to the whole wave.

## 5. Is the field a squeeze?

| medium | energy per volume | two alike | light | verdict |
|---|---|---|---|---|
| M1, an ordinary solid | power −6.0 to −6.4; 95 per cent and more within three hops | either sign, by direction, and dying off too fast | with a push-pull wave | **out** by (a), (b) and (c) |
| M2, contacts that pass on a kept count | power −4.02 | push | two waves | **stays** |
| M3, voxels with a size of their own | power −4.04 | **pull** | with a third long wave | **out** by (b) and (c) |
| M4, M2 with voxels that take up some of the count | as M2 within its range, then it ends | push | with a push-pull wave, and a lowest rate | **out** by (a) beyond its range and by (c). Measurement leaves it less than 4 parts in $10^{40}$ |
| M5, ropes | reaches far only for a strong pull (*published*) | not worked | not worked | **out** by (d) |

- **The coordinator's two reasons, tested as asked.** *A squeezed point in a solid falls off as the sixth power and the electric field as the fourth:* right for an ordinary solid, and published. It is not right for every medium. M3 reaches exactly as far as a charge. *A squeeze brings a push-pull wave:* right for M1, M3 and M4. *What sinks M3 is the sign.*
- **Why the sign goes that way** (*by head*). A voxel that swells its neighbors makes room for the next one that wants to swell. So two alike help each other, as two weights on a rubber sheet do. Only if a count is held fixed as it passes through do two alike push. That is Maxwell's case, and M2.
- **Side push against pull** (*by head*, *standard*). Balance on every shell gives a stress that falls as $r^{-2(1+m)}$, with $m$ the side push over the pull. A solid has $m=\frac12$ and $r^{-3}$, ropes $m=0$ and $r^{-2}$, lines of force $m=1$ and $r^{-4}$. *Lines of force are like no solid and no rope.* They pull along themselves as hard as they push sideways.
- **What M2 shifts.** Think of a net of pipes, already full. One drop more at one voxel moves one drop's worth out through every closed shell. Nothing is compressed. Maxwell had it so: "electricity can always be said to move as an incompressible fluid" (Lorentz, 1923). *So the word is displacement, and "strain on the contacts" only if one adds that the voxels do not move.*
- **What is squeezed in second order** (*by head*, with an assumption). A field presses on its medium by its own energy per volume. If a voxel is as stiff as its own scale allows, $\hbar c/d^4$, that squeezes it by 2 parts in $10^{68}$ at the electron's own length. One hop from a charge that something holds it would be 3 parts in 10,000.
- **Where a squeeze of the M3 kind belongs.** Row 9 and section 9D have the spacing close near a mass as one over distance. There two alike pull, as they do here. *An electron's weight has that reach, and its charge has not.*
- **In a solid with $K=2G$,** AVE-Core's value, a swollen ball holds 40 per cent of its energy as squeeze inside and 60 as pure shear outside, and seven eighths of that within twice its radius (*standard*, Eshelby).

## 6. The vacuum as a metamaterial

*Added after,* on *Grant's* remark and a lead of the coordinator's.

- **Homogenization is the map.** Averaging $E$ along contacts and $D$ and $B$ through faces (Smith and Pendry, 2006) gives the capacitor and the coil of section 3 on all three nets.
- **The electron's gap, checked on a ladder.** One series resonance and one shunt resonance to a cell, and nothing else. The gap's two edges are exactly the two resonances. Half their distance is the rest rate. Up to a hundredth of a radian a cell the wave follows the electron's own law to 4 parts in a million. With both at one frequency there is no gap. *This is standard for lines of the composite right- and left-handed kind,* and has been read as Dirac's equation with a mass (Tan and others). The coordinator's lead is right, and it is on this branch since section 9AI, in other words: "the gap of a line whose series and shunt resonances are not quite tuned together".
- **How well tuned.** For an electron the two agree to 1.8 parts in $10^{16}$ of $c/d$ at $3.5\times10^{-29}$ m. Nothing on this branch holds them there. It is a balance set by hand.
- **What a cell keeps to itself.** Nets with six, four and three ports, each with its own capacitors and coils, have the same $c$ and the same 377 ohms. They first differ at the square of $kd$. And all that can be measured at a voxel's ports fits many insides (Foster's theorem: "The realisation of the driving point impedance is by no means unique.").
- **Hidden parts work one way only.** I put random coils and capacitors inside the contacts and the rings, 200 times. Long waves kept their $c$. Light's slowing at short waves was never under the plain net's, and up to 7.6 times it. So a limit on that slowing is a ceiling on the spacing, whatever is hidden there. It is never a measure of it. *By head and not tested:* parts that join separate contacts could lower it.
- **What a laboratory's metamaterial has and the vacuum has not:** an outside, and rulers made of something else. Ours are patterns in the same medium. So only pure numbers can be measured, and section 9 lists them.

## 7. Light that runs along the contacts

*Added after,* to find out why Q1003 fails. At a voxel with four contacts eight numbers come in, two crosswise parts on each. Long waves of light use six. Three electric patterns come back as they went in, and three magnetic ones turned over. **Two patterns are left over, and what the voxel does with them decides.**

| the two left-over patterns | alike both ways through | long waves | miss |
|---|---|---|---|
| answered by $i$, as in section 9HA | yes, but no real field can do that at slow swings | two | first power, $\pm kd/16$ |
| given back alike on all voxels, or turned over on all | yes | **three.** The third runs at 0.08 to 0.71 of a contact's speed | none of the kind |
| **given back on A and turned over on B** | yes | two, equal in speed | second power, 1/72 to 1/31 of $(kd)^2$ |
| **each turned into the other, on both** | no, a gyrator | two, equal in speed | the same |
| one given back, one turned over, the other way about on the neighbor | yes, but it marks an axis | two, unequal | first power |

- **I tried 24 answers for A with 24 for B,** mirrors and turns of the plane that the two patterns span, 30 degrees apart. 184 of the 576 pairs leave light alone with two waves. Twelve of those are clean, and one rule covers them: the turns of A and of B add to half a turn. Only the two at the ends of that row are alike both ways through.
- **In circuit words:** for these two patterns A has to be an open and B a short, or both have to be gyrators.
- **So with voxels all alike, alike both ways through, and storing nothing, a four-port net has no clean light along its contacts.** On six ports it has: there the left-over patterns fall into two families by themselves, one given back and one turned over (Johns's node of 1987).
- **The branch's own light is not touched.** It has a capacitor on each contact and a coil in each ring, one number to a contact, and no left-over patterns.

## 8. The clock of AVE-Core's four-port wave engine

Read, and its rule written again in my own script. The engine was not run.

| | with the engine's clock $dx/(c\sqrt2)$ |
|---|---|
| long waves, every direction | $\sqrt2\,c$ |
| the sharp front along a cube axis, a contact, a diagonal of a cube's face | $\sqrt2$, 1.633 and 2 times $c$ |
| at ten steps to a wave | 1.378 to 1.414 |

- **There is one wave and not two.** The rule carries one number for a contact. It has no crosswise parts, so it is no light. The common part and the three differences are not two waves with two speeds. They are the charge and the current of the same one.
- **A clock of $dx/c$ makes its long waves run at $c$.** AVE-Core's note of 2026-06-16 says of the front that "dt fixes that to √2c". The long waves run at that speed as well.
- **The three speeds on record** (1.4505, 1.6330, 1.3608) are 40 and 17.32 steps' worth of way in 39, 15 and 18 whole steps. Two are the long wave's and one is the front's. They show no difference between directions.
- **The grid holds two nets that never touch.** What starts on both is two waves in two media.

## 9. Natural units

**Units.** *Arithmetic,* from the values of 2022.

| | one electron unit | one voxel unit at $3.5\times10^{-29}$ m |
|---|---|---|
| length | $3.8616\times10^{-13}$ m | $3.5\times10^{-29}$ m |
| time | $1.28809\times10^{-21}$ s | $1.167\times10^{-37}$ s |
| energy | 510,998.95 eV, $8.187\times10^{-14}$ J | $5.64\times10^{21}$ eV, 903 J |
| weight | $9.10938\times10^{-31}$ kg | $1.005\times10^{-14}$ kg |
| charge | $1.60218\times10^{-19}$ C | the same |
| voltage | 510,999 V | $5.64\times10^{21}$ V |
| current | 124.384 A | $1.37\times10^{18}$ A |
| impedance | 4,108.24 ohms | the same |
| electric field | $1.3233\times10^{18}$ V/m | |
| magnetic field | $4.414\times10^9$ T | |
| force | 0.212 N | $2.58\times10^{31}$ N |
| temperature | $5.93\times10^9$ K | $6.5\times10^{25}$ K |

| in electron units | |
|---|---|
| the vacuum's 377 ohms | $4\pi/137.036=0.0917012$ |
| hydrogen's radius | 137.036 |
| hydrogen's binding energy | $1/(2\cdot137.036^2)=2.6626\times10^{-5}$ |
| the muon, the proton | 206.768 and 1,836.153 |
| the coat of section 9HF, 174.1 GeV | 340,705 |

- **Decibels** are logarithms to base ten. The natural kind is the neper, to base $e$: 1 neper is 8.686 dB. From the voxel's voltage to the electron's is 36.9 nepers, 320.9 dB. *The same ratio counted as an energy is half of that,* 18.5 nepers or 160.4 dB. The branch's 21.7, 176 and 199 dB are 2.50, 20.3 and 22.9 nepers.
- **What is left.** The medium has six dials (section 9Z), and Planck's constant makes seven. Three units take three of them. Four pure numbers stay: **1/137.036; the electron's top speed over light's,** 1 as far as measured; **the spacing over the electron's own length,** at most $9.06\times10^{-17}$ on four ports; and **gravity,** $Gm^2/\hbar c=1.75\times10^{-45}$. Units derive none of them. *A match that needs a choice of units is no match.*

**AVE-Core's natural units, read only.** *Grant*, 15:26:01Z: "Also review this concept of natural vacuum units in AVE core".

- **The table of `manuscript/ave-kb/common/natural-units-cheatsheet.md` does not agree with itself.** It has $Z_0=1$ (:56) beside $e=\sqrt\alpha$ (:57) and $V_{yield}=1$ (:60). With $\alpha=e^2Z_0/4\pi\hbar$ that makes $1/\alpha=1{,}722$, off by exactly $4\pi$. *Known there since 2026-08-03* (`_orchestration/docket-entries/2026-08-03-imax-mechanical.md`:87-108) and open.
- **The same mix works as a premise** in `op21-multi-mode-mode-counting.md`:15, and one step of `theorem-3-1-q-factor.md`:71 "holds because in natural units ($Z_0 = 1$, $\ell_{\text{node}} = 1$)" a factor is one. *Line 73 of that page says the content holds in any units.* I have not checked its derivation.
- **The code has a third set:** `src/ave/core/constants.py`:375, "Charge unit   = e".
- **Three sets agree with themselves.** *I would take the first,* since whole charges stay whole and the code has it already.

| set | $e$ | $Z_0$ | $V_{snap}$ | $V_{yield}$ |
|---|---|---|---|---|
| **$e=1$** | 1 | 0.0917 | 1 | 0.0854 |
| $Z_0=1$ | 0.3028 | 1 | 3.302 | 0.2821 |
| $e=\sqrt\alpha$ | 0.0854 | 12.57 | 11.71 | 1 |

- **Its "lattice units" are electron units.** By *Grant's* ruling of 2026-12-21 $\ell_{node}$ is the electron's own length and not the grain.
- **"Exchange rates".** `universal-constants-exchange.md`:10 says so of $G$, $c$, $\hbar$, $\varepsilon_0$ and $e$ together, and "not parameters of nature". It is right for any four of them, since length, time, weight and charge are four units. The fifth leaves 1/137, which no unit takes away. The page's own list of inputs, at :21, keeps it.

## 10. Where results slip against the map

*No main result falls.* Recorded here and in the living document. The notes of others are not edited, and nothing on `main` is.

| where | what it says | what the map says |
|---|---|---|
| living document, section 3.3, and many counts | the grain is below about $5\times10^{-28}$ m | that is the three-port ceiling. On four open ports $3.5\times10^{-29}$ m. Several notes say so already |
| `research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md`:36-37, :135-138 | capacitor $\sqrt{32}\,\varepsilon_0d$, coil $\sqrt{32}\,\mu_0d$ | three ports. On four $4/\sqrt3$ each |
| living document, section 4A, first row | "the scalar part (squeeze)" for a mass's pull and a charge's far field in one row | a mass's squeeze reaches out. A charge's common part is nought outside its voxel |
| living document, section 4A, the row with the Clarke step | charge and light as a three-phase split | right for three contacts. With four: a common mode and three differences. Two of them carry light, and the one along the wave goes with charge |
| Q812 and :131 of the note of section 9HA | light runs at half of a contact's speed on four ports too | only on the voxels of section 7. The voxel used there answers by $i$ |
| words in several notes | the electric field as a "strain" | a displacement. The voxels do not move |
| AVE-Core, `src/ave/core/k4_tlm.py`:195 | "wave crossing a 4-port junction is exactly c0" | its long waves run at $\sqrt2\,c_0$ |
| AVE-Core, `k4-port-irrep-decomposition.md`, the two rows on speed | common mode at $c\sqrt2$, "longitudinal"; three differences at $c$ | the common mode has no direction, and there is one speed |
| AVE-Core, `boundary-observables-m-q-j.md`:25 and `saturation-rim-inversion.md`:23 | "rest mass is the A1 longitudinal DILATATION", and $m_ec^2$ is "trapped acoustic compression energy" | *not decided here* for the knot itself. Around it any squeeze is as weak as gravity, $1.75\times10^{-45}$ at the electron's own length, and none of the charge's field is one |

## 11. How it was checked

- **Two ways to every still field:** the count out of the voxel is one and nought elsewhere, to $2\times10^{-6}$ with the even background a closed net needs, and to $10^{-16}$ with it taken off. The energy on the electron's own contacts agrees with the net's published return sum, 1.7929.
- **Springs:** the bulk stiffness from an even strain, with the speeds along a cube axis, gives the speeds along a diagonal of a cube's face to 1 part in a million.
- **M4:** the squeeze's share against the field's, found on the net, follows $\left(\frac r{r+\lambda}\right)^2$ to 7 per cent from four hops on, for two ranges $\lambda$.
- **The engine's front** came out the same from the rule's geometry and from walking 40 steps on the net.
- **The sign table** gives back a field put in, to rounding.
- **Grounds for no more:** nobody else has checked any of this.

## 12. What went wrong on the way

- **I took a voxel over from section 9HA without asking whether a real field can do what it does.** Q1003 fails by it.
- **I then thought that only a gyrator would do.** Trying all pairs of answers showed the second way, an open on A and a short on B.
- **Three ports slow light more than twice as much as four** at the same spacing. I had forgotten that in Q1002.
- **Near the voxel a net is no even solid.** So the volumes of the shells, the squeeze's share and the push between two swollen voxels do not follow the textbook there.
- **I had put M4's three marks down to one part.** It takes two.

## 13. What this does not show

- **That there are voxels.**
- **What an electron's knot is.** It is taken as one kept count on one voxel. Why there is one, and what holds it, is not touched.
- **What happens at full strength,** inside the electron's own voxel or anywhere else.
- **What a contact holds.** Twist and slip both fit. A plain shift of the voxels does not.
- **Which cell is there.** Section 6 says why no measurement of long waves can.

## 14. What it changes, and what comes next

- **For the language:** charge is a voxel's common mode, the field its three differences. "Displacement" for the electric field. A figure read at one voxel is good to first order only.
- **For the electron:** its charge makes no squeeze outside its own voxel. Whatever is squeezed out there belongs to its weight.
- **For AVE-Core,** *proposed and not made:* one set of natural units, $e=1$, on the cheat sheet; a clock of $dx/c$ in the four-port engine, or a line that says that its waves are not at $c$; and the common mode no longer called lengthwise. Each needs *Grant's* go-ahead.
- **What comes next.** An independent check of sections 3 to 5, since other steps will lean on them. The question that the metamaterial view puts most plainly is what holds the two resonances in tune (section 6). Sections 9DC, 9DD and 9DJ have looked for it on the boundary, and another lane has just fixed lines on it (commit `9d2d2487d`).

## 15. Sources

From AVE-Core, read at `main` @ `f16a83ea3`: the test note's list, and

- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/op21-multi-mode-mode-counting.md`:15 and `theorem-3-1-q-factor.md`:71
- `manuscript/ave-kb/common/boundary-observables-m-q-j.md`:25, `saturation-rim-inversion.md`:23, and `manuscript/ave-kb/vol2/appendices/app-f-solver-toolchain/universal-constants-exchange.md`:10, :21
- `research/2026-06-16_photon-c-isolation-result.md`:35: "**dt fixes that to √2c.**"
- `manuscript/ave-kb/common/trampoline-analogy-primer.md`:61, which calls the substrate a "Lorentz-saturating chiral K4 metamaterial"

From this branch:

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`, sections 9AI ("the gap of a line whose series and shunt resonances are not quite tuned together"), 9D, 9Z, 9HA and 9HG
- `research/2026-12-24_nothing-in-the-medium-sets-the-voxels-size-the-old-figure-is-a-right-ceiling-air-showers-lower-it-energy-is-the-better-handle-and-the-four-port-electron-needs-one-more-hop_result.md`:46 (the ceiling on four ports), :22 (six dials)
- the note of section 9HA, :57: "a wave of two crosswise parts, as light is, at 1/2 on six, eight and twelve", :131

Published, beside those of the test note:

- "electricity can always be said to move as an incompressible fluid": H. A. Lorentz, *Clerk Maxwell's Electromagnetic Theory*, Rede Lecture, 1923, <https://gutenberg.org/cache/epub/70453/pg70453-images.html>
- Tests of Coulomb's law, light's weight under $10^{-14}$ eV: Williams and others, 1971, in the list of the Particle Data Group, <https://pdg.lbl.gov/encoder_listings/s000.pdf>
- Homogenization by averaging fields: Smith and Pendry, 2006, <https://scholars.duke.edu/publication/703274> (only the abstract read)
- "we have established a one-to-one mapping between Maxwell's equations and the Dirac equation in 1D", with "The gap closing at ω₁ = ω₂ or m = 0": Tan and others, <https://arxiv.org/pdf/1211.5413>
- Foster's theorem: <https://en.wikipedia.org/wiki/Foster%27s_reactance_theorem>
- The six-port node: Johns, 1987, <https://ui.adsabs.harvard.edu/abs/1987ITMTT..35..370J/abstract> (only the title read)
- The constants of 2022: <https://physics.nist.gov/cuu/Constants/Table/allascii.txt>

*Standard, from memory:* Eshelby's swollen ball, screening, the balance of stresses on a shell, gyrators, sampling.

Scripts and stored figures: `research/2026-12-23_spherical-voxel-working-scripts/map/` (`mp_lib.py`, `mp_waves.py`, `mp_real.py`, `mp_real2.py`, `mp_answers.py`, `mp_engine.py`, `mp_field.py`, `mp_squeeze.py`, `mp_media.py`, `mp_cells.py`, `mp_units.py`, `mp_page.py`, `mp_picture.py`; the longest runs under a minute).
