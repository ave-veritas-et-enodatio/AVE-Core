# Blind notes (written before opening must_move.py, wheels.py, the page or the sheets)

## (1) Strain-only parts never ring
Theorem. Capacitors C>0, resistors R>0, ideal transformers: transformers only say v = N x. Then (s N'CN + N'GN) x = 0, both matrices symmetric and not negative, so every s is real and <= 0. 300 random nets of mine: largest Im s = 0. Known (RC/RCT synthesis, Cauer, Brune), not from this net.
It is complete for lumped, linear, passive, undriven, memoryless links: every such link is resistors + transformers + gyrators (symmetric part, skew part). So "coils or gyrators" is exhaustive there.
"Carry no light" follows: without R nothing evolves at all (s = 0), with R uniform chain k = sqrt(w r c)(1-i)/sqrt2: over one wavelength voltage falls to 1/535, power by 54.6 dB, at every frequency.
A wave that keeps its energy needs a skew link between two amounts: two stores that trade, or two capacitors and a gyrator, or a first-order law (same thing: partners x and y).

Counter-cases:
- memristor, passive, at rest: is a resistor for small signal. No. Biased (neuron membrane, NbO2): looks like a coil, rings; ions flow, battery feeds. Outside "undriven".
- hysteresis: loss only. Neon lamp + R + small C on a big charged C: only strain holders and a lamp, blinks. Large signal; the big C is a supply. Outside "small signal". Pulses, not light (they kill each other).
- delay line, retarded strain: C with a delayed resistor rings if delay > RC/e, but whatever is under way in the link is energy held in a second store. Hides the flow. Any real loop of capacitors and wires has inductance.
- ferromagnet: energy all exchange strain, law first order: w = D k^2, ONE swing. Gyrator; electron spin. Antiferromagnet: w = ck, TWO swings, ONE pace, energy all strain. Nothing travels, spins tip. True counter-case to "needs coils", covered by "gyrators".
- vortices, gyro lattice, electrons in a magnet's field: gyrators; circulation, spin, magnet.
- pumped capacitors: three C's pumped 120 degrees apart in a ring of R: exponents -6.88 +- 0.75i: turns, no coil, no gyrator. N-path filter: R, C and a rotary switch, rings at the clock. The clock moves and feeds.
- constraints: ideal constraints that keep power = transformers or gyrators. Nothing new.
- strain in hidden 4th direction: direction is irrelevant, what counts is mass or no mass.
- quantum hopping: two islands and a thin gap (Josephson): charge swings, no coil drawn. Quantum ice: strain states + ring hopping give a photon: two swings, one pace, w = ck (known, Hermele-Fisher-Balents 2004). Nothing moves classically. But the hopping term is a second store (acts as coil, L = hbar/(2e Ic)); its partner amount is a current, flips sign on a film run backward.
- only looks as if: RC all-pass cells with centre-tapped transformers, each cell 100 times the impedance: 100 cells delay a voltage tone 3.2 periods and keep 92 percent of the VOLTAGE. Power falls 20 dB per cell. Taper always worsens the power: >= 54.6 dB per wavelength.
- time as a 4th direction: a chain of +C in series and -C to ground AT REST has cos(kn) as its rest pattern. All strain, nothing moves, read along one axis it is a wave. Needs one sign reversed (saddle, both ends given). Counter-case to "something has to move" as such. With all signs plus: patterns die off, no wave.
- C=diag(1,-1), G=[[0,1],[1,0]]: s = +-i without gyrator, but negative R = supply.

"Something spins or a supply feeds it": the law (Onsager, Casimir) says: a passive skew link between two amounts that are BOTH unchanged on a film run backward needs a background that does change (magnet, field, rotation, circulation, persistent current). A Hall plate in a permanent magnet's field: no supply, nothing seen to turn; "spins" is the electron's spin, a word. And if one of the two amounts itself flips sign (coil's flux called "strain"), the gyrator needs nothing at all behind it: C + gyrator + C is only a renamed coil. So half law, half label.

## (2) Wheels
Conjugates: angle = e*flux linkage/hbar, spin = charge/e. g = e^2 Z/hbar = 4 pi alpha Z/Z0. Z=471: g = 0.1146.
Cubic net, wall charges and seam loops, transverse 2/3: spin^2 = <w>/(3g), angle^2 = g<1/w>/3, <w> = 2.3876, <1/w> = 0.4553.
spin 2.63 units, angle 7.56 deg, product 0.3476 (floor 1/3, not 1/2, because only 2 of 3 parts swing). At 377 ohm: 2.95 and 6.76.
A lone LC at 471: 2.09 and 13.7.
Small one: the angle. Big one: the count. Wholeness survives as exp(-2 pi^2 s^2) = 3e-60. So blurred, yes.
Hidden: 7.6 is only the part seen through loops (seams). The rest of one wall's angle, turning all wheels round a voxel together, is not fixed by anything; its partner is the voxel's charge, which is sharp. So one wall alone has no readable angle. Loop round a seam: 17.3 deg, that can be read.
If the angle stands for charge: spin counts flux in h/e, tremble 0.048, angle 2.6 whole turns (950 deg). Then the count is sharp and the angle is blurred: opposite sentence.
Once in 1.3 Gyr: 1.5e-16 rad/s. Rms rate of one wall 0.30 w0 = 2.3e20 rad/s for a 386 fm voxel. Ratio 6.5e-37. Mean spin 1.7e-36 of a unit. It is a mean, can be drawn as a line. The noise is bounded (7.6 deg), not a walk, so the mean angle passes the tremble after 27 million years. Before that nobody reads it at one wall.
Ground state noise is not a visible jitter: it is a spread between repeated readings.
"so ... can drift slowly": the drift doesn't need the blur per se: it needs coil energy much larger than step energy; same small g.

Added after opening the programs (not blind): Hall plate with wired contacts loses too much (rings at best with e^-2pi per beat), so the example in answer.md is a weightless voice coil: C on a coil in a magnet's field (Bl), pushing a spring k. V = Bl x', C V' = -k x/Bl, so w = sqrt(k/C)/Bl; k = 1000 N/m, Bl = 5 T m, C = 100 uF give 632 rad/s = 101 Hz. Both stores strain, energy kept, no supply, the coil's motion holds no energy.
