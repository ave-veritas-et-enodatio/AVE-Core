# What sets how thick the coat is, and with it how light the electron is? A layer between voxel and gap in which the medium is neither. Definitions and tests

**Date:** 2026-12-25, 06:47Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Nine lines, Q578 to Q586 (this lane keeps the Q500s). **None is worked by script at this commit;** section 8 says what is known or expected by head. Paper only: states of rest of a medium on a fixed repeat, waves on fixed sheets, arithmetic on published measurements. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the layer on the boundary between voxels and gaps, how thick it is at rest, and how much of a wave gets through it. *Where:* bulk, alike at every voxel. *How fast:* at rest. *How strong:* large signal for the medium, which goes all the way from voxel to gap; small signal for the wave. *Depends on our net:* that the necks thicken the layer does not, the sizes do.
**Inputs, named as Grant's ruling asks.** **Planck's constant, which ties a wave's level to its beat.** Also the electron's weight, the level of 174 GeV of what joins its two halves (*standard*), and one top speed for both halves, for now set equal by hand (question 89 is open).
**Put in by hand:** the strand of section 9DI with its two steps, a medium that one number describes at each place, an energy with three states of rest, the dials named in section 3, **and that something hides the twins,** or that they never arise. Nobody has shown either in three dimensions (section 9HC).
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

**The last result (section 9DI) left the electron light because its two halves sit on the two sides of the boundary between voxel and gap, each some 12 sheets of a coat away from it, and hardly meet. That depth was put in by hand. It was also a touchy setting: one per cent more store changed the weight 3.7-fold. What in the medium could set the depth, and set it firmly?**

*Grant has not chosen this step.* It belongs to the option I recommended on a card of 2026-12-25, 06:23Z. I have started it while that card is open, and *Grant* can redirect it.

It takes up three things of *Grant's:*

- The coat, 2026-12-24, 04:49Z: "would evenly coat every single voxel and port out there, right? So it would be continuous."
- The steady push, 2026-12-24, 19:13Z: "that pressure of another one starting to form could always be there." And at 19:14Z: "Feels like this should map pretty cleanly to cavitation."
- The question that leads all of it, 2026-12-25, 01:48Z: "what is an electron".

As the cause of a small difference between voxel and gap the steady push had to act on one side only (section 9DA). Here it gets another job, and acts on both sides alike: it says how thick the layer between them is.

**Two neighbor lanes** keep the label, the strands and what hides the twins (sections 9HB, 9HC), and whether voxels can make a coat of loads by themselves (sections 9GE to 9GG, and its test note of 06:17Z today). This note keeps the layer's thickness and what it does to the electron's weight.

## 2. Words

- **Voxel, gap, boundary.** The boundary has two sides. One is called voxel and the other gap. Nothing is said about what either is inside.
- **The between state.** A state of the medium that is neither voxel nor gap. It takes no side.
- **The layer.** A skin on the boundary in which the medium is in the between state. It is what this lane has called the coat. It runs on through every port.
- **Its two faces.** Where the medium goes over from the between state to voxel, and to gap. The electron's left half sits at the one and its right half at the other.
- **Cost, $\delta$.** How much more energy a piece of medium holds in the between state than as voxel or gap, over the size $u$ of the medium's own energy (section 3).
- **Edge, $1/b$.** The length over which the medium goes over from one state to the next.
- **Neper.** A loss by a factor of 2.72.
- **Nepers per edge, $p$.** How much a wave of the electron's loses when it crosses one edge length of the layer.
- **Touchy.** By how many per cent the electron's weight changes when one dial changes by one per cent. The last step's store had some 130.
- **Strand, store, port step, through step, joint, twin:** as in section 9DI. The **joint** sits in the middle of the layer. It takes up the weak label and has a level of 174 GeV.

## 3. Two media

One number $\varphi$ says what the medium is at each place: $+1$ voxel, $-1$ gap, $0$ between. Voxel and gap count alike in the energy, and that is what keeps the two halves mirror images.

- **The plain medium.** Its energy for each volume is $u\,[\,(\nabla\varphi)^2/b^2+(\varphi^2+\delta)(1-\varphi^2)^2\,]$. The first part makes every change cost something, the second has three states of rest. Between them stands a hump of $0.148\,u$. *Standard, from memory:* Christ and Lee used this form in 1975. Two dials: the edge over the voxel's radius, $1/bR$, and the cost $\delta$.
- **A medium with a ripple of its own.** Its energy is $(\nabla^2\varphi)^2+(g_2\varphi^2-g_0)(\nabla\varphi)^2+(\varphi^2-1)^2(\varphi^2+f_0)$ with $g_2=4\sqrt{1+f_0}+g_0+0.01$. *Published* for mixtures of oil, water and soap. There $\varphi$ says oil or water, and the between state is the one in which the two are mixed finely. With $g_0=3$ and $f_0=0$ it holds the four-port net by itself as a state of least energy against small changes, at a repeat of 12.56. The repeat is the edge of the cube that holds eight voxels, so a voxel's radius is 2.72 there. Two dials: $g_0$, how strongly it wants to ripple, and $f_0$, the cost.

**The wave.** The strand of section 9DI, with sheets of one thickness, a port step of 0.1 and a through step of 0.5 hop. Its store follows the medium: $4+1.4\,\varphi$ hops, so that it ends at 5.4 in a voxel, as in section 9AM, and at 2.6 in a gap. A half sits where the store is 4.8 or 3.2, so at $\varphi=\pm0.571$. In the middle of the layer the wave loses a factor of 3 from sheet to sheet, which is 1.10 nepers.

## 4. The picture, by head

- **Two faces push each other apart, and the cost pulls them together.** Each face has a tail that reaches into the layer, and the push falls off as fast as the tail. So the layer rests at a thickness that grows only as the logarithm of one over the cost. *Standard:* ice keeps a skin of water a little below its melting point for this kind of reason. *Published:* the walls in ordered alloys fill with the disordered state in this way as they near their change.
- **So the electron's weight is a power of the cost:**

$$\frac{\text{weight}}{174\ \text{GeV}}\approx\frac{1.3}{\sqrt p}\left(\frac{\delta}{0.15}\right)^{p}.$$

- **That needs no very small number.** The electron asks for 2.9 parts in a million. With $p=4$ a cost of 0.7 per cent does it, with $p=3$ one of 0.24 per cent, with $p=2$ one of 0.03 per cent.
- **In words:** the electron is light because the medium is not far from the between state everywhere. That is *Grant's* medium held just short of cavitating, and the electron's weight reads off how far short.
- **On the four-port net the boundary itself thickens the layer.** At every neck the boundary bends one way along the neck and the other way round it. A face that moves off the middle then loses area, on either side. So the faces' own pull drives them apart. The layer rests only if the between state costs at least

$$\delta_{\min}\approx\frac{0.614}{(bR)^2}\left[\ln\frac{(bR)^2}{0.42}+1\right],$$

a few per cent more for thick layers. With less the between state eats up voxels and gaps.
- **So there is a lightest electron,** and it is set by the edge over the voxel's radius: in the formula above $\delta$ cannot count for less than $0.615/(bR)^2$.
- **There is a real film that does this.** In thin crystals of bismuth selenide the waves on the two faces have no weight when the crystal is thick. When it is thin they reach each other through it and get one: 252, 138, 70 and 41 meV for two, three, four and five layers, and none that could be seen for six (*published*, Zhang and others, 2010). An electron in this picture is the same thing in the vacuum's own layer.
- **What keeps the halves equally fast** is not changed by any of this. The layer is alike on both sides by its make. The weak force still breaks that (section 9DI).

## 5. What the layer has to be able to do

- Stand at one thickness on a boundary full of necks, without that thickness being put in.
- Make the electron light without a very small number being put in.
- Not be touchy.
- Be thick everywhere. If it had thin spots, the electron's weight would leak there and nowhere else.

## 6. When it stands and when it drops out

Fixed beforehand. **The medium sets the depth, on paper,** if at least one of the two media meets all three:

- The layer stands on the four-port net with no thickness put in, and the electron's 2.9 parts in a million are reached with no pure number under 1/100 or over 100 (Q579 and Q580, or Q583).
- One per cent on any one dial of the medium changes the electron's weight by less than a third (Q582, or Q584).
- The thickest place of the layer is at most 1.5 times as thick as the thinnest (Q581, or Q583).

**It is a trim by another name** if the first holds only with a number under 1/1,000. **It drops out** if the layer runs away or closes at every cost, in both media.

## 7. How it is calculated

- **Flat.** The plain medium has a closed form: $\varphi=\sqrt\delta\,T/\sqrt{1+\delta-T^2}$ with $T=\tanh(b\sqrt{1+\delta}\,h)$ at a distance $h$ from the middle. The strand's sheets lie at $b\,h=(s-\tfrac12)\,1.0986/p$. Their stores follow $\varphi$. The weight is worked with the scripts of section 9DI, for the cut strand with its twins taken out.
- **On the net.** The medium on a grid over one repeat of the four-port net, with voxel and gap changing places from one repeat to the next. It is brought to rest at a given amount of between state, and the cost that holds it there is read off. That way states past the smallest cost can be followed too. $R$ is half the distance from voxel to voxel.
- **The leak on the net.** From points spread evenly over the middle of the boundary I follow the normal to both faces, and work the loss along it with sheets of one thickness. The weight is the mean over the boundary. The factor in front is taken from flat layers.
- **With a ripple of its own.** The same with that energy, for repeats around 12.56, to find the one of least energy.
- **A second way.** The flat layer once from the closed form and once by bringing the medium to rest. The net on a finer grid. For the published medium two other nets whose repeats are also published, 7.88 for the one with six ports and 10.08 for the one with three.
- **The strands' own sea.** A stack of sheets with one store all through, half filled, on the endless four-port net: energy for each voxel and sheet as a function of the store.

## 8. Known or expected by head before this note was fixed

- **Q578** I have worked by head, and it could hardly fail. It tests my scripts.
- **Q579** to **Q582** follow from the formulas above, which treat the boundary as if it were bent alike everywhere. It is not: at its flat points it does not bend at all, and at its necks 1.7 times the mean. How much that matters I have only guessed.
- **Q583.** The repeat is published. The place of the faces and the evenness I have from a rough wave that has the net's shape.
- **Q584** is a guess.
- **Q585.** The sign is a theorem: the lowest energy of anything, worked against a dial that enters it plainly, always curves downward. The size is a guess within a factor of 10.
- **Q586** is *arithmetic* on published clocks.

**So the risk lies in Q579 to Q584.**

## 9. The lines, fixed before any is worked by script

- Q578: "a flat layer in the plain medium: the electron's weight goes as a power p of the cost, and p is the number of nepers the wave loses over one edge: for p = 1, 2, 3 and 4 the slope of ln weight over ln cost between costs of 0.0001 and 0.01 is p to within 4 per cent; the electron's weight comes at a cost of 3e-7, 0.00027, 0.0024 and 0.007, each within a factor of 1.5"
- Q579: "on the four-port net the layer stands only above a smallest cost: 0.044, 0.021 and 0.0125 for an edge of 1/10, 1/15 and 1/20 of a voxel's radius, each to within 25 per cent; below it the between state eats up voxels and gaps"
- Q580: "so there is a lightest electron, and ours is within reach: with p = 4 for every edge narrower than 1/10 of a voxel's radius (1/8 to 1/13), with p = 3 narrower than 1/17 (1/13 to 1/22)"
- Q581: "the layer is thickest where the boundary is most bent and thinnest at its flat points: at the electron's weight, for p = 4 and an edge of R/15, thickest over thinnest is 1.05 to 1.35, and the boundary as a whole leaks 1.1 to 2.5 times as much as it would if it were everywhere as thick as on average"
- Q582: "the plain medium's layer is not touchy: at the electron's weight, for p = 4 and an edge of R/20, one per cent more cost makes the electron 10 to 20 per cent heavier"
- Q583: "the medium with a ripple of its own, at g0 = 3 and f0 = 0: brought to rest on the four-port net it has its least energy at a repeat of 12.56 to within 1 per cent, and that energy is below a medium all voxel or all gap; the electron's halves sit 0.2 to 0.35 of a voxel's radius off the middle, and the thickest place of the layer is less than 1.2 times the thinnest"
- Q584: "that layer is not touchy either: with sheets thin enough for the electron's weight, one per cent more g0, the net free to find its repeat again, changes the weight by less than 20 per cent, and so does a cost f0 of 0.01"
- Q585: "the strands' own sea counts against the between state: a half-full strand costs more at a store of 4 than on the average at 5.4 and 2.6, by 0.02 to 0.2 hop for each voxel and sheet"
- Q586: "clocks: as the Earth goes nearer to the Sun and back, the cost follows the Sun's pull, in units of the depth of its well over c^2, by less than one part in a million; a medium whose between state takes over at a black hole's edge, and that nears it in step with the depth of the well, would show a million times that or more, so this layer is not what gives way there"

**What each outcome would show.** Q578 failing: my scripts or my formula are wrong. Q579 failing by a layer that never stands: the plain medium is out on any net with necks. Q579 or Q580 failing in size: the necks matter more, or less, than their mean. Q581 failing: the electron's weight is made at a few thin spots, which would be another picture. Q582 and Q584 failing: the depth is as touchy as before, and nothing is gained but a name. Q583 failing in the repeat: I have the published medium wrong. Q585 with a large size: the sea alone would close the layer, unless the medium is far stiffer than one strand.

**To be reported and not tested:** what the same layer does to the other eight weights and to the neutrinos; how hard light and the sea pull the faces together; how much the faces tremble; whether a layer in a medium with a ripple can rest at several thicknesses; how the numbers compare with the film of bismuth selenide.

## 10. What it cannot show

The electron's weight as a number: the cost, the edge and the nepers are dials, and one of them has to be set. What the between state is. What the joint is and why its level is 174 GeV. What hides the twins, or keeps the two halves equally fast once the weak force is in. That a voxel is a place where a number is $+1$. And why the medium has three states at all.

*A mark against, known beforehand.* In the published medium flat layers have less energy than the four-port net. The net holds against small changes, but it is not the lowest state (*published*). In the plain medium something else has to hold the net (sections 9DG and 9EF).

## 11. Sources

From the branch:

- `research/2026-12-25_the-electrons-two-halves-can-sit-on-the-two-sides-of-the-boundary-as-mirror-images-equally-fast-and-light-since-they-hardly-meet-but-the-weak-force-breaks-the-mirror-so-the-other-side-needs-one-of-its-own_result.md`:63: "One per cent more store on both sides changes the weight 3.7-fold. So whatever sets the depth has to do it by a rule."
- `research/2026-12-25_the-electrons-two-halves-can-sit-on-the-two-sides-of-the-boundary-as-mirror-images-equally-fast-and-light-since-they-hardly-meet-but-the-weak-force-breaks-the-mirror-so-the-other-side-needs-one-of-its-own_result.md`:161: "What sets the depth, or why it differs from one kind to another. The number is put in."
- `research/2026-12-25_the-electrons-two-halves-can-sit-on-the-two-sides-of-the-boundary-as-mirror-images-equally-fast-and-light-since-they-hardly-meet-but-the-weak-force-breaks-the-mirror-so-the-other-side-needs-one-of-its-own_result.md`:51: "Each rings at the same rate. The hole couples them, and the split between the two joint notes is the electron's rest rate."
- `research/2026-12-24_one-smooth-surface-does-not-carry-the-row-of-waves-but-a-coat-with-some-thickness-that-runs-on-through-every-port-does-and-with-sheets-that-grow-outward-it-finds-its-own-balance_result.md`:20: "Raise or lower every store by 2 per cent and the hand moves by three sheets"
- `research/2026-12-24_a-steady-one-sided-push-gives-the-electrons-weight-its-form-if-the-voxels-surface-resists-bending-tension-alone-cannot-hold-voxel-and-gap-alike-and-that-push-is-neither-the-expansions-nor-a-rate-of-forming_result.md`:18: "The push only has to be there, as Grant said."
- `research/2026-12-25_one-boundary-can-have-two-slightly-different-sides-if-its-own-weight-sits-a-little-off-its-middle-its-trembling-then-leaves-the-electrons-small-steady-bend-and-can-line-the-heavy-ends-up-but-it-has-to-flow-sideways_result.md`:25: "Its thickness holds the net straight if its two faces lie $0.16\,R$ off its middle."
- `research/2026-12-25_can-voxels-make-the-vacuums-coat-by-themselves-loads-that-turn-a-voxel-as-they-cross-loads-that-do-not-and-turns-without-a-load-on-one-kind-of-voxel-definitions-and-tests_prereg.md`:17: "If a load can also cross without turning the voxel, does the coat come by itself, and is there still an electron next to it?"

Published, looked up before this note was fixed, through a page reader that works from stored copies:

- The medium with a ripple of its own, its numbers, and the repeats 12.56, 7.88 and 10.08: Góźdź and Hołyst, 1996, <https://arxiv.org/pdf/cond-mat/9604003>; that flat layers are the lowest: the same, <https://arxiv.org/pdf/cond-mat/9604013>
- Why the between state of such mixtures does not fill the wall between oil and water: it "is directly related to its structure.": Gompper and Schick, 1990, <https://link.aps.org/doi/10.1103/PhysRevLett.65.1116>
- A layer of one state on another near a change at rest, with a thickness that grows as the logarithm: Del Re, Fabrizio, Tosatti, 2016, <https://arxiv.org/pdf/1512.00760>
- Walls in ordered alloys: "a logarithmical divergence of the width of the walls": <https://rd.springer.com/chapter/10.1007/978-94-011-2886-5_11>
- The film of bismuth selenide: the gap comes "due to the coupling between the surface states from two opposite surfaces of the Bi2Se3 film", with 0.252, 0.138, 0.070, 0.041 and 0 eV for two to six layers: Zhang and others, 2010, <https://arxiv.org/pdf/0911.3706>
- Halves at two places in a thick wall, and small weights without small numbers: Arkani-Hamed and Schmaltz, 1999, <https://arxiv.org/abs/hep-ph/9903417>
- What can hold two walls at a distance without a trim: Goldberger and Wise, 1999, <https://arxiv.org/abs/hep-ph/9907447>
- Clocks: the ratio of proton to electron weight drifts by "-8(36)×10^-18/yr" and follows the Sun's pull by "7(45)×10^-8": Lange and others, 2021, <https://arxiv.org/abs/2010.06620v1>

*Standard, from memory:* the form of Christ and Lee; the skin of water on ice; that the lowest energy curves downward against a dial.
