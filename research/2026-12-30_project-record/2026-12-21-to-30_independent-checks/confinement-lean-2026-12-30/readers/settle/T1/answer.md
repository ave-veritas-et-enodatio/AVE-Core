settled once these wordings are in

## What has to change, most important first

**1. Page table and README: "there is a first β on which poles of the box's response close in as the box grows."** Lean doesn't prove this "first". Its β is the first at which boxes of 2, 4, 8, ... steps all fail. Poles might close in lower down. Replace: "Either color is held at every β, or there is a β above zero on which poles of the box's response close in as the box grows, and color is held at every β below it."
Or keep "first" and add my theorem `t4_color_first_zeros` (`T1.lean`), which proves it, though Lean can't exclude zero as that β.

**2. "By the pole theorem, that could only fail where poles close in."** Wrong. For the count of three every box fails at 5, but the poles are only proved to be somewhere up to 5. Replace: "By the pole theorem, if it fails at some β, poles close in on that β or on a lower one."

**3. WHAT-IS-NEW, point 2: both cases may happen, "and the comment and the page say so."** Neither does. Add to the page: "Both can be true at once: poles may close in while color is held on both sides." In `Margin.lean`, "Which of the two cases holds for color is open" becomes "Whether zeros close in for color is open, and both cases can hold at once", and "or it lets go where zeros close in" becomes "or zeros close in on a coupling below which it is held".

**4. "A pole has to walk onto the real β first."** No single box has a pole there (proved). Replace: "At or below the β where color is lost, poles come as close to the real β as you like while the box grows. (These are poles in β, not in frequency.)"

**5. "Poles ... keep a distance from the real β that doesn't shrink as the box grows."** Add: "It may be smaller at larger β."

**6. "What holds is a threshold."** True, and on this grid it's needed, too: any cost law with a fixed pull V charges at least V/k for a current of 1/k (proved, `T7.lean`). Add: "Nothing weaker gives a fixed pull here, because weak current would spread over many rows. In a thin bar of resistors it can't, and there every step costs the same." A threshold also works on any finite net, if every way across meets enough such parts (`T1.lean`).

**7. "Passed them through a second proof checker" (page, README).** Write "passed the headline theorems and everything under them through".

**8. "Every signal dies off in every large box"** (comments in `Margin.lean`, `Refinement.lean`). Our check corrected this. Write: "any two readings of the space links, each on one slice, lose touch in every box of side `2^(k+1) L`."

## The build
All 29 files compile and replay. The second kernel accepts all 38 names, and refuses when I swap one proof or forbid one axiom. All 38 show only the three standard axioms. Our points are taken over, apart from 8.

## Tried to break, couldn't
- **The margin.** One distance for all sizes is the content: each box has its own (proved). For the count of three none works up to 5 (proved).
- **`HeldAt`** can fail: with one phase it's false (proved).
- **4 watts** is true but loose: about 0.51 far apart (Watson's sum).
- **Cost like current to the power p** (by hand): bounded above 3/2. Between 1 and 3/2 the total grows forever, but the pull fades.

## Where our check was wrong
Nothing found here.

## Not checked
A margin for color at small β: known on paper, not in Lean. The step from zeros to poles: one line on paper. The simulation papers. I saw half of U3's report, after my own proofs were done.
