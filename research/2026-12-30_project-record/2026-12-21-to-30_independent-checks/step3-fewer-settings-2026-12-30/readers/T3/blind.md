# T3 blind (written before the page, reasons.py or any paper was opened; I had read only SHEET.md)
Start 18:46 UTC. Numbers from blind.py, blind2.py in this folder.

What has to come out: root_k = D(1 + r*sqrt2*cos(twist + 120k)). Sum of weights / (sum of roots)^2 = (1 + r^2)/3, r = AC RMS/DC. Readings: r = 0.9999967. Twist 12.7325 degrees.
Other ways to say the same: the zero-sequence loss equals the balanced-set loss; three phases lose 2/3 of what a neutral of the same wire loses; the self term squared = sum of the squares of the two ties (coupling 0.7071 each) in a one-way ring; root vector and its mirror image in (1,1,1) are at right angles.

## My circuits
WORK by themselves (45 degrees or 1:1 with no number typed):
1. Running wave on a net, N alike balanced lines at every junction, long wave. Node voltage V, currents V*sqrt(d)*cos/Z. Outgoing wave on line k = (V/2)(1 + sqrt(d) cos). Equal electric and magnetic energy makes DC = AC RMS. Q = 2/N for ANY N and any number of dimensions: honeycomb 2/3, square 1/2, tetrahedral 1/2, cube 1/3. So N = 3 is picked, and nothing else. EXACT RING SHAPE, twist = direction of travel. Miss = -0.07 (k*l)^2, so 5 in a million needs about 800 lines per wave. A returning wave of 1 part in 100,000 in size already moves it 2 in 100,000: it needs ONE wave, not a noise. A cut-off (weight in the inner plane) breaks it: r = v/c.
2. Max power into a resistor behind a pure reactance: R = X, power factor 0.707. Same thing: nose of a feeder's power curve; pull-out torque of an induction motor (rotor R/s = X). An extremum, not a typed number. But something has to seek the maximum, and D and AC have to be the resistor's and the reactor's voltage. Three-phase motor has three alike parts, yet its three phases have equal RMS: no three different weights. HALF.
3. Diffusive line (RC cable, skin effect): impedance angle 45 degrees at every frequency, since it's the root of j. Same objection: gives R = X in one line, not a DC against a balanced set. HALF.
4. Wien bridge oscillator: locks where R = X, transfer 1/3. Only with two alike R and two alike C. HALF, not three parts.
5. Four-stage ring oscillator: 45 degrees a stage. THREE stages give 60 degrees, X/R = 1.732, Q = 4/3. FAILS for three.
6. Half-duty switch: DC = AC RMS exactly, but at three legs at one time you get (1,0,0) or (1,1,0), Q = 1 or 1/2. FAILS.
7. Shot noise / speckle: an exponential spread has spread = mean exactly. For three draws the ratio of means is 1/2, and one draw in 200,000 lands within 5e-6. FAILS as a reason for a sharp value.
8. Equal temperature: one DC mode against two AC modes gives r^2 = 2, Q = 1. FAILS (one share per sequence block instead of one per mode would give 2/3, but that's typed).
9. One-way ring fed at one port: zero and forward sequence equal, reverse missing: complex sum gives 2/3, but the sizes give 0.38. FAILS on the readings.
10. Class of operation: A gives 1, B gives 1.571, 1.414 is at 217.6 degrees: typed. FAILS.
11. Rectifiers: ripple/DC 1.21, 0.48, 0.18 (three pulses), 0.04. FAILS.
12. Three saturating cells: (1,0,0), (1,1,0), (1,1,1): 1, 1/2, 1/3. FAILS. A shared limiter that holds the total AC power equal to DC power: works, but the 1:1 is typed in the limiter.
13. Best reciprocal three-port: 1/9, 4/9, 4/9, amplitude 2/3. Same 2/N as in no. 1, but Q of the outgoing set is 1. FAILS alone; it's the junction in no. 1.
14. Maximally flat three-resonator filter: couplings 0.7071 each. A chain with loaded ends, not a ring; "maximally flat" is a designer's wish. HALF.
Count: 1 whole, 4 halves (2, 3, 4, 14), 9 fail.

## What no. 1 assumes
Weight = power leaving a junction on one line, root = the outgoing wave (with a sign). All three weights come from ONE wave, so the wave has to be a background that's always there, not the particle. Each family listens to one line only, with the same tie. The net has two flat directions, isn't space, carries a wave with no cut-off. In space the pattern would turn with the particle and the electron's weight would swing with direction; so the plane must be internal.
## The twist
In a long wave the net is alike in all directions, so turning costs nothing there. First direction term of the honeycomb is a six-fold one of sixth order: it would pull to 0 or 30 degrees, never 12.7. A term that locks to three, cos(3 twist), sits at 0 or 60. Two terms, cos3 and cos6, sit at cos(3 twist) = -a/4b = 0.786: that's a typed ratio, one number for one number. At DC = AC RMS the product of the three roots is -1/2 + cos(3 twist)/sqrt2: it's zero at 15 degrees, where the electron's root vanishes. A limit at 15 with something that backs off by 2.27 degrees is possible, but the 2.27 is a number.
So: the ring saves one number only if no. 1 is taken for real, and then the setting is gone from the half but the new parts (inner plane, one wave, three lines) must be paid for by something else they explain.
## What a material would need (blind)
One: three alike lines meet at every inner junction. Two: one long inner wave always runs, with no return and no cut-off. Three: a family's weight is the power on its own line. Four: something holds the direction. Five: it must hold with light's load in, or cancel it.
I expect a page that calls no. 1 "wrong" to be right for space and too hard for an inner plane.
