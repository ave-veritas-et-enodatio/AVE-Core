# S2. Hydrogen as the judge (W7 to W10)

I solved the radial equations directly and checked them against the exact formulas. I saw some readers' numbers first; the sums use none. Rung: consistency.

| Row, no spin | Who sees the voltage | 2p above 2s, GHz |
|---|---|---|
| Coil to ground | textbook rule | +29.2 |
| Coil to ground | parts at the node only | -29.1 |
| Coil to ground | every part (the page's own rule) | -14.6 |
| Two arms | both arms (the page's own rule) | **+7.30** |
| Two arms | shunt arm only | 0 |

With spin, the upper 2p lies 10.944 above 2s and the lower 2p; light's load makes that 10.969 above the lower 2p.

**W7. HOLDS IF two things change.**
Drop the complaint about different pairs: 29.2 and 10.97 are both the shell's full width. And the textbook rule isn't a free pick: by reader B's source, pions, which have no spin, follow it. The harsher point is that the page uses that rule for the coil and its own rule for the arms.
Counter-case: two coil lines side by side give eight states, but no split in a magnet.
Sentence: "A coil to ground gets the speeds right but has no spin, so hydrogen's lowest state wouldn't split in a magnet; in a strong magnet it splits by 28 GHz per tesla. By the voltage rule that spinless pions follow, its second shell would also be 29.2 GHz wide, against 10.97 measured."
(28: memory; my sum gives 28.02.)

**W8. HOLDS IF "hydrogen doesn't choose" is said only of the two rows with spin.**
7.3 is right: two thirds of 10.944, the middle of the 2p levels weighted by their states. So the bare arms put that middle where the electron's equation does, and the bare coil doesn't. (Measured: 6.25, because light's load lifts 2s by 1.06.) Bare against bare, hydrogen leans toward the arms.
With spin, the two rows are one equation. But the coil's extra part must also lift 2s by 21.9 GHz; one that only turns the spin leaves the shell 32.8 GHz wide. So the page's label misleads.
In three directions, without spin, a node holds one number and the arms hold three. The electron side has one state at rest and the right speeds. The positron side has three, and two of them never move at any push. So 7.3 describes a slow electron without the spin-turning, not a whole particle.
Sentence: "Opposite offsets fit once spin is in: 10.94 GHz comes from the electron's known equation, borrowed here, and the coil with its extra part is that same equation in another form. Without spin the two arms give 7.3 GHz, the middle of the 2p levels, and no spread between them."

**W9. HOLDS, more strongly than written.**
Drawn literally in three directions, its round pattern's deepest level is 3.40 eV, not 13.6. The next pattern has no separate levels: on finer grids the count between two fixed energies went 37, 73, 146.
Counter-case: swapping volts and amperes throughout gives the coil's levels, but that's the coil renamed.
Sentence: "Capacitor in line: along one line it's the coil's mirror image, with the same speeds. In three directions the mirror breaks, because a node holds one number and the arms hold three, and hydrogen comes out wrong by electronvolts."

**W10. HOLDS IF the superconductor is corrected too.**
Niobium's cutoff would be 1.2 × 10¹⁵ Hz, but above some 7 × 10¹¹ Hz it stops superconducting (inputs from memory). So the fade depth is measured there, not the speeds. Counter-case: some layered superconductors do show the cutoff (memory). The W's magnet is about twice that of the plainest charged wave of its kind (memory).
Sentence: "Its speeds fit the Z and light in a plasma; in an ordinary superconductor what's measured is how deep the field gets in. The W is charged and has a magnet, so there the bare coil needs an extra part, as it does for the electron."

**Energy**, lower 2p to upper: in, 45.4 µeV, paid by the radio source; stored, all of it; out, the same on falling back.

## What all of us missed
1. **Spin keeps the electron and the positron twins.** Exchange the arms, as the page's ledger does for a positron. Without spin, one state at rest becomes three, and antihydrogen's round pattern would bind by 3.4 eV. With spin both have two states and equal levels, and antihydrogen is measured to agree with hydrogen (memory).
2. **The capacitor in line has a home.** For the Z's lengthwise wave, potentials as volts and amperes give k·A = ω·φ and k·φ = (ω - m²/ω)·A: a capacitor in line. Its crosswise waves are the coil to ground.

Sums: levels.py, three_d.py, proca.py.
