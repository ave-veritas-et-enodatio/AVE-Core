# Blind part, reader A (written before opening the page or its programs). Sums: blind_check.py
Rule: k^2 = -Z'Y', so any pair with Z'Y' = m^2 - w^2 does it (L' = C' = 1).
Ways found:
1. Coil to ground: Z' = jw, Y' = jw + m^2/(jw). One wire, real coils and capacitors, uniform.
2. Capacitor in series in the coil arm: dual of 1.
3. Constant reactances of opposite sign: Z' = j(w+m), Y' = j(w-m) (or swapped, or any f(w), 1/f(w) split). Not a one-wire real part (X(-w) = -X(w) fails), so two phases and gyrators, or a narrow band around one tone.
4. Taper: L' = exp(2mz), C' = exp(-2mz). One wire, only coils and capacitors. In leveled amplitudes u = V/sqrt(Zo), i = I sqrt(Zo): u' = m u - jw i, i' = -m i - jw u. That is again the Dirac equation in one direction, with real numbers.
5. Same as 4 but uniform: identical cells coil, capacitor, ideal transformer of ratio exp(m a). One wire, passive, reciprocal. Cell sum gives k^2 to w^2 - m^2 as a goes to 0 (a = 0.01: 0.578 against 0.5625).
6. Alternating cells (two impedances, SSH, Bragg grating, distributed feedback): gap 2m around a carrier, only the slow part obeys the rule.
7. Two weightless wires running opposite ways with coupling m per meter. All of 3 to 7 are this one: forward wave returned at m per meter.
8. Waveguide width (cutoff), plasma or superconductor to ground (kinetic coil): these are 1. Junction to ground: 1 with a coil that depends on amplitude.
Mixed 3 and 4: Z' = j(w + m cos a), Y' = j(w - m cos a) plus transformer m sin a gives the same k for each a. The rule can't tell which part it is.
Equal parts j(w+p), j(w+p) in both arms only shift w (no gap). Opposite parts make the gap.
Build of 3: per meter L' = 1, C' = 1 in each phase; series gyrator m between phases, V1 += -m I2, V2 += +m I1; shunt gyrator of opposite sense, I1 = +m V2, I2 = -m V1. Gyrators store nothing, sum of powers zero.
At rest, w = +m: series arm j2m so I = 0; shunt arm 0 so V free; Zo = sqrt((w+m)/(w-m)) = infinite. All energy in capacitors, steady; it goes from phase 1's capacitor to phase 2's and back through the shunt gyrator. No swing with the coils. w = -m: V = 0, all in coils, Zo = 0, turns the other way.
Charge on capacitors: q1 = Q cos mt, q2 = Q sin mt. Sum not steady (Q(cos+sin)); balanced three phase sum is 0 at all times; only q1^2+q2^2 is steady. Gyrators to ground carry charge away, so charge isn't kept on the line.
Moving at v: capacitors (1 + sqrt(1-v^2))/2, coils (1 - sqrt(1-v^2))/2 for w>0. v = 0.6: 0.9 and 0.1. Half and half only at light's pace. For the coil-to-ground line: shunt capacitor 1/2 always, series coil v^2/2, ground coil (1-v^2)/2. So "half and half" is true of 1, 2, 4, 5, not of 3.
Stored circuit energy (|V|^2+|I|^2)/2 plays the part of the density psi*psi, not of w psi*psi. The amount is free; m sets the beat, not the joules.
Tank: Z = 4108 ohm, V = 511 kV gives peak current V/Z = 124.4 A; 19.8 A = e m/(2 pi) = charge once per beat, not a peak or rms current. C V = e by construction, C V^2/2 = mc^2/2. The tank swings coil to capacitor. It is line 1 at rest (or 4/5 at rest), not line 3 at rest. Seen from one phase only, 3 looks like a tank whose coil is the other phase's capacitor seen through the gyrator.
Gyrator: finished two-phase line has S not symmetric (worst entry difference 1.33 at w = 1.3), but flipping the leads of phase 2 repairs it exactly (2e-16): S = s S^T s. All magnitudes equal both ways, no isolator, same time-reversal after the same flip. So direction of turning is marked, direction of travel isn't.
Piece 1/m long between 1 ohm lines: 3, 4, 5: at beat m returns (mL)^2/(1+(mL)^2) = 0.50; at beat 0 tanh^2(1) = 0.580. Coil to ground or series capacitor: 0.20 at m, 1.00 at 0. So the sent-back share depends on which part.
Three directions: (w-m)V = s.k I, (w+m) I = s.k V with the 3 Pauli matrices; 4 anticommuting matrices, 4 complex = 8 real amplitudes (2 V phases pairs, 2 I). Arms survive, the wiring between arms becomes a matrix. Real form with 4 real amplitudes exists (Majorana) if no charge is wanted (from memory).
Truer statement: weight is the line's cutoff, the lowest beat it carries; or the share returned per meter. All forms agree on those; the part is a choice.
