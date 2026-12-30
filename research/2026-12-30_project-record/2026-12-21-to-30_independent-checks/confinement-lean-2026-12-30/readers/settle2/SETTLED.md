# `Rate.lean`, page revision 43: how far the poles of a color box keep away. 2026-12-30, 19:29Z

**The Lean statements hold.** All 30 files compile, all 30 replay, and the second proof checker accepts all 47 headline names with the three standard axioms only. Three fresh readers (Claudes, no person) tried to break the new theorems and couldn't. What needs changing is the page's words round them, most of all what it expects for color. It's settled once these are in. No new round is needed.

**19:38Z:** the author has taken all of it in (page revision 52). A script of theirs finds the same half in Gross-Neveu.

## Most important
| | Now | Put instead | Why |
|---|---|---|---|
| 1 | "If the textbook is right I expect the poles there and no nearer. That is an argument, not a theorem." | "If the textbook is right, poles come at least that near, unless they close in on some β, and they may come nearer. A second resting state of the whole box would turn faster than the signal, and it could bring poles in to 0.66 or 0.33. Color has such a state when it's hot. Nobody has shown that it lasts that far." | The argument lets only the signal turn. The energy of a whole box goes with a higher power of the grid step, so it reaches 90 degrees sooner. 0.66 and 0.33 are our reader's estimates |
| 2 | "In a model that can be solved the poles sit exactly on such a line" | "One solvable model has them on such a line once the box is endless, another at half of it." | Many-component Gross-Neveu, constant field: its line is at 2, its poles head for 1.0. In the page's own model seven boxes of seven also have nearer ones on finer grids, and they climb toward the line as the box grows |
| 3 | "So the mass gap in meters can be asked this way" | "If color's poles close in on no β and stay outside the line on fine grids, there's a mass gap in meters. If they come inside, this road gives none, and the gap can still be there." | It's enough, and not needed |
| 4 | "So if the textbook is right, poles come at least that near on ever finer grids" | "So if the textbook is right, poles close in on some β, or on ever finer grids they come nearer than any distance greater than 1.313." | The second way out was missing |
| 5 | "poles of the box's response have to stay outside one exact line" (top) | "it's enough that poles of ever larger boxes close in on no β and, on fine grids, stay outside a line known up to a correction like 1/β²." | Enough, and half of it was missing |

## Lean fixes a stretch of β first, then lets the box grow
- Add "at each β, once the box is large enough" in both tables and in the bullet on the line.
- After "serves every fine grid" add: "in large enough boxes. How large may depend on the grid, without limit in meters." In `WHAT-IS-NEW`, "grows like `beta` in meters by this proof" goes: "This proof puts no limit in meters on the passing box."
- "which the theorem allows, because it asks only about fine grids": "which the theorem allows if they stop short of the real β as the box grows. That's unknown."

## Smaller
- "also sets how fast signals die off": "also puts a floor under how fast signals die off. With poles 0.1 away the floor at β = 6 is a reach of 10²⁵ meters."
- Row of `gap_everywhere_of_margin`: "at least at the rate" becomes "at every rate below", and "every real β" becomes "every β from zero up". The same twice in `Rate.lean`. Its header needs "further away by a fixed amount than".
- Row of `gap_in_meters_or_poles_inside`: "At least one is true: ..., or on ever finer grids they come inside the line below by more than any fixed multiple of 1/β²."
- "What keeps it above zero is the same unpaid item": "is open too, and needn't be what gives the pull." Counting thirds at β = 5 keeps a rate and lets go.
- "I worked out the sum": Meurice had that line in 2009 (0907.2980), and the script finds the edge of the endless box, not poles. Under "New here" write "the line's value for color, 1.313". And drop "All of this is known physics in other words".
- Circuit words: at a cutoff the reach becomes endless, here only its phase turns. "Give β an imaginary part and the rate gets a phase. At 90 degrees it's as if a leaky resistor grid had become coils and capacitors: the signal runs. Nothing runs at a real β."
- "Simulations could test the line": "not by usual sampling. In a box 4 cells wide the sum there is down by roughly e⁻¹⁵⁰" (a rough estimate).
- For voxels add: "One voxel size needs one β only, near 30 by the textbook formula." The page reads as if they needed every fine grid.
- `WHAT-IS-NEW`, item 2, "for color it should hold": "It holds only if no second resting state takes over first."

## Could the condition be empty or false for color?
Not empty by its wording: it can be met, and boxes near the hot change do no harm, because the size may depend on the stretch of β. Whether it's true for color is open, and point 1 is a real reason to doubt it. If it's false, the theorem still says something true, and the gap needs another road.

## Checked and right
33/(8π) = 1.313 and 0.352 by hand and by numbers. Three loops only shift κ (0.9 is enough from β = 5.55 up). The number 2/π is lossy, some 1.86 would be the best this method gives, but its exponent can't be bettered. Closing in at β = 0 isn't excluded by Lean.

## Borrowed, and by label
Borrowed: the textbook's grid step, "finer means a larger β", one measured length for meters. By label: "no nearer", "the same unpaid item". Not checked: where color's poles sit, and every proof line by line.
