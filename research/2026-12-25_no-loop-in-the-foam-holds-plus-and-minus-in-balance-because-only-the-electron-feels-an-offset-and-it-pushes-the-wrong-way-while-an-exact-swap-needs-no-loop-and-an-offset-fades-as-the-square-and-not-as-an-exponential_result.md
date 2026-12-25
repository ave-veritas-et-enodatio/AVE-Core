# No loop in the foam holds plus and minus in balance, because only the electron feels an offset and it pushes the wrong way. An exact swap needs no loop. And an offset fades as the square, not as an exponential

**Date:** 2026-12-25, 20:59Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine*. Paper only: levels of fixed patterns, sums, poles of small linear models. No engine, no file on `main` edited, no claim minted. Nobody has checked it.
**Test note:** `research/2026-12-25_can-a-feedback-loop-hold-plus-and-minus-in-balance-the-control-loop-block-by-block-the-bias-or-offset-as-its-sensor-its-setpoint-or-its-error-what-holds-a-voxel-in-minus-and-the-rival-exact-likeness-definitions-and-tests_prereg.md`, commit `9e4d450`, sixteen lines fixed before any script of this step.
**Comes after:** the sponge, commit `ef7c69c`.
**Whose ideas.** *Grant's,* typed on 2026-12-25: "maybe it takes something to hold a voxel in minus that plus doesn't. Is one at the bias of the bulk and the other just offset from it?" (20:21Z), "feedback, let's map our PID/stability and controls diagram" (20:30Z), "the bias/offset?" (20:31Z). The first sketch of the loop and the split supply are the coordinator's.

**Tags.** *Kind:* a loop round one number, the imbalance. *Where:* bulk, but for the one voxel of section 4. *How fast:* nought to a few beats. *How strong:* the electron and the imbalance are small signal, the rails are large signal. *Depends on our net:* tried on four sponges.
**Inputs.** Planck's constant; one top speed; the rails' strength; the spacing, 3.5e-29 m or 1e-31 m where that is said; the electron's weight; the bias at 174.1 GeV; the W's weight. A beat is 5.6e12 GeV at 3.5e-29 m.
**Put in.** Each voxel has a sign that stays. How stiff a voxel holds on to its room is a dial.

---

## 1. In short

- **The loop as the foam has it does not hold.** Stiffness is there: a voxel can hold on to its room. But an offset comes in behind it. A voxel that keeps its room does not notice that plus is a little stronger than minus.
- **The only part that feels the whole difference is the electron, and it pushes the wrong way.** Its filled waves lie lower the larger the difference is. If they are also what holds the rails up, the loop's gain is 1.06 to 1.25. Over one means that the balance latches to one sign.
- **The walls are not the P. They are a second wrong-way path.** The area between unlike voxels is largest at balance, so tension drives it away.
- **There is no I.** In a medium without losses and without a supply everything together only gives way less or more. It never nulls. The way round it is a part that slides for nothing. That needs a reading whose energy is least at balance, and this one's is greatest.
- **An offset goes straight through.** Its share is 0.9 to 0.96 for voxels 1 depth across, 0.03 to 0.1 for 12. It falls as the square of the depths and not as an exponential.
- **The 174 GeV is not the shift of the rails' middle.** Rails with the weak label would make the W 3e10 times too heavy. A middle without the label can not tie a labelled half to an unlabelled one. It can only sit on top, and then the electron would feel far too much of it.
- **The rival is better.** If a shift or a turn of the pattern swaps plus and minus, nought is a resting point with no gain at all. All four sponges have such a swap. The loop then has one task, to be stable, and that needs a stiffness from outside this account.

## 2. The diagram

![The control loop: setpoint, stiffness, plus and minus voxels, the electron as the reading, and what is missing or pushes the wrong way](2026-12-23_spherical-voxel-working-scripts/loop/out/loop.png)

| block | what it is here | size | sign |
|---|---|---|---|
| setpoint | as much plus as minus | nought | |
| P | each voxel keeps its room | not known. It has to beat the two orange paths, 2 to 150 beats a voxel for voxels 1 to 6 depths across (12 depths: 580) | right |
| I | something that adds up the difference | none found | |
| D | pairs of electrons and positrons, later light | dead after 0.1 to 1,000 swings | right |
| wrong way 1 | the electron's filled waves | gain 1.06 to 1.25 if they hold the rails up | wrong |
| wrong way 2 | the walls' tension | -0.4 to -0.6 of the walls' own energy, times the imbalance squared | wrong |
| disturbance | offset, noise, misfits | behind the P | |
| reading | the electron's weight | 1 to 3 beats times the imbalance | |

**What stood in the sketch and what did not.** The setpoint, the reading and the sign of the filled waves' path stand. 320 dB for stiffness alone stands as arithmetic. As a loop with one beat of dead time, stiffness alone can only halve the error. "Stiffness of the walls" has to be stiffness of the voxels. "Rings without damping" is too kind: with an I and no losses the ringing grows.

**Where the ringing goes.** A swinging imbalance is a swinging weight, and that makes pairs. The electron is so the reading, the wrong-way path and the damper in one. Under 1.02 MeV only light can take the energy.

## 3. The offset

![How much of an offset the electron feels as weight, against the size of a voxel in depths](2026-12-23_spherical-voxel-working-scripts/loop/out/offset.png)

| voxel, in depths | 0.5 | 1 | 2 | 3 | 6 | 12 | 24 |
|---|---|---|---|---|---|---|---|
| Kelvin's foam, 8 opposite | 0.989 | 0.956 | 0.841 | 0.696 | 0.338 | 0.088 | 0.0224 |
| four-port net | 0.986 | 0.947 | 0.812 | 0.649 | 0.287 | 0.071 | |
| Kelvin's foam, 10 opposite | 0.984 | 0.937 | 0.780 | 0.596 | 0.221 | 0.051 | |
| three-port net and mirror | 0.975 | 0.905 | 0.690 | 0.472 | 0.134 | 0.028 | |

- **Why a square.** The wave sits on the walls and leans to the weaker side by offset over strength squared. That is the same as walls that have moved, and it is what gives the weight.
- **Is it the same thing as the bias that joins the two halves?** Yes, times this share. *Grant's* offset and the 174 GeV are one and the same term. What the sponge adds is that only a share of it is felt.
- **Plus at the bulk's bias and minus offset from it** is the same picture with another zero: plus at $M_0+\delta$, minus at $-M_0+\delta$.
- **It can be trimmed away** by giving minus a little more room. So a weightless electron does not need plus and minus to be alike. It needs one sum to vanish. But nothing here does the trimming.
- **A sum of nought by itself is not enough** (Q1643). The plain average of the bias is not what the electron reads, unless the sponge is faint.

## 4. What holds a voxel in minus? (*added after the lines were fixed*)

Sixteen voxels of Kelvin's foam. One minus voxel is taken from minus over nought to plus, its neighbors stay. The energy counts the filled waves and what it costs to hold a bias, set so that the rails themselves are at rest.

| voxel, in depths | at nought | as plus |
|---|---|---|
| 1 | -0.2 beats | -0.7 beats |
| 3 | -1.6 | -6.4 |
| 6 | -5.9 | -23 |

It goes downhill all the way. **There is no sill, so in this account a voxel is not held in minus at all.** The same holds for a plus voxel among minus ones. The filled waves want neighbors alike (Q1636). So the pattern needs a push for unlike neighbors from something else, of 1 to 23 beats a voxel.

## 5. A loop that stops at 174 GeV and not at nought

- **By its own saturation:** the gain would have to sit within 1e-21 of one. That is 420 dB and worse than what it should explain.
- **By a latch:** published in 2015. A slow ramp is the integrator, the expansion of space is the damper, and bars that grow as the bias comes on are the stop. It reaches cut-offs of 1e8 GeV. A voxel of 3.5e-29 m asks for 5.6e12.
- **A null of this kind that nature may have:** the angle of the strong force is under 1e-10, 200 dB. The published way to it is a part that slides for nothing. There the energy is least at nought. In our sponge it is greatest.
- **In the real bias the sign is measured** (*by head, lowest order, standard*): the filled waves of the top quark push away from nought 3.2 times as hard as the W, the Z and the Higgs hold. Waves that may share a state push the right way, filled waves the wrong way. That is the one lead for a reading with the right sign.

## 6. The energy

| what | in | stored | out | who pays |
|---|---|---|---|---|
| the rails | 1 to 420 beats a voxel are given back by the filled waves | in what holds the rails | | the filled waves. What holds the rails is not named |
| an offset of 174 GeV | the filled waves sink by 1e-20 of a beat a voxel | | | the bias itself, when it came on |
| an imbalance of 1e-16 held by a stiffness of 200 beats | 1e-30 of a beat a voxel | in the voxels' stiffness | nothing | whatever pushes |
| ringing | half of stiffness times swing squared | first in walls and voxels | pairs, then light | what set it off. The heat stays in the vacuum |
| a true I with a supply | without end | | | nobody known |

## 7. The lines, and how they came out

- Frozen (Q1640): "a uniform offset $\delta$ gives the electron a weight $f\delta$ in all four sponges, straight to 2 per cent up to a twentieth of $M_0$, four states alike; for voxels 1, 3 and 12 depths across $f$ is over 0.9, between 0.5 and 0.75, and between 0.02 and 0.12" **Fails in one number, by the three-port sponge.** Shares of 0.905 to 0.956 at 1 depth, 0.472 to 0.696 at 3 (the 0.472 is the three-port one), 0.028 to 0.099 at 12. Straight to 0.3 per cent. The four states are alike to 1e-13, and minus the offset gives minus the weight.
- Frozen (Q1641): "with strong walls an offset does to the electron what moving every wall by $\delta/M_0^2$ into the minus side does, because the wave leans to the weaker side by just that much: at 12 depths the two weights agree to 20 per cent; so $f$ falls as the square of the depths across a voxel and not as an exponential, and an electron's 3 parts in a million of 174 GeV would ask for voxels 500 to 3,000 depths across" **Fails in one number, by the three-port sponge.** At 12 depths the two weights are in the ratio 0.94 to 1.04 for three sponges and 0.74 for the three-port one. On a finer grid the share times the square of the depths is 12.7 at 12 depths and 12.9 at 24: a square and no exponential. Three parts in a million ask for voxels 1,160 to 2,090 depths across. That is finer than a wave on voxels can be, so it is out.
- Frozen (Q1642): "the balance is one number and not two: an offset of a twentieth of $M_0$ can be trimmed away by giving minus more room, down to 1e-6 of a beat, on every sponge, though plus and minus are no longer alike then" **Fails for the three-port sponge.** On the other three the offset is trimmed away to 1e-8 of a beat and better by giving minus 0.9 to 2.5 per cent more room. On the three-port one 1e-5 to 1e-4 of a beat stays. That sponge is left- or right-handed by itself, and once plus and minus are unlike, its two spins part. So there the balance is two numbers.
- Frozen (Q1643): "it is not enough that the plain average of the bias is nought by some law, as the three currents of a motor without a neutral wire add up to nought: with rooms unequal and strengths trimmed so that the average is nought, 25 to 40 per cent of the weight is left at 6 depths; in a faint sponge the rest falls as the square, to under 1 per cent at half a depth" **Fails in one number, by the three-port sponge.** Left at 6 depths: 30, 30, 34 and 43 per cent. At half a depth 0.3 to 0.4 per cent, at one 1.3 to 1.7. In beats the rest goes as the cube of the strength. The framings thread found the same by hand today ("a zero sum is not enough").
- Frozen (Q1644): "the filled waves' energy is greatest at balance against a uniform offset too, in every sponge, and on 200 patterns drawn at random its curve never bends upward" **Holds.** On all four sponges, and on 200 random patterns pushed evenly or in a random shape. *Known by head.*
- Frozen (Q1645): "if the filled waves themselves hold the rails up, the loop's gain for a uniform offset is over 1 for voxels 1 depth across, so the whole vacuum latches to one sign, and under 1 at 3 and 6 depths, where each voxel is a latch of its own; but moving the walls lowers the energy at every depth, so without something that holds each voxel's room there is no balance at all" **Fails in its middle clause.** The gain is over 1 at every size that I tried: 1.15 to 1.09 (Kelvin's foam, 0.5 to 6 depths) and 1.25 to 1.11 (four-port net, 0.5 to 12) with a cut-off of 15 to 19 beats, 1.11 and 1.06 with 24. So no voxel is a latch by itself there. Moving the walls lowers the energy at every size, by 0.3 to 290 beats a voxel times the imbalance squared.
- Frozen (Q1646): "the area of the walls between unlike voxels is greatest at balance in all four sponges, so their tension pushes away from balance as well" **Holds.** Walls moved by a fifth of the spacing have 46, 46, 25 and 13 per cent less area. The bend is 1.1 to 1.6 times what a smooth wall of the same count of holes would have.
- Frozen (Q1647): "stiffness alone: holding the imbalance to the electron's 3e-17 to 9e-17 against a push of full size takes 320 to 332 dB at 3.5e-29 m and 370 to 382 dB at 1e-31 m; and as a loop with one beat of dead time, stiffness alone can not even halve the error without breaking into oscillation" **Holds.** 321 to 331 dB and 372 to 381 dB. With one beat of dead time the loop breaks out at a gain of 1, where half of the error is left.
- Frozen (Q1648): "an integrator does null a constant error; but in a medium without losses it does not only ring, the ringing grows, for every strength of it: loss has to exceed the integrator's strength over the stiffness. With dead time of one beat and a steady loss it could bring a full-size error down to 1e-16 in under 200 beats, 1e-34 s" **Holds.** 2,000 loops without losses: every one grows. The loss needed is the integrator's strength over the stiffness, to nine digits. With dead time the best case takes 37 beats for 16 powers of ten, 4e-36 s.
- Frozen (Q1649): "no lossless network without a supply, whatever its hidden parts, nulls a constant push: 1,000 networks drawn at random, none under a thousandth of the free answer times its own stiffness ratio; a part that slides for nothing nulls a constant offset exactly if the reading's energy is least at balance, and runs to the rail if it is greatest, as the filled waves' is" **Holds.** All 1,000 networks give way in the sense of the push, none by less than its stiffest part would. The slider ends at zero (1e-15) if the reading's energy is least at balance and at the rail if it is greatest.
- Frozen (Q1650): "the ringing's energy goes into pairs of electrons and positrons: a swing of 1 to 5 beats with a stiffness of 10 to 200 beats dies within 1 to 3,000 swings; under twice an electron's rate only light can take it" **Fails at its lower end.** 0.1 to 1,040 swings. Under one swing the formula itself no longer holds. The swing is then dead at once.
- Frozen (Q1651): "the 174 GeV is not the shift of the rails' average: rails that carry the weak label would make the W 1e10 times or more too heavy, since the W reads the mean square; rails that do not carry it can not tie a labelled half to one without a label. Added on top of the rails it is *Grant's* offset, and goes through with the same $f$" **Holds.** A rail of 1 beat with the label gives the W 2.6e12 GeV, 3.2e10 times the measured one. *The label part is standard.*
- Frozen (Q1652): "a loop that stops at 174 GeV and not at nought: by its own saturation its gain has to sit within 1e-20 of one; by a latch that trips as the bias comes on it has been written down (2015), with a slow ramp as the integrator and the expansion of space as the damper, but it reaches 1e8 GeV, and voxels 3.5e-29 m apart ask for 5.6e12" **Holds.** 9.5e-22 at 3.5e-29 m, 7.8e-27 at 1e-31 m. The published latch falls short by a factor of 56,000, and of 2e7.
- Frozen (Q1653): "if plus and minus are exactly alike, minus needs nothing that plus does not. With the 174 GeV as common offset a minus voxel lies higher by 1e3 to 1e6 GeV, a billionth or less of what holds it, and that difference moves the walls and adds to the weight by an amount of the same size as the offset's own" **Fails in one clause.** A minus voxel lies 1.4e3 to 2.4e4 GeV higher. But I had taken for granted that something holds it. In the filled waves' account nothing does (section 4). The second push is the same size as the first only if the stiffness is a few hundred beats. Close to the edge of stability it is many times larger.
- Frozen (Q1654): "the rival: with plus and minus exactly alike the energy is even in the imbalance to rounding in all four sponges, so nought is a resting point with no gain at all, and the loop has only to be stable. A small difference between them comes out magnified by the wrong-way paths and is never nulled" **Holds.** Even to 1e-12 of a beat on all four.
- Frozen (Q1655): "so of the sketch: the reading, the setpoint and the sign of the filled waves' path stand; the walls are not the P but a second wrong-way path; an integrator without losses grows; and nothing in this foam is an integrator" **Holds.**

**9 hold: Q1644; Q1646; Q1647; Q1648; Q1649; Q1651; Q1652; Q1654; Q1655. Seven fail, each in one clause or number.** Four of those seven fail by the three-port sponge alone.

## 8. Second ways

- The offset against walls moved by the lean of the wave: 0.94 to 1.04, but 0.74 on the three-port sponge.
- Finer grids (33 and 35 points a side): the share at 12 depths falls from 0.099 to 0.088 and from 0.079 to 0.071. So the 12-depth numbers for the other two are good to about 12 per cent.
- The gain with a cut-off of 24 beats instead of 19: 1.11 for 1.15 at 1 depth, 1.06 for 1.09 at 6. It creeps toward one as the cut-off goes up, but stays above it.
- Pairs: the standard rate against a sum over free waves, to 2 parts in 10,000.

## 9. Marks against it

- **The gain is only as good as its assumption,** that the electron's filled waves alone hold the rails up, with one kind of holding cost everywhere.
- **The cut-off is the grid's.** On real voxels it would be near three beats and not 15 to 24.
- **The stiffness is a word so far.** Nothing here says what makes a voxel keep its room.
- **All of it needs voxels with a sign of their own.** Nothing here speaks for voxels.

## 10. What comes next

- Whether the electron's two halves stay pure enough in a sponge at all: a fast electron has to run almost wholly on one half.
- *Grant's* question of 20:48Z, "would it be geared to do that? topological defined/locked into this behavior?", that is, what could make plus and minus exact mirrors and still leave a break of 3 to 9 parts in 1e17. After this step the break has to know plus from minus and be the same everywhere.

## 11. Sources

Scripts, stored outputs and pictures: `research/2026-12-23_spherical-voxel-working-scripts/loop/`. Published, looked up on 2026-12-25: a loop that stops at a level, <https://arxiv.org/abs/1504.07551>; the strong force's angle, <https://arxiv.org/abs/2601.19735>, and the slider, <https://arxiv.org/abs/1812.02669>; that nulling every constant disturbance takes an integrator, under stated conditions, <https://arxiv.org/abs/q-bio/0309003>.
