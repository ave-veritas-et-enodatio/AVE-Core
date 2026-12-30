# C4. Was the fine-grid limit built in Lean this autumn?

**Short answer.** Yes, a limit was built, but it holds no Wilson loops, so nothing in it speaks of the pull. The page's credits miss a public Lean project with the same leak number, a week earlier. I read files, built nothing.

## 1. "The fine-grid theory was built this autumn": STANDS ONLY IF its limits are named

The theorem is `YangMills.jointExistence`, by OpenAI's models, received by the working group on 27 October 2026. For every closed matrix group with a simple Lie algebra there is one family of Wilson grids in four dimensions, and every sequence of growing boxes has a subsequence with a limit theory. That theory obeys the Wightman axioms, and its stress trace doesn't match any finite combination of free fields.

- **Taken as given:** only that the group is simple. I found no `axiom` and no `sorry` in the solution, and all 9,507 file hashes match. The definitions don't make it trivial: the grid law is Wilson's, and beta grows like the logarithm of 1/spacing.
- **Sense of the limit:** spacing to zero in a fixed box along one chosen sequence, then the box to infinity along subsequences. It covers local fields at separated points, in one selected phase.
- **Missing:** a mass gap, a unique limit, Wilson loops. The assessment lists "Establish the area law for Wilson loops" as open.
- **Checked by:** the working group (Douglas, Jaffe, Nissim and Rajasekaran prepared the assessment), helped by OpenAI's Astra. They write "We do not claim to fully understand the proof yet." On 25 November they repeat: no gap, no unique limit.
- **Objection:** Nielsen (read only through arhancanli's summary) says uniqueness is missing and generalized free fields aren't excluded. The assessment agrees.

**Replace** "The fine-grid theory was built this autumn. The working group's assessment says the construction does not prove a mass gap." **with** "OpenAI's models built a fine-grid theory in Lean this autumn, for every simple compact group. The working group judges that it exists as a limit of Wilson's grid. The limit isn't shown to be unique, and it has no mass gap and no Wilson loops, so it says nothing about the pull. The group doesn't yet claim to fully understand the proof."

## 2. "Da Silva Junior and arhancanli had it first. Both leave the same box test open": STANDS, but incomplete

Box and quantity are the page's own. Their limit 0.058 is a leak of 5.6 percent; the page needs 2.

- **Da Silva Junior** (21 December), `bridge_of_relaxed_proved`: if the test passes for infinitely many periods on all fine enough grids, at bounded physical size, OpenAI's actual theory has a mass gap in the selected phase. The test carries the whole load. No outside reader yet.
- **Arhancanli** (23 December), `mass_gap_of_frequent_test_058`: the same test, but the facts about the limit are assumed, as fields of `Construction`. Only AI referees.
- **Missing: [latticedefect/unified-field-lean](https://github.com/latticedefect/unified-field-lean)**. Folder Dec23 defines `boxDefect` by the page's formula and proves a gap on every larger cube for SU(N) from a leak below 1/80. It has a first-failure theorem too.

**Replace with** "The mass gap from one box, in Lean: da Silva Junior, arhancanli and latticedefect had it first. All use this page's box and leak number, and none shows that it passes on fine grids. Da Silva Junior's version reaches the gap of the fine-grid theory itself."

## 3. "My proof reaches β = 1/250,000": STANDS, but others are far ahead

With the same action, latticedefect states a passing box for SU(3) up to 3/20 (`smallBox_three_twentieths`). Da Silva Junior has 1/100 for every group. [Srivats](https://github.com/bharathsrivats/fisher-lorentz-formalization) states the area law for Wilson loops below 1/12.

**Add** "Others' Lean files reach 3/20 for color."

## 4. "New here: the pull from one box, checked in Lean": STANDS ONLY IF narrowed

Counter-case tried: latticedefect's `flux_slab_of_smallBox` gets an area law from one box, but only for a phase that squares to one (not color), in a slab of fixed thickness.

**Replace with** "New here, as far as I could find: in Lean, one passing box gives color a pull in boxes that grow in all four directions. A two-phase version in a slab of fixed thickness came earlier."

## 5. "yang-mills-vortex notes for the pull, whose structure my proof follows": STANDS

Box shapes and fourth-power step match. It's a 902-page manuscript by Karl Whitford-Pollard, without Lean. Its Theorem 20.307 claims more: Wilson loops of every size.

**Add** "(not refereed; by its own words this part was checked only by the AI that drafted it)".

## 6. December 2026

The four-dimensional gap is open in every source I read, including the [30 November status sheet](https://ncatlab.org/nlab/files/YM-Mass-Gap-Status_2026-11-30.pdf) and [Wikipedia](https://en.wikipedia.org/wiki/Yang%E2%80%93Mills_existence_and_mass_gap). I found no Clay ruling ([Dataconomy](https://dataconomy.com/2026/11/12/nobel-panel-validates-openais-yang-mills-existence-proof/) says the finding isn't one) and no Lean community thread.

## Not checked

The inside of any proof. The latticedefect download was cut off, so I saw only part; its dates are folder names. Quanta's and Woit's pieces: titles only. `/home/user/audit72/tests/C4_same_box.lean` (not run) should show leak = 1 - exp(-D), D being the other repositories' quantity.
