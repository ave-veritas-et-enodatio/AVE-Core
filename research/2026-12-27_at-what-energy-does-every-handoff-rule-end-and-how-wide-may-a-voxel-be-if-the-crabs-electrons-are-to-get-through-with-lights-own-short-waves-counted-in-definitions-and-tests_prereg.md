# At what energy does every handoff rule end, and how wide may a voxel be, if the Crab's electrons are to get through with light's own short waves counted in? Definitions and tests

**Date:** 2026-12-27, 08:50Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Twelve lines, Q2747 to Q2758. **No script of this step has run at this commit.** The numbers "by hand" below come from closed formulas and a pocket calculator, and section 6 says which lines that leaves open. Paper only: levels of nets that stand still, and closed formulas. Nothing is stepped in time. Not the AVE engine. No file on `main` edited, no claim minted.

**Whose choice.** It is test 11 of the plan. The plan's words: "The Crab, for the voxel's size: Each handoff rule ends at some top energy. The Crab's electrons reach 2.3 PeV, so a rule that stops short of that is out. Test 6 did it for the simplest hop with its strain. Repeat it for what comes out of test 7, and with light's own short waves counted in". That it comes next is the coordinator's pick (another Claude), in the plan's order. The cut into lines is mine.

**Tags.** *Kind:* a limit on the voxel's size, read off a measurement. *Where:* bulk. The waves at stake are 15 to 23 million of the widest voxels long, and the electron's round in the nebula is $6.9\times10^{14}$ m; no single voxel is asked anything. *How fast:* hard light of 1.5 PeV swings $3.7\times10^{29}$ times a second, a beat of the widest voxel takes $10^{-37}$ s. *How strong:* small signal. *At rest:* the voxels do not move. *Depends on our net:* the shape of the limit does not, the lag numbers in it do.
**Inputs, named as *Grant's* ruling asks.** **Planck's constant:** it turns the energies measured in the Crab into wave numbers, and that is all it does here. Light's speed, light's strength 1/137 (for how fast an electron over its top sheds), the electron's weight, the energies measured in the Crab.
**Put in by hand:** the handoff rules themselves, each as its own section has it; light by area over gap (question 210, not answered by *Grant*), and beside it light as waves inside the walls; one top speed for long waves of light and electron; that voxels stand still. The voxel's width of $3.5\times10^{-29}$ m is the branch's ceiling and no measurement.
**Working assumption (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one.** Nothing here hangs on it but the word "wave": all that is asked is how the waves of the whole net run.
**Labels.** *Grant*, *the coordinator*, *standard*, *published*, *mine*, *by hand*, *by head*, *arithmetic* or *identity* (could hardly fail), as in the notes before.

---

## 1. What was measured, and what is known so far

- *Published:* the Crab nebula, 2 kpc away, shines in single light quanta of $0.88\pm0.11$ and $1.12\pm0.09$ PeV. An electron of about 2.3 PeV gave the harder one, in a field of some 112 microgauss (LHAASO 2021, <https://ar5iv.labs.arxiv.org/html/2111.06545>). A share of protons in the hardest light is not excluded there; a review of 2026 finds that the data "do not require a hadronic component" (<https://arxiv.org/pdf/2611.20542>).
- *Published:* a second witness that does not need that light. The nebula's flares are synchrotron light of electrons of some 1 PeV (Abdo and others 2011, <https://arxiv.org/pdf/1011.3855>; mean field there about 200 microgauss). The flare of April 2011 peaked at $375\pm26$ MeV (Buehler and others 2012, <https://ar5iv.labs.arxiv.org/html/1112.1979>).
- *Published:* what such electrons say about their own short waves (Liberati, Maccione and Sotiriou 2012, <https://www.arxiv.org/pdf/1207.0670>; Li and Ma 2022, <https://arxiv.org/pdf/2204.02956>), and that light's and the electron's have to be taken together (He and Ma 2022, <https://ar5iv.labs.arxiv.org/html/2210.14817>), there for a lag that grows with the first power of the energy.
- *Published:* light by itself. Hard light that lagged too far would no longer make showers in our air. That leaves a lag scale over $1.7\times10^{13}$ GeV (Satunin 2021, <https://ar5iv.arxiv.org/html/2106.06393>), in the words below $s\sqrt{b}<1.2\times10^{-29}$ m. On foams as they fell that is $6\times10^{-29}$ m, so **light alone would still let the widest voxel pass.**
- *Section 9QA (test 6):* light's own lag on bubbles as they fell is $b=0.0367\pm0.0002$, and an electron with a perfect step would shed hard light on voxels over $2.6\times10^{-31}$ m. The simplest hop allows $1.9\times10^{-32}$ m bare and $2.4\times10^{-32}$ with its own field.
- *Sections 9UB, 9UC, 9QB (test 7), 9PC, 9ZA, 9ZC:* every handoff rule tried so far, by pace alone, ends between 1.4 and $24\times10^{-32}$ m.
- *Section 9PD:* the hardest cosmic ray asks for far finer voxels if light lags so. That leans on quarks and is test 10's business, in another thread. This step uses electrons only.

What nobody on this branch has asked: whether *any* handoff rule, ours or one still to be found, can bring the widest voxel back while light lags as it does; and what light's lag is on nets in good order, on evened foams, and with light drawn the other way.

## 2. Words, defined

- **Handoff rule:** how an electron's count passes from voxel to voxel or from corner to corner. All of it that long waves can feel is in how the energy $E$ of a wave hangs on its wave number $k$.
- **$s$:** the side of a cube with one voxel's room. **Lag number $b$:** how far short waves fall behind. For light $\omega^2=k^2[1-b_\gamma(ks)^2]$, for the electron $E^2=m^2+k^2[1+p\,ms-b_e(ks)^2]$, $m$ its weight as an inverse length. **Pull $p$:** what the weight does to the top speed. A negative $b$ is a wave that runs ahead.
- **Pace:** the electron's speed against soft light. A textbook electron lags by $m^2/2k^2$, 2.5 parts in $10^{20}$ at 2.3 PeV. **$T$:** how much more it lags, as a multiple of that. $T=1$ is twice the textbook's lag. $T=-1$ is as fast as light. All steps so far let $T$ be between $-1$ and $1$, and so does this one. (*Published* fits of the nebula's light allow 0.8, section 1.)
- **Soft light, hard light:** light far below the electron's own energy, and light that takes a good share of it.
- **Top energy** of a rule at a width: the highest energy up to which the electron passes all three tests of section 3(a), at every lower energy as well. **Out at a width:** the top energy there is under 2.3 PeV. *Over the top* an electron that outruns light or sheds hard light is stopped. One that lags by more than $T=1$ is not stopped, but its synchrotron light comes out softer by $(1+T)^{3/2}$ and weaker by $(1+T)^2$ than the light that is seen.
- **Cap:** the widest voxel that is left for *any* electron law at all, given light's lag.
- **Two drawings of light.** *Area over gap:* each wall a capacitor, each seam a coil (question 210). *In the walls:* the voltage across a wall varies smoothly from place to place in it, and at a seam the voltages of the walls that meet add up to nought (section 9YB).
- **ONE** $=m/K^2=1.906\times10^{-32}$ m with $K$ the wave number at 2.3 PeV, $1.166\times10^{22}$ per meter.

**The problem space:** one electron of up to 2.3 PeV and the light it gives off, on nets of voxels at rest. **The solution space:** pairs of a handoff rule and a voxel width whose top energy is 2.3 PeV or more.

## 3. The answer by hand, before any script

**(a) Three tests.** Write $u=(s/\mathrm{ONE})^2$ at 2.3 PeV; at other energies it goes with the fourth power.
*Pace:* $T=3b_eu-p\sqrt u$ has to lie between $-1$ and $1$.
*Hard light:* an electron sheds light that takes the share $x$ of its energy if
$$F(x)=p\sqrt u+u\big[b_\gamma x^2-b_e(3-3x+x^2)\big]-\frac{1}{1-x}>0 .$$
*Light that splits:* hard light turns into an electron and its opposite if $G(x)=u'\big[b_e(1-3x(1-x))-b_\gamma\big]-p\sqrt{u'}-\frac{1}{x(1-x)}>0$, with $u'$ taken at the light's own energy, 1.12 PeV.
All three hang on $s$ and the energy only through $sE^2$. So a rule's **top energy goes as one over the root of the width,** and one number per rule says both. *For a rule that lags* the synchrotron light ends somewhere however fast the electron runs: with a lag number alone at $8.7\ \mathrm{MeV}\cdot\mathrm{ONE}/(s\sqrt{b_e})$ in the nebula's mean field, reached at $T=\frac12$.

**(b) Any law at all.** Let the electron's energy be $k+m^2/2k+g(k)$ with any $g$. Pace within $T$ says $g$ can't fall faster than $T\,m^2/2k^2$. No hard light at 2.3 PeV says $g(K)-g((1-x)K)+\frac{b_\gamma}{2}s^2x^3K^3\le\frac{m^2}{2K}\frac{x}{1-x}$. Put together $g$ drops out:
$$b_\gamma u\,x^2(1-x)\le1+T\ \text{ for every }x,\qquad\text{so}\qquad s\le\sqrt{\frac{27\,(1+T)}{4\,b_\gamma}}\ \mathrm{ONE},$$
reached by light that takes two thirds of the energy. The law that gets there is that of an electron $\sqrt{1+T}$ times as heavy. *In words:* an electron that lags on purpose sheds later, but the nebula's light doesn't let it lag by more than about its own amount again. What counts are its energies between 0.77 and 2.3 PeV, and their synchrotron light lies between 4 and 39 MeV. With $b_\gamma=0.0367$ and $T=1$ the cap is $3.66\times10^{-31}$ m, 96 times finer than the widest voxel. With $T=10$, which would turn the synchrotron light of 2.3 PeV electrons from 39 MeV into 1 MeV, it is $8.6\times10^{-31}$.

**(c) Light's lag by hand, area over gap.** On cubes $b_\gamma=\frac1{12}\sum n_i^4$: 1/12 along an edge, 1/24 along a face diagonal, 1/36 along a body diagonal, 1/20 in the mean. Put a plain wave on a net whose voxels are all alike and each its own image through its middle. The true wave can only be slower, so in the mean over directions light can't lag by less than $\frac25\langle\delta^2\rangle-\frac1{60}\langle h^2\rangle$, $\delta$ the distance from the middle of the loop round a seam, over the loop's face, and $h$ the way across a wall, each weighed by its share of the room. That gives cubes their 1/20 exactly and Kelvin's foam at least 0.0226. For foams without order it is a guide and no bound. A net and its dual (corners for voxels, seams for walls) have the same light, since electric and magnetic field only change places (*identity*).

**(d) Light in the walls.** On cubes, with the voltage in the plane of travel, $\cos\kappa=\frac12(\cos k_x+\cos k_y)$ with $\kappa$ the wave number inside a wall. So $b_\gamma=\frac1{12}\sum n_i^4-\frac1{24}$: 1/24 along an edge and nothing along a face diagonal. With a plain wave as in (c) light can't lag by less, in the mean over directions, than $\frac{17}{180}\langle y^2\rangle$, $y$ the distance from a wall's own middle over its face: 0.0157 on cubes, 0.0066 on Kelvin's foam.

**(e) Good order.** There the lag differs by direction, and an electron on its round takes all directions of a circle. The kindest great circle's worst direction counts. On cubes every great circle has a direction with $\sum n_i^4\ge\frac12$, so at least 1/24, and the cap is $3.4\times10^{-31}$ m. Small circles round one lucky direction are left out: the nebula's field points every way.

**(f) How sharp the top is.** The golden rule gives hard light at the rate $\frac{\alpha m^2}{2k}\int dx\,\big[(1+(1-x)^2)F(x)+\frac{x^2}{1-x}\big]$ over the $x$ with $F>0$. The unit in front is 2.1 per meter at 2.3 PeV. The nebula can push an electron by at most its field times light's speed, 3.4 eV for each meter.

**(g) Kindest reading.** No electron can give more than it has. The 1.12 PeV light less one error is 1.03 PeV. An electron of just that energy makes every width $(2.3/1.03)^2=5.0$ times larger.

## 4. The lines, fixed now

*Light's own lag*

- Q2747: "with walls as capacitors and seams as coils light's short waves fall behind on every net in good order that we have, in every direction tried and for both of its waves: by 1/12, 1/24 and 1/36 on cubes along edge, face and body diagonal, by 0.0226 to 0.037 in the mean on Kelvin's foam and on Weaire and Phelan's, by 0.09 to 0.12 on four ports in good order"
- Q2748: "on foams without order that were evened out it is 0.028 to 0.036, under the 0.0367 of foams as they fell; and a foam has the same light whether its bubbles or its corners are the voxels, level by level to 1e-9"
- Q2749: "with light drawn as waves inside the walls it falls behind as well in the mean over directions, but less: on cubes 1/24 along an edge and nothing along a face diagonal for the wave whose voltage lies in that face, and 0.0157 to 0.025 in the mean; on Kelvin's foam 0.0066 to 0.011; on foams without order 0.007 to 0.02"

*What no handoff gets round*

- Q2750: "whatever law an electron's energy follows, if it keeps pace with soft light within T = 1 and sheds no hard light at 2.3 PeV, voxels are at most sqrt(27/(2 b)) times 1.906e-32 m wide with b light's own lag; a search over all laws finds the same to 1 per cent and none better; that is 3.66e-31 m on foams as they fell, a hundredth of the widest voxel, and under 1e-30 m for both drawings of light on every net of Q2747 to Q2749"
- Q2751: "with light as it is now drawn, setting the electron's own lag by one number finer than about 0.0015 gains nothing more: the best that such a setting reaches is 2.7 to 2.9e-31 m"

*Our own rules*

- Q2752: "for each of our handoff rules the pace is the limit, and neither hard light nor light that splits lowers it: 1.3 to 25e-32 m, as told before; test 7's corners on Kelvin's foam, not worked till now, allow 2 to 20e-32 m by direction and sign"
- Q2753: "at the widest voxel, 3.5e-29 m, our rules therefore end between 44 and 195 TeV: the simplest hop at 53 TeV and 60 with its own field, test 7's corners at 67 to 127, a perfect handoff at 198, and no law at all gets past 235"
- Q2754: "the top is sharp: an electron a tenth over it gives off hard light within 2 m, by hand 0.4, and loses 60 to 80 per cent of its energy in one go on the mean, where the nebula hands it at most 3.4 eV for each meter and one round is 7e14 m long"

*How far the verdict leans on readings*

- Q2755: "the second witness says the same without any light of PeV energy: at the widest voxel the synchrotron light of our rules that lag ends at 5 to 100 keV in the nebula's mean field, however fast the electron runs, and that of a perfect handoff at 0.3 MeV, while the flare of April 2011 peaked at 375 MeV, which would ask for more than 1,000 times that field"
- Q2756: "read the kindest way in all at once, an electron with no more energy than the 1.03 PeV of the light it gave, T = 1, and the drawing and the net where light lags least all the way round, no voxel over 5e-30 m is left, a seventh of the widest"
- Q2757: "for the widest voxel to pass three numbers have to be nearly nought at once: light's lag under 4.0e-6, the electron's own under 1.0e-7 and its pull under 5.4e-4; as drawn now they are some 9,000, 70,000 and 1,900 times too large for the simplest hop on foams as they fell"

*Energy*

- Q2758: "an electron under its top energy: nothing in, its 8.2e-14 J of weight and its 3.7e-4 J of motion stored, and out only what the nebula's field shakes off it, which its motion pays; over its top: some two thirds of its 3.7e-4 J go out as one quantum of hard light, its own motion pays, no gap; and every sum in joules that was told for the widest voxel is 96 times larger at the cap, 8.7e4 J to the beat"

## 5. How each is worked

- **Q2747.** The net of capacitors and coils in one repeating cell, its two light waves at wave numbers $ks$ from 0.1 to 0.4 along at least 200 directions, and $b$ from the fall of $\omega^2/k^2$ toward $k=0$. Cubes, Kelvin's foam, rhombic dodecahedra, Weaire and Phelan's foam (section 9YB's program, `foamcell/`), and the four-port net in good order with one like capacitor at each contact and one like coil round each ring of six. *Check:* cubes against 1/12, 1/24, 1/36.
- **Q2748.** Test 6's program (`strain/st_light.py`) on foams evened three times: boxes of 125 to 729 voxels, extrapolated to boxes without end. The dual net on three of them.
- **Q2749.** Section 9YB's program with smooth functions on each wall. *Check:* cubes against 3(d), and finer triangles against coarser ones.
- **Q2750.** The formula of 3(b). Beside it a linear program: the values of $g$ on a fine grid of wave numbers and $b_\gamma u$ as unknowns, all pace and shedding conditions as inequalities, $b_\gamma u$ made as large as they let it.
- **Q2751 to Q2753.** One program for all three tests with $b_e$, $p$ from the saved outputs of sections 9UB, 9UC and 9QB, each with light's $b$ of its own net and in the units of its own voxel. The pull of test 7's corners on Kelvin's foam by test 7's own program. Rules whose numbers aren't saved (sections 9PC, 9ZA, 9ZC) are quoted.
- **Q2754.** The rate of 3(f), summed over $x$. *Check:* with light that has a small weight instead of a lag, against the textbook's rate for that.
- **Q2755 to Q2758:** arithmetic.

## 6. What could fail, and how the answer is decided

- **By hand or arithmetic, could hardly fail:** the cubes in Q2747, the last clause of Q2748, the cubes along two directions in Q2749, the formula in Q2750, most of Q2752, Q2753, Q2755, Q2757, Q2758. They still can show a slip of mine.
- **Could fail:** **the lag on Kelvin's, Weaire and Phelan's and evened foams, and its sign in every direction (Q2747, Q2748); all numbers for light in the walls but cubes (Q2749); the last clause of Q2750; test 7's corners on Kelvin's foam (Q2752); the range in Q2754; Q2756.**
- **A handoff rule is out at a width** if its top energy there is under 2.3 PeV, and out without appeal if it is under 1.03 PeV.
- **The widest voxel is sunk for every handoff rule,** ours and any still to be found, on a net at rest and with light drawn in one of these two ways, if the cap of Q2750 is under $3.5\times10^{-29}$ m on every net and Q2756 holds too. Then no work on the electron's handoff alone can bring that width back.
- **If on some foam light's lag is nought within $4\times10^{-6}$ all the way round,** the widest voxel is not excluded by light there, and only the electron's own rules are at stake.
- **What would be left in either case:** voxels finer than the cap; a line for light that does not lag, which would have to be found and not only set; or voxels without any state of rest (section 9PC, *by head*).

**What it cannot show.** That the vacuum has voxels: a smooth vacuum passes with nothing to set. That light's line is one of the two drawn here. What a liquid does to light's lag (test 10). Whether the hardest light of the Crab comes from electrons, which is why Q2755 and Q2756 are there. The electron's own field in the rules of test 7: it is worked for the simplest hop only, and widens that by 1.1 to 1.3 times. An independent test of the limits: only the step on test 6 and this one, both mine, have light's lag in them.

## 7. Energy ledger, as the result will have to state it

In, stored and out for an electron under its top energy and over it, for hard light that splits on its way to us, and what a beat is worth at the cap.

## 8. Sources

Branch sections 9PC, 9PD, 9QA, 9QB, 9UB, 9UC, 9YB, 9ZA, 9ZC and the plan's tab of the framings document. *Published:* LHAASO 2021, <https://ar5iv.labs.arxiv.org/html/2111.06545>; the review of 2026, <https://arxiv.org/pdf/2611.20542>; Abdo and others 2011, <https://arxiv.org/pdf/1011.3855>; Buehler and others 2012, <https://ar5iv.labs.arxiv.org/html/1112.1979>; Liberati, Maccione and Sotiriou 2012, <https://www.arxiv.org/pdf/1207.0670>; Li and Ma 2022, <https://arxiv.org/pdf/2204.02956>; He and Ma 2022, <https://ar5iv.labs.arxiv.org/html/2210.14817>; Satunin 2021, <https://ar5iv.arxiv.org/html/2106.06393>.
