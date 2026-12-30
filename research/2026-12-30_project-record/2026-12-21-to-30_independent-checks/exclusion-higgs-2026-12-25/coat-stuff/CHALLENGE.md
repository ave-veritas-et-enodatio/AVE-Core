# Attempts to refute F1 to F7 (section 9HF, the vacuum's coat)

Code: own/f1.py (independent), own/f1b.py (the author's script with the pull changed), own/f2.py, own/f2b.py, own/f357.py; outputs beside them.
rerun/stuff: copies of st_growth, st_unknown, st_voxel, run again: saved .json byte for byte the same.

## F1. Unknown pairs at 156 GeV or more: UPHELD, medium
- Text: result 1 "156 GeV or more, whatever their number of strands"; 4 "for any number of strands from 1 to 80 ... 186 or more"; living 9HF and row 125 "156".
- st_unknown sets y^2 V^2/2 = m^2 at 172.57: y = .9912. st_growth.start() has .9329 and section 5 of the same note uses it.
- Best defence: at leading order m = yV/sqrt2 is the usual condition (as for top pairs). Then 156 is a leading-order figure. The note does not say so, and says "at its known weight ... with the growth counted in".
- Author's script, pull at .9329: 80 strands 140.6 / 140.7 / 141.1 (target weight), 141.1 / 141.1 / 141.8 (pull read at 172.57). 120 strands: 138.4 / 138.9 / 140.3. Own code: 141.2 / 141.2 / 141.9 and 139.0 / 139.4 / 141.0. Own code with .9912 gives back 155.7 / 156.2 / 157.9.
- Parts over 100.8 GeV: least is 174 (3 strands, Planck length), not 186.
- With the strands' share in the weak push (b = -19/6 + N/3) it is boundless above 35 / 34 / 24 strands; least ripple there 149.2 / 148.9 / 147.3.
- Cut of the note: 15 GeV, so 140.1. "1 to 80" stays out by it, barely. "Whatever their number" does not (about 90 strands on), except by the 100 GeV label rule, since such parts weigh under 30 GeV. Verdict "out" stands.
- Slip of the checker: own/unk_var.py adds N/6 to the weak push's coefficient, right is N/3. The 24 to 36 in the audit is right.

## F2. Hands on the four-port net: UPHELD, medium
- Uniform nets 24, 48, 72: ripple/2gap 1.0148, 1.0037, 1.0017 (gap 1); 1.108, 1.029, 1.013 (.3); 1.617, 1.205, 1.097 (.1); 3.37, 2.30, 1.75 (.03). Each time it sits just under the lowest loose pair of that sum (1.0149, 1.11, 1.69, 4.52 at 24).
- Shells around the light wave's zero: edge 1.0000 to 1.0003, no root for any of the four gaps. 1 - pull x answer at twice the gap: +.271, +.109, +.040, +.013, the same on every net.
- What is there: a broad bump among the loose pairs, peak at about 1.5, 1.9, 2.5, 3.8 times twice the gap.
- Neither the 24^3 net nor the coarse edge is named in the note. "Fails in this case", "never below" and the verdict on pairs stand.

## F3. Second unit costs the same: PARTLY UPHELD, medium
- Fixed length, matrix elements 1/2, 1/2: heights 0, 3, 6 (equal costs) give 11.31, by formula, by a real push and by a whole tower 3l. It would ring at 201. Heights 0, 3, 3 give 0. So equal cost is neither enough nor needed. The note's 0.9999 is the self-push divided by 45.6, the slope of a store with a small quartic part, and that is not said.
- Survives: "no junction, no small island" for the makes worked (14.1 and 22.6, ring 202), since there costs and matrix elements are both fixed. It follows from the self-push, not from the costs.
- Disclosed already: negative central value (section 5), trough known only at its bottom (section 12), "mine, as a reading".

## F4. Buried in noise, so no single voxel turns: UPHELD, medium
- Text confirmed: result 1 and 6, living 9HF "So no single voxel", front answer in bold.
- Tried: "the lean is not visible at one node, so one node cannot do it". Fails. The turning is y x (coat at that place), linear; the mean share of each voxel is y x 246 GeV x (part of the electron there), noise or none. Zero-point noise has no mean and cannot by itself leave a ripple behind. Without noise nothing would change.
- One voxel does little because the electron spans 7.7e14 voxels each way.
- 176.03 = 184.10 - 8.07, the first being 20 log10(hbar c/(v d)). At any spacing the same 8.07.
- The bold sentence is true as "one voxel does next to nothing"; the "so" is not.

## F5. 176 dB in the title: UPHELD, low
- 176.03 dB at 5e-28 m, 199.13 at 3.5e-29, 325.84 at the Planck length. Living line 2917: four-port net less than 3.5e-29 m.
- Result: header calls 5e-28 "only an example" and names 3.5e-29 "by an estimate"; section 6 has both. Title, bullet in 1, "Last updated", front answer, table row and row 125 have 176 bare. As a floor it is true ("at least 176").

## F6. Title says more than shown: PARTLY UPHELD, low
- Assumption is in bold in the header of the result ("Sections 3, 5, 6 and 8 fall if something does"), in the standard-words paragraph inside section 1, and in 12; in the living document in the front answer, the table row, row 125, the table line 825 and in 9HF (the pairs line 824 lacks it). Missing in the title, in "Last updated", and in the plain-word bullets of section 1.
- 203 to 125 GeV needs a shift of .212: right, for one heavy scalar at tree level near the weak scale.
- "Of anything known" in the title is itself a limit. The second ripple at 322 is mentioned, not tested; seesaw partners and near-conformal pushes are not mentioned.

## F7. Top's weight to 0.1 GeV: UPHELD, low
- Asked for: 171.90 (10^11.6), 171.44 (10^12.75), 171.03 (10^14.5), 170.83 (10^16.4), 170.80 (10^18.3), 170.83 (Planck). Strong push +-.33; the note's own half GeV for the way of working is another +-.27.
- To bring the strong push under .1 GeV it must be known to +-.00027, 3.3 times better.
- The note has "give or take 0.3 for the strong push" one sentence earlier, and the living document does not carry the 0.1 GeV sentence. So low.
- That the direct weight (simulation) and the one from the rate (pole) are of different kinds is not said.
