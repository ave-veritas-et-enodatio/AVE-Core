# T1: template 0.2
`circuit_law.py` passes, the four tables rebuild byte for byte, and no old cell of `particles.tsv` changed. The fixes brought new errors.

## Wrong, change
1. **T2.** "224 MHz, 23 uncertainties" comes from ratios rounded to eight digits. Unrounded it's 220.2. Write "220 MHz, 22", as the check had it.
2. **T19.** 10.969 GHz isn't "2S to 2P3/2", which reads 9.911 (from memory). The script takes j = 3/2 minus j = 1/2. Write "2P1/2 to 2P3/2 (for a plain coil, 2S to 2P)". README: "spread of hydrogen's second shell".
3. **T10.** The formula as typed gives 3.3e-53, not 3e-55. Add "times the mixing shares, about 0.012". No script works it out.
4. **Power 5.0007 ± 0.0008** (README, page). `audit_points.py` has `.0005/2.903` for `.005/2.903`. Right is ± 0.0010.
5. **The corner.** "Thirteen slow leaks say nothing" and T6's "None of them feels where the corner is" repeat what the check withdrew. Write: "At lowest order the slow leaks can't show the corner. The W's own door can, the top's lengthwise share, and a 2 % term between quark decays and the muon."
6. **"NOT a coil to ground"** says more than `weight_as_a_part.py` shows. Write "Not a plain coil to ground alone. With a part that turns the spin in step it passes."
7. **`leak_ladder`.** "To 5 %" was checked only at corners of 10 and 30 times, with the pair's ohms 5 times the tank's. With equal ohms, Q is 25 % over the README's formula at 10 times and 87 % at 3. Add: "Keep the pair's sqrt(L/C) at least 5 times the tank's ohms, and R 10 times that." Neutrals crash it (KeyError).

## README against itself
- Line 1 cites "tests T2, T3" for "not algebra". T3 is now a circle: cite T2 alone.
- "Lands within 6 %": T6b's 1,324 against 1,420 is 7 % low.
- The old mirror bullet keeps the conflict "at the books' 7 GM/c2" and says the edge "can't be told from a matched load". The last section takes both back.
- "Two relations in it": three now, and only the ring is in `circuit_law.py`.
- "Told, one number for each row": the table calls the proton's weight grown, and lets W and Z follow from bias and weak.
- "The first two hang on the bias": not light in a superconductor.
- "Three kinds of part": the Higgs has a fourth. The neutrinos' part is "not known", yet they have a tie. Blank it.
- "Divide every beat by the rest beat": light has none. Write "all rows with weight lie on one curve, and light is the line it runs into".
- "Give the new value to the functions": they take the W's weight, not `weak`. Double the bias alone and the strength drops to a quarter. Resetting `BIAS` does nothing.
- The docstring's two tanks are "steady" only as the length of the pair. The plain sum still swings.

## The check, point by point
- **1, box:** TAKEN.
- **2, decays:** IN PART. Left, no reason given: the corner, the count (seven of T6's twelve test it), the first row's 0.9984 ± 0.0007 (worked out, used nowhere).
- **3, tank:** IN PART. The README lacks the second pick (one charge rms on the capacitor) and the shut port.
- **4, tests:** TAKEN. But this eleven isn't the check's: T6c and T19 came in, T11 and T16 went out. "Sorted by the audit thread" isn't true of T6c, T14b, T18, T19.
- **5, neutrinos:** IN PART. Left: lines tied through their cutoff coils.
- **6 and 9, stages, mirror:** TAKEN at the end, old bullets left.
- **7, light's line:** NOT TAKEN here, no reason: "against about 1" lacks "depends on the hardware".
- **8:** TAKEN for the quark angle.
- **Papers:** TAKEN for T11, T16.
- **THE CHECK WAS WRONG:** nowhere here.

## Luck
The author's sums are right: 1 in 152 and 1 in 66. "About one in a hundred" lies midway, and one in 80 inside the same range, so accept it. But "one time in three" uses only the looser count (0.39; the closer gives 0.19). Write "one time in three to five".
