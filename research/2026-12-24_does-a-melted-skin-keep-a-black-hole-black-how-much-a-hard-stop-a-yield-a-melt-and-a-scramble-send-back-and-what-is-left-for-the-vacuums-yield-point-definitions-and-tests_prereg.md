# Does a melted skin keep a black hole black? How much a hard stop, a yield, a melt and a scramble send back, and what is left for the vacuum's yield point. Definitions and tests

**Date:** 2026-12-24, 20:59Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Twelve lines, Q620 to Q631. **None is worked by script at this commit; section 5 says what is expected by head.** Paper only: closed formulas, one wave equation solved at fixed rates, and nets of voxels solved at fixed rates. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the medium at rest round a mass, in its last stretch before a black hole's edge, and a small wave on it. *Where:* from one voxel to the light ring; bulk. *How fast:* a few hundred hertz for the mergers, $2.3\times10^{11}$ hertz for the pictures. *How strong:* the medium at large signal, the wave at small signal, save in Q622. *Depends on our net:* hardly. Any net whose voxels have a top rate does the same; a plain cubic one stands in, with one number on each voxel for one polarization of the wave.
**Inputs, named as Grant's ruling asks.** Light's speed, the strength of gravity, the mass and spin of the hole. Planck's constant enters Q630 only. The voxel's spacing is taken at $5\times10^{-28}$ m, the coarsest used on the branch.
**Put in by hand:** the law of slowing outside a mass, as measured; that the medium stands still; and, line by line, the way in which it gives.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *The books*: the volumes and the knowledge base on `main` @ `f16a83e`. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. Why this step

*Grant*, in the project chat, 19:19Z: "An actual phase transition in the medium, a melting of the voxels, question mark?" And at 19:20Z: "If it's a material, there should be a yield or rupture point." Questions, not rulings.

Section 9EA of the living document found that a medium which stands still has to give way in a skin at the edge, and said, *added after and not worked*, that melting would have a job there: it would turn a mirror into the black thing that is seen. This note works it. It can fail, and part of what I wrote there I now expect to fail.

Question 90, whether the medium stands still or runs in, is open and with Grant. This note takes standing still as given and asks what it costs.

## 2. Words

- **The last stretch.** Close to a black hole's edge the clock rate falls in step with the distance left, measured along a real ruler. *Standard.* That is so at every mass.
- **An e-fold.** Each time the distance left shrinks 2.718 times. To a wave every e-fold is alike: the last stretch is an even line whose length is counted in e-folds.
- **A wave's measure, $\Omega$.** By how much its phase turns in one e-fold. It is the wave's rate over the edge's own rate, $c^3/(4GM)$ without spin; with spin, both are taken for someone who turns with the hole. The wavelength on the spot is $2\pi/\Omega$ times the distance left.
- **The return.** The share of a wave's *height* that comes back. Its square is the share of *power*. *Straight back* means within some ten of the edge's own time units, 16 ms for GW250114.
- **Ways to give.** *Rupture:* the net ends, held or free. *Yield, as a metal does:* it carries its yield load and slips under any more. *Melt:* it holds shape for a relaxation time and flows after that; both light and gravity's waves push sideways, and a liquid at rest cannot carry a sideways push. *Scramble:* the voxels are out of order, still stiff, and nothing is lost. A glass is a scramble.

The books call the melt "Disordered; no coherent K4 order", and of a cell driven to its limit they say: "It becomes a mirror". Their ruled list of losses has three channels: a port that radiates, a resistive load at a boundary, and rupture. A loss in the bulk below yield is not among them.

## 3. How each is worked

- **Q620.** The published search and its own formulas for spin; the ring-down's rate from the standard continued fraction.
- **Q621.** Layers one spacing apart, the first at half a spacing, each with its own clock rate; the recursion from the edge outward, matched far out to a wave going in and one coming back. The time of return is the slope of the return's phase.
- **Q622.** The law of a material that slips at its yield load, one push along the standing load and one across it, by its closed form and by a load path followed at one point.
- **Q623, Q624.** A melt with one relaxation time $\tau$ has the stiffness $G\,\frac{-i\omega\tau}{1-i\omega\tau}$ at the local rate $\omega$. The wave equation in it is Bessel's, of imaginary order; solved so, and checked by direct integration.
- **Q625, Q626.** A cubic net, 24 by 24 voxels or more sideways and repeated, solved layer by layer. Above the scrambled layers every sideways wave is matched exactly. A net of finite size that loses nothing gives everything back in the end, so the return is averaged over rates with a half-width of 0.1 of the edge's own rate: that keeps what is straight back. It is held against the same net in order.
- **Q627.** The first part is the rule for the best taper between two lines (Dolph; Klopfenstein). The second is a net with one sideways direction and columns that end at different depths.
- **Q628, Q629.** The standard hump for a wave with two lobes, without spin. The ring-down is the rate at which it rings with nothing coming in from outside and whatever the line asks at the inner end.
- **Q630, Q631.** Arithmetic. For Q631, scattering by cells of one spacing whose slowing differs at random, long waves: one over the path is $\frac{2}{3\pi}\sigma^2k^4d^3$.

## 4. What would count

A melted skin keeps the hole black if it sends back less than 0.059 of a merger's wave, and does so without a dial that has to be set by hand, and if light is not turned back before it gets there.

## 5. Expected by head before this note was fixed

- **An even net at rest is a tapered low-pass ladder.** Its top rate, as seen from far away, falls to nought toward the edge, and every wave is turned back where the two meet. *Standard* for nets of this kind: published work finds that packets "bounce back" before the edge. So light turns some $10^{14}$ spacings out, and no thin skin helps against that. I did not see this when I wrote section 9EA.
- **A liquid is a mirror for sideways waves.** What cannot carry a wave sends it back. A thin melt with its time tuned can take up a good part. I expect the best to be near 0.3 over the band, but the case with the last voxel free is close to a tuned absorber, and I am not sure of it.
- **Scrambled voxels are too fine for a merger's wave.** At one distance the wave is ten times as long as that distance, so only the last voxel or two are coarse enough to scatter it. My own claim of section 9EA should fail here.
- **A scramble is black for light,** which gets short enough. So light and mergers ask for different things.
- **Unevenness helps only if it is as wide as it is deep or wider, and deep in e-folds.**
- **A small loss, alike in every e-fold, does it with room to spare,** because there are more than 70 e-folds. I expect a window of about 2 to 8 per cent of the height per e-fold.
- **The rule behind it:** a hole is black at every rate, so nothing near its edge may have a size or a time of its own. A melt has both.

## 6. The lines, fixed before any is worked by script

- Q620: "the limit used in section 9EA is out of date: a search of GW250114 made public in October 2026 leaves a return of at most 0.059 of a wave's height, 0.35 per cent of its power, 25 to 30 times less than the 9.4 per cent used there; a skin of 12 spacings of 5e-28 m lies inside what was searched, its first return coming after 0.20 to 0.27 s; and with that hole's spin the ring-down's measure at the edge is 0.60 to 0.70 and not 1.495, so one wavelength there is 9 to 10.5 times the distance left"
- Q621: "a net in good order that stands still and loses nothing is a mirror for every wave: the return is 1 to 1e-9 at measures from 0.3 to 300; a wave comes back after the time it takes to where its local rate meets the net's top rate, half its measure in spacings from the edge, to 1 per cent from 30 up; for the light in the picture of our own galaxy's black hole that place is 2e-14 to 5e-14 m from the edge, for M87*'s 3e-11 to 7e-11 m, each more than 1e13 spacings, so that light never gets to a skin a dozen spacings deep"
- Q622: "a skin at its yield point that gives without hardening sends back half the power of a wave that pushes along the standing load, a quarter of it at the wave's own rate, which is at least 70 times the limit; a small wave that pushes across the load is left as it was to first order in its height, and so all of it comes back from the last voxel"
- Q623: "a melt with one relaxation time, from the last voxel at half a spacing out to 12 spacings: whatever the time, and with the last voxel held or free, the height that comes back, as a root mean square over measures from half to one and a half times the ring-down's, stays above 0.15, two and a half times the limit"
- Q624: "a melt that begins far enough out to meet the light of the pictures, 6e13 spacings, and whose relaxation time is at most 1000 times what light takes from voxel to voxel, sends back more than 99.9 per cent of a ring-down wave from its front, because what cannot carry a wave returns it"
- Q625: "voxels out of order but losing nothing: with the 12 layers next to the edge scrambled in any of four ways (contacts' stiffness at random by up to ten either way, half of all contacts cut, clock rates at random by up to three either way, a fifth of the voxels missing), more than a quarter of a ring-down wave's power, 70 times the limit, is back within 16 ms"
- Q626: "the same disorder is black for fast waves: with clock rates at random by up to three either way in the 40 layers next to the edge, the power that comes straight back falls with the wave's measure, 0.645, 3, 6.5 and 13 in that order, and is under 5 per cent at 13"
- Q627: "an edge that is uneven and loses nothing: to keep the return under the limit at every measure from the ring-down's up, the depth at which the wave is turned has to vary by a factor of at least 236, and between half a spacing and 12 at least 0.25 is left at some such measure, whatever the shape; and unevenness counts only if it is wide: where the depth varies at random by a factor of eight, at measure 1.495, patches 100 spacings wide leave less than 0.2 of the height and patches 2 spacings wide more than 0.6"
- Q628: "a small loss spread over the whole approach needs no skin and no tuning: from the light ring to a last voxel of 5e-28 m there are 70 to 80 e-folds for 62 suns, so a loss of 1.7 to 2.1 per cent of the height in each, each way, keeps the return under the limit; if the loss goes in step with the pull, the ring-down's damping stays within the 10 per cent left open as long as it is under some value between 6 and 12 per cent an e-fold, and at 1.9 per cent light that leaves the heaviest measured pulsar loses less than 2 per cent of its power"
- Q629: "if the medium swallowed waves at some level short of the edge the ring-down would show it: to stay within 4 per cent in pitch and 11 per cent in damping, as GW250114 leaves open, that place has to lie at a level 2GM/(rc^2) of at least some value between 0.85 and 0.98, worked without spin"
- Q630: "room: if nothing goes further in, the skin has to hold what falls in; with at most hbar c over the spacing in each voxel, a skin of 12 spacings holds a black hole's own energy only if the spacing is under 30 to 35 Planck lengths, alike at any mass; at 5e-28 m it holds less than 1e-11 of it"
- Q631: "the vacuum has an order to lose: on a net of 5e-28 m whose voxels carried light at speeds that differ at random by 10 per cent, light of 1 PeV would be scattered within a centimeter, where light of 2.5 PeV has come 1.4 kpc; so in free space the differences are under one part in 1e11"

**What each outcome would show.** Q621 *holding:* three things the books say of the vacuum, that it stands still, loses nothing and is in order, cannot all be true near a black hole. Q623 *failing:* a thin melt can do it if its time is set right. Q625 *failing:* scrambled voxels swallow a merger's wave, and what I wrote in section 9EA stands. Q626 *failing:* not even light is swallowed by a scramble. Q628 *failing:* there is no window between what the mergers' silence asks and what the ring-down allows. Q631 *holding:* the vacuum is not a glass, so a melting of the voxels means something. Q620, Q624, Q630 and Q631 are arithmetic on published numbers or closed formulas; the first part of Q621 and of Q627 is bookkeeping.

**To be reported and not tested.** Which ways out are left to a medium that stands still, with their prices. How much unevenness at every size it would take. What all this leaves for the vacuum's yield point, on one scale: the share of its clock rate that a voxel loses across itself. What Grant would have to rule on.

**What it cannot show.** Whether the medium stands still. What a voxel is. What a wave of full strength does. Spin enters through the wave's measure only. The nets carry one number per voxel and not light's or gravity's full pattern of pushes.

## 7. Sources

The books, on `main` @ `f16a83e`:

- `manuscript/vol_9_vacuum_datasheet/chapters/14_phase_diagrams.tex`:67: "Disordered; no coherent K4 order; the crystal's parent medium"
- `manuscript/ave-kb/common/envelope-anatomy.md`:106: "**It becomes a mirror**"
- `manuscript/ave-kb/common/envelope-anatomy.md`:101: "**leaves the storage business and joins the boundary business**"
- `manuscript/ave-kb/common/substrate-native-terminology.md`:33: "(1) radiative port, (2) boundary-Joule extraction, (3) Regime-IV rupture"
- `manuscript/vol_3_macroscopic/chapters/03_macroscopic_relativity.tex`:186: "\textbf{nothing literally advects} --- the bulk substrate is at rest in the CMB frame"
- `manuscript/vol_3_macroscopic/chapters/08_gravitational_waves.tex`:371: "Gravitational waves propagate exclusively as lossless, trace-free,"
- `manuscript/vol_4_engineering/chapters/11_experimental_falsification.tex`:151: "The Event Horizon acts as a hard reflective boundary (Total Internal Reflection)."
- `manuscript/backmatter/02_full_derivation_chain.tex`:357: "The AVE vacuum is an amorphous disordered chiral manifold, not a crystalline lattice."
- `research/2026-06-17_bh-shear-echo-forward-prereg.md` and `research/2026-08-05_echo-delay-v2-reach-through_result.md`: the books' own lanes on echoes, both for a mirror at $7GM/c^2$. This note is about the edge at $2GM/c^2$.

Published, read on 2026-12-24, some in summary only:

- The search: Prasad, Sarkar and Sarkar, <https://arxiv.org/pdf/2610.12429>. One event, not yet refereed as far as I can see. Its limit is for a return of the same share at every rate, after 12 to 300 ms.
- The ring-down of GW250114: <https://arxiv.org/html/2509.08099v1>, pitch $+2\pm2$ per cent and damping $-1^{+10}_{-9}$ per cent off the standard, 90 per cent.
- Nets at an edge: at rest, <https://arxiv.org/pdf/2112.12827>; falling in, <https://arxiv.org/abs/hep-th/9908099>, <https://arxiv.org/abs/hep-th/9709166>.
- The pictures: <https://arxiv.org/pdf/2311.09484>: a fully reflecting surface could be told apart and is disfavored, a partly reflecting one is not excluded.
- The best taper: <https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_III_-_Networks_(Steer)/07%3A_Chapter_7/7.5%3A_Tapered_Matching_Transformers>.
- Light of 2.5 PeV from 1.4 kpc: <https://arxiv.org/html/2310.10100v4>.

*From memory:* the relaxing liquid's stiffness (Maxwell), the standard hump, the scattering of long waves by small cells (Rayleigh).
