# K1. For the author

The main findings hold. Point 6 is wrong as written, and the first replacement sentence lacks a condition.

**1. Point 1, the first sentence, needs a condition.** In `SU_pair_everywhere` the time side is ℓ = 2^j ℓ₀, the cross-sides are 16·2^j·ℓ, and R runs from 1 to half the remaining side (4ℓ or a doubling). The bound is 108·exp(-σRℓ), so the cost is at least σR minus log(108)/ℓ. No reading can exceed 9, so the theorem is silent until σRℓ passes log 12. Change "at every distance, in closed boxes as large as you like" to: "at every distance up to half the box, once the box lasts long enough in time. The boxes can be as large as you like." Say that this replaces the page's first two sentences and that the last two stay.

**2. Point 6 is the wrong way round.** A filter that blocks the zero sequence keeps the balanced part, as the page says. A relay filter, which passes only the zero sequence, is the opposite (S1 said so). Write: "'Zero-sequence filter' has two meanings, and only the blocking kind fits. Clearer: 'like a wye load without a neutral wire.'"

**3. The three sentences for Grant.** "Lean checked every step: ... the pull ... never fades" credits Lean with too much. Lean bounds the cost; the pull step by step is S1's paper argument. Quarks go unmentioned. Write: "The proof is real, and Lean checked it: in the usual grid model of color, without quarks, if one small box passes a heat test, the cost of holding two color charges apart grows at least in step with their distance."

**4. Point 3 is weaker than what's proved.** In `SU_gap_everywhere` all four sides are equal, and the energy treats them alike, so the direction can be space as well as time (renaming the axes is a paper step). Write: "Any two readings, each on one slice of the grid, lose touch exponentially with the distance between the slices, up to half the box (`SU_gap_everywhere`). Links that run from slice to slice aren't covered."

**5. Point 7 is too hard.** The page says that the proof must use both facts, not that both are enough. Replace "Two facts aren't enough" with "True, but a third fact is needed." Nobody ran the rotations times thirds: write "by our reasoning their thirds freeze, too." Start the new sentence with "If the simulations and our estimates are right,".

**6. The check's own verdicts by label.**
- "In the cousin the same kind of turn never loses its grip" is wrong. The cousin's turns are the same for every field. The page speaks of turns that follow the field, and calls that an estimate itself. Delete the item.
- "The road by one coarse grid hasn't been tried." Your `Refinement.lean` starts on it, and the downloaded 4Y-M project conjectures a refinement bound. Write: "is open."
- "Unless it has millions of them" is S3's estimate. Add: "by our estimate, if the settings form a group, at a stiffness of 30."

**7. "In short" leaves out what the page says.**
- 5: "It belongs in the first line." The page opens with "The full problem is not solved." Delete that sentence.
- 4: add "The page's ledger says so under 'Unpaid'."
- 3: "first sentence" should be "second sentence." Add: "The page's table does say R = ℓ, 2ℓ, 4ℓ."

**8. Points 2 and 9 miss a gain.**
- 2: add "Drop 'from 32 box widths on': the pair bound holds at every distance, and 32 widths is now only the shortest time side."
- 9: only `SU3_pair_explicit` needs 1 percent. `SU_pair_explicit` takes any leak below 2 percent. I compiled the case at 1/250,000 (`K1.lean` in my folder): the pull is at least log 12/512², from a time side of 512 steps on. Add: "`SU_pair_explicit` gives numbers at 1/250,000, too."

**9. "New here" lost its hedge.** Put "as far as we could find" back.

**10. "Its length L"** should be "L, half its width."

Fair as they stand: points 4, 5, 8, 10, 11 and 12, and the credits.

**Not checked:** dates, simulation numbers, other people's proofs.
