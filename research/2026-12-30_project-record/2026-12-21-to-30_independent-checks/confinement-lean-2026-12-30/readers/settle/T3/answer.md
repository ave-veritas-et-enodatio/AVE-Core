settled once these wordings are in

## What has to change, most important first

**1. "On a coarse grid the phases jump at random, and then the flux through a link comes in whole units ... On a fine grid the units blur, and whether a threshold is left is the open step."**
Wrong as known physics: the units stay whole at every stiffness, and what blurs is the count at rest. Replace:
"Flux through a link comes in whole units on every grid, because a link is a turn that closes on itself and the quantum weight is put in by hand. On a coarse grid a unit is costly and the resting links are almost all empty, so one unit more meets a threshold. On a fine grid units are cheap and every count jumps, so one unit more can spread as if it came in fractions: light lets go that way with its units still whole, and whether color keeps a threshold is the open step."

**2. "Even resistors hold if a link can carry only whole units."** The theorem takes one fixed pattern of counts. Add "and the counts stand still", in `Circuit.lean` too. My exact sum (`net.py`), four parallel wires with whole units hopping between them: an extra unit costs 98% of a bare one at stiffness 0.1, and 25% at 2, like four plain resistors.

**3. "About 700,000 numbers at 2%, or 2 million at 1%."** The author's `refinement_vs_simulation.py` says otherwise: at β = 5.69, L = 6 leaks 10%, L = 8 1.6%, and L = 10 is the first under 1%. Write "about 2 million numbers at 2%, or 5 million at 1%".

**4. "15 to 19 newtons."** The page's 1% box, 2.0 to 2.4 femtometers, gives 19 down to 13. Write "13 to 19 newtons".

**5. "Not used: weak coupling."** By label: every "in meters" rests on `twoLoopStep`, a weak-coupling formula. Write: "Not used in the proofs: weak coupling, smooth fields, or a box of infinite size. The textbook grid step comes from weak coupling."

**6. "In: the work of pulling a lone phase away ... for every meter."** Lean bounds the total. Write: "In: the work of making the pair and pulling it apart, together at least σ times the distance." Add under "Unpaid": "The jumping draws no power; in known physics it's the resting state's own motion." That completes the ledger.

**7. "Near 30 on the project's voxel."** Add "by the textbook formula, far beyond the last simulated grid (0.026 femtometers)".

**8. Two small ones.** "As in a resistor": the grid has no losses, so "as in a coil". "A pole has to walk onto the real β": write "poles have to close in on the real β as the box grows".

## Against CHECK.md

- **Taken over:** points 1 to 4 and 6 to 12, the four files, the credits.
- **Taken over wrongly:** point 5 (item 1 above).
- **Left out, worth a line under "Assumed about the material":** "For color, a voxel's link would need small turns that mix and small turns that add up to a whole third."

## Could go

"The simulated box size is evidence, not proof." "That is some 6 × 10¹³ of the project's voxels across." "Each needs one thing about color that is still open."

## Tried to break, couldn't

- **4 watts** is a true bound. The real value is 0.33 watt between neighbors and 0.51 far apart. Worth adding.
- **A threshold** is needed as well, on paper: if weak current gets cheap, spread it over many rows.
- Type II; 42 halvings; 2.3 trillion kelvin; 6 × 10¹³; 15 refinements; 1,700 and 157,000 newtons.
- Every other "can't", "never", "only" has its mechanism.

## Where our check was wrong

700,000 and 2 million (fine-grid masses on a coarse grid), 15 to 19 newtons, and silence on light's whole units.

## Not checked

The Lean proofs, the pole papers beyond one abstract, light's old proofs (from memory).
