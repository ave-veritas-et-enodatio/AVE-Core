# What an independent check corrects in the steps on the vacuum's coat and on its noise

**Date:** 2026-12-25, 16:17Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** correction note, hypothesis level. *Mine*, on faults found by another session of this project. Paper only: the known growth of measured strengths, sums over the waves of a fixed net, levels of one place, arithmetic, published pages. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**What it covers.** Section 9HF of the living document, on what the vacuum's coat is made of, and what the one-page answer to *Grant's* question takes from it. The same check is still to come for section 9HE (how weights answer when the coat ripples) and for section 9HG (the electron in the vacuum's noise). What it finds there will be added here.
**Whose choice.** The project's coordinator picked the check, on my recommendation. *Grant* has not chosen it and can redirect it.
**What kind of check.** Another Claude session wrote its own code from the test note before it opened mine, reran my saved scripts, and gave seven of its ten faults to a second pass that tried to refute them. None fell, two were narrowed, and three were then called small. By its count five of the ten lines that I had fixed beforehand could have failed, at least in part. The rest is identity, arithmetic or published. No person has checked this step. I tested each fault again with my own code before I changed anything, and all ten hold.
**Tags.** *Kind, where, how fast, how strong:* as in the note that is corrected. *Depends on our net:* section 4 is about the net with four ports, section 5 is by factors of a few. The rest is not.
**Inputs, named as Grant's ruling asks.** Planck's constant, light's speed, the coat's level, the weights of the W, the Z, the top quark and the Higgs particle, the strengths of the known pushes. Nothing new is put in.
**Working assumption (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one.** The coat's noise is worked that way. The self-push of one voxel is not: there neighbors act by their averages, so those figures are estimates (section 7).
**Nothing is said of what is inside a voxel.**

## 1. In short

- **Every saved number comes back,** and the verdicts on the ten fixed lines stand. So does the answer: the coat is not made of pairs, nor of anything that fills up at a voxel, as long as nothing unknown takes part in between. A plain linear thing is left, or a slide.
- **One conclusion does not stand, and it stood in bold on the one-page answer.** I wrote that at one voxel the coat's level is buried in its own noise, "so no single voxel turns an electron's left half into its right one". The *so* is wrong. The level cannot be *seen* at one voxel. But the turning does not have to see it. It goes by the coat's average, each voxel gives its mean share of it, and the noise takes nothing away. One voxel does next to nothing for a plainer reason: an electron is spread over $7.7\times10^{14}$ voxels each way or more.
- **Two sets of figures were wrong.** Pairs of something unknown would ring at 147 GeV or more, and not at 156. And on the net with four ports, pairs of the two hands have no sharp ripple at all. The 1.5 to 237 per cent that I gave came from a sum that was too coarse.
- **One rule was too general.** "The second unit on a voxel has to cost the same as the first to about 2 parts in 10,000" holds for a store that stiffens a little. What the ripple measures is the coat's self-push, and that hangs on more than what a second unit costs.
- **Some sentences lacked their conditions.** The 176 dB of the title are for voxels $5\times10^{-28}$ m apart, wider than a net with four ports may be. There it is 199 dB or more.
- **For *Grant's* question** the first sentence of the answer stays: two weightless halves that the vacuum keeps turning into each other. The picture gets simpler. What turns them is a steady bias that acts by its average, like a small DC level under a lot of noise that feeds a plain resistor.

## 2. The noise does not stop the turning

At one voxel the coat's level lies far under the coat's own noise, and I concluded that one voxel cannot turn a half over. That would be so if the coat had to get over a threshold. It does not. It acts in proportion to its value at each place. *In circuit words:* put 1 V under 1,000 V of noise on a resistor. A scope on that node will not show you the volt, and the mean current is still what 1 V drives.

**Tested** on one place with the two halves of an electron and one swing of the coat, its steady level and its noise, solved as one state:

| the coat's noise over its level | how fast the halves turn into each other, over the rate without noise |
|---|---|
| 0.1 | 1 |
| 1 | 1 |
| 10 | 1, to better than 1 part in $10^{13}$ |
| 30 | 1, to better than 2 parts in $10^{13}$ |

- For an electron that stands on its place this is exact (*arithmetic*). For one that moves there is a rest that goes by the square of the coat's grip, and that is a few parts in a million million (*by head*).
- **So each voxel gives its mean share,** the level times the grip times the part of the electron that is there, with noise or without.
- **That share is tiny because the electron is large.** It is spread over its own length in all three directions. That is $7.7\times10^{14}$ voxels each way for a spacing of $5\times10^{-28}$ m, $1.1\times10^{16}$ for $3.5\times10^{-29}$ m and $2.4\times10^{22}$ for the Planck length. This would be so if the coat had no noise at all.
- **What the figure in dB does say:** how far the coat's level lies below the voxel's own scale. That is the known question why the level is so low, in other words. It says nothing new about an electron.
- **What stands:** at one voxel the coat points any way at all, no reading there shows the level, an average does, and to blot the level out at one voxel costs 396 eV, or less if voxels are closer than $5\times10^{-28}$ m.

## 3. Pairs of something unknown

The top quark has to sit in the same coat. I had taken its pull on the coat from its weight by the plain formula, which gives 0.991. Published, with what the strong push adds taken out, is 0.933, and the rest of my own note uses that. The pull goes into the ripple by its fourth power. And I had left something out, and said so: strands that carry the weak label load the weak push. Too many of them, and it is boundless before the voxel's scale is reached.

| voxels apart by | 80 strands, as I wrote | 80 strands, with the published pull | 120 strands | most strands that the weak push bears | the least ripple up to there, their load counted | the least ripple if the parts weigh over 100.8 GeV |
|---|---|---|---|---|---|---|
| $5\times10^{-28}$ m | 155.7 GeV | 141.1 | 138.9 | 35 | 149.1 | 187, with 6 strands |
| $3.5\times10^{-29}$ m | 156.1 GeV | 141.2 | 139.4 | 32 | 148.9 | 186, with 5 strands |
| the Planck length | 157.9 GeV | 141.8 | 140.9 | 24 | 147.3 | 174, with 3 strands |

- **"156 GeV or more, whatever their number of strands"** becomes 147 GeV or more, for as many strands as the weak push bears. Without that limit more than some 90 strands would come under 140.1 GeV, which my own rule still lets pass. The check has 34 strands in place of 32 for the second spacing. Nothing hangs on it.
- **"186 or more"** for parts over 100.8 GeV becomes 174 or more.
- **So pairs stay out,** by the ripple and by the label. The margin is smaller, 22 GeV where I had 31.
- **"Its parts weigh 62.6 GeV"** is the plain count, a ripple at twice the gap. My own top quarks break that rule once all known pushes are counted: 280 GeV against a top quark of 245. So that figure belongs to the plain picture only. The verdict rests on the table.

## 4. Pairs of the two hands on the net with four ports

My sum ran over 24 points each way, evenly spread, and never came near the place where light's wave has no energy. In such a sum the lowest loose pair lies above twice the gap by the coarseness of the sum alone, and the "ripple" I gave sat just under that false edge. With finer sums it slides down. With the points crowded where it matters, it is gone.

| gap, in hops | "ripple" above twice the gap, 24 points each way | 48 points | 72 points | points crowded at the zero | where loose pairs answer most, over twice the gap |
|---|---|---|---|---|---|
| 1 | 1.5 per cent | 0.4 | 0.2 | none | 1.5 to 1.6 |
| 0.3 | 11 per cent | 2.9 | 1.3 | none | 1.9 |
| 0.1 | 62 per cent | 20 | 10 | none | 2.2 to 2.7 |
| 0.03 | 237 per cent | 130 | 75 | none | 3.7 to 4.2 |

- **So on that net such a coat has no sharp ripple.** Where it would ring, its pairs already come loose. *In circuit words:* a tank with a low Q, tuned well above twice the gap.
- **What stands:** Q850 fails in this case, such a coat never rings below twice the gap, and the verdict on pairs.

## 5. What one voxel may and may not do

How hard a stuff pushes on itself hangs on two things: what the second unit costs, and how easily it goes in. I had spoken of the first only. For a thing of fixed length, such as a pointer that turns in four directions, the self-push is $22.6\,r/(1+r)$, if the second unit costs $r$ times as much as the first.

| the second unit costs, over the first | self-push of a thing of fixed length | it would ring at, for voxels $5\times10^{-28}$ m apart |
|---|---|---|
| nothing | 0 | 126 GeV |
| the same | 11.3 | 201 |
| 5/3, a voxel that turns | 14.1 | 202 |
| no second unit goes in | 22.6 | 202 |

- **So equal cost is neither enough nor needed.** The 2 parts in 10,000 are the self-push divided by 45.6. That holds for a coil and a capacitor with a small bend, and for that only. For a thing of fixed length to pass, the second unit would have to cost next to nothing, at most 0.24 per cent of the first.
- **What is measured, and stays:** the coat's self-push at the voxel's scale is $-0.004$, and $-0.006$ to 0.002 with one input moved at a time. A voxel that turns has 14 and one with room for a single load 23. They are out for that, and not for what their second unit costs.
- Bends of a higher order than the first do not show in the ripple. So "linear" is said of the first bend only.

## 6. Conditions that were missing

| what I wrote | what holds |
|---|---|
| "at one voxel its level lies 176 dB under its own noise", in the title and in other places by itself | For voxels $5\times10^{-28}$ m apart. With four ports they may be $3.5\times10^{-29}$ m apart at the most, by the estimate of section 9Z. There it is 199 dB, and 326 at the Planck length |
| "not made of pairs", "nor of anything that fills up at a voxel", in the title and in the summary | If nothing unknown takes part between 174 GeV and the voxel's scale. One heavy unknown thing that leans on the coat could take 0.21 off its self-push near 174 GeV. Then a voxel that turns would pass, with 125 GeV in place of 203. The step says so in its inputs and near its end, and not where it matters most |
| "an average over 130 million voxels each way" | That is the width of an average with soft edges, in space and in time. A plain box in space and time needs 425 million a side, and one read at a single moment 605 million |
| "The top quark's trembling makes 30 per cent of its stiffness. The rest is there at the voxel's scale already" | The W and the Z tremble too, and I had left them out. With them it is 10 or 18 per cent, by two usual ways of keeping the books (*gauges*). So the split is no measured thing. That the coat is a stuff of its own only gets stronger |
| "To 0.1 GeV it", the top quark's weight, "would say how fine the voxels of a linear coat can be" | Only with the strong push known to 0.00027, some three times better than now. Today that alone moves the weight asked for by 0.33 GeV. And from $10^{14.5}$ GeV up to the Planck scale the weight asked for moves by only 0.2. Also, the two measured weights are not of one kind: the first is a dial in a simulated collision, the second follows from the rate |
| "A mirror alone keeps the electron's two halves equally fast enough only if it weighs under $6.3\times10^{7}$ GeV (section 9DI)" | For voxels of the Planck length. At $5\times10^{-28}$ m that section has 1.8 GeV. So the two leads exclude each other all the more |
| 126.4 GeV for a linear coat and 203 for a stiff one, $5\times10^{-28}$ m apart | That takes $\hbar c$ over the spacing as the voxel's scale. For the net with four ports it is 3.6 times that, to first order. It moves 126.4 to 126.8, 203 to 199, and the top quark asked for from 171.9 to 171.7 |
| *(left out of the living document)* | A coat that is strictly linear at the voxel misses the measured ripple by 1.3, 2.2 and 3.3 uncertainties for the three spacings, with the top quark's direct weight. By how often it is made it is 0.3, 0.9 and 1.7. So the finer the voxels, the worse it fits |

**Not looked at, by me or by the check:** a new strong push whose ripple is light because its growth nearly stops, and two coats side by side. The first is a slide's cousin and also no matter of the voxel.

## 7. The working assumption

- **The noise** of the coat is that of the whole medium at its lowest level, all voxels as one state. What one voxel shows of it is an average. That is in line with the assumption.
- **The self-push of one voxel** lets neighbors act by their averages, so it goes against the assumption, as an estimate. The figures 14.1 and 22.6 carry that. The verdict does not: anything over 2 looks alike from far away.
- **What work without averages says.** *Published:* grids in four dimensions, each worked as one whole, with a boundless self-push on every point (Gerhold and Jansen, 2010). There "the largest Higgs boson mass is indeed obtained at infinite bare quartic coupling constant, as expected", and it is about 630 GeV on a grid as fine as 1,500 GeV. My growth gives 509 GeV for that grid. That is where it is worst, since there the push is still strong all the way. Carried over to voxels $5\times10^{-28}$ m apart, the difference lifts my 203 GeV to 209, and to 205 with the net's own scale of section 6 (*mine, a rough estimate*). Out stays out.

## 8. What stands

- Pairs of top quarks, pairs of something unknown, a scaled copy of the strong force's pairs, and anything that fills up at a voxel are out, by the rule fixed beforehand and with the condition above.
- What is left, as candidates and no finding: a plain linear thing with four numbers on every voxel, or a slide of something stiffer.
- Why the coat's level is so low is as open as before. And this is no support for voxels.

## 9. What I ran

- `stuff/st_audit.py`, in `research/2026-12-23_spherical-voxel-working-scripts/`: everything above, some four minutes, output in `stuff/out/audit.json`.
- `checked/ck_coat_mknote.py` fills the figures of this note from there.
- The picture `stuff/what_the_coat_is_made_of.png` is corrected in its words: that its right half is for one example of a spacing, and that the noise does not stop the turning.

The check's own reports and code are with the project's files and not on this branch.

## 10. Sources

- The top quark's pull, and the growth of the strengths: Buttazzo and others, 2013, <https://arxiv.org/abs/1307.3536>.
- A boundless self-push on grids worked as one whole: Gerhold and Jansen, "Upper Higgs boson mass bounds from a chirally invariant lattice Higgs-Yukawa model", 2010, <https://arxiv.org/abs/1002.4336>, read through a page reader and not in print. It has a top quark of 175 GeV and a bottom quark of the same weight.
- The limit on a second weak force: `research/2026-12-25_the-electrons-two-halves-can-sit-on-the-two-sides-of-the-boundary-as-mirror-images-equally-fast-and-light-since-they-hardly-meet-but-the-weak-force-breaks-the-mirror-so-the-other-side-needs-one-of-its-own_result.md`:43: "At $5\times10^{-28}$ m the carriers may weigh 1.8 GeV."
- *Standard, from memory:* what a heavy thing that leans on the coat does to its self-push; that shares of a stiffness hang on the gauge.
