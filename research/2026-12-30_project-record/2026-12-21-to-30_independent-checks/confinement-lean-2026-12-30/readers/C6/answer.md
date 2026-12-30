# C6. Plain words, circuit words, and what's told

**Verdict.** The page is honest about the big gap, and the plain numbers I recomputed hold. But a circuit builder still takes away three wrong things: this is the real vacuum, the test stresses insulation, and we now know what holds color.

## Changes, most important first

**1. "If one finite box of vacuum passes a leak test, color is held at every larger distance, and the pull never fades."** STANDS ONLY IF: glue without quarks, fixed test charges, this grid model, distances ℓ, 2ℓ, 4ℓ. With the page's numbers ℓ is 32 box widths, about 74 femtometers. In nature the line snaps near 1.2 to 1.4 femtometers (from memory). Replace with:
"Nothing here shows that a vacuum of voxels holds color. Lean has checked a statement about the standard grid model of color, glue only, no quarks: if one box passes a heat test, the energy between two fixed color charges is at least a fixed pull times their distance, at every doubling from some larger size on."

**2. "The test is a hi-pot test on one sample."** FALLS. No voltage and no color charge is applied. The number is heat content: minus ln(1 − leak) equals 2L times the area under the box's entropy curve from half the temperature to the full one. "Heat it to the temperature that belongs to L" STANDS. Replace with:
"The test is a heat test: warm the box to the temperature that belongs to L. If it takes up almost no heat, it passes. A failed test doesn't show that color is free."
At the page's five-phase jump two resting states would share the weight: large boxes fail, yet both sides hold color.

**3. Why color is held isn't in the theorem.** It says only why holding spreads to larger sizes. "Nothing here derives what keeps the vacuum shut" is true but stands last in the ledger. Move it to the top.

**4. "The vacuum has to refuse to share, like an insulator below breakdown."** FALLS as a picture. A charge's field spreads through a real insulator, and the pull fades. "Kirchhoff's law alone does not hold color" STANDS. My nets:

| Links apart | 4 | 8 | 16 | 32 |
|---|---|---|---|---|
| Cubic resistor net, ohms | 0.465 | 0.486 | 0.496 | 0.500 |
| Flat net of threshold parts, volts | 6.9 | 12.3 | 22.1 | 40.7 |

Wilson's cells have no threshold: a weak twist costs its square, as in a resistor. Replace with:
"Parts that pass nothing below a set voltage would hold: every link costs that voltage again. The cells here have no such threshold. On a coarse grid it is the jitter, put in with the quantum weight, that holds color."
lone_phase_needs_wire is also true for ordinary current in a resistor net, so it can't tell held from free.

**5. "The average keeps only the balanced part, like the zero-sequence filter."** FALLS. A balanced set has no zero sequence, so that filter blocks it. Replace with:
"The average keeps only states with no net phase, like a wye load without a neutral wire."

**6. "Unpaid: nothing at strong coupling."** STANDS for the box test only. Replace with:
"Unpaid at strong coupling: the jitter and the color group, both put in by hand. By the usual formula a step there is about 1.8 femtometers, as wide as a proton, so that isn't our vacuum."

**7. "Stored: all of it, in the live line."** BY LABEL. Lean bounds the total from below, not where it sits. Replace with:
"Stored: at least σ per meter, in the field between the two. The narrow line comes from simulations."

**8. "It says color holds at every coupling."** FALLS: the script runs two-phase color at five couplings. Light held at β = 2.5 STANDS (12 halvings). "So it can't be the reason" should read "so it can't tell the two apart."

"Rung: consistency" STANDS in plain meaning (I couldn't see the project's definition).

## Light and counts
The theorem covers light word for word. In my run (L = 2) light's leak is zero within 0.03 up to β = 0.45, and above 0.97 from 0.9 on. On a fine grid no box passes: the slowest waves drop in pitch as fast as the box cools, so the leak stays at 0.86 or more (own estimate). A count of two tends to 0.875, of three to 0.963. So a pass at strong coupling doesn't set color apart from light.

## What was put in
- **Matters for a vacuum of parts:** quantum weight, SU(3) on every link, mirror symmetry, and time steps equal to space steps (the proof swaps them, so parts in running time aren't covered). The page doesn't list the invariant measure.
- **Can be swapped:** the group, and any continuous energy per cell that reads the same both ways round.
- **Foam "isn't covered":** STANDS for this proof. A handed four-state ring breaks the squaring step. "Foam can't hold color" would be BY LABEL: strong-coupling expansions work on nearly any net (from memory).

## Not checked
Lean wasn't run: tests/C6_light_and_wire.lean should show the box theorem for light and the wire theorem for ordinary current. No web, no papers.
