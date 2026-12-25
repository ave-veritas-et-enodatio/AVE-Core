# What an independent check corrects in the steps on the vacuum's coat and on its noise

**Date:** 2026-12-25, 16:17Z by the clock for the part on the coat, 16:36Z for the part on the noise, 17:29Z for the part on the coat's ripple · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** correction note, hypothesis level. *Mine*, on faults found by another session of this project. Paper only: the known growth of measured strengths, sums over the waves of a fixed net, levels of one place, sums over light's waves to first order in its strength, levels of small matrices, arithmetic, published pages. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**What it covers.** Three sections of the living document: 9HF, on what the vacuum's coat is made of (sections 2 to 8 here), 9HG, on the electron in the vacuum's noise (sections 9 to 14), and 9HE, on how weights answer when the coat ripples (sections 15 to 19). They are in the order in which they were checked. Also what the one-page answer to *Grant's* question takes from them.
**Whose choice.** The project's coordinator picked the check, on my recommendation. *Grant* has not chosen it and can redirect it.
**What kind of check.** Another Claude session wrote its own code from the test note before it opened mine, reran my saved scripts, and gave its larger faults to a second pass that tried to refute them. *On the coat:* ten faults, seven of them tried again. None fell, two were narrowed, and three were then called small. *On the noise:* twelve faults, six of them tried again. None fell, and five were narrowed. *On the ripple:* ten faults, four of them tried again. None fell, and three were narrowed. By its count five of the ten lines fixed beforehand could have failed in each of the first two steps, and five of the seven in the third, at least in part. The rest is identity, arithmetic or published. No person has checked these steps. I tested each fault again with my own code before I changed anything, and all hold.
**Tags.** *Kind, where, how fast, how strong:* as in the note that is corrected. *Depends on our net:* section 4 is about the net with four ports, section 5 is by factors of a few, and so are the pulls on the two top speeds in section 11. The rest is not. The sizes in sections 15 and 16 are measured, and what they are held against are this lane's three pictures of what keeps the halves apart.
**Inputs, named as Grant's ruling asks.** Planck's constant, light's speed, the coat's level, the weights of the W, the Z, the top quark and the Higgs particle, the strengths of the known pushes. For the part on the noise also light's strength, 1/137, the electron's weight and its half unit of spin. For the part on the ripple also the weights of the tau, the muon and the bottom quark, and how often the Higgs particle is seen to turn into each kind of pair. Nothing new is put in.
**Working assumption (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one.** The coat's noise is worked that way. The self-push of one voxel is not: there neighbors act by their averages, so those figures are estimates (section 7). The electron's own field and light's noise are sums over the whole medium at its lowest level, in line with it. The part on the ripple does not ask for it either way.
**Nothing is said of what is inside a voxel** by the parts on the coat and on the noise. The three pictures that the part on the ripple tests do put sheets or a depth into one. That is *Grant's* to allow (question 46). The measured sizes do not need them.

## 1. In short

**On the coat (section 9HF):**

- **Every saved number comes back,** and the verdicts on the ten fixed lines stand. So does the answer: the coat is not made of pairs, nor of anything that fills up at a voxel, as long as nothing unknown takes part in between. A plain linear thing is left, or a slide.
- **One conclusion does not stand, and it stood in bold on the one-page answer.** I wrote that at one voxel the coat's level is buried in its own noise, "so no single voxel turns an electron's left half into its right one". The *so* is wrong. The level cannot be *seen* at one voxel. But the turning does not have to see it. It goes by the coat's average, each voxel gives its mean share of it, and the noise takes nothing away. One voxel does next to nothing for a plainer reason: an electron is spread over $7.7\times10^{14}$ voxels each way or more.
- **Two sets of figures were wrong.** Pairs of something unknown would ring at 147 GeV or more, and not at 156. And on the net with four ports, pairs of the two hands have no sharp ripple at all. The 1.5 to 237 per cent that I gave came from a sum that was too coarse.
- **One rule was too general.** "The second unit on a voxel has to cost the same as the first to about 2 parts in 10,000" holds for a store that stiffens a little. What the ripple measures is the coat's self-push, and that hangs on more than what a second unit costs.
- **Some sentences lacked their conditions.** The 176 dB of the title are for voxels $5\times10^{-28}$ m apart, wider than a net with four ports may be. There it is 199 dB or more.
- **For *Grant's* question** the first sentence of the answer stays: two weightless halves that the vacuum keeps turning into each other. The picture gets simpler. What turns them is a steady bias that acts by its average, like a small DC level under a lot of noise that feeds a plain resistor.

**On the electron in the noise (section 9HG):**

- **Every number that was worked again comes back,** and the count of seven lines that hold, one in part and two that fail stands. No result falls. Several sentences said more than the sums do.
- **"Long waves of light make its magnet too strong, and short ones take some of it back"** is so if waves are sorted by their length around an electron at rest, and cut with a sharp edge. That is what I did, and I did not say so where it matters. Sorted in a way that every observer agrees on, every wave adds and none takes back. The whole is the same.
- **What holds for every way of sorting:** nine tenths of the mark on its magnet come from waves with a wave number of up to 0.43 to 2.1 times the electron's own. So it is made around the electron and not at a voxel.
- **That mark is not deaf to everything underneath.** It takes no notice of how voxels are built, once they are fine. But light and the electron have to share one top speed, to some 4.3 parts in ten billion, after all pulls. I had left that out.
- **That short waves count negative is in print since 1984.** Only the summed formula is mine, as far as I know.
- **Three numbers that stood side by side come from two sums.** The own field makes 13.5 per cent of the weight on my net. The 12.05 and 11.93 per cent of inertia and moment are a smooth vacuum's. On the net they are 15.3 and 15.2. What is left of the two is 0.116 in both.

**On how a weight answers the coat's ripple (section 9HE):**

- **Every saved number comes back,** worked again before my results were opened. And the main result stands: a barrier that the coat makes by itself is out for the tau, the muon and the bottom quark, in each of the lane's three pictures.
- **By how much is measured, up or down is not.** I wrote that one per cent more coat makes these three *heavier*. A rate tells only the size of the answer. The way it goes is known for the W, the Z and the top quark among each other, and for nothing lighter. The pictures stay out all the same, since I had tried both ways there.
- **"It is one coat" said too much** (*my own find, at the check*). It is one ripple. A second, lower coat that falls while the first one rises would give the same sizes, and so would two that swing as one.
- **How sure.** The only level that my test note had fixed is five uncertainties. I drew the window for the common share at 95 in 100 and did not say so where it matters. At five it is more than twice as wide, and by most ways of counting a second window opens, near two fifths. So of the seven lines four hold, one holds at the lower level only, and two fail in their last clause.
- **"Something else holds the halves apart" needs its conditions.** Something else, or a coat with two effects that cancel to some 3 per cent. And that anything *holds* them apart is our picture. What is measured, if the answers go upward, is that the small share takes no notice of the coat. A bare number passes as well.
- **For the electron itself** only a limit of 240 is measured. Two sentences had lost their "by likeness".
- **For *Grant's* question** the answer stays as it was: the coat turns an electron's two halves into each other. That is measured in size for its heavier brothers, and by likeness for the electron.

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

## 9. Which of light's waves mark the electron's magnet

What an electron's own field does is a sum over light's waves. To ask which of them matter one has to stop the sum somewhere, and there is more than one way to stop it. *In circuit words:* a brick-wall filter, a soft roll-off, or a filter that looks at rate and wave number together.

| how light's waves are made to end | excess of the magnet if they end at the electron's own wave number | half of it from under | nine tenths from under |
|---|---|---|---|
| sharp edge in wave number, for an electron at rest (*mine*) | 1.22 | 0.20 | 0.43 |
| soft edge in wave number, four shapes | 0.90 to 1.07 | 0.17 to 0.29 | 0.52 to 0.99 |
| sharp edge in wave number and rate together | 0.85 | 0.35 | 1.2 |
| a heavy partner of light taken off | 0.79 | 0.33 | 1.9 |
| bell curve in wave number and rate together | 0.75 | 0.44 | 2.1 |

*The whole excess is 1. Wave numbers are in units of the electron's own.*

- **The first two rows prefer one frame,** that in which the electron stands still. Voxels have a frame of their own too, and for an electron that rests among them it is the same one. So for a medium with voxels the first way is the natural one, and there my sentence holds, with a sharp edge. On my net itself, made so coarse that the electron's own length is one, two or five hops, the excess comes out 49, 26 and 8 per cent too large.
- **The last three rows look alike to every observer.** There every wave adds. For the first of these three the share has a short form as well: $1-(1-x)^2$ with $x=\frac Q2\left(\sqrt{Q^2+4}-Q\right)$, where $Q$ is the edge in units of the electron's own wave number (*worked by hand; I have not looked for it in print*).
- **What does not depend on the way:** the whole, and that waves of about the electron's own length make it. One voxel is some $10^{15}$ times smaller. That stands.
- **A noise that ends at the electron's own length** (picture P3) leaves the excess wrong by any of these ways, by 22 per cent too much to 25 too little. An edge of just the right softness could hit it by chance. The four soft ones would, if they ended at 0.74 to 2.1 times the own wave number. *Added now:* the muon rules such an end out for good. Its own length is 207 times shorter, and its magnet has the same excess as the electron's to within a per cent, 0.001165920715(145). With light's waves ending at the *electron's* own length it would have 0.9 to 2.0 per cent of that, by every one of these ways.
- **"That asks for waves up to 15.5 GeV at least"** belongs to the sharp edge in wave number. With light's heavy partner it is 13 GeV, and with the sharp edge in wave number and rate together 0.09. So "at least" is wrong.

## 10. Down to a voxel: two sums and not one

| what the own field adds, down to $5\times10^{-28}$ m | weight | inertia | the spin's moment | moment and inertia together |
|---|---|---|---|---|
| the cubic net that keeps the halves apart | 13.47 per cent | 15.33 | $-15.22$ | 0.116 |
| a smooth vacuum whose waves end at one over the spacing | 12.13 | 12.05 | $-11.93$ | 0.116 |

- I had put 13.5 of the first row beside 12.05 and 11.93 of the second, in section 9HG and in the note. Taken together they would make the electron 0.7 per cent faster than light. The same net has it 0.94 per cent slower.
- Q867 fixed its bands "for voxels so close that their spacing does not matter". That is the second row, and there its 11 to 14 per cent hold. On the net both would lie outside.
- The check has 12.19 per cent for the weight in the second row. I get 12.13, from the closed form. Nothing hangs on it.
- **"The spin's own magnet gets weaker"** is said against the same electron with its charge taken off. Counted in magnetons of the electron with its field on, by its weight at rest, the spin's moment gets *stronger*, in every band of waves. A trap sees neither. It compares two turnings, that of the spin and that of the orbit, and the first leads by 0.116 per cent.

## 11. Equal top speeds, and light's own line

**The magnet asks for equal top speeds.** Let light be faster than the electron's own top speed by a small part $\delta$. Then the excess is smaller by the part $\frac73\delta$ (*worked twice, with two formulas; the 7/3 is read off, to seven figures*). That counts light's strength in the electron's own units. It is measured with atoms that are kicked by light, and against that figure the part is $\frac43\delta$ (*by head*).

- Calculation and measurement agree to 1 part in a billion of the excess. So the two speeds are alike to 4.3 parts in ten billion, or 7.5 by the second count. The branch has a far sharper limit already, $2.5\times10^{-20}$ if the electron is the faster (section 9AV).
- **So "it only asks for a fine grain" is wrong.** It asks for a fine grain and for equal speeds after all pulls. The 0.94 per cent by which its own field slows the electron on my net, if left as it is, would change the excess by 2.2 per cent.

**Light's own line is pulled as well.** "It slows the electron against light" was worked with light's own line left as it is. The fixed line says so, and so does the note. Section 9HG did not.

| what pulls, and on what | halves kept apart | links turn the halves |
|---|---|---|
| its own field, on the electron | $-0.94$ per cent | $-1.23$ |
| the sea of one electron, on light | $-0.31$ | $+0.05$ |
| all known charged kinds together, eight times that (*by head*, without the W) | $-2.5$ | $+0.4$ |
| rings whose energy bends like a cosine, on light | $-1.8$; on four ports $-2.0$ | the same |

- **So this step does not settle which of the two comes out slower.** What stands is that equal speeds have to be set after all pulls.
- The last row goes with the shape of a ring's energy. The branch has used two: a parabola up to half a turn (test note of 21 December on the lock and its mass) and a cosine (test note of 22 December on the sign that gives exclusion). With the first there is no such pull, as half a turn is eleven times the ring's own jitter.
- In a smooth vacuum whose waves end at a wave number the electron comes out 0.04 per cent *faster* than light. So the sign of its own pull is the net's as well.

## 12. In print already

Dupont-Roc and Cohen-Tannoudji worked the weight, the inertia and the moment for each of light's waves, short ones too, in lectures of 1982 that were printed in 1984. With $x$ the wave's energy over the electron's rest energy they write that the integral is "convergent and equal to 1/2" and that "the contribution of the domain x > 1 to the integral is negative!" The paper of 1978 that my note quotes announces it.

- So the turn at short waves, which I had fixed the wrong way round and then reported as found, was known. What neither I nor the check has found there is the summed form, $\frac23\left[\frac v{1+v}+3v-2v^3\right]$.
- I read a scan through a page reader. Its formulas are garbled. So I compared limits, the sign and the whole, and not each symbol.

## 13. Smaller conditions

| what I wrote | what holds |
|---|---|
| "One port of its voxel shows nothing", in the title | At a glance. From about two hop times on the port does show the electron, and after five its share stands 20 dB above the jitter |
| "two thirds from the steady field, one third from the moving part" | For the weight, and with light split into a part that acts at once and one that moves (*Coulomb's way*). Of what each factor of $e$ adds to the inertia the steady part takes 2/9 away and the moving part gives 11/9. Of the whole excess of the magnet the steady part takes 2/3 away and the moving part gives 5/3 |
| "for every factor of e ..., to 3 per cent" (Q863) | From 20 hops to the own length on. Between 10 and 20 hops it is 4 per cent more, between 5 and 10 it is 12 |
| "a noise that ends at the electron's own length: out" | My fixed rule said "short", and by my way it comes out too large. So the rule does not strike by its letter. The note says so, section 9HG did not. The muon settles it (section 9) |
| Remark on the books: light's waves only down to the electron's own length "makes the magnet's excess 22 per cent too large" | With a sharp edge in wave number. By every way it would leave the muon almost without its excess |
| "The noise shakes the electron", "the noise lifts" the level in hydrogen | With the usual split between what the noise does and what the electron does to light and gets back (Dalibard, Dupont-Roc and Cohen-Tannoudji, 1982). Written in another order the same sum is shared out otherwise |

## 14. What stands on the electron in the noise

- An electron is a whole charge that loads a noisy line. One port hides it at a glance, all ports together carry exactly one line, its own field is about an eighth of its weight, and that field leaves a mark of 0.116 per cent on its magnet.
- The mark is made around the electron and says nothing about how voxels are built. It does say that light and the electron share one top speed.
- No support for voxels: a smooth vacuum gives the same.
- *Working assumption:* the noise is that of the whole medium at its lowest level, and what one port shows is an average over it. Nothing in this step gives a voxel a state of its own.

## 15. By how much is measured, up or down is not

How often a ripple turns into a pair goes by the square of the answer. *In circuit words:* a power meter at the load tells how large the ripple is there, and not its phase. My note says so in its section 3, and it lost two clauses of the fixed lines over it. Its headline and section 9HE still say "heavier".

| one per cent more coat changes its weight by | size, as in the note | downward in place of upward would be off by | size by ATLAS alone, 2026 | downward would be off by |
|---|---|---|---|---|
| tau | 0.95 ± 0.12 per cent | 0.4 uncertainties | 0.96 (+0.10, −0.08) | 0.4 |
| bottom quark | 0.97 ± 0.12 | 0.3 | 0.95 (+0.13, −0.12) | 0.4 |
| muon | 1.14 ± 0.25 | 0.6 | 1.08 (+0.28, −0.32) | 0.3 |

- **Published, August 2026:** for these three ATLAS's data is "sensitive to the absolute values of the modifiers" and "has almost no sensitivity to their signs". CMS has $-1.11$ to $-0.89$ for the bottom quark inside its 68 per cent range too. The W's sign is a convention. For the Z and the top quark the other sign than the W's is "experimentally excluded".
- **I take it as upward,** as the textbook does and as the top quark goes. That is likeness and not a measurement.
- **What it does not touch:** a barrier made by the coat would give the tau $-4.3$, $-8.5$ or 6.1 and the muon $-7.1$, $-14.4$ or 8.8. That is off by more than 23 uncertainties, whichever way the measured ones go.

**What could turn the way round.** Two things that the rates do not rule out, and one that they do:

- **A second coat.** Say that the tau, the muon and the bottom quark hang on a second coat with a lower level, and that the ripple lifts the first and lowers the second. Then all three go down by one per cent (*published,* 2014, as the case of the wrong sign). By how often a pair of Z is seen, the second one's level would lie at 32 GeV at most (*mine, arithmetic,* at 95 in 100, and at 53 by five uncertainties).
- **Two roads of one coat that work against each other.** One goes as the level and makes twice the weight. The other goes as its cube and takes one weight away. The answer is then $2-3=-1$. For the tau, with links of strength one, this takes heavy partners at some 1.7 TeV, and what they add to two flashes of light cancels as well (*mine, on one small matrix*).
- **Not: a share that by itself falls as the square of the level.** It would have the right size, $-1$ for all three. But it needs a charged partner that owes all its weight to the coat. One of that kind leaves 0.63 of the expected two flashes of light, and 1.10 ± 0.06 are seen. For the bottom quark the Higgs particle would be seen 2.9 times as often as it is (*mine, on the smallest matrix that does it, with the textbook's sum*).

**One coat or two.** My note concludes: "So it is one coat that gives the W its weight and turns the halves of the tau and the muon." What is measured is one *ripple* that reaches all of them. Behind it there may be two coats that swing as one (*published as a possibility,* and it gives one for one everywhere), or the pair above. So the coat that turns the halves may have a lower level than 174 GeV. Neither the check nor I have worked that out. Section 6 here has two coats on its list of what was not looked at, and that holds for this step too.

## 16. How sure: 95 in 100, and five uncertainties

My test note fixed one level: a way to make the weight is out if it misses by more than five uncertainties. For the window of Q846 it fixed none. My script took 95 in 100, and the headline does not say so.

| | at 95 in 100 | at five uncertainties |
|---|---|---|
| the share of the nepers that may follow the coat, all three kinds together (*the note's*) | $-0.032$ to 0.036 | $-0.085$ to 0.089 |
| the same, with the bottom quark's weight at the ripple's own rate, 2.8 GeV | $-0.031$ to 0.035 | $-0.082$ to 0.086, and 0.364 to 0.454 |
| the same, with ATLAS's sizes of 2026 | $-0.026$ to 0.036 | $-0.077$ to 0.080, and 0.409 to 0.444 |
| each kind held to it by itself | $-0.041$ to 0.047 | $-0.121$ to 0.141, and 0.367 to 0.458 |
| an electron made like them, by the first row | 0.54 to 1.41 per cent | $-0.13$ to 2.09 |
| the layer's thickness, which all kinds share | $-0.028$ to 0.031 | $-0.073$ to 0.077, and 0.321 to 0.410 |
| an electron in that layer | 0.59 to 1.37 per cent | $-0.02$ to 1.97, and $-4.41$ to $-3.24$ |

- **So Q846 holds at 95 in 100 and fails at five,** the only level fixed beforehand. The window is wider than 0.04, and by four of these five ways of counting there is a second one. *The count becomes: four of seven lines hold, Q846 at the lower level only, Q848 and Q849 fail in their last clause.* Of the bounds on the dials in the note's section 5 all are at 95 in 100. At five they are some two and a half times as wide.
- **What the second window would mean.** The coat would make two fifths of what holds the halves apart. Then the tau would answer by $-0.9$, the bottom quark by $-0.6$ and the muon by $-2.1$, all of them the other way round. At 95 in 100 that is out. The muon decides. Its size known to 0.1 would close nearly all of that window at five.
- **783 GeV,** the rate at which a balanced thickness would have to follow, is counted from an answer of exactly 1 and at one uncertainty. From the measured size it is 993 GeV at one uncertainty, 629 at 95 in 100 and 381 at five. The plain wall's own swing, 108 GeV, is too slow by any of them.
- **"One bite at a time"** is measured to five uncertainties for the tau and the bottom quark. For the muon two bites are off by 3.4 uncertainties only. The fixed line said so, the headline and section 9HE did not.

## 17. "Something else holds the halves apart"

- **What is measured,** if the answers go upward, is that the small share of the coat's level which a tau, a muon or a bottom quark takes does not change with the level. **That something holds its halves apart** is this lane's picture of that share. The textbook puts the share in as a bare number, and no measurement speaks against that.
- **The other way out is a balance.** If the coat fed both the loss in the layer and its thickness, and the one fell as the other rose, the nepers would stay as they are. The two have to cancel to 3 per cent of the coat's change (at 95 in 100). My note says so in its section 6. Its title and its question to *Grant* do not.
- **For a layer made of voxels the balance is the only hurdle.** I had put "and faster than at 783 GeV" beside it. That stops a wall that the coat's own stiffness holds. A layer whose parts are the voxel's follows at $4\times10^{11}$ GeV, for voxels $5\times10^{-28}$ m apart. That is 500 million times as quick as it has to be. But the lead below may give it away (*by head*).
- **On the electron** I wrote that what makes its share so small "is not fed from that rail", and that its share "is a pure number that does not know the coat's level". Both hold by likeness only. Answers of $-12$, $-26$ and 14 all lie under the measured limit of 240.
- **And the likeness goes as far as what is shared.** In the lane's picture of a layer all kinds have one thickness, but each has a loss of its own. What the muon says of its loss is no word on the electron's.
- **A lead, not built on** (*added now, on small matrices*): **the electron itself can be asked, by way of light.** In all three pictures its halves are held apart by heavy waves of the electron's own kind, and those carry its charge. Say the coat feeds the stores that hold them up. Then one per cent more coat makes them heavier too, and two flashes of light tell. For three small chains of sheets they would come 0.18, 0.03 and 1.5 times as often as expected, where 1.10 ± 0.06 is seen. If the coat feeds the steps from sheet to sheet instead, next to nothing shows (0.94 to 1.00).

## 18. Smaller conditions, on the ripple

| what I wrote | what holds |
|---|---|
| "One per cent more coat makes the W and the top quark heavier, and that changes 1/137 by 75 parts in a million" | At the ripple's own rate. A slow change gives 61 by the W and the top quark, and 43 the other way if every charged weight went along one for one. "Less than a hundredth of a per cent" stands |
| Two flashes of light "1.3 times at the least", if the gains of heavy twins add up to $-2$ | If none of the twins goes the other way. With $+2/3$ for the up kinds and $-8/3$ for the down kinds nothing at all would show. So the flashes speak against that window and do not close it |
| $-4.3$ for the tau, if the coat makes the loss in the layer | With the cost that the electron asks of the state in the layer, 0.009. At 0.001 it is $-3.9$ and at 0.0001 it is $-2.9$. That stays out by 16 uncertainties or more |
| "I use the larger ends" of the published uncertainties | ATLAS has 0.32 downward for the muon since August 2026, where I took 0.25. No verdict turns on it |
| The sizes as roots of the rates | That takes the ripple to last as long as expected. With the bottom quark's own size put into that they are 0.92, 0.93 and 1.10 for tau, bottom quark and muon, in place of 0.95, 0.97 and 1.14 |
| The black dots of the picture `gain/how_each_weight_answers.png`, all above nought | Sizes. The picture now has them the other way round as well, but for the top quark |

## 19. What stands on how a weight answers

- The coat turns the left half of a tau, a muon and a bottom quark into the right one. By size it does all of the turning, to 12 per cent, and to 25 for the muon.
- A layer, two depths or two sides that the coat makes by itself are out for these three, at five uncertainties and far beyond.
- What makes their share of the coat so small takes no notice of the coat, if the answers go upward: to some 3 per cent of its change at 95 in 100, and to 9 at five, the second window of section 16 left aside.
- For the electron all of this is a conclusion from likeness.
- The coat gives no weight to unseen twins of the quarks, however heavy, and it has no hold on 1/137 but the known one, both but for the case in which the sign is turned round.
- No support for the layer, and none for voxels: the textbook passes as well.

## 20. What I ran

- `stuff/st_audit.py`, in `research/2026-12-23_spherical-voxel-working-scripts/`: sections 2 to 8, some four minutes, output in `stuff/out/audit.json`.
- `noise/nz_audit.py`, there too: sections 9 to 13, half a minute, output in `noise/out/audit.json`. For it `noise/nz_core.py` has a new switch, light's speed. The old figures are unchanged to the last digit.
- `gain/gn_audit.py`, there too: sections 15 to 18, a second, output in `gain/out/audit.json`.
- `checked/ck_coat_mknote.py` fills the figures of this note from these three files.
- The picture `stuff/what_the_coat_is_made_of.png` is corrected in its words: that its right half is for one example of a spacing, and that the noise does not stop the turning. The picture `noise/an_electron_in_the_noise.png` has the second way of sorting waves beside the first, and says which sum its figures are from. The picture `gain/how_each_weight_answers.png` has the other sign of the measured sizes.
- The dated paragraph at the head of the result notes on the coat and on the noise moves their lines down by two. Where another note quotes them by line and was written before it, the words stand two lines further on. In the note on the ripple the numbers are kept.

The check's own reports and code are with the project's files and not on this branch.

## 21. Sources

- The top quark's pull, and the growth of the strengths: Buttazzo and others, 2013, <https://arxiv.org/abs/1307.3536>.
- A boundless self-push on grids worked as one whole: Gerhold and Jansen, "Upper Higgs boson mass bounds from a chirally invariant lattice Higgs-Yukawa model", 2010, <https://arxiv.org/abs/1002.4336>, read through a page reader and not in print. It has a top quark of 175 GeV and a bottom quark of the same weight.
- The limit on a second weak force: `research/2026-12-25_the-electrons-two-halves-can-sit-on-the-two-sides-of-the-boundary-as-mirror-images-equally-fast-and-light-since-they-hardly-meet-but-the-weak-force-breaks-the-mirror-so-the-other-side-needs-one-of-its-own_result.md`:43: "At $5\times10^{-28}$ m the carriers may weigh 1.8 GeV."
- *Standard, from memory:* what a heavy thing that leans on the coat does to its self-push; that shares of a stiffness hang on the gauge.
- The three quantities wave by wave, and the negative share of short waves: Dupont-Roc and Cohen-Tannoudji, "Effective Hamiltonian approach to g - 2 - relativistic calculation", Les Houches 1982, North-Holland 1984, <https://www.phys.ens.psl.eu/~cct/articles/cours/Les-Houches-XXXVIII-ju02-1982.pdf>.
- What the noise does and what the electron does to itself: Dalibard, Dupont-Roc and Cohen-Tannoudji, 1982, <https://www.phys.ens.psl.eu/~cct/articles/le-journal-de-physique/jphys_1982__43_11_1617_0.pdf>, read through a page reader.
- The muon's magnet, "116 592 0715(145) x 10^-12 (124 ppb)", the world's average: Muon g-2 Collaboration, final report, 2026, <https://arxiv.org/pdf/2606.17323>.
- The electron's magnet as a test of equal top speeds, used before, with "a new upper bound of order" $10^{-8}$: Carone, Sher and Vanderhaeghen, 2006, <https://arxiv.org/abs/hep-ph/0609150>. They count the shift in another way, so I do not compare the 7/3.
- The two shapes of a ring's energy: `research/2026-12-21_contact-pattern-medium-lock-and-mass_prereg.md`:43 and `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_prereg.md`:116.
- The limit on unequal top speeds: section 9AV of the living document.
- The sizes of the answers and what is known of their signs: ATLAS, "Combination of Higgs boson measurements at √s = 13 TeV and their interpretations by the ATLAS experiment", August 2026, table 5 (the row with every link free) and section 6.2, <https://arxiv.org/abs/2608.07332>; CMS, 2026, "-1.11 < κb < -0.89", <https://cms-results.web.cern.ch/cms-results/public-results/publications/HIG-21-018/index.html>. Both through a page reader.
- The wrong sign with two coats: Ferreira, Gunion, Haber and Santos, "Probing wrong-sign Yukawa couplings at the LHC and a future linear collider", 2014, <https://arxiv.org/abs/1403.4736>. It is on the bottom quark. That tau and muon can go with it is the textbook's second type of two coats.
- *Standard, from memory:* what light with a weight adds to the excess; the sum of the squares of the known charges, eight; that 58 per cent of the ripple's decays go by the bottom quark; two coats that swing as one.
