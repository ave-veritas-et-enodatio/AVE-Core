# Sheet N: numbers, scripts, and whether the page agrees with itself

Files here: `result.md` (the page), `questions.md` (questions and expectations, fixed before), `scripts/` (six programs and their outputs in `scripts/out/`; they've been run again and come out the same, byte by byte, so don't just run them).

1. Go through every number in `result.md` and find it in an output or work it out yourself. List each that's missing, rounded wrongly, or stands for something else than the page says.
2. Read the six programs line by line. For each: does it compute what its headline and the page say? Look for conditions built in (a check that can't fail, two "ways" that are one way, a formula used outside where it holds). In particular:
   - s2: is the "cheapest state without links" really the cheapest? What does "waves longer than w" mean for a grid of spacing w? Is light = two plain waves fair for the count and for the cost?
   - s3: does it test links, or disorder made on one side alone? What would a test on links be, and does the claim hold there?
   - s4: is "one part alone reads pure noise, whatever is kept in the whole" shown for anything but this code?
   - s5: is "at most 1/4" a limit of the way of reading chosen, or a general one? Try other ways to read A and to act on B.
   - s6: check the formula for the spread of lines from the start, the count, and "nearly all of it because both sides know the whole number". Is the comparison with 13 to 37 nats one with something measured, or only the size put in again?
   - s1, bridge: the formulas are used at the largest distance; do they still hold there? The black hole limit: which rule of thumb, which L, and is "about 1 in 10^23" the same thing in the text, in the table and in the output?
   - s1, horizon: which steps make the ratio 1 by definition?
3. Does the page contradict itself? Compare "In short", the tables, "What I expected and what came", "Soft spots" and "For the map". Sentences that say more than their table does, words that change their meaning (link, cut, comes out, put in, exact, price), reasons that don't carry what they stand for. Look hard at: "Why this kind has no state of rest and ours has one: it counts by surface, ours counts by volume"; "None of them can strike links on a board"; "One more of them across a cut costs at least kT ln 2"; "strikes everything without a board"; "This count doesn't know how a wall law is tied to bending, so the two together could fix it"; "12 of 13" and "8 of 13" against the line-by-line table.
4. The energy ledger: does each row balance (in = stored + out), and is the payer named right?
Rank what you find by how much it changes what a reader thinks.
