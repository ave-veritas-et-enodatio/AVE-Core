# A steady one-sided push gives the electron's weight its form if the voxels' surface resists bending; tension alone cannot hold voxel and gap alike; and that push is neither the expansion's nor a rate of forming

**Date:** 2026-12-24, 20:19Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited. Paper only: shapes of least energy, small ripples on fixed shapes, sums over levels, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_a-steady-push-on-the-voxels-surface-can-it-supply-the-bend-that-is-the-electrons-weight-does-the-shape-hold-and-how-strong-would-it-have-to-be-definitions-and-tests_prereg.md`
Prereg-commit: `469d7c2e8db2a43d62acbbe071701ea688f36832`

**Tags.** *Kind:* the shape of one smooth surface that runs through all voxels and ports, at rest, under a steady push. *Where:* bulk, alike at every voxel; ripples of every wavelength down to next neighbors. *How fast:* at rest; and how slowly the push may change over billions of years. *How strong:* small signal for the ripples; the electron's own pull on the shape to first order. *Depends on our net:* the numbers do. The four- and three-port nets behave alike, the eight-port net does not.
**Inputs, named as Grant's ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight. The voxel's spacing is not known, so three values are carried side by side.
**Put in by hand:** the two-part wave with spin tied to motion, exclusion's sign, a half-full sea, and the electron's top speed set equal to light's. *New in this step, and also put in:* that the surface has a tension and a stiffness, that a net holds the voxels in place, and the push itself.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Added after*: not among the fixed lines.

*Grant*, in the project chat at 19:13Z: "Even if it's slow, that doesn't mean it's not continuous process, right? So even if a new voxel doesn't appear right away, that pressure of another one starting to form could always be there." And at 19:14Z: "Feels like this should map pretty cleanly to cavitation. What do you think? A consistent cavitation rate?" Ideas, not rulings.

## 1. In short

- **The form: yes.** A steady push on one side of the voxels' surface gives the surface a steady average bend, in step with the push. That bend is the electron's weight. No voxel has to form for it. The push only has to be there, as Grant said.
- **It needs a surface that resists bending.** With tension alone, as in soap films and ordinary bubbles, the state in which voxel and gap are alike sits on a hilltop, and it runs away. A stiff surface turns the hilltop into a valley. The push then shifts the resting place a little, and that shift is the weight.
- **Held just short of giving way** is a real state of this model. Tension flattens the valley. At 3.4 times the stiffness over the voxel radius squared the valley is flat, and past that one side swells at the other's cost.
- **A consistent cavitation rate: no.** The push can be steady, but the weight cannot come from a rate of forming. The universe grew 23,000 times as fast when the oldest light set out, and the electron weighed the same then to about 1 per cent.
- **Not the expansion's own push either.** That is too weak by 60 powers of ten at least.
- **The size is still one calibrated number:** the push over the stiffness. It is about $3\times10^{-15}$ at the coarsest spacing, and less at finer ones. The small number has moved there. It is not explained.
- **The largest mark against:** nothing in the medium yet tells a voxel from a gap, and without that there is no one-sided push.

![Hilltop, valley, push](2026-12-23_spherical-voxel-working-scripts/pressure/hill_valley_push.png)

## 2. The fixed lines and what became of them

- Frozen (Q500): "method: on the four-, three- and eight-port nets the surface of a film changes with the space inside by twice its bend, worked from films 0.02 of share to either side of one made 0.05 above the balanced share, to 2 per cent" **Holds.** 1.004, 1.003 and 1.016 times twice the bend, in that order, on the finest covering of each.
- Frozen (Q501): "hilltop: on the same three nets the film with no bend has more surface than the films made 0.05 and 0.10 of share to either side, and the bend falls as the share rises, by between 1.2 and 3.5 over the voxel radius for each whole unit of share" **Holds.** The surface drops from 0.9604 to 0.9426 at 0.10 off on the four-port net, and likewise on the others. The bend falls by 1.77 to 1.83, 1.36 to 1.42 and 2.87 to 3.17. On the eight-port net the balanced share is 0.537, not one half.
- Frozen (Q502): "tension alone, sides sealed: on the film with no bend of each of the three nets some ripple loses surface at every place of a grid of six by six by six wave vectors set off from the middle" **Holds** at all 216 waves on each net. The best of them still loses 1.8, 0.9 and 4.9, in units of one over the radius squared.
- Frozen (Q503): "tension alone, every voxel and gap sealed and held: on the four-port film with no bend no ripple loses surface, at the middle or at any place of that grid" **Holds.** The least gain is 1.23 at the middle (1.23 on a finer covering) and 1.46 elsewhere. The three-port net does the same with room to spare. *The eight-port net does not:* there one ripple loses 0.88 to 0.95.
- Frozen (Q504): "a surface that resists bending, held, with its sides open: the film with no bend of each of the three nets stands at the middle and at every place of that grid for any tension from -a to +b times the stiffness over the radius squared, with a and b both between 0.3 and 5" **Holds.** a and b are 1.23 and 3.36 on the four-port net, 4.56 and 2.09 on the three-port net, 1.15 and 0.55 on the eight-port net. Finer coverings move these by a tenth at most, but for the last, which is 0.65 there.
- Frozen (Q505): "the weight's form: on the balanced four-port film with stiffness and no tension a steady uneven push P gives an average bend of 0.147 P R^2 over the stiffness to 3 per cent, the pushed side grows, the most bent place is bent less than three times as much as the least bent one, and on the film pushed to a share 0.02 off the electron's level is the average bend to 5 per cent" **Holds.** 0.1478 on the finest covering. The pushed side grows by 0.0843 $PR^3/\kappa$. The most bent place is bent 1.33 times as much as the least. The electron's level is 0.0350 and the average bend 0.0350.
- Frozen (Q506): "the sea holds the balance if its shortest wave is fixed: with each rate weighed by exp(-(t rate)^2), t being 0.35 and 0.5 of the radius over the surface speed, the half-full sea has less energy on the balanced film than on the films made for shares of 0.45 and 0.40, on the four-port and on the three-port net; with thirty waves a voxel filled instead it has more" **Holds.** On the four-port net the alike film lies lower by 0.059 and 0.241 at 0.35, and by 0.019 and 0.077 at 0.5, in units of Planck's constant over two pi times the surface speed over the radius. On the three-port net it is 0.048, 0.196, 0.016 and 0.063. With thirty waves filled it lies higher by 0.33 and 1.36, and 0.32 and 1.37.
- Frozen (Q507): "how strong: the push's work has to be at least 1e35 J/m^3 for the electron's magnet and at least 1e36 J/m^3 for collisions of electrons with positrons, while the push that goes with the measured expansion does less than 1e-24 J/m^3, short by more than 1e58 times at both spacings" **Holds.** $4.2\times10^{35}$ J/m³ for the magnet and $3.3\times10^{37}$ for collisions. The expansion's push does $1.5\times10^{-25}$ at the coarsest spacing, and less at finer ones.
- Frozen (Q508): "not a rate: an electron whose weight followed the rate of expansion would change at least 1e5 times faster than clocks allow; one whose weight followed the push of a cavitating medium with that rate, which is through a logarithm, would still change at least 100 times faster than clocks allow, and since redshift 0.89 at least 1000 times more than the methanol lines seen there allow" **Holds.** $4.1\times10^{5}$ times faster for the rate itself. Through the logarithm 1,100 to 1,700 times faster than clocks allow, and 3,500 to 5,200 times more than the methanol lines allow.
- Frozen (Q509): "leftover flaws: if the offset were a few gaps in which a voxel had really formed, the most energetic light seen would allow a share of them below 1e-25 at a spacing of 5e-28 m, where 2.8e-16 is needed, and above 1e-17 at 8e-32 m, where 4.5e-20 is needed" **Holds.** Light allows $3.3\times10^{-27}$ at the first spacing and $8.1\times10^{-16}$ at the second.

All ten hold, which says less than it seems to. *Known by head before the note was fixed:* Q500, Q502, Q501 on the four-port net, the first two clauses of Q505, and Q507 to Q509, which are arithmetic on measured figures that I looked up afterward. *Could have gone otherwise:* Q503, Q504, the rest of Q505, and Q506.

## 3. What the push does

On the four-port net, with P the pressure in voxels less that in gaps, $\kappa$ the stiffness, $\gamma$ the tension, R the voxel radius (half the cube root of the space for one voxel) and H the size of the average bend:

$$H=\frac{P}{6.77\,\kappa/R^2-2.01\,\gamma},\qquad m_ec^2=\hbar v_sH,\qquad v_s=\tfrac32c .$$

- **In words:** a push against a spring. Stiffness is the spring, and tension takes away from it.
- **The pushed side grows, and it is the other side that ends up bulging.** In a soap film the pushed side bulges and is the smaller one. That is the difference between a valley and a hilltop.
- **The bend is fairly even.** The most bent place is bent 1.33 times as much as the least bent one, all in the same sense.
- **The electron still reads the average.** On a film pushed to a share 0.02 off, its level is 0.0350 and the average bend 0.0350, in surface speed over radius. The rule was found on films with the same bend everywhere, and it holds where the bend varies.
- **Bend and offset go together,** whatever the tension: H is 1.75 times the offset over R, where the offset is the voxels' share of space less the balanced one.

## 4. Does the shape hold?

A ripple *falls* if it lowers the energy. 217 waves of ripple were tried on each net, from next neighbors to the longest. Tension is given in stiffness over radius squared.

| What is assumed | four ports | three ports | eight ports |
|---|---|---|---|
| Tension alone, everything free to move | some ripple falls at every wave | the same | the same |
| Tension alone, voxels and gaps held in place | only one thing falls: every voxel swelling at once | the same | ripples of 66 of the 216 waves fall as well |
| The same, and each voxel and gap keeps its own space | **holds** | **holds** | falls |
| Stiff surface, voxels and gaps held | **holds** for tensions from -1.2 to +3.4 | -4.6 to +2.1 | -1.1 to +0.55 |
| Stiff surface, only the voxels held | -1.2 to +3.0 | -2.4 to +2.0 | -0.090 to +0.21 |

- **With no tension at all** a stiff surface holds with nothing held (*by head*: bending can only cost energy).
- **The first hold is stricter than it looks** (*by head*). A swelling that varies from place to place moves voxels or gaps a little, so holding both rules it out at every wavelength. The last row is the fairer test. There, on the four-port net, what gives way first is a pattern in which voxels swell in one place and shrink in another.
- **A second way, without a push.** If voxels and gaps are held and each keeps the space it was born with, tension alone holds the balance on the four- and three-port nets. The weight is then a trim: each voxel larger than an even half by 6 parts in $10^{16}$ at the coarsest spacing. That would never drift. But every new voxel would have to be born with the same trim.

## 5. What would make voxel and gap alike to begin with

- The alike state has the *most* surface of all states of its kind. So a medium that gains by growing surface, and is stiff enough not to wrinkle, rests there.
- **The electron's own sea favors that state** if its shortest wave is fixed. The alike film's sea then lies lower, by 0.059 per voxel against a share of 0.45 and by 0.241 against 0.40 (in $\hbar v_s/R$, four-port net, waves cut off at 0.35 R). If the *number* of its waves is fixed it favors the opposite. Which of the two holds is not known, nor whether the sea does it by gaining surface or by being stiff itself.
- **So the two halves of Grant's picture part here** (*by head*). New voxels that come with their own gaps push for more surface on both sides alike, which favors the balance. A voxel that keeps trying to form *in a gap* pushes on one side, which gives the weight. In circuit words the first is common mode and the second is differential mode.

## 6. How strong it has to be

An electron weighs less where the surface is less bent, so it pulls the surface flat round itself. What it can tell of the push is one number, the push's work on the offset, W, for each unit of space. The electron's magnet asks for W of at least $4.2\times10^{35}$ J/m³, or three times that if the surface answers as fast as a voxel can. Collisions of electrons with positrons ask for $3.3\times10^{37}$. The Higgs field, which plays this part in standard theory, has $2.0\times10^{46}$.

| | spacing $5\times10^{-28}$ m | $5.5\times10^{-31}$ m | $8\times10^{-32}$ m |
|---|---|---|---|
| Offset: voxels' share less one half | $2.8\times10^{-16}$ | $3.1\times10^{-19}$ | $4.5\times10^{-20}$ |
| Least push, from collisions (Pa) | $1.2\times10^{53}$ | $1.1\times10^{56}$ | $7.3\times10^{56}$ |
| Push if the stiffness is the natural one, $\hbar v_s/R$ (Pa) | $2.3\times10^{70}$ | $1.7\times10^{79}$ | $5.6\times10^{81}$ |
| That push, in units of stiffness over $R^3$ | $3.4\times10^{-15}$ | $3.7\times10^{-18}$ | $5.4\times10^{-19}$ |
| Expansion's push falls short by (magnet) | $2.8\times10^{60}$ | $2.5\times10^{63}$ | $1.7\times10^{64}$ |
| Voxels inside a critical bubble | $4.2\times10^{45}$ | $3.2\times10^{54}$ | $1.0\times10^{57}$ |

- **Strong enough is easy; small enough is the puzzle.** At the natural stiffness the push passes every limit by 17 powers of ten or more. What wants a reason is that it is so small against that stiffness.
- **These pressures act across each voxel's own surface.** They are not a stress in the bulk, so they cannot be set beside the yield figures in the books.
- **How near to giving way?** At the natural stiffness and the coarsest spacing, tension could flatten the valley to $5\times10^{-18}$ of its steepness before collisions would show it. Being near the edge is allowed. Nothing measured asks for it.
- **The pull is short.** The surface answers an electron's pull within about one voxel. A soft medium does not give it a long reach, as I had thought it might.
- *Worked* with the voxels held and the gaps free. Holding the gaps too would make the surface stiffer against the electron, and the limits looser.

## 7. What measurements allow

- **The expansion's push** is $5.3\times10^{-10}$ Pa. At the coarsest spacing its work is $1.5\times10^{-25}$ J/m³. A single electron in 548 cubic kilometers would use that up.
- **Clocks.** A weight that followed the rate of expansion would change by $3.3\times10^{-11}$ a year, 400,000 times what clocks allow. A weight that followed the *push* of a cavitating medium moves with the logarithm of the rate, and is still 1,100 to 1,700 times too fast.
- **Methanol lines** at redshift 0.89 allow a change of $4\times10^{-7}$. The logarithm gives $1.4\times10^{-3}$ to $2.1\times10^{-3}$.
- **The oldest light** finds the electron's weight at $1.0078\pm0.0067$ of today's. The logarithm gives 2.7 to 4.1 per cent more.
- **If only the steady part of the expansion counts,** clocks have nothing against it. Then it is the strength that fails.
- **A smooth background** does not speak against slow forming. New voxels appearing at random leave an unevenness of $8\times10^{-71}$ in a cube of one kiloparsec.
- **Light not scattering.** Suppose the offset were gaps in which a voxel really had formed. At $5\times10^{-28}$ m that takes a share of $2.8\times10^{-16}$, where the most energetic light seen allows $3.3\times10^{-27}$. At $5.5\times10^{-31}$ m it takes $3.1\times10^{-19}$ and light allows $2.5\times10^{-18}$, so there light does not rule it out. *Added after, by head:* electrons would hit such flaws too. At that spacing a beam at 100 GeV would be lost in about 7 hours by this alone, and the beams at LEP lived 7 to 11 hours, limited by known causes. So flaws are open only well below that spacing.

## 8. Grant's picture, point by point

| Grant's words | What stands |
|---|---|
| "doesn't mean it's not continuous process" | Right. A push needs no voxel to appear. The steady push is the version that passes. |
| "that pressure of another one starting to form could always be there" | It gives the weight its form, if it acts on one side only and the surface is stiff. |
| "map pretty cleanly to cavitation" | In part. In cavitation a bubble above a critical size grows by itself and one below it shrinks. That size is the bend's radius, $5.8\times10^{-13}$ m, one and a half times the electron's own length. But in cavitation it marks a hilltop, and here a valley is needed. |
| "A consistent cavitation rate?" | No. If the offset were voxels on their way to being born at today's rate of growth, each would have to take 43 s at the coarsest spacing, or 0.05 s at $5.5\times10^{-31}$ m. And the offset would then have followed the rate, which was 23,000 times today's. |

**A lead, by head: standing starts.** In quantum mechanics a change that cannot be completed still leaves a small standing part in the lowest state. Its share falls off as an exponential of the barrier. A voxel forever starting in a gap, and never finishing, would be such a part. It has no rate, it does not drift, and it scatters nothing, because it belongs to the state of rest. The offset asks for an exponent of 36 to 45, an ordinary number where $3\times10^{-16}$ is not. This is the nearest thing I know of to what Grant described. It is not worked. *Added at 20:21Z:* it does not get round the largest mark against. Where the two sides are alike, a gap starting in a voxel is just as likely, and the two cancel exactly. So standing starts could say why the weight is so small, but not what tells the sides apart.

## 9. What counts against it, and where I was wrong

- **Nothing tells a voxel from a gap.** On the four-port net the two are the same net, shifted. On the three-port net they are mirror images, so there something with a hand could tell them apart (*by head*).
- **The medium cannot simply choose a side** (*added after*). With tension a little past the limit it would, as a magnet does when it cools, and nothing would have to tell the sides apart. But the valley it settles in is then so shallow that the electron's magnet would show it, by a factor of $10^{11}$ at the natural stiffness and at any spacing.
- **Stiffness is put in.** Nothing here says what would make the surface stiff.
- **A push is not the only thing that would do.** A skin whose two faces differ, so that it likes to be slightly bent, gives the same weight with no push and always holds (*by head, standard for the skins of living cells*).
- **The stored energy.** The push stores half of W. If that had weight of its own it would outweigh dark energy $3\times10^{46}$ times. The Higgs field in standard theory has the same trouble, and worse.
- **I expected long ripples to fall even with voxels and gaps held.** They do not, for the reason given in section 4.
- **The spacing $8\times10^{-32}$ m** in the fixed lines came from a ceiling that the step on the two speeds withdrew at 19:47Z, four minutes after the lines were fixed. The lines are judged as written. The matched surface's own ceiling is $5.5\times10^{-31}$ m, and Q507 holds there too.

## 10. What is not shown

What a voxel's surface is made of, or why it would be stiff. What tells a voxel from a gap. Why the push has its size. Nothing was followed in time: whether a disturbed surface really settles in the valley would take a run, and that needs Grant's word.

**What could come next.** First, what tells a voxel from a gap: what fills them, the two faces of the skin, a hand on the three-port net, or starts that never finish; and what each would show in measurements. Then what makes the surface stiff, beginning with the electron's own sea. Or the sealed voxels of section 4, which need neither push nor stiffness.

## 11. Checks that could have failed

- On a ball the method gives the known levels of ripples, -2, 0 and 4, as -2.006, -0.016 at worst, and 3.97 to 3.98.
- The surface that a small ripple gains was also measured on films really moved. On two coverings, the finer one last, it gives 0.983 and 0.992 of the calculated level for the ripple that falls, and 1.06 and 1.03 at worst for two that do not.
- *Published:* the film of the four-port net holds against ripples that keep each side's whole space, within one repeat (Ross 1992). The method agrees: there only the swelling of all voxels at once falls.
- Read point by point, the bend of a pushed film looks rougher than the 1.33 of section 3. Evened out over a tenth of a radius it is 1.35, 1.31 and 1.28 on ever finer coverings, where the solution, evened out in the same way, has 1.26.
- *Weak spot:* on the eight-port net the search for the films wanders, so its films were built one by one and its numbers are good to a few per cent only.

## 12. Sources

From the branch and the corpus:

- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:45: "On a soap film the bend is the pressure difference between the two sides over twice the tension."
- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:83: "Why the sides are almost alike and not quite is open."
- `research/2026-12-24_on-the-matched-surface-two-photons-make-a-pair-under-the-measured-conditions-and-as-strongly-the-mismatch-is-the-bend-strong-light-moves-the-line-up-and-one-photon-alone-stays-whole_result.md`:93: "That asks for neighbors closer than $5.5\times10^{-31}$ m"
- `research/2026-12-24_nothing-in-the-matched-surface-ties-the-electrons-top-speed-to-lights-of-six-reasons-only-an-electron-made-of-lights-own-wave-passes-and-that-wave-brings-no-charge-half-spin-or-sharpness_result.md`:133: "One figure in section 4 is withdrawn: voxels closer than $8\times10^{-32}$ m for electrons of 2.3 PeV"
- `research/2026-12-24_nothing-in-the-medium-sets-the-voxels-size-the-old-figure-is-a-right-ceiling-air-showers-lower-it-energy-is-the-better-handle-and-the-four-port-electron-needs-one-more-hop_result.md`:63: "a long wave is scattered out of its line at sigma^2 k^4/(2 pi n) in each unit of length"
- `research/2026-12-23_what-sets-the-level-not-the-whole-net-an-open-net-cannot-rest-at-the-law-the-bending-needs-and-growth-is-new-spheres_result.md`:1: "growth has to be new spheres"
- `research/2026-12-23_what-sets-the-level-not-the-whole-net-an-open-net-cannot-rest-at-the-law-the-bending-needs-and-growth-is-new-spheres_result.md`:167: "the change would be 3.26e-11 or 3.53e-11 a year"
- `manuscript/ave-kb/common/form-deriving-value-importing.md`:285: "dark energy = a real DC offset (the latent heat of substrate crystallization; a genuine medium pressure)"
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/hollow-vortex-binding.md`:42: "closed by the surface tension of the void↔vacuum boundary."

*Published, looked up after the lines were fixed:* clocks, [arXiv 2010.06620](https://arxiv.org/abs/2010.06620); methanol, [arXiv 1412.7757](https://arxiv.org/abs/1412.7757); the electron's weight at the oldest light, [arXiv 1912.03986](https://arxiv.org/abs/1912.03986), with a later value of $1.0047\pm0.0066$ or $1.0121\pm0.0063$ by the data used in [arXiv 2407.16845](https://arxiv.org/abs/2407.16845); the electron's magnet, [arXiv 2209.13084](https://arxiv.org/abs/2209.13084), taken as open by $10^{-12}$ because the two measured strengths of the charge disagree; collisions, [hep-ph/0104165](https://arxiv.org/abs/hep-ph/0104165), 12.4 TeV; two joined bubbles and what stops the smaller from emptying, [arXiv 1505.06115](https://arxiv.org/abs/1505.06115); films ruled by stiffness and not by tension, [cond-mat/0301325](https://arxiv.org/abs/cond-mat/0301325) and [cond-mat/0009025](https://arxiv.org/abs/cond-mat/0009025); beams at LEP, [EPAC 1998](https://epaper.kek.jp/e98/PAPERS/WEY01B.PDF).
*Standard, from memory:* the law of Young and Laplace, the bending energy of thin skins (Helfrich 1973, Canham 1970), the second variation of area, the critical bubble.

Scripts and outputs: `research/2026-12-23_spherical-voxel-working-scripts/pressure/`.
