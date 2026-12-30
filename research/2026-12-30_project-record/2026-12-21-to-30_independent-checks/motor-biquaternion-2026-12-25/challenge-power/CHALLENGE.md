# Challenge to the check of "speed as a power factor, weight as reactive power"

Own code in mine/ (m1 meter, m2 push, m3 machine, m4 line and cubes, m5 voxel and port, m6 one axis), each with its .out.
Copies of ur_power, ur_machine, ur_line, ur_rows, ur_equation rerun in rerun/unrolled: all five output files identical byte for byte.
No engine, no net stepped in time.

## The main finding: there IS a real line that reads as the texts say
The check says the weight as vars is false for a real line. That holds for a uniform line only.
Take a line whose impedance climbs as Z0 exp(2ax) with the wave speed c the same all along (exponential taper; the exponential horn in sound).
V' = -L I_t, I' = -C V_t. With v = V/sqrt Z, i = I sqrt Z, f = (v+i)/2, B = (v-i)/2 this is
  f_t + c f_x = -w0 B,  B_t - c B_x = w0 f,  w0 = a c,
to 1e-14 in 1000 random cases. That is ur_power.py's own equation of "one axis", so one axis of the electron IS such a line.
Ordinary volts and amps on it, one wave running up, at 31 places: power factor 0.600000 and |Q|/|VI| 0.800000 at each place when v/c = 0.6; P/(W c) = 0.600000.
So |VI| : P : Q = frequency : ck : cut-off = E : pc : mc^2. Below cut-off P is nought. A ladder of 100 LC sections reads 0.6000 to 0.6004.
Published form: horn text by Kolbrek (grc.com PDF, eq. 9; text extraction lost the root sign): resistance from 1 - m^2/4k^2, reactance m/2k, cut-off at m = 2k. Same thing.
The halfway meter V=(f+jb)/r2, ZI=(f-jb)/r2 is therefore not an arbitrary name: it is the plain meter of that line. The d/q meter belongs to another circuit (section 3 of the result), and there PF = 1.
For the electron itself nobody can put a probe on either, so there it stays a naming.

Second correction to the answer: "vars measure magnetic less electric store, the weight does not". On the result's own volts and amps of section 3
E(V^2 - Z^2I^2) = mc^2 at 0, 0.6 and 0.9 c. So the weight is volt store less amp store there. That it does not add load by load is right.

## Fault by fault
- P1 partly. L_sum does have a partner: the level common to both halves (a voltage), section 4 of the result. Levels 0.9/1.7 against -1/+1 differ by a common shift of 1.3 and a scale. Resistance, the rotor's own mechanics and the capacitors do stay over. Framing 52 and Q2207 say part of it.
- P2 partly. Right for a uniform line, wrong for an exponentially tapered one. The missing meter in framing 66 and 9ZA is real.
- P3 partly, low. The note says "S is what is stored". (|V|^2+|I|^2)/2 = 1.000000 at every place of a uniform standing wave, so stored energy and P add everywhere. Only volt-amps depend on the place.
- P4 partly. The rule is spelled out ("out times n, in over n") and framing 60 says a transformer only passes energy on while a faster electron holds more. But no text says that net power is not kept. Real transformer 1.414 on the 0.6c wave: f 0.894 -> 1.107, b 0.447 -> 0.791, net 0.6 -> 0.6; on a full standing wave net stays 0.
- P5 partly, low. The text itself gives the common factor. Ratio of the two rates (1-b)/(1+b) is the same in slip and boost at any speed (0.015228 at b = 0.97). The cB half: a miss of 0.8 b holds for E as large as cB; in a motor E is b cB and the miss is 0.86 b^2. So "goes with the square" is right for a motor. Pole pitch point stands.
- P6 partly. Numbers right (0.6406 at 0.75, 0.1986 at 2). Each row is right; the text never says that both sit in one machine and never warns.
- P7 partly. 0.8509, inertia 1.1752. Cubes: 0.98719/0.96156 and 0.91291/0.73874; the drop is exactly three times, speed = (2 + offset)/3 to five digits. All texts say "on a line". Missing: inertia and three directions.
- P8 upheld. 0.0198, 0.0642, 0.1370 from rest against 0.0019, 0.0432, 0.2079. Living 9ZA gives no chance, only "makes a pair".
- P9 partly. Title and table stand (two steady counter-running fields). Pendulum and energy sentences are wrong for an electron at rest, and contradict the sentence before ("If one were weaker, the electron would be moving").
- P10 partly. Floor (kd/6)^2/sin^2 confirmed. But "the half-distance speed does not follow it" is WRONG: lack in half-distance speed 0.05556, 0.07407, 0.11111, 0.22220, 0.58156 kd^2 at 90, 60, 45, 30, 18 degrees = twice the floor each time. The checker's own w_floor.out shows it (0.999989 at 45 against 0.999994 at 90, kd = 0.01). "The same rule once more" stands for every angle.
- P11 partly, low. Swing 0.5 at all speeds, lowest -0.5, -0.2, 0. The result prints the formula and says no axis can be picked out.
- P12 upheld, low. 50.0 and 100.0 cycles; 2 Im f*b = 0.30 + 0.30 for a port across with spin square to both.

## Second reader
- MP-C1 true, and said in the result; framing 60 quotes 17 of 18 without it. Of the seventeen that hold only four could have failed; the fifth is the one that failed.
- MP-C2 partly: said in result section 11 and corrected there; missing in framing 66 and 9ZA.
- MP-C3 partly: see the main finding.
- MP-C4 true, no fault. (F-B)/(F+B) is the lowest power factor along a uniform line, not the one at each place.
- MP-C5 partly: with sideways momentum p the exponent is multiplied by 1+(p/mc)^2 and the chance per wave is then exact (0.001868 against 0.001867), not a leading term.
- MP-C6 refuted: push at 0, 30, 60, 90 degrees to the travel gives 0.00321, 0.00320, 0.00319, 0.00319, rule 0.0032. What it needs is a port along the push, with the sideways tie counted in.
- MP-C7 partly: identity confirmed; no text carries the line's rule over.
- MP-C8 true, no fault.

## New
- NEW-1. Section 3 gives the two lines of a port without a condition. They are closed only if the wave runs along that port (ur_equation.py: "slopes only along the port's axis n"). Else the sideways slope ties the forward half of one motor to the backward half of the other. At 0.6c, port at 70.5 degrees: 0.707 of the tie; the two lines alone miss by 0.57 of E psi. So at one port something IS left over on the biquaternion's side.
- NEW-2. Test note: "AT REST all its strength goes from the forward half to the backward half". Result 11, framing 66 and 9ZA dropped "at rest". Handed over per quarter beat: 1 at rest, 0.64 at 0.6c, 0.19 at 0.9c, i.e. 1-(v/c)^2. The ledger "nothing goes in or out" for one axis is also for rest only: at 0.6c the strength at a place swings 0.2 to 0.8.

## Next step
1, 2, 4, 5 stand (1: the inertia falls 1.3 % at M=1 but 11 % at M=3). 3 is better put with the tapered line. 6 is too strict: at Q x saliency = 1 the reversal is 100 % backward with 21 % of the volts left, plain on a scope; the note's own motor numbers give 1.38 and 32 %.

## Not checked
The stepped block in framing 66, framing 52's bias figures, Akagi's paper, whether the halfway-meter reading of a tapered line has been set beside an electron before.
