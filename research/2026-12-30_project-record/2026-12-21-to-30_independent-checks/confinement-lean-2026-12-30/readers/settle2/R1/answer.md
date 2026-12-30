Settled once these wordings are in. The Lean statements hold.

**Change, most important first**

1. Page: "So if the textbook is right, poles come at least that near on ever finer grids." Wrong: the line lies beyond 1.313 at every β, so poles on it never come that near. The other outcome, poles closing in, is missing. New text of the bullet: "If poles closed in on no β, and on fine grids kept a fixed distance greater than 1.313, the rate would outgrow every fixed value in meters. So if the textbook is right, poles close in on some β, or on ever finer grids they come nearer than any distance greater than 1.313." In the header of `Rate.lean`, "poles further away than" needs "by a fixed amount".
2. WHAT-IS-NEW, item 3: "grows like `beta` in meters by this proof." False: in `PolesOutside` the size from which poles stay outside may depend on β in any way. Replace: "This proof puts no limit in meters on the passing box." In the page's bullet, after "serves every fine grid", add: "in large enough boxes. How large may depend on the grid, without limit in meters."
3. Page, top: "poles of the box's response have to stay outside one exact line." Lean shows this is enough, not needed, and only with a second condition. Replace: "it is enough that poles of ever larger boxes close in on no β and, on fine grids, stay outside one exact line." Likewise, "So the mass gap in meters can be asked this way" becomes "So a yes to this question would be enough for the mass gap in meters".
4. Page, row of `gap_in_meters_or_poles_inside`. Replace: "At least one is true: one rate of dying off, in meters, serves every fine grid; such poles close in on some β; or on ever finer grids they come inside the line below by more than any fixed multiple of 1/β²." If the first case holds, the theorem says nothing about poles.
5. Page, row of `gap_everywhere_of_margin`: "at least at the rate" becomes "at every rate below", and "every real β" becomes "every β from zero up". Same in `Rate.lean`, twice.
6. Page: "also sets how fast signals die off" becomes "also puts a floor under how fast signals die off".

**Tried to break, and could not**

- Build, replay and nanoda pass for all 47 names, with only the three standard axioms.
- Proved in Lean: `PolesOutside` is monotone in R and can be satisfied (trivial group). With κ at least b² + b it is empty on [a, b], a > 0, harmless because the theorem asks for every b. A gap at every rate forces independent slices.
- By hand: every SU(3) box has a zero within 69 of β = 0, so a huge R fails there.
- `twoLoopStep` is the textbook's step. By hand and by numbers, `quarterLine` is its 90-degree line to order 1/β. Three loops only shift κ.
- 2/π is lossy. This method's best constant is about 1.86. Its exponent is sharp, so it cannot better 33/(8π).

**Not checked**

- Where color's poles sit, novelty, and every proof line by line.
- Lean has no example for color with R > 0, and does not exclude closing in at β = 0.
