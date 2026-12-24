# The boundary has to tremble. Does its own shaking hold voxel and gap level, does it leave a small offset, and which pushes fade or grow on the way out to the electron? Definitions and tests

**Date:** 2026-12-24, 23:49Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Seven lines, Q537 to Q543 (this lane keeps the Q500s). **None is worked by script at this commit; section 7 says what is expected by head.** Paper only: shapes of least energy, the rates of small ripples, sums of half quanta, arithmetic on published strengths. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the boundary between voxels and gaps in its state of rest, which with Planck's constant is not a state of standing still. *Where:* local, ripples from next neighbors down to a fraction of a voxel; the offset asked about is the average over the bulk. *How fast:* the ripples' own rates; the push of the shaking is a steady one. *How strong:* small signal, to first order in Planck's constant; the shape of the valley in Q537 is large signal. *Depends on our net:* the numbers do. The sign in Q538 does not, *by head.*
**Inputs, named as Grant's ruling asks.** **Planck's constant is an input here, and it is the cause of all the shaking.** Also light's speed, the unit of charge, the electron's weight, the published strengths of the known pushes, and the electron's top speed set equal to light's.
**Put in by hand:** a boundary with a stiffness and with a mass for each piece of surface; a net that holds the voxels in place; the two-part wave with spin tied to motion, exclusion's sign, a half-full sea. The stiffness has been put in since section 9DA of the living document. **The mass of the boundary is new here.** Nothing is claimed about what is inside a voxel. "Voxel" and "gap" are the names of the two sides of the boundary.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*, typed at 23:01Z: "If you stepped back and evaluated this from a systems or dynamics perspective, what is intuitive and physically motivated that we are overlooking?" My answer was motion: in this lane the boundary stands still and only the waves on it move, but with Planck's constant as hardware a boundary with any give has to tremble. I added two guesses: the shaking might hold voxel and gap level where tension alone lets them fall, as a vibrating hand holds up an upside-down pendulum, and it might leave a small offset.

*Grant*, by a tap at 23:29Z: "Let the boundary tremble". It chooses the step and is not a ruling. *Grant*, typed in the project chat at 23:29Z: "Are we dancing around the concept of screening?" Section 6 takes that up.

## 2. The boundary and its stillness

The net is the four-port one. Voxel and gap are level when each has half of space. Space is divided into one voxel and one gap for every $8R^3$, which defines the voxel radius $R$. The boundary has

- a **stiffness** $\kappa$: bending costs $\frac{\kappa}{2}(2H)^2$ for each piece of surface, with $H$ the average bend. *Put in.*
- a **tension** $\gamma$: surface costs $\gamma$ for each piece.
- a **mass** $\sigma$ for each piece of surface. *Put in, new.*

One number then says how still it is. I call it the **stillness**

$$S=\frac{\sqrt{\kappa\sigma}\,R^2}{\hbar}.$$

It is the boundary's own action against Planck's constant. In circuit words it is an impedance match: $\sqrt{\kappa\sigma}$ is what a ripple meets on the boundary, and $\hbar/R^2$ is what Planck's constant brings to one voxel. At a large $S$ the boundary all but stands still. The "natural" stiffness of section 9DA, $\hbar v_s/R$, together with ripples that at a wave number of $1/R$ run as fast as the electron's wave on the boundary, $v_s$, would be $S=1$. The offset is $x$, the voxels' share of space less one half.

**Voxels are held in place** by the net, as in the fairer test of section 9DA. The gaps are free, and so is the size of every voxel.

## 3. What the shaking pushes

*Standard:* a wave of rate $\omega$ keeps half a quantum, $\frac12\hbar\omega$, at rest. If the rates depend on the shape, the half quanta push on the shape. Three kinds of wave ride the boundary: its own ripples, light, and the electron's sea, which counts with the other sign.

**Most of that push is only surface.** *By head:* the short waves do not feel the shape. They only count the surface, so what they do is add to the tension. For a wave as fast as light with its shortest wave fixed at wave number $q$ it is $+\hbar cq^3/12\pi$ for light held on the boundary and $-\hbar cq^3/6\pi$ for the electron's sea.

**And that part drops out in a medium that has settled** (*by head, from standard pieces*). If new boundary can form, it forms until one more patch costs nothing. Then the whole tension is nought, whatever the shaking puts into it, as in the skin of a cell or in a soapy film that can draw on the liquid. So here I count a fixed number of waves for each voxel, and I take out the change that comes from the surface alone: every sum is brought back to the surface of the level state. What is left is what the shaking does to the *resistance to bending*, and this is what can hold voxel and gap level.

**By head it is a loss.** A bend slows a short ripple of rate $q^2$ (in units of $\sqrt{\kappa/\sigma}$) by $\frac34(2H)^2$ on the average over directions. With $N$ ripples for each voxel the half quanta then change by $-4.6\,Nx^2$, in units of $\hbar\sqrt{\kappa/\sigma}/R^2$, where the stiffness itself holds with $+47.4\,S\,x^2$. So the shaking makes the valley shallower. The same step gives the two published figures for a flat film: $\frac{3}{4\pi}kT$ of stiffness lost for each factor of $e$ in length when a film is warm, and $\frac{3}{16\pi}\hbar\gamma/\sqrt{\kappa\sigma}$ gained when a film at rest is under tension.

## 4. How it is calculated

- **The level film** and films at other shares come from the scripts of section 9DA. For a share off level the film of least bending energy is found: twice the bend, $M$, obeys $\kappa(-\nabla^2M-|h|^2M+\frac12M^3)+\gamma M=P$, with $h$ the bending tensor and $P$ the push that keeps the share.
- **The ripples** are the small moves about that film. Their energy is written out in `tm_film.py`. On a ball it gives the known levels $(l-1)\,l\,(l+1)(l+2)$, and on the level film it is the square of the operator of section 9DA. Both were tried before this note.
- **Sums** run over a grid of phases from cell to cell, four each way or more, on coverings of 14 and 20 or more steps to the cell. The $N$ slowest ripples for each voxel are kept. A sum at $\pm x$ is averaged and divided by $x^2$, with $x$ of 0.05 and 0.1.
- **The electron's sea** is the sum of the electron's own rates on the same films, counted with a minus sign. **Light held on the boundary** is the plain wave on it, with half a quantum each. Both have rates that go as one over the root of the surface.
- **A neck's swing** is the root mean square of the average path of the boundary round a port, weighed by $e^{-(z/0.2R)^2}$ along the port's axis, within 0.6 $R$ to either side. The waist of a neck on the level film has a radius of 0.71 $R$. A neck *stays open* if three times its swing is less than its waist.
- **Shapes drawn from the shaking.** Every ripple that repeats from cell to cell, up to 20 for each voxel, gets a size drawn from its own law of rest, for $S=10$. On each shape the electron's level is worked, with its sign, and the average bend is read off.
- **The drag.** The same ripples, up to 40 for each voxel, are laid one at a time on the level film, up and down, at a small size. From the change of the electron's top speed and of light's, to second order, follows the change for the ripple's size at rest. *The ripple is taken as frozen while the wave passes.* Light is taken in the reading that gives two free waves: its electric part lives on the boundary and its magnetic part in all of space. Its speed then follows from how well the boundary carries an even electric field.

## 5. Does it leave an offset?

*By head, and it settles the matter in principle:* between sides that are exactly alike, a shape and its mirror (voxel for gap) are equally likely. The average offset is nought, however hard the boundary shakes. The one way round this is a medium that leans to one side by itself. Section 9DA found that a *small* lean of that kind would show in the electron's magnet. Q537 asks whether a lean could start small at all.

What is left is the size of the shaking against the offset that is wanted. The offset is a DC level of $2.8\times10^{-16}$ at a spacing of $5\times10^{-28}$ m. The shaking is AC.

## 6. Grant's question: are we dancing around screening?

*Standard:* screening is what the shaking of the waves at rest does to a push on its way out. Each wave leans a little toward or away from a charge. Every doubling of distance adds a little, so the change is slow, a logarithm, and it goes on for as long as there are waves without weight to do it.

- **A push that fades.** The electron's sea shields a charge, as the molecules of an insulator do.
- **A push that grows.** *Standard, and in circuit words:* in the vacuum permittivity times permeability is fixed by light's speed. A sea that is more magnetic must then be *less* electric. Where the carriers of a push carry charge and spin themselves, as those of the color push do, they line up as small magnets and win. The push grows with distance until it takes hold.
- **Why it matters here.** A push that starts at an ordinary strength at the grain and grows by a logarithm takes hold at a length of the grain times $e^{2\pi/(b\,\alpha)}$. An exponent of 35 needs nothing unusual. This is the known way to get a tiny energy with nothing trimmed.
- **What the boundary's own shaking can do** (*by head*). It has no waves without weight beyond the size of a voxel. So it acts once, at the grain, and is then used up. It cannot creep.

The published strengths are run with one-loop steps: $1/\alpha$ changes by $-\frac{b}{2\pi}$ for each factor of $e$ in length outward, with $b=7$ for color above the heaviest quark and more below, $b=\frac{19}{6}$ for the weak push, and for charge the measured fade.

## 7. Expected by head before this note was fixed

- **Q537.** The films with the same bend everywhere, from section 9DA, give $47.4\,x^2+151\,x^4$ for the stiffness and $-14.1\,x^2-15.7\,x^4$ for the surface. The true shape can only lie lower. At a tension of 3.36 the fourth-order term comes out at 99 or a little less.
- **Q538.** $-4.6\,N$, as in section 3. *Against what I told Grant.*
- **Q539.** The old sums of section 9DA already give $-16$ to $-6$ for the electron's sea. For light held on the boundary I expect a small number and do not know its sign.
- **Q540.** Between 2 and 6. I do not know whether the loosening at that stillness is less than the valley.
- **Q541.** The mean follows from likeness and could hardly fail. The size I put at $0.05\,v/R$.
- **Q542.** *By head:* a rippled sheet has more surface, and the electron has farther to go. Each ripple adds the same surface, $\frac{\hbar}{4\sqrt{\kappa\sigma}}$. That gives a loss of speed of $0.016\,N/S$. For light in the two-wave reading a finely rippled sheet carries an even field as well as a smooth one, so to this order it is not slowed.
- **Q543** is *arithmetic* on published figures: 115 at the grain and 137 at the electron for charge; 34 at the grain for color.

**So the risk lies in Q538, Q540 and Q542.**

## 8. The lines, fixed before any is worked by script

- Q537: "the valley: on the four-port boundary that resists bending, a share x off level costs 47 x^2, to 3 per cent, plus between 110 and 170 times x^4, in units of the stiffness, for x up to 0.1; and at the tension that flattens the valley the x^4 term is still positive, between 50 and 110, so that a lean could only start from nought"
- Q538: "the shaking loosens: with a fixed number N of ripples for each voxel, voxels held, and the change of surface taken out, the ripples' half quanta change the valley by -3 to -6.5 times N x^2, in units of Planck's constant over 2 pi times the root of stiffness over mass, over R^2, for N of 20, 30 and 40"
- Q539: "light and the sea do not hold it either: counted in the same way, light held on the boundary and the electron's sea each change the valley by less than 20 x^2, in units of Planck's constant over 2 pi times their surface speed over R, for 20 and for 30 waves a voxel, and the electron's sea makes it shallower"
- Q540: "how still it has to be: with 40 ripples for each voxel the necks stay open only if the stillness S is above a value between 1 and 10, and at that value 20 ripples for each voxel take less than the whole of the valley away"
- Q541: "no offset: on 60 shapes drawn from the shaking at S = 10 the electron's level is the average bend, to 5 per cent of its spread, its mean is within three standard errors of nought, and its spread is between 0.02 and 0.1 v/R, at least 1e13 times the electron's own weight at a spacing of 5e-28 m"
- Q542: "the drag: for each further ripple counted between 10 and 40 a voxel the shaking slows the electron's wave by 0.010 to 0.022 over S, and light, in the reading that gives two waves, by less than a third of that"
- Q543: "fade or grow: from 5e-28 m out to the electron's own length the push of charge fades by 10 to 25 per cent; the push of color grows more than tenfold and takes hold between 0.05 and 1 GeV; the weak push, if its carriers had no weight, would take hold only below 1e-12 GeV"

**What each outcome would show.** Q537 failing with a negative term: a medium past its limit would jump to a large lean, and a small one cannot come about at all. Q538 failing with a positive sign: my guess to Grant was right and the shaking holds the level by itself. Q539 failing: light or the sea matters more than the ripples. Q540 failing low: the shaking is harmless at any stiffness; failing high: a boundary that shakes at its natural stillness cannot be four-ported at all; the second half failing: open necks do not yet mean a level medium. Q541 failing: the likeness of the two sides is not kept by the scripts. Q542 failing: the shaking slows both alike, which would be good news for the two top speeds. Q543 failing: a slip in arithmetic.

**To be reported and not tested:** the same sums with voxels free; smaller numbers of ripples; the shortest wave fixed in place of the number; what a push that grows would need in order to give the electron's weight.

**What it cannot show.** What makes the boundary stiff or heavy. How many ripples a voxel's boundary has. What the small difference comes from, if the shaking does not make it.

## 9. Sources

From the branch:

- `research/2026-12-24_with-a-partner-voxel-and-gap-can-be-exactly-alike-and-the-electrons-weight-is-the-small-difference-between-them-the-partner-nature-offers-is-the-up-and-down-quark-together-and-the-price-is-a-proton-that-may-decay_result.md`:130: "But Planck's constant is hardware here, so a boundary with any give has to tremble."
- `research/2026-12-24_with-a-partner-voxel-and-gap-can-be-exactly-alike-and-the-electrons-weight-is-the-small-difference-between-them-the-partner-nature-offers-is-the-up-and-down-quark-together-and-the-price-is-a-proton-that-may-decay_result.md`:134: "Anything lopsided rectifies AC into DC."
- `research/2026-12-24_a-steady-one-sided-push-gives-the-electrons-weight-its-form-if-the-voxels-surface-resists-bending-tension-alone-cannot-hold-voxel-and-gap-alike-and-that-push-is-neither-the-expansions-nor-a-rate-of-forming_result.md`:19: "the state in which voxel and gap are alike sits on a hilltop"
- `research/2026-12-24_a-steady-one-sided-push-gives-the-electrons-weight-its-form-if-the-voxels-surface-resists-bending-tension-alone-cannot-hold-voxel-and-gap-alike-and-that-push-is-neither-the-expansions-nor-a-rate-of-forming_result.md`:120: "The medium cannot simply choose a side"
- `research/2026-12-24_a-steady-one-sided-push-gives-the-electrons-weight-its-form-if-the-voxels-surface-resists-bending-tension-alone-cannot-hold-voxel-and-gap-alike-and-that-push-is-neither-the-expansions-nor-a-rate-of-forming_result.md`:93: "The surface answers an electron's pull within about one voxel."
- `research/2026-12-24_a-steady-one-sided-push-gives-the-electrons-weight-its-form-if-the-voxels-surface-resists-bending-tension-alone-cannot-hold-voxel-and-gap-alike-and-that-push-is-neither-the-expansions-nor-a-rate-of-forming_result.md`:121: "Nothing here says what would make the surface stiff."
- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:18: "Its electric part lives on the surface and its magnetic part threads voxels and gaps alike."

Published, looked up before this note was fixed:

- A flat film at rest, Borelli, Kleinert, Schakel, 2000: under tension the shaking at absolute zero stiffens it, by $\frac{3}{16\pi}$ of its measure for each factor of $e$, and leaves the tension alone at that order: <https://arxiv.org/abs/cond-mat/9905241>
- Warm films lose $\frac{3kT}{4\pi}$ of stiffness for each factor of $e$ in length; and a sponge of one film with the same liquid on both sides, in which inside and outside are alike or, past a transition, not alike, "paradoxical" because the difference is hard to see: Peliti, <https://arxiv.org/abs/cond-mat/9501076>. Light scattering showed the hidden likeness: Roux and others, 1990, <https://www.scilit.com/publications/de16ed01dd681cc58f87e9409b33dd91>
- A film that can draw on more material has no tension, and what is left is a scatter that falls as one over the root of its number of pieces: Samuel and Sinha, <https://arxiv.org/abs/cond-mat/0603804>
- A crystal kept from leaning by its own shaking: strontium titanate, which leans once oxygen-18 takes the place of oxygen-16: <https://arxiv.org/abs/2508.10735>
- Structure at the grain shows in the top speeds "at the percent level" unless it is trimmed: Collins and others, 2004, <https://arxiv.org/abs/gr-qc/0403053>
- Strengths of the known pushes at high energy and their one-loop steps, and that the known vacuum's own valley loses its fourth-order term between $10^{10}$ and $10^{12}$ GeV: Buttazzo and others, 2013, <https://arxiv.org/abs/1307.3536>
- Permittivity times permeability and the push that grows: <https://arxiv.org/abs/0803.2589>
- A magnetic atom in a metal takes hold at a tiny energy, but not where the sea has no waves at nought: <https://arxiv.org/abs/cond-mat/0210015>

*Standard, from memory:* half a quantum for each wave at rest; the second change of the surface; the bending energy of thin skins (Helfrich 1973); an even field on a finely rippled sheet (Keller 1964, Dykhne 1970).
