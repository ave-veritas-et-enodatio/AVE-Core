# S2. Prior work and the fine-grid theory

## 1. "New here" (M18): HOLDS IF narrowed

Report C4 cites latticedefect's `flux_slab_of_smallBox` and says color is not covered. That FALLS. Their folder Dec27/ColourClimb has `charged_climbs` for every SU(N), color named: if `boxDefect` is at most 1/16, the charged share is at most (1/15)^(4^k) after k doublings of two sides. The other two sides stay at 2L₀. The same folder has a pull for color on slices of any size at beta up to 1/250 (`string_any_N`). I found there neither one passing box that rules boxes growing in all four directions, nor a proof that counting thirds alone fails. The vortex notes say the latter on paper for two phases and for light.

Replace "New here, as far as I could find: ..." with:
"New here, as far as I could find: in Lean, one passing box gives color a pull in boxes that grow in all four directions, and counting thirds alone fails the test. The latticedefect repository had the pull three days earlier for boxes with two sides held fixed."

## 2. latticedefect (M18): numbers HOLD, one date FALLS

The leak is the page's formula. The gap from one box with leak below 1/80, for every SU(N), is in folder Dec23. The passing box up to beta 3/20 is in folder Dec29, one day before the page.

Sentence: "latticedefect had the same leak number and the gap from one box a week earlier, and on December 29 a passing box for color up to beta 3/20; mine reaches 1/250,000."

## 3. Kanazawa, Tomboulis and Yaffe (M18): HOLDS

Kanazawa's Theorem 2 bounds a loop by the twist of the same periodic box, for any N. Nothing passes to a larger box. 0805.2742 leaves the volume dependence open, and hep-lat/0108017 assumes the decay. One credit is missing: Kanazawa's own note says Borgs and Seiler (1983) had already bounded pairs of straight lines this way, and such pairs are the page's object.

## 4. "One box for all larger ones is from this autumn" (M18): FALLS as worded

Finite-box criteria are old (Aizenman and Simon, 1980). New this autumn is the test by partition functions of closed boxes. Grover (2611.07400, November 5) treats quantum Hamiltonians and the gap only. For the pull, two drafts stand beside the vortex notes: Sussman and Alpöge (SU(2), three dimensions) and SYLforge (four dimensions, color included, boxes of at least 256 steps). The vortex notes share the page's box shapes, so "whose structure my proof follows" HOLDS.

Replace "One box is enough, on paper: ..." with:
"On paper, Tomboulis and Yaffe (two phases), Kanazawa (any number) and Borgs and Seiler (pairs of lines) bound the pull by the twist of the same box. That one box rules all larger ones comes from drafts of this autumn, none refereed: Sussman and Alpöge in three dimensions, SYLforge and the yang-mills-vortex notes in four. My proof follows the last."

## 5. Other numbers (M18)

- 1/12, Srivats: HOLDS, in the same beta. Their README names an earlier one by Eriksson, in a smaller window.
- 5.6 percent, da Silva Junior: HOLDS IF "for boxes of at least 256 steps" is added. arhancanli has 2.2 percent for every size.
- Missing: "On paper the gap at strong coupling is proved for color below beta 3/16 (Shen, Zhu and Zhu, 2204.12737)."

## 6. The fine-grid theorem (M17): HOLDS IF corrected

`JointExistence` asks only that the group be simple. Wilson's weight, the closed four-dimensional grid and Haar measure are the real ones. I found no hypothesis or definition that empties it. Four corrections:

- It is one submission, received October 27, with a second version on November 4.
- In each fixed box the spacing goes to zero along one chosen sequence. Only the growing boxes need a subsequence.
- The coupling may differ from box to box; only its leading logarithm is fixed. So it does not hand over one grid theory in ever larger boxes, as the page's box of fixed size needs.
- The quote reads: "We do not claim to fully understand the proof yet."

Replace the page's sentence with:
"The fine-grid theory was built in Lean this autumn, for every simple compact group. The limit is not shown to be unique, and the working group's assessment finds no evidence in it for or against a mass gap. The theorem says nothing about the pull."

## 7. The O(4) cousin (M19): HOLDS IF "on paper" is added

Theorem 9.2 brings every finer grid to one fixed stiffness and gets a passing box of one physical size. It first needs decay at every fixed stiffness, which color lacks. It is not in OpenAI's Lean files.

Sentence: "For the O(4) cousin the open step is proved on paper, not refereed: every fine grid is brought down to one reference grid, using decay at every fixed stiffness, which is not proved for color."

## Limits

I compiled nothing. Not checked: proofs inside the repositories, commit dates (I used folder names), the 1983 and 1985 papers, the date of Sussman and Alpöge's file.
