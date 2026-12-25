# A control view of the foam circuit: a voxel is a lossless virtual neutral that tells all on from all off, the electron's tie echoes like a motor's saliency at standstill, and light's loop has no damping and no lag. What would set the parts is still three empty blocks

**Date:** 2026-12-25, 22:00Z by the clock (worked 20:49Z to 21:05Z) · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited. Paper only: fixed foams, one wave number at a time, small matrices, sums. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-25_a-control-view-of-the-foam-circuit-one-shunt-in-the-common-return-the-echo-at-standstill-the-voxel-as-virtual-neutral-and-three-neutrals-apart-definitions-and-tests_prereg.md`
Prereg-commit: `0d59e1f` (eight lines, Q1940 to Q1947, before any script).

**Tags.** *Kind:* what in the foam circuit could count as a sensor, a neutral and a loop. *Where:* one voxel, one wall, one seam; each line says so. *How fast:* from standstill to light's end. *How strong:* small signal, but for one whole charge on one voxel. *Depends on our net:* no; every number names its foam.
**Inputs.** Light's speed, 377 ohms, **Planck's constant,** the electron's charge and weight. The spacing $7.0\times10^{-32}$ m, borrowed as in version 2.
**Put in by hand:** all that version 2 puts in; three phases on a voxel (quark step, section 9GP); an electron as two halves with a tie (section 9YA).
**Working assumption** (*Grant*, 2026-12-25: no voxel has a state of its own). A voxel that is all on or all off goes against it. It is taken as a sharp large-signal state, on purpose.
**Labels.** As in version 2's result note.

*Grant*, 2026-12-25. 20:30Z: "feedback, let's map our PID/stability and controls diagram". 20:31Z: "review how the lowside shunt on the common return from three phases is used for FoC sensorless motor drivers". 20:32Z: "and how that's used by the SDE/park/smith transformations". 20:32Z: "do we have a virtual neutral here?" **The steps are the coordinator's, not Grant's.** "SDE" was read as Clarke; "Smith" both ways, the predictor and the chart. Grant has not said which.

## 1. In short

- **Do we have a virtual neutral? Yes, every voxel is one,** and without loss. It sits at the average of its neighbors, weighted by wall area over distance. It tells all on from all off. It can not see a shift that a whole block shares: only the block's outer walls do.
- **One shunt in the common return** reads nought in 000 and 111 and one phase's current in the other six states. The zero part, Clarke's third number, tells 000 from 111, and nothing else does. So color's currents are blind to "all on", and the charge is not: a charge has its own return, light's field.
- **The echo at standstill is there in form.** The tie between the electron's halves sends a wave back like the difference of $L_d$ and $L_q$, at twice the angle, and is home after half a turn. Per voxel it is 1.8e-19.
- **Light's loop** is two integrators in a ring. It has no damping and a phase margin of nought, and no choice of parts changes that. It has no lag either: at most 6e-74 s, a 3e-34th of the time across a voxel.
- **The outer loops are what is missing.** What sets 174 GeV, what holds plus against minus, and what holds the gap: each has a value put in by hand and a controller that nobody has.
- **Of eight fixed lines six hold in full. Two slip in one clause each:** Q1940 and Q1943.
- **It is no support for voxels.** It says where a drive's picture is right in form.

![The control diagram: light's loop and the electron's as inner loops, three outer loops with empty blocks, and three neutrals](2026-12-23_spherical-voxel-working-scripts/version2/control-view.png)

## 2. Drive and foam, side by side

| In a drive | In the foam | Same in form? |
|---|---|---|
| Clarke: three currents to alpha, beta and zero | three phases on a voxel: color's two waves, and light's | yes (section 9GP) |
| Park: turn with the rotor's angle | turn with the electron's own beat, 1.24e20 Hz | yes |
| $L_d-L_q$, seen at standstill from an echo | the tie between the electron's halves | yes, an echo at twice the angle |
| Low-side shunt | nothing: a reading that is kept has to be paid for, and version 2 keeps none | no |
| Virtual neutral from three resistors | a voxel between its walls | yes, without loss |
| Two PI controllers | none known | no |
| Smith predictor against a digital lag | no lag to predict | not needed |
| Smith chart | the electron's line sits on the rim at rest and moves to the middle with speed | yes |

## 3. Energy in, energy stored, energy out

| Case | In | Stored | Out | What pays |
|---|---|---|---|---|
| A shunt in a drive | $I^2R$ | nothing | heat | the motor's supply |
| Light's loop | what is sent in | walls and seams, half each | the same | no gap |
| The electron's echo | the half that is sent in | the tie, for a moment | the other half, all of it | no gap |
| One charge that lifts its voxel | 5.9 kJ | field in the walls | the same, when it leaves | whoever puts it there |
| Swings under the expansion | nothing | nothing | 6.6 to 7.1 parts in 1e18 a second | not lost: shared over more voxels |
| A controller with gain | it would need a supply | | | **version 2 has none** |

## 4. The fixed lines and what became of them

- Frozen (Q1940): "in a drive with a floating star point the shunt's current is nought in 000 and 111 and one phase's in the other six states. With a wire from the star point it is the whole neutral current in 111. Alpha and beta vanish in 000 and 111 only, and the zero part is 0, 1/3, 2/3 and 1. So the shunt and the neutral are blind where the other one sees, and together they tell all eight states apart. A voxel's charge has a return, light's field. So 'blind to all on' is true for color's currents and not for the charge's" **Holds but for one clause.** The shunt is met to 1e-15. Alpha and beta are two thirds long in six states and nought in two. They tell seven states apart, the zero part four, both together all eight. **The slip:** "with a wire from the star point it is the whole neutral current in 111" is right for a shunt in the plus rail. The low-side shunt that Grant named sees that current in 000, and stays dark in 111.
- Frozen (Q1941): "a stretch of N voxels sends back N times 1.8e-19 of an electron's one half in the other, the same to 1 per cent from just above the electron's own beat to 10,000 times it as long as the stretch is under a hundredth of a wave; and if the two halves are turned against each other by an angle each, the echo turns by twice that and is back after half a turn. That is the saliency echo of a drive in form, L1 over L0 at twice the angle" **Holds.** The echo over N ties is 0.9995 at 1.01 times the electron's beat and 0.9998 at 10,000 times, with a stretch of half a hundredth of a wave. The phase turns by twice the angle and is home after half a turn. For a drive the backward part over the forward part is $|L_d-L_q|/(L_d+L_q)$ at twice the rotor's angle, to 1e-16.
- Frozen (Q1942): "a neutral voxel at rest sits at the average of its neighbors weighted by area over distance; in every wave of the net that moves, the charges on each voxel's walls add up to nought to 1e-12; one whole charge lifts its voxel by 5.5e22 V if the neighbors are held and 7.3e22 V if they follow; and a shift shared by a block of voxels shows only on the block's outer walls" **Holds.** The average is met to 2e-15. The sums in all waves of five foams are 7e-16 to 1.1e-14 by singular vectors. *(A plain eigen-solver gives up to 3.2e-12; that is its rounding, checked.)* 5.47e22 V and 7.35e22 V. In a box of 54 voxels a block of ten is lifted: 102 walls see it, the 19 inside do not. On Kelvin's foam a large wall counts three times a small one, though its area is only 2.6 times as large.
- Frozen (Q1943): "in an even field uneven walls do not offset a neutral voxel at all, on any foam, to 1e-12 of field times spacing, because its walls' areas close. With walls that are all equally thick they do, by 2 to 10 per cent of the spacing on foams without order. If neighbors are plus or minus at random, their average is off nought by 0.2 to 0.5 of the level" **Holds but for one number.** With area over distance the offset is 9e-16 at most. With walls all equally thick one voxel alone is off by 8.9 to 9.7 per cent, all of them together by 9.2 to **10.5,** single ones by up to 28. Foams in good order: none, by symmetry. Random signs: 0.29 on Kelvin's foam, 0.41 on Weaire and Phelan's, 0.43 to 0.45 without order.
- Frozen (Q1944): "when a charge crosses a wall of a foam its return comes back through all walls near by. On Kelvin's foam exactly one seventh of it comes straight back through the same wall, on average; 0.18 to 0.22 for a large wall and 0.05 to 0.09 for a small one" **Holds.** On endless Kelvin's foam 0.1974 and 0.0701, average one seventh (*known*: Foster's rule). Without order the average is 0.122 to 0.127, and single walls run from next to nothing to 0.80.
- Frozen (Q1945): "light's loop is two integrators in a ring. Its phase margin is nought, its poles sit on the axis, and no change of its capacitors and coils to other positive values moves them off" **Holds** (*identity*). Poles off the axis by 5e-16 with parts drawn at random.
- Frozen (Q1946): "if the coils answered late by a time tau, light would grow at the rate of half tau times the square of its beat. Light of 3.7 PeV that has come from Cygnus X-3 leaves at most 1e-73 s, under 1e-33 of the time across a voxel. So nothing in light's loop senses first and answers later, unless it predicts its own delay to that share, as a Smith predictor does" **Holds.** 6.2e-74 s if the wave may grow by a factor $e$ on the way, 2.7e-34 of the time across a voxel.
- Frozen (Q1947): "what takes energy out of a swing is, for one wall, light that leaves; for a swing that all voxels share only the expansion is left, three times the Hubble rate: 6 to 7 parts in 1e18 of its energy a second, an e-fold in 4 to 5 billion years" **Holds,** 6.55 to 7.10 parts in 1e18, 4.5 to 4.8 billion years. *Two remarks.* The energy is not lost, it is shared by more voxels. And this is the net of parts that never bend: the ripple of the 174 GeV level dies by itself in some 4,900 swings, into pairs of particles.

## 5. The coordinator's claims, checked

- **Right:** a voxel is a virtual neutral; it tells all off from all on; it can not see a shift that all share.
- **Wrong:** uneven walls do not offset it in an even field, as long as their capacitors go as area over distance.
- **Right in form:** the echo at twice the angle. **Wrong in one point:** a low-side shunt sees the neutral's current with all low sides on and not with all high sides on.

## 6. Three neutrals that are not one (*added after*)

1. **The voxel.** A sum of currents, a virtual neutral, no loss.
2. **A proton's star point.** Three colors add up to nought and no wire leads out (sections 9GN, 9GP). A voxel adds currents. A seam adds the voltages of its three walls round a ring, like an open corner of a delta.
3. **The way back of a moving charge.** The field that closes the current when a charge hops. This is the return that sees "all on".

## 7. Found on the way, without a fixed line (*added after*)

- **The Smith chart.** Seen from a line without weight, the electron's line has the reflection $\sqrt{(1-\beta)/(1+\beta)}$: 1 at rest and at every beat under its own, 0.58 at half of light's speed, 0.23 at nine tenths. It starts on the rim and ends in the middle, where a line without weight is matched.
- **d and q** of an electron, its halves in step and out of step, lie 1.022 MeV apart: twice its weight.
- **An ordered checkerboard on Kelvin's foam** puts the average of a plus voxel's neighbors at $-0.6$ of the level.
- **At the lag of Q1946** the net's own shortest waves would grow by a factor $e$ in 1.3e-7 s. So the true bound is much sharper than the one from the sky.
- **Light's loop as a tuned circuit:** its Q is at least 2.8e42.

## 8. What went wrong on the way

- I had the shunt in the wrong rail for its clause on 111.
- The 10 per cent of Q1943 was a round number from an earlier step with other boxes.

## 9. What it does not show

That a voxel has three phases, that an electron's halves sit on a wall, or that anything reads a voxel. The three outer loops of the drawing are gaps. The balance of plus and minus was worked by the foam-wall step: its filled waves push the wrong way with a gain of 1.06 to 1.25, and an exact swap of plus and minus needs no loop (commit `174ffdb`). The gap has a result note of its own (Q1948 to Q1959).

## 10. Sources and scripts

Single-shunt reconstruction: Microchip AN1299, <https://www.microchip.com/content/dam/mchp/documents/MCU16/ApplicationNotes/ApplicationNotes/01299A.pdf>. Injection at standstill: <https://arxiv.org/abs/1902.02430>. Smith predictor: <https://www.kollmorgen.com/content/tuning-delay-time-compensation-smith-predictor>. Virtual neutral: <https://docs.espressif.com/projects/esp-iot-solution/en/latest/motor/bldc/bldc_snls_comparer.html>. Distance of Cygnus X-3: <https://arxiv.org/abs/2309.15027>, its light: <https://arxiv.org/abs/2512.16638>. Width of the 125 GeV ripple: 4.1 MeV by theory, 3.0 +2.0/−1.5 measured, <https://arxiv.org/abs/2409.13663>.

Scripts, in `research/2026-12-23_spherical-voxel-working-scripts/version2/`: `v2_control.py` (all numbers), `v2_control_draw.py` (the drawings). Stored numbers in `out/control.json`.

**Nothing here is a ruling.**
