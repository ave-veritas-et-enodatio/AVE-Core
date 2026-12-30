# L3. The hand

**Verdict.** Every filling has one hand: STANDS. "None" for outline links: STANDS, exactly. "Light feels it if the links feel the keys": FALLS as written. The links must also tell a contact from its mirror contact.

## 1. The study missed a symmetry
I rebuilt the solid from Figure 3 of 2609.19214. Swapping x and y gives the same solid with every bump turned into an equal dent, all 192 of them. The rule of eight children goes into itself under that swap. So the filling in a mirror is the same filling with bumps and dents exchanged. The three papers don't seem to say so.

A bump always sits in a dent, so a wall is the same wall either way. My nets:

| Law | Hand (part of the pace times ks, mean over directions) |
|---|---|
| Outline only | below 1e-19 |
| Two sizes of key, links 2 against 0.7 | below 1e-19 |
| Any strengths, contact and mirror contact alike | below 1e-19 (with coils 1e-13, rounding) |
| Links that know bump from dent | below 1e-19 once the box's 14 misfit walls are evened out |
| Coils that read two panels at one edge together | 1.4e-4 (one draw) |
| Every place its own strength (the study's law) | 4e-5 to 1.4e-3, middle 3e-4 (12 draws, 8 cubes wide) |

In a finite box a single direction keeps a leftover in row three (5.6e-6 at 64 cubes, down to a fourth with each doubling).

## 2. Claims
**One hand: STANDS**, as an unrefereed theorem. My count agrees: 2,388 neighbor poses, 44 legal, none mirrored. Assumed: parts sit on the grid (proved there, unchecked here).

**Shape or order?** The shape, and only through its keys. The bare outline has three mirrors, and its order is its own mirror image.

**The papers.**
- 2609.19214 (Theorems 1.2, 7.4): mirrored copies are allowed and never mix; a whole filling may be mirrored; whether a mirror-symmetric shape can do it is open.
- 2609.24779: a tile never fits its mirror image.
- 2609.23783: with three colors for keys, 310 of 611 contacts are mirrored, and all die by the second shell.

**"None (below 1e-8)": STANDS, exact by symmetry**, if the law that turns outline into strength has no hand of its own.

**"3e-4 to 7e-4": STANDS ONLY IF** every place on the part gets its own strength. That law is drawn, not derived from keys, and the range is too narrow. In keys_weak.txt two of three draws at the smallest box have errors as large as the value.

**"Fades in step": STANDS ONLY IF** the outline is felt too. If only the keys are felt, it fades as the square, or as the cube when contact and mirror contact differ oppositely. The allowed share is then some 1e-8 or 1e-5, not 1e-15.

**"Fails at any size above a Planck length": STANDS** for the study's law. Borrowed: light's path in a growing universe, the bursts' polarization. The study's h is half the difference between the hands (my blind sum missed that).

| Source | h times width, at most | Width at h = 3e-4 to 7e-4 | Share allowed at 1e-31 m |
|---|---|---|---|
| 1301.5367, weakest | 4e-50 m | 6e-47 to 1.3e-46 m | 6e-16 to 1.3e-15 |
| 1301.5367, best (100826A) | 1.4e-50 m | 2 to 5e-47 m | 2 to 5e-16 |
| GRB 061122, my rework, redshift 0.57 | 0.9e-50 m | 1.3 to 3e-47 m | 1.3 to 3e-16 |

So "2 parts in 10^15" is too loose. The 3.4e-16 printed in 1303.4186 doesn't follow from its own equation 5, which gives 1.1e-16 (full Planck mass) or 2.2e-17 (the reduced one it quotes).

## 3. Counter-cases to "fails"
- **Unlucky starting angle:** no help. Round waves turn every straight wave alike.
- **Patches of both hands:** they pass if smaller than some 3 to 30 nm. One gapless filling forbids them; separate seeds with faulty borders don't.
- **Canceling:** the hand changes sign as strengths are turned, so a trim can hit nought.

## 4. Words to change
D5: "The parts have one hand, through their keys; the order of the outlines has none. Light feels it only if links or coils tell a contact from its mirror contact. Then it's some 1e-4 to 1e-3 of the pace times ks and fails the bursts at any size above some 1e-46 m; at 1e-31 m less than 1 part in 10^15 of it may be left. If they feel only the outline, or each wall by itself, there is none, exactly, by symmetry."

E10: "Only for laws that tell a contact from its mirror contact."

sweep/marks.py, entry for map line 3: for "Links that feel the keys" write "Links that tell a contact from its mirror contact".

**Not checked:** the Lean files, laws from real key shapes, electrons.
