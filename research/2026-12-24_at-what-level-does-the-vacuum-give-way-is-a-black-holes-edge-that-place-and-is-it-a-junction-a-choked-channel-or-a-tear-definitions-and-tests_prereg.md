# At what level does the vacuum give way, is a black hole's edge that place, and is it a junction, a choked channel or a tear? Definitions and tests

**Date:** 2026-12-24, 20:00Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Ten lines, Q600 to Q609 (Q208 to Q299, Q300s, Q400s and Q500s are kept for steps that run beside this one). **None is worked by script at this commit; section 5 says what is expected by head, and that is nearly all of it.** Paper only: arithmetic, closed formulas, one equation for a wave that passes a hump, solved at fixed rates. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the medium at rest or in steady flow round a mass; the medium under a steady local load. *Where:* bulk, from one voxel to billions of kilometers. *How fast:* at rest; slow against one voxel's own rate; a few hundred hertz for the merger signal. *How strong:* large signal, which is the point of the note. *Depends on our net:* hardly. The voxel's spacing enters Q601, Q606 and Q609; no ties, no net and no electron object enter any line.
**Inputs, named as Grant's ruling asks.** Light's speed, the strength of gravity, the electron's weight and charge. Planck's constant enters two numbers only, the edge's temperature in Q604 and the length $\ell_{node}$. The voxel's spacing is taken at $5\times10^{-28}$ m, the coarsest used on the branch; $\ell_{node}$ and the Planck length stand beside it where they matter.
**Put in by hand:** the law of slowing outside a mass, $1-2GM/(rc^2)$. It is measured, and nothing on the branch supplies it.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *The books*: the volumes and the knowledge base on `main` @ `f16a83e`. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, in the project chat, 19:19Z: "Does it do anything itself, or is it hard braced against its neighbors and it dilutes any action through them? Of course, based on its current ground energy state, which may or may not be above open free vacuum, right? It almost feels like this large signal is something we could walk in terms of the concept of what a black hole means here. An actual phase transition in the medium, a melting of the voxels, question mark?"

At 19:20Z: "If it's a material, there should be a yield or rupture point. And look at the event horizon. Seems awefully like a transistor junction". At 19:21Z, to the offer of this lane: "Yes, but also review the thermodynamic process of the universe within AVE". That review has its own test note, beside this one. Questions and pictures, not rulings.

## 2. Words

A yield point can be set by five different things. They part company at once, because a black hole's edge comes at every size.

- **Level.** How deep a place lies: $GM/(rc^2)$, a share of $c^2$. Clocks there run slow against clocks far off. In circuit words it is the voltage of a point against a far ground.
- **Pull.** The level's change per length, $GM/r^2$. The field.
- **Stretch.** The pull's change per length, $GM/r^3$. It is what is left to feel in free fall. The mean density inside goes the same way.
- **Load.** Energy or force at one place: a pressure, a tension, a field energy, in J/m³.
- **Heat.**

*The edge* is the place from which no signal comes out, at $2GM/c^2$. *The books* have a second one at $7GM/c^2$, where they say the shear and bulk stiffness go to nought.

*Two readings of the medium at the edge.* **Standing:** the voxels stay where they are and every wave slows, to a stop at the edge. This is the books' reading ("nothing literally advects") and fits Grant's ruling that waves slow under strain. **Flowing:** waves keep their speed through the voxels and the voxels run inward, at the speed of light at the edge. *Standard:* outside the edge both give the same clocks, the same paths and the same light. They are two accounts of one set of measurements until the voxel's own size matters.

*A transistor's two limits.* A field-effect transistor has two marks on its data sheet. **Pinch-off:** the channel can carry no more once its far end has dropped by a set share of the gate's own level. **Breakdown:** the crystal gives way where the local field is too high. The first is a level. The second is a field. A diode junction that breaks down backward is the second kind.

## 3. How each is worked

- **Q600, Q602, Q603.** Published sizes, distances, masses and speeds, with the formulas below. Paths of light in the books' law by the rule that $n\,r\sin\psi$ stays the same along a ray.
- **Q601, Q609.** The level, its first and second changes, at high precision. For a voxel held still the *share of its clock rate lost across it* is the spacing times the slope of the logarithm of the clock rate along a real ruler. *Full scale* is a level that changes by $c^2$ across one voxel; the stretch across one voxel is $GM d^2/(r^3c^2)$ of that, with $d$ the spacing.
- **Q604.** A gated channel without friction, *standard* (Dyakonov and Shur): level $U$, wave speed $s^2=eU/m$, flow $v$, with $v^2/2+s^2$ and $Uvw$ kept along a channel of width $w$. An inflow at the speed of escape, $v^2=2GM/r$. Temperature at a choke, *standard* (Unruh): $T=\frac{\hbar}{2\pi k_B}\left|\frac{d(v-s)}{dx}\right|$.
- **Q605.** The kernel $S(A)=\sqrt{1-A^2}$ with each strain $A$ that the books use for gravity, as a series in $GM/(rc^2)$.
- **Q606.** The delay is the time for light down to one spacing from the edge and back to the light ring. The hump is the standard one for a wave with two lobes, solved at fixed rate, in steady state.
- **Q607.** Flow at the speed of escape carries less and less through smaller spheres, so voxels have to vanish on the way: the share per second is $\frac32\sqrt{2GM/r^3}$. For standing still, the published clock comparisons.
- **Q608.** Published loads against the books' four ratings.

## 4. What would count

The yield has to come at the same size in $GM/c^2$ from a few suns to billions of suns; to leave alone every place where matter and light are seen to be as usual; and, if it is a material's yield, to be something a voxel could notice.

## 5. Expected by head before this note was fixed

I have been through all ten by head, so what this note protects is the choice of figures and the bounds, not surprise. Four numbers from the repository's constants were already printed by script earlier today: $\ell_{node}=3.8616\times10^{-13}$ m, the medium's density $7.9097\times10^6$ kg/m³, the shear rating $1.0375\times10^{22}$ Pa and the pressure at which the books' bulk law gives way, $-0.377$ of the medium's energy density.

- **It is a level, not a load.** M87*'s disc is some 1,650 times as wide as our own galaxy's, for some 1,250 times the mass. The power is about 1.04. Pull gives a half, density a third.
- **But a voxel cannot tell a level.** In free fall it feels stretch only, about $10^{-64}$ of full scale. Held still it does feel something: the clock rate falls to nought at the edge, so the last voxel before it loses all of what is left, for every mass. So *a standing medium has to give way in a skin one voxel deep, and a flowing one does not*. The level says where, and the voxel's strength says how thick the skin is.
- **The books' own law has no edge.** With $n=1+2GM/(rc^2)$, $n$ is 2 at the Schwarzschild radius and not boundless, as they say.
- **$7GM/c^2$ is ruled out** by pulsars that shine from inside it, among others.
- **The transistor is the right picture and the junction is the wrong half of it.** The edge is pinch-off, not breakdown.
- **A standing net that loses nothing is a mirror with a delay.** I expect the first echo after 0.1 to 0.2 s, and too loud to have been missed. I do not know the share that gets through the hump; I guess 30 to 60 per cent.
- **Prices.** A flow needs voxels to vanish everywhere round every mass, at a rate that dwarfs the expansion. Standing still needs every wave to slow alike.
- **No local yield has been seen.** Every local rating the books print is passed somewhere in nature.

## 6. The lines, fixed before any is worked by script

- Q600: "what sets the edge: the dark disc's size in the two pictures goes as the mass, taken from stars, to a power between 0.95 and 1.15; if an edge were set by the pull or by the density instead, and fixed by the one in our own galaxy, a hole of 35 suns would have an edge more than 50 times as wide as the 350 km at which the two of GW150914 were still seen apart"
- Q601: "what one voxel feels, at a spacing of 5e-28 m: in free fall the pull differs across it by less than 1e-60 of full scale at the edge of ten suns, and by less for heavier holes; held still at one spacing from the edge it loses all that is left of its clock rate across one spacing, to 1 per cent, alike for one sun, ten, 4.3 million and 5.4 billion"
- Q602: "the books' own law of slowing, n = 1 + 2GM/(rc^2), leaves light half its speed at 2GM/c^2, stops it nowhere outside the center and allows no closed orbit of light; the dark disc would be 4 GM/c^2 in radius if whatever reaches 2GM/c^2 is lost and 9 if whatever reaches 7GM/c^2 is, where the standard law gives 5.196; the picture of the one in our own galaxy is within one of its errors of 5.196 and more than five of them from 9"
- Q603: "matter is seen inside 7GM/c^2: 7GM/(Rc^2) is above one by more than the quoted errors for all three pulsars with both mass and width measured, 1.35 or more for the heaviest; each is at least twice as wide as 2GM/c^2 at its middle value; and bodies that filled 7GM/c^2 would have touched at 700 to 750 km, at a signal of 45 to 55 Hz, where GW150914 was followed to 350 km and 150 Hz"
- Q604: "two limits, and the edge is like the first: in a gated channel without friction the flow chokes where the level has fallen by one third of its swing, at any length and any swing, while the slope there goes as one over the length; an inflow at the speed of escape chokes at 2GM/(rc^2) = 1, at any mass, while the slope there goes as one over the mass; and the rule for the temperature of a choke gives Hawking's to 1e-9"
- Q605: "of the four ways the books put gravity into their kernel S, the two whose squared strain is in proportion to GM/(rc^2) to start with slow a clock by GM/(rc^2), as measured, and stop it at 2GM/c^2; the two whose strain itself is r_s/r or 7GM/(rc^2) slow it by nothing at that order, where the slowing is measured to 2.5 parts in 100,000"
- Q606: "if the net stands still and loses nothing, all that falls in comes back: for 62 suns without spin after 0.09 to 0.24 s, for any spacing between 4e-13 and 1.6e-35 m; a wave at the ring-down rate gets through the hump at the light ring with 30 to 60 per cent of its power; so if as much goes in as out, the first return carries at least five times the power that a search of that signal leaves room for (0.21 in amplitude, 95 per cent)"
- Q607: "the prices: if voxels run in at the speed of escape, the share of them that has to vanish each second is 2.6e-3 at the Earth's surface, more than 1e14 times the rate at which the expansion adds them; if they stand still, every wave, the electron's and light's, has to slow alike with the level to better than one part in a million"
- Q608: "the books' four local ratings are passed in nature with nothing seen to give way: stress, 1.04e22 Pa, more than 1e9 times over by the electric tension at a uranium nucleus's surface and more than 5e12 times over by the push inside a proton; field, 1.32e18 V/m, more than 1000 times over at that nucleus, with its one electron's level as reckoned; magnetic, 1.89e9 T, more than 50 times over on a magnetar that shines; heat, 5.93e9 K, more than 300 times over in a collider's fireball"
- Q609: "where a voxel would truly be torn: the pull changes by full scale across one voxel only at 1.5e-17 m from the center of ten suns at a spacing of 5e-28 m, and at 1.3e-7 m if the spacing were l_node; that place would lie at the edge only for a hole lighter than 1 kg in the one case and lighter than 1e15 kg in the other"

**What each outcome would show.** Q600 failing: size and mass do not keep step, and a level does not set the edge. Q601's second half failing: a standing medium could pass the edge without a local failure, or would fail at some sizes only. Q602 *holding:* the books have to change their law of slowing before they can speak of an event horizon. Q603 *holding:* $7GM/c^2$ cannot be where matter or the medium gives way. Q604 failing: Grant's transistor is a likeness of words only. Q605 failing: the kernel cannot carry gravity in any of the books' forms. Q606 failing in its last part: a perfect mirror just outside the edge is still open. Q608 failing on a rating: that rating may stand. Q609 is arithmetic.

**To be reported and not tested.** The three accounts of the edge (a mirror, a matched load that swallows, a choked flow) side by side with what has been measured. The largest loads known, of each kind, as a floor for any local yield; the thread on the steady push asked for it. What Grant would have to rule on.

**What it cannot show.** What a voxel is, why light and clocks slow with the level, or by which law. Whether the medium stands or flows. What lies inside. Pair making is kept apart on purpose: section 9BA of the living document finds it to be a gap being crossed and not a yield.

## 7. Sources

The books, on `main` @ `f16a83e`:

- `manuscript/vol_3_macroscopic/chapters/03_macroscopic_relativity.tex`:186: "\textbf{nothing literally advects} --- the bulk substrate is at rest in the CMB frame"
- `manuscript/vol_3_macroscopic/chapters/02_general_relativity_and_gravity.tex`:43: "marks the point where the EM-transverse refractive strain $n(r)-1 = 2GM/(c^2 r)$ reaches unity and $n(r) \to \infty$"
- `manuscript/vol_3_macroscopic/chapters/03_macroscopic_relativity.tex`:198: "is the separate, deeper boundary at $r_{sat}=7GM/c^2=3.5\,r_s$"
- `manuscript/vol_3_macroscopic/chapters/15_black_hole_orbital_resonance.tex`:417: "beyond unity --- the topology is destroyed"
- `manuscript/vol_3_macroscopic/chapters/20_white_dwarf_predictions.tex`:103: "z_{\text{AVE}} = \frac{1}{\sqrt{1 - 2GM/(c^2 R)} \cdot S(\varepsilon_{11})} - 1"
- `manuscript/ave-kb/vol3/cosmology/ch15-black-hole-orbitals/ave-bh-horizon-area-theorem.md`:84: "matter cannot exist inside $r_{\text{sat}} = 7 G M / c^2$ per Regime IV ruptured topology"
- `manuscript/ave-kb/vol3/cosmology/ch15-black-hole-orbitals/ave-bh-horizon-area-theorem.md`:77: "photons see standard Schwarzschild geometry with the photon sphere at $r_{ph} = 3GM/c^2$"
- `manuscript/vol_9_vacuum_datasheet/chapters/07_saturation_characteristics.tex`:27: "$r_s/r$ (gravitational metric strain)"
- `manuscript/vol_9_vacuum_datasheet/chapters/07_saturation_characteristics.tex`:45: "only spatial gradients of $A$ across the substrate are physically observable, not absolute per-node values."
- `research/2026-06-11_dark-sector-response-characterization.md`:238: "Under that convention `S(A(r))=√(1−r_s/r)`"
- `manuscript/vol_4_engineering/chapters/11_experimental_falsification.tex`:151: "The Event Horizon acts as a hard reflective boundary (Total Internal Reflection)."
- `manuscript/ave-kb/vol2/appendices/app-f-solver-toolchain/semiconductor-junction-analogy.md`: the shell between $7GM/c^2$ and $2GM/c^2$ as the depletion region of a junction, with a data sheet. It is the books' own transistor picture, and the prior art for Grant's.

Published:

- Sizes: M87*, <https://dspace.mit.edu/handle/1721.1/133292.2>, with its mass from stars, <https://arxiv.org/pdf/2611.05486>; our own galaxy's, <https://arxiv.org/pdf/2311.08680>, <https://www.arxiv.org/abs/2311.09484>, with its mass, <https://www.arxiv.org/abs/2112.07478>.
- Pulsars: <https://www.arxiv.org/abs/2406.14467v2>, <https://arxiv.org/abs/2407.06789v1>, <https://authors.library.caltech.edu/records/p7g3f-efq19>. A disc of gas that reaches inside $3GM/c^2$: <https://www.arxiv.org/abs/1506.00007>.
- The merger: <https://arxiv.org/pdf/1608.01940>. Echoes: <https://arxiv.org/pdf/2302.12158>, <https://arxiv.org/pdf/2112.06861>.
- Clocks: <https://arxiv.org/abs/1812.03711>, <https://arxiv.org/abs/2010.06620v1>.
- Channels: the choke, <https://scilit.com/publications/4537268aba226ab3cc92250b9e444383>; pinch-off and the high field beyond it, <https://www.ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf>.
- Black holes as a flow: <https://arxiv.org/abs/gr-qc/0411060>. Nets at an edge: <https://arxiv.org/abs/hep-th/9908099>, <https://arxiv.org/abs/hep-th/9709166>.
- Loads: uranium's one electron, <https://arxiv.org/pdf/2309.15456>; the push in a proton, <https://www.energy.gov/science/henp/articles/quarks-under-pressure-proton>; the fireball, <https://portal.fis.tum.de/en/publications/temperature-measurement-of-quark-gluon-plasma-at-different-stages/>, <https://arxiv.org/abs/1603.04775v2>; magnetars, <https://arxiv.org/pdf/1309.4167>.

*From memory:* the distance to our own galaxy's center, 8.277 kpc; the radius of a uranium nucleus, 7.4 fm; the standard hump.
