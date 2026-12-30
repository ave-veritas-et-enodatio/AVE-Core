settled once these wordings are in

The theorem holds as math. Where no zeros come near, the logarithm of a box sum is smooth and bounded, so a leak that is tiny on one stretch of β can't jump on the next. The cost: each stretch raises the box side to about its fifth power, so no useful size follows.

**1. Page, row 3, evidence: old number, wrong color.** "More than 0.15 away" is from 2010. The page's own second link (1112.2734, Fig. 3, read off the plot) has 0.15 at 4 cells and 0.12 at 6. My dice agree at 4. Write:
"For three phases I found only boxes 4 cells wide: about 0.10 to 0.12, near β = 5.55 (https://arxiv.org/abs/0710.5771), so no trend. For two phases it's 0.15 at 4 cells and 0.12 at 6 (https://arxiv.org/abs/1112.2734), and the authors expect it to settle above zero. For light it falls to 0.0001 at 20 cells (https://arxiv.org/abs/1202.2109). These boxes have equal sides. The test also needs the short box, L by 2L by 2L by 2L."
For that box and three phases, hep-lat/9107002 has about 0.045 at L = 4, outside its authors' confidence limit. So the evidence speaks neither way.

**2. Page: "By the pole theorem, that could only fail where poles close in."** The theorem covers only the first failure. Light is expected to fail at every β above 1.0113 with no poles near. Write: "could only begin to fail at a β where poles close in."

**3. Page: from "their distance from the real β is a stability margin" to "walk onto the real β first."** The box sum is positive at real β, so no pole of a finite box gets there. A builder would also expect ringing, or a gain margin. Write:
"β is a setting and not a frequency, so this is no gain or phase margin, and no pole of a finite box reaches the real β. The theorem says: turn β up from zero. At the first β where all the boxes 2, 4, 8 and so on fail, poles come as close as you like, in boxes as large as you like. Poles can also close in while color stays held, as expected for five or more phases."
`Margin.lean` says "cannot let go quietly", too. Zeros and poles are the same points, by one line of calculus that isn't in Lean.

**4. Page table: "or there is a first β on which poles of the box's response close in".** Lean doesn't say it's the first such β. Write: "or it is held up to some β, and at that β poles of the two test boxes close in". The README's "a first coupling at which zeros" needs the same.

**5. Page: "I found no earlier version of the pole theorem".** Write:
"The pole theorem is a known idea in a new setting. Penrose and Lebowitz (1974) spread a gap through a zero-free region for lattice gases, and remark that β works as well. Dobrushin and Shlosman (1987) tied zeros to dying off for classical spins. Meurice (https://arxiv.org/abs/2612.06189, December 2026) proposes this road for color. New, as far as I could find: the leak number as what spreads, the pull, and Lean."

**6. Page: "Lean now holds three ways to finish."** Each is at least as strong as its result. Write: "Lean holds three conditions that would be enough. None is known to be easier than the open step. Only the first answers it. The other two give no size in meters."

**Couldn't break.** The definitions cover both test boxes. 1.0113 is right.

**Our check** came before the pole theorem.

**Not checked.** I know the 1974 and 1987 papers only secondhand. A preprint (preprints.org 202611.1282) claims a passage from zeros to the gap for every compact simple group. I saw only its abstract. For two phases in the short box at L = 4 my dice hint at 0.07 to 0.09, not firm.
