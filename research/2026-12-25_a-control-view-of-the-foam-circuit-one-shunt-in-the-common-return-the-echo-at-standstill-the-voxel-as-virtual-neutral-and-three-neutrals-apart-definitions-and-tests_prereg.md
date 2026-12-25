# A control view of the foam circuit: what does one shunt in the common return see, what is the echo at standstill, is a voxel a virtual neutral, and which three neutrals have to be kept apart? Definitions and tests

**Date:** 2026-12-25, 20:49Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Eight lines, Q1940 to Q1947. **None is worked by a script at this commit;** section 5 says which I have by hand. Paper only: fixed foams, one wave number at a time, small matrices, sums. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* what in the foam circuit could count as a sensor, a neutral and a loop. *Where:* one voxel, one wall, one seam; each line says so. *How fast:* from standstill to light's end. *How strong:* small signal, but for one whole charge on one voxel. *Depends on our net:* no; every number names its foam.
**Inputs.** Light's speed, 377 ohms, Planck's constant, the electron's charge and weight. The spacing $7.0\times10^{-32}$ m, borrowed as in the test note of 20:26Z.
**Put in by hand:** as there. Also three phases on a voxel (from the quark step, section 9GP) and an electron as two halves with a tie (section 9YA).

## 1. What is asked, and by whom

*Grant*, project chat, typed 2026-12-25. 20:30Z: "feedback, let's map our PID/stability and controls diagram". 20:31Z: "review how the lowside shunt on the common return from three phases is used for FoC sensorless motor drivers". 20:32Z: "and how that's used by the SDE/park/smith transformations". 20:32Z: "do we have a virtual neutral here?"

**The steps are the coordinator's, not Grant's:** to add a control view to version 2 of the circuit, with unknown blocks marked, and to check two sets of claims it had made from its head. *First:* a shunt in the common return reads nothing in the states 000 and 111, so it senses color and not charge; at standstill a drive injects a fast signal and reads saliency from the echo that turns backwards, in proportion to $L_d-L_q$, and that would be the two halves and their tie, with the vacuum's noise as the injected signal; the echo repeats every half turn. *Second:* a voxel is a virtual neutral that sits at the area-weighted average of its neighbors; it tells all off from all on; it can not see a shift that the whole vacuum shares; uneven walls offset it. It asked where the picture breaks, and for three neutrals drawn apart. It read "SDE" as Clarke and "Smith" as the Smith predictor and has asked *Grant* to say if that is wrong.

**Not here:** the loop that could hold plus and minus in balance. The foam-wall step works on it (test note `9e4d450`, Q1640 to Q1655).

## 2. What drives do, from the sources

- **One shunt.** The bus shunt carries one phase's current in six of the eight switch states and nought in the other two, all low sides on and all high sides on. Two samples in one period and the rule that the three currents add up to nought give all three. When two phases switch almost together the window is too short, and the pattern has to be shifted (Microchip AN1299).
- **Then** Clarke turns three currents into two, Park turns those with the rotor's angle, two PI controllers act on currents that stand still, and the way back ends in the switch pattern.
- **Standstill.** Without speed there is no voltage from the magnet to read. A fast voltage is injected. The answer has a part in proportion to $L_0=\tfrac12(L_d+L_q)$ and one in proportion to $L_1=\tfrac12(L_d-L_q)$ that goes with twice the rotor's angle. So the angle is found but for half a turn, and saturation of the iron tells which half (arXiv 1902.02430).
- **Smith predictor.** Digital loops answer late, by about one and a half periods. A model of the motor inside the controller takes that delay out of the loop, as far as the model is right (Kollmorgen).
- **Virtual neutral.** Three equal resistors from the phases to one point stand in for a star point that can not be reached.

## 3. Words

- **All off, all on:** the states 000 and 111 of three phases. In the quark step's reading a voxel with all three on is an electron, with none a neutrino, with one or two on a quark.
- **Zero part:** the mean of three phases, Clarke's third number. **Alpha and beta:** the other two.
- **Neutral voxel:** a voxel whose walls' charges add up to nought.
- **Echo:** what comes back in the electron's one half when the other is sent in.
- **Lag:** a coil that answers a voltage a time $\tau$ late.
- **Return:** the current that closes the circuit when a charge moves. In a foam it is the change of the charges on the walls.

## 4. The lines, fixed before any script

- Q1940: "in a drive with a floating star point the shunt's current is nought in 000 and 111 and one phase's in the other six states. With a wire from the star point it is the whole neutral current in 111. Alpha and beta vanish in 000 and 111 only, and the zero part is 0, 1/3, 2/3 and 1. So the shunt and the neutral are blind where the other one sees, and together they tell all eight states apart. A voxel's charge has a return, light's field. So 'blind to all on' is true for color's currents and not for the charge's"
- Q1941: "a stretch of N voxels sends back N times 1.8e-19 of an electron's one half in the other, the same to 1 per cent from just above the electron's own beat to 10,000 times it as long as the stretch is under a hundredth of a wave; and if the two halves are turned against each other by an angle each, the echo turns by twice that and is back after half a turn. That is the saliency echo of a drive in form, L1 over L0 at twice the angle"
- Q1942: "a neutral voxel at rest sits at the average of its neighbors weighted by area over distance; in every wave of the net that moves, the charges on each voxel's walls add up to nought to 1e-12; one whole charge lifts its voxel by 5.5e22 V if the neighbors are held and 7.3e22 V if they follow; and a shift shared by a block of voxels shows only on the block's outer walls"
- Q1943: "in an even field uneven walls do not offset a neutral voxel at all, on any foam, to 1e-12 of field times spacing, because its walls' areas close. With walls that are all equally thick they do, by 2 to 10 per cent of the spacing on foams without order. If neighbors are plus or minus at random, their average is off nought by 0.2 to 0.5 of the level"
- Q1944: "when a charge crosses a wall of a foam its return comes back through all walls near by. On Kelvin's foam exactly one seventh of it comes straight back through the same wall, on average; 0.18 to 0.22 for a large wall and 0.05 to 0.09 for a small one"
- Q1945: "light's loop is two integrators in a ring. Its phase margin is nought, its poles sit on the axis, and no change of its capacitors and coils to other positive values moves them off"
- Q1946: "if the coils answered late by a time tau, light would grow at the rate of half tau times the square of its beat. Light of 3.7 PeV that has come from Cygnus X-3 leaves at most 1e-73 s, under 1e-33 of the time across a voxel. So nothing in light's loop senses first and answers later, unless it predicts its own delay to that share, as a Smith predictor does"
- Q1947: "what takes energy out of a swing is, for one wall, light that leaves; for a swing that all voxels share only the expansion is left, three times the Hubble rate: 6 to 7 parts in 1e18 of its energy a second, an e-fold in 4 to 5 billion years"

## 5. What I have by hand, and where it could fail

- **By hand:** Q1940 (a table), Q1941 (a formula for a short stretch), Q1942 but for the check on all waves, the first half of Q1943 (the areas of a closed cell times their normals add up to nought), the one seventh of Q1944 (Foster's rule for networks: seven walls and one voxel a cell), Q1945 (all stores are sums of squares), Q1946, Q1947 (arithmetic).
- **Could fail:** the sizes in Q1943 and Q1944.
- **What none of these shows:** that a voxel has three phases, or that an electron's halves sit on a wall. They ask whether the drive's picture is right in form where it is used.

## 6. Energy ledger, as far as it can be written now

*In:* for a shunt, $I^2R$, taken out of the motor's supply and lost. A seam's coil takes $\Phi^2/2L$ and gives it back. *Stored:* in walls and seams as in section 9YB. *Out:* the same. *Who pays:* a reading that is kept somewhere has to be paid for; nothing in version 2 keeps one. A controller with gain needs a supply; version 2 has none.

## 7. Sources

Microchip AN1299, single-shunt reconstruction: <https://www.microchip.com/content/dam/mchp/documents/MCU16/ApplicationNotes/ApplicationNotes/01299A.pdf>. Injection at standstill: <https://arxiv.org/abs/1902.02430>. Smith predictor: <https://www.kollmorgen.com/content/tuning-delay-time-compensation-smith-predictor>. Virtual neutral: <https://docs.espressif.com/projects/esp-iot-solution/en/latest/motor/bldc/bldc_snls_comparer.html>. Distance of Cygnus X-3, 9.67 +0.53/−0.48 kpc: <https://arxiv.org/abs/2309.15027>. Its light at 3.735 ± 0.411 PeV: <https://arxiv.org/abs/2512.16638>.

**Nothing here is a ruling.**
