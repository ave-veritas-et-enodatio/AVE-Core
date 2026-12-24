# What does it cost the medium to run in? A stream round every mass, or a drain into black holes only, and how slow may the drain be? Definitions and tests

**Date:** 2026-12-24, 22:20Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Twelve lines, Q632 to Q643. **None is worked by script at this commit; section 5 says what is expected by head.** Paper only: closed formulas, one wave equation on a net solved at fixed rates, and paths of small parcels under Newton's law. No engine, no medium stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the medium's own steady motion round a mass, and a small wave on it. *Where:* from one voxel to a galaxy; bulk. *How fast:* the flow is steady; the waves run from a few hundred hertz, the mergers, to $6\times10^{29}$ hertz, the highest light. *How strong:* the medium at large signal near a black hole and at small signal everywhere else. *Depends on our net:* hardly. Any net whose voxels have a top rate does the same in Q639; the rest uses only a count of voxels.
**Inputs, named as Grant's ruling asks.** Light's speed, the strength of gravity, masses, sizes and speeds as measured. Planck's constant enters Q636 only. The voxel's spacing is taken at $5\times10^{-28}$ m, the coarsest used on the branch.
**Put in by hand:** the law of slowing outside a mass, as measured; for the drain, that voxels are neither made nor lost and each keeps its size.
**Labels.** *Grant*: Grant's own words or card taps. *Standard*: textbook or published. *The books*: the volumes and the knowledge base on `main` @ `f16a83e`. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. Why this step

Section 9EC of the living document found that near a black hole three things cannot all be true: the medium stands still, it loses nothing, it is in good order. Question 93 asked which gives. *Grant*, by a tap on the card, 22:03Z: "Standing still: let it run in". The card said what follows: work out on paper what running in costs, in energy, order and noise, and that it can fail. The tap settles which way is worked. It does not settle that the medium runs in.

**A correction first.** Sections 9EA and 9EC, both result notes, and the card say that a medium which runs in loses voxels round every mass, 0.26 per cent of them a second at the ground. That is true of one way of running in and not of the other:

- **The stream.** The medium falls freely from rest far away, into every mass. Its speed is then the whole reason that clocks run slow. It has to lose voxels all the way in.
- **The drain.** Voxels are neither made nor lost and each keeps its size. Then the same volume crosses every sphere in a second. At the center of a star there is nowhere for it to go, so round a star the medium stands still. Into a black hole it can go, because nothing asks that it come out.

The second is not mine. It is how the medium moves in one corner of a published theory (Einstein and aether; Horava), and how space is sliced in many computations of merging black holes. The books hold a third view, that the medium is at rest with the cosmic background and "nothing literally advects".

## 2. Words

- **Loss of volume.** The share of the medium that goes in a second of its own time. For a steady flow inward with speed $W$ in units of light's speed it is $(c/r^2)\,d(r^2W)/dr$.
- **A hole's edge.** Where $2GM/(rc^2)=1$; its radius is $r_s$.
- **The drain's strength.** $W=C/r^2$, with $C$ one number. The largest $C$ that a steady flow can have is where the clocks of the voxels stop at some radius for good.
- **A swing.** One full period of a wave, counted by a clock far away. Voxels that run in are counted per column of voxels, by the same clock.
- **A wave's measure, $\mu$.** Its rate over the edge's own rate, $c^3/(4GM)$ without spin, as in section 9EC.
- **$y_e$.** How many voxels lie between a black hole's edge and the place further in where a drifting voxel's clock stops. It is the drift at the edge over the edge's own rate, in spacings.
- **The return.** The share of a wave's *power* that comes back out.
- **Yield load.** The load past which a solid gives in shape. The books put it at $1.04\times10^{22}$ Pa.

## 3. How each is worked

- **Q632, Q635.** Closed formulas, with a numerical integral as a second way.
- **Q633.** Algebra by machine: the curvature of a flow with even clocks and even rulers, to first order; and the condition that rulers stay even in empty space, for the free fall toward two equal masses.
- **Q634.** Paths of parcels through the Earth, with its measured layers of density, and through the Sun, with a standard gas ball in two versions. A stream crosses itself where parcels from two sides reach the line behind the body.
- **Q636.** First-order quantum rules. A voxel goes in a time $T$, smoothly. Two ways for matter to feel it: only through the flow it makes, a sink of one voxel's volume, which is how the stream makes gravity in the first place; or also by contact, with the strongest push a voxel has, $\hbar c$ over its size, over its own volume. While it goes it is an empty spot for light.
- **Q637, Q638.** The standard steady slices of a black hole, their inner volume by direct integration, and the time they take to settle.
- **Q639.** Close to the edge the voxels' clock rate rises in step with the distance $y$, in spacings, from the place where it is nought, and the voxels drift inward together. A wave of one fixed rate obeys
$$\Big(-i\mu-y_e\frac{d}{dy}\Big)\frac1y\Big(-i\mu-y_e\frac{d}{dy}\Big)F(y)=\big(y+\tfrac12\big)\big[F(y+1)-F(y)\big]-\big(y-\tfrac12\big)\big[F(y)-F(y-1)\big],$$
the last term dropped where $y<\tfrac12$. It is solved on a grid, with the wave coming in from outside given and everything that goes out taken up. Checked by the count that such an equation conserves, by a finer grid, by another rule for the last voxel, and by a closed solution.
- **Q640, Q641, Q642, Q643.** Closed formulas for a sink in a uniform stream, with measured numbers. A ball pushed through a stuff with a yield load $k$ moves only if pushed harder than $2\pi R^2k/0.143$, *standard*. The steady drain does work $8\sqrt3\,\pi kCc$ against such a load per factor 2.718 in distance, and $16\pi\eta C^2c^2/r^3$ against a friction $\eta$ outside $r$.

## 4. What would count

Running in can be paid for if there is one kind of it that loses no voxels where matter and light would show it, that is black for every wave seen to go in, and whose friction, yield and weight fit what is measured. The stream fails if heat, noise, crossing or gravity's waves rule it out. The drain fails if the least drift that keeps a hole black is more than the largest that a steady drain can have, or if a wave goes on coming back however fast the drift.

## 5. Expected by head before this note was fixed

- **The stream is dear.** Nearly all of its loss is in empty space, where nothing is there to set it off. It is a dust, and dust falling past a body crosses itself behind it. A flow has three numbers at each place and gravity needs six.
- **Noise is not what kills it.** In an earlier estimate by head I had found no time $T$ that suits both light and cold matter. Done again with the response of a whole crystal that is wrong: I now expect a window, wide if matter feels only the flow, narrow if it also feels contact.
- **The drain needs one voxel a swing.** For a slope that goes on for ever the equation of Q639 has a closed solution. A wave comes back only after its wave number has run through one whole turn of the net, and by then its rate is lower by the number of voxels that have run in per second. So a wave comes back lowered in pitch, and one whose rate is under that number does not come back at all. The edge matters no more than the last voxel or two.
- **So the drain may be very slow,** and nothing in the light of a black hole tells how slow.
- **Near a hole the medium changes its shape whichever way one picks,** because holes move and nothing comes out at their back. That gives the yield point of Grant's 19:20Z message a job.
- **But a yield load cannot do that job.** A load worth the name would have stopped the heaviest holes in their tracks, or eaten them. This one I had not seen before today.

## 6. The lines, fixed before any is worked by script

- Q632: "a medium that falls freely from rest far away loses 2.63e-3 of itself a second at the ground; between the ground and the Moon's distance 460 to 475 times as much is lost as inside the Earth; and if it were lost inside the Earth only, the pull at the Moon would be 1e5 to 4e5 times too weak"
- Q633: "a flow with even clocks and even rulers cannot carry gravity's waves: to first order its curvature has no part that lies wholly in space, and theirs has; and for two equal masses the rulers cannot stay even, by an amount that falls off with distance just as the two masses' own difference from one does"
- Q634: "one medium cannot fall freely past many masses: the Sun's stream past the Earth, 51 to 52 km/s, crosses itself 7 to 14 Earth radii behind the Earth, short of the Moon, and our galaxy's stream past the Sun crosses itself inside the Sun"
- Q635: "a voxel that goes may leave next to nothing: at most 3e-6 to 9e-6 joules for each cubic metre gone, by the heat that comes out of Uranus, the Moon and the Earth, and at most 2e-5 to 5e-5 by cold copper in a laboratory; the books' energy of a cubic metre of medium is 1e28 to 1e30 times that"
- Q636: "noise does not rule the stream out: if matter feels only the flow, any time from under 1e-23 s to over 1e-12 s will do for a voxel to go; if matter also feels contact, there is still a stretch of times left, the longest at least ten times the shortest"
- Q637: "a medium whose voxels are neither made nor lost stands still round a star and drains into a black hole at up to (3 sqrt 3/4)(GM/c^2)^2 c/r^2, which is 0.325 of light's speed at the edge; the volume that takes in, 16.3 (GM/c^2)^2 c a second, is what the inside of the hole gains, to 1 per cent by direct integration, so none need be lost inside either"
- Q638: "the full drain sets in by itself: started at rest it is within 1 per cent of full after 4.0 to 4.6 GM/c^3, a minute and a half for our galaxy's hole, and what is missing then falls 2.718 times in each 0.92 GM/c^3, to 2 per cent"
- Q639: "a drain is black if at least one voxel runs in for each swing of the wave: at measure 30 the return falls below 0.35 per cent at a y_e between 4 and 6, where the rule gives 4.8, and stays below; at measure 0.632, a ring-down's, it does so between 0.1 and 2; so at 5e-28 m the light of the pictures asks for a drift at the edge of 3e-25 to 5e-25 of light's speed, a merger for less than 1e-32, light of 2.5 PeV for about 1e-6, and the full drain is black for every wave longer than some four voxels"
- Q640: "a hole that moves at 370 km/s through the medium and drains at the full rate takes in a tube 30 to 35 of its edge radii in radius, and bends the medium for good past the books' share 0.085 within 60 to 100 edge radii of its way; one that takes in nothing still pushes aside a tube as wide as itself; so near holes the medium changes its shape whichever way one picks, and that at the pace of the orbit where two holes circle"
- Q641: "the full drain turns 5.3 eta r_s c^2 of power into heat against a friction eta, so for a hole of any mass to have lasted ten billion years eta must be under 3e8 to 5e8 Pa s, five to six times under what gravity's waves allow; and if the heat came out as the light that was looked for at Gaia BH1, under 30 to 100 Pa s"
- Q642: "a yield load cannot be what lets the medium give near a hole: M87*'s stays within 0.03 arcsec of its galaxy's middle, so a medium that goes round it gives at under 1 to 100 Pa, and by the greatest pull its galaxy has at under 500 to 5000 Pa; a medium that drains into it at the full rate for ten billion years gives at under 200 to 2000 Pa, or the work would have used up the hole; the books' yield load is at least 1e17 times too high"
- Q643: "the medium that drains must not weigh: its energy density plus its pressure must be under 5e3 to 2e4 joules per cubic metre, or M87*'s hole would have gained its own mass in ten billion years, and the books' figure is 1e19 to 1e21 times that; and all black holes together take in less than 1e-18 of the volume that growth adds"

**What each outcome would show.** Q639 *failing:* either the drain cannot keep a hole black at all, or it takes more than a count of voxels to say when it does. Q636 *failing:* noise alone rules the stream out. Q634 *failing:* one medium could fall past many masses after all. Q642 *failing:* a yield load of ordinary kind is allowed near a hole. Q632, Q635, Q640, Q641 and Q643 are arithmetic on measured numbers. Q633, Q637 and Q638 are checks of known mathematics. So four lines can fail: Q634 in its numbers, Q636, Q639 and Q642.

**To be reported and not tested.** Which kind of running in is left, and at what price. What drives a drain. What Grant would have to rule on. What has to be corrected in earlier sections.

**What it cannot show.** Whether the medium moves. Why clocks slow near a mass: for the drain that has to be put in, as for a medium at rest. What lets a net flow in shape and carry light and gravity's waves at the same time. Spin is left out. Close to the edge the numbers of Q640 to Q642 are flat-space reckoning, good to a factor of a few.

## 7. Sources

The books, on `main` @ `f16a83e`:

- `manuscript/vol_3_macroscopic/chapters/03_macroscopic_relativity.tex`:186: "\textbf{nothing literally advects} --- the bulk substrate is at rest in the CMB frame"
- `manuscript/ave-kb/common/the-abandoned-interior.md`:177: "observationally identified with the **CMB-isotropic frame.**"
- `manuscript/ave-kb/vol2/particle-physics/ch05-electroweak-mechanics/gauge-boson-masses.md`:38: "**no finite $K$ is incompressible**". *Grant* had the old premise struck on 2026-08-03. The drain does not ask for a stiff voxel. It asks that voxels are neither made nor lost, and that the loads on them are far too small to squeeze them.
- `manuscript/vol_1_foundations/chapters/04_continuum_electrodynamics.tex`:271 and `manuscript/vol_4_engineering/chapters/01_vacuum_circuit_analysis.tex`:373: the yield load, as used in section 9EA.

Published, read on 2026-12-24, some in summary only:

- A medium at rest round stars and falling into black holes: Eling and Jacobson, <https://arxiv.org/pdf/gr-qc/0604088>. The volume-keeping corner of such theories, with black holes that look like the standard ones from outside: Franchini, Herrero-Valea and Barausse, <https://arxiv.org/pdf/2103.00929>; where it stands with measurements: <https://arxiv.org/pdf/2307.13039>.
- Steady slices and how they settle: Beig and O Murchadha, <https://arxiv.org/pdf/gr-qc/9706046>. The growing inside of a hole: Christodoulou and Rovelli, <https://arxiv.org/pdf/1411.2854>. The river picture: <https://ar5iv.labs.arxiv.org/html/gr-qc/0411060>.
- Freely falling media cross themselves: Jacobson and Mattingly, <https://ar5iv.arxiv.org/html/gr-qc/0007031> ("geodesics launched normally from a spacelike surface will typically cross"); Contaldi, Wiseman and Withers, <https://eprints.soton.ac.uk/454780/>.
- Nets falling in: <https://arxiv.org/abs/hep-th/9908099>, <https://arxiv.org/abs/hep-th/9709166>.
- Heat: the Earth, 91.6 mW/m2, <https://en.wikipedia.org/wiki/Earth%27s_internal_heat_budget>; the Moon, 18 mW/m2, <https://www.osti.gov/biblio/5787569>; Uranus, 78 mW/m2, <https://arxiv.org/pdf/2502.20722>; cold copper, $10^{-11}$ W/kg unexplained, <https://arxiv.org/pdf/1801.06857>.
- Knocks seen in 92 kiloton-years of water: <https://www.arxiv.org/pdf/hep-ex/0501064>. Light of 2.5 PeV from 1.4 kpc: <https://arxiv.org/html/2310.10100v4>.
- Dark holes: Gaia BH1, <https://arxiv.org/pdf/2311.05685>. Friction and gravity's waves: <https://arxiv.org/pdf/1603.02635>.
- M87's hole at the middle of its galaxy: <https://arxiv.org/pdf/1506.07607>. The Sun's motion against the cosmic background, 369.82 km/s: <https://www.aanda.org/articles/aa/full_html/2020/09/aa33880-18/T3.html>. The galaxy's escape speed at the Sun: <https://arxiv.org/pdf/2402.00108>. The mass in black holes: <https://arxiv.org/pdf/astro-ph/0405585>.
- A ball in a stuff that yields: Beris and others 1985, <https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/creeping-motion-of-a-sphere-through-a-bingham-plastic/58DA7E990C0D389D714EC311337CB0E0>, with the meaning of its number from <https://arxiv.org/pdf/2005.08429>.
- The limit on what may come back from a merger: <https://arxiv.org/pdf/2610.12429>.

*From memory:* the Earth's layers of density (PREM), the gas ball (Emden), long waves scattered by small spots (Rayleigh), the damping of gravity's waves by friction (Hawking).
