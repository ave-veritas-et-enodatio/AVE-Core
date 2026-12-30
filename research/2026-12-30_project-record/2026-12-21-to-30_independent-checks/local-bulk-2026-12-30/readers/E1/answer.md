# Sheet E, reader E1

I remember Slagle and Preskill, "Emergent quantum mechanics at the boundary of a local classical lattice model" (about 2022): bits stream through an extra direction, the wave is a small bias in their odds, and the bulk is much faster than light. I don't recall their depth. Lab figures marked (m) are from memory. All sums are mine.

**E1.** A general pure state takes 2^(n+1) - 2 real numbers. With b bits per place per layer and p bits per number: depth = (2^(n+1) - 2) p / (n b). At 2p = b this is 2^n/n.

| n | real numbers | 2^n/n |
|-|-|-|
| 120 | 2.66e36 | 1.11e34 |
| 56 | 1.44e17 | 1.29e15 |
| 105 | 8.11e31 | 3.86e29 |

Sure. A stack that holds the wave only as a bias e in its dice needs more: about 2^n/e^2 layers.

**E2.** A limit for storing a GENERAL state, not every state. The cat takes about ten bits (n and a phase). Any stabilizer state of 120 qubits fits in 7,381 bits (62 layers at one bit per place); plain computers copy Clifford circuits cheaply (Gottesman-Knill).
(a) Faster than light: cheap. One running point (two numbers) handed from place to place gives the exact odds for any single-qubit settings. Checked for all 256 outcomes at n = 8. For sideways settings, a 10-bit running angle plus one parity bit gives an error near 0.01 at n = 120. So about 10 to 20 layers, whatever n is. The price: a hidden state of rest (line 3).
(b) Not faster than light: if settings are chosen freely and far apart, no depth works. Quantum beats the best fixed list by 2^(n/2-1) = 5.8e17 at n = 120, and two particles already suffice (85 against 75). But light crosses a chip in some 0.1 ns, far less than readout takes, so a cat on one chip can be copied even at light speed.

**E3.** The random circuit asks; the cat does not. For a cat, f = 0.5 is only the bar: plain "all 0" already scores 0.5 with no link.
For storing a general state to fidelity f, the least is (2^n - 1) log2(1/(1-f)) bits, so
depth = 2^n log2(1/(1-f)) / (n b), about 1.44 f 2^n/(n b) for small f.

| case | layers (b = 1) |
|-|-|
| general state, n=120, f=0.5 | 1.1e34 |
| n=53, f=0.002 | 4.9e11 |
| n=56, f=0.35 (m) | 8e14 |
| n=105, f=0.001 to 0.002 | 5.6e26 to 1.1e27 |

Best estimate: about 1e27 layers for n = 105. Assumed: one column per qubit, a blind rule that stores the whole state, no shortcut, the claimed fidelity.
What weakens it:
1. A lab state is fixed by its gate list (about 13,000 bits for 105 qubits, 40 cycles: 120 layers). A small memory can do the sum with vastly more beats. So 2^n/n is no proven minimum; that no shortcut exists is well-supported belief, not theorem.
2. The f at 105 is extrapolated. Where output was checked directly, plain computers did the sum.
3. The usual score (XEB) asks little: picking the likelier of two random strings scores 0.5, so doing that in 4 runs of 1,000 scores 0.002. Finding those odds is the hard part.
4. Why only n columns? With parts of 1e-31 m, a square centimeter has 1e58 places. One layer then holds 192 general qubits (a cubic centimeter: 289). Then no lab so far asks for depth: the count's weakest point.

**E4.** 1e34 layers are 1,000 m. At one spacing per light-time (beat 3.3e-40 s), one crossing takes 3.3 microseconds, there and back 6.7. So 10 microseconds fits one round trip. One crossing asks 1e39 layers/s, 0.33 c. But gates pair numbers far apart in the stack, so expect one crossing per cycle: 40 cycles need 13 c. At 105 qubits (5.6e26 layers, 56 micrometers, 0.2 ps) time is no obstacle. A light-speed, one-column stack would run out of time near n = 116 to 126. If the dice make bits wander instead of march, crossing takes D^2 beats: 3e28 s.

**E5.** "For n two-state parts linked in a deep random circuit, checked to fidelity f, a stack that blindly stores the whole state, with one column per part and b bits per place, would need about 2^n log2(1/(1-f))/(n b) layers: roughly 1e27 for 105 parts at f = 0.002, if the extrapolated fidelity holds. For a cat of 120 it needs only some tens of layers if its signals may outrun light, and no depth is enough if they may not and the parts are measured far apart."

**E6.** Dice alone cost nothing: a stack in balance with a bath flips forever with no net energy. But balance has no direction, so bits wander. A driven, one-way or forgetting rule must pay at least kT ln 2 per bit forgotten. If 2^120 bits were each wiped every beat at 2.7 K: 1e53 W; wiped once: 3.5e13 J. So the rule must be reversible, in balance, or made of bits whose energy the edge can't feel (an added assumption: a bare rule sets no energy or temperature). Dice noise must not leak to the edge, or line 1 breaks. Sure of the kT ln 2 rule; guessing that it applies to such bits.
