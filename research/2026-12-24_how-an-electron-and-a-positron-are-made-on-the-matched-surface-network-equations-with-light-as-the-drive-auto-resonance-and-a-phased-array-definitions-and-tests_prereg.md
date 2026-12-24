# How an electron and a positron are made on the matched surface: the network equations with light as the drive, the conditions, and where auto-resonance and a phased array come in. Definitions and tests

**Date:** 2026-12-24, 19:19Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Ten lines, Q300 to Q309 (the numbers from Q208 to Q299 are kept for the step on the two speeds, which runs beside this one). **None is worked by script at this commit; section 5 says what is expected by head.** Paper only: waves on fixed surfaces, steady-state network equations, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* waves and light on one smooth surface that runs through all voxels and ports. *Where:* bulk, alike at every voxel; the place where a pair is made is $3.9\times10^{-13}$ m wide, which is some $10^{15}$ voxels. *How fast:* light near the electron's rest rate; one photon alone up to the highest energies seen. *How strong:* small signal, first order in each light; strong light in Q307 and Q308 only. *Depends on our net:* Q306 does; the others hardly.
**Inputs, named as Grant's ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Put in by hand:** the two-part wave with spin tied to motion, exclusion's sign, a half-full sea, what light is on the surface (question 53), light's speed set equal to the electron's top speed (question 54), and that light acts on the wave by shifting its phase per length, which is the usual rule.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, typed at 18:52Z: "Ok, and their impedance mismatch comes from what? Have we worked through the “construction” of an electron and positron?" Grant was offered that work and wrote at 18:53Z: "Can you do it in parallel?" A go-ahead for this step on paper, not a ruling.

*Grant*, spoken at 18:55Z (machine-transcribed): "Could this be thought of as two waves colliding, where the time at which they get to the voxel that's sustaining the two waves sloshing? Determines the impedance mismatch. And think about what constitutes a photon in this model. It'd be a packet of wave energy that's free flying through the gaps or along the surfaces. So when two of those collide head on, would they create a positron electron pair?"

*Grant*, typed at 18:59Z: "Can we do network equations or analysis on the conditions for pair creation?" And at 19:00Z: "I think we should also keep in mind that auto-resonance might be a part of what needs to happen here. Or a phased array type approach."

## 2. What an electron and a positron are here

- **Two waves on one surface.** At each point the wave's spin can point outward or inward. The bend of the surface links the two at the rate $\omega_c$, which is the bend times the surface speed. So there are two ways to ring at rest. *In step*, at $+\omega_c$: put together, the spin is the same everywhere. *Out of step*, at $-\omega_c$: at each point the spin is that one turned half a turn about the outward direction.
- **The sea.** All waves below the middle are filled, one each.
- **An electron** is one wave added above the middle. **A positron** is one wave missing below it. So to make a pair is to take one filled wave from *out of step* to *in step*. In circuit words it is a mode conversion, from differential to common. One whole unit of charge has then moved from one place on the surface to another, and nothing else is made.
- **Rates** are measured from the working frequency $\omega_0$, which the branch leaves open.

## 3. The network equations

**The electron's line, no light.** Let V be the in-step part of the wave and I the out-of-step part, along one direction z, with c the top speed:

$$\frac{\partial V}{\partial z}=-j\,\frac{\omega+\omega_c}{c}\,I,\qquad \frac{\partial I}{\partial z}=-j\,\frac{\omega-\omega_c}{c}\,V,\qquad Z=\sqrt{\frac{\omega+\omega_c}{\omega-\omega_c}},\qquad k=\frac{\sqrt{\omega^2-\omega_c^2}}{c}.$$

*Read as parts:* every short stretch has one tank in series and one in shunt. The series tank rings at $\omega_0-\omega_c$, where the line is a short: that is the filled wave at rest, all current. The shunt tank rings at $\omega_0+\omega_c$, where the line is open: that is the electron at rest, all voltage. If both rang at one frequency the line would be matched and would pass everything. *Standard:* engineers know this as an unbalanced composite right- and left-handed line. **So the mismatch Grant asks about is the offset between the two tanks, $2\omega_c$, and on the film it is the bend.** It is there before any light arrives.

**With light.** Light shifts the wave's phase per length by $eA/\hbar$, with A light's vector potential. A light that runs along the line has its field across it, so it joins the voltage of one spin's line to the current of the other's. Two lights, with frequencies $\omega_1,\omega_2$ and wavenumbers $q_1,q_2$, make a set of sidebands, and in the steady state

$$\big[\omega+n_1\omega_1+n_2\omega_2-H(k+n_1q_1+n_2q_2)\big]\Psi_{n_1n_2}=\sum_{j=1,2}\big[G_j\Psi_{n_j-1}+G_j^\dagger\Psi_{n_j+1}\big],\qquad G_j=\frac{ceA_j}{2\hbar}\,\tau_x\,\sigma\cdot\varepsilon_j ,$$

with $H(k)=c\,\tau_x\,\sigma\cdot k+\omega_c\tau_z$, where $\tau$ acts on (V, I) and $\sigma$ on the spin, and $\varepsilon_j$ the direction of the light's field. This is the harmonic balance, or conversion matrix, of a mixer with two pumps. On the film H is the rate $v_s(-i\sigma\cdot(n\times\nabla)+\text{bend})$ and the light's part is $v_s(e/\hbar)\,\sigma\cdot(n\times A)$ with light's own pattern A on the surface.

**Words used in the lines.** *Strength of a light, a:* $eA/mc$ at the peak. *Chance of a pair:* pairs made per second over the densities of the two lights and their closing speed (light's long-wave speed), summed over the electron's directions and all spins, averaged over polarizations unless said. It is an area. *Textbook:* Dirac's equation with the film's own rest rate, its top speed 2/3, and the charge that the film's own static field shows. *Misfit:* the chance over the textbook's, less one.

## 4. What would count

The matched surface has to make pairs by itself, under the conditions that are measured, and as strongly. The same charge has to set the pull between charges and the strength of pair making; the two come from different patterns on the surface. If light's own pattern couples otherwise, the surface is out.

*Measured already* (looked up 2026-12-24): thousands of pairs from light meeting light at the STAR experiment, 6085 in the published sample, in agreement with the textbook; 106 ± 14 positrons from a gamma ray and several laser photons at SLAC; gamma rays of far galaxies thinned out by faint starlight; and the same act run backwards, the decay of the lightest positronium, at $7990.9\pm1.7$ per microsecond.

**A conflict with the corpus, recorded and not edited.** The corpus says a pair is *not* made by photons colliding and needs two nodes at their full limit. Measurement says pairs are made by photons colliding, at $10^{-30}$ of a voxel's full scale. Measurement goes first. The corpus also says to sweep the drive *down* in one leaf and *up* in another. The lines are in section 7.

## 5. Expected by head before this note was fixed

- **Frequency and wavelength.** The two lights bring a total rate F and a total wavenumber K. A pair can take them only if $F^2-c^2K^2\ge(2\omega_c)^2$. For two photons at an angle θ that is $E_1E_2(1-\cos\theta)\ge2(0.511\ \mathrm{MeV})^2$. *Bookkeeping*, given the line's law. A single photon has $F=cK$ and never can, if the two speeds are the same.
- **Timing.** The first of two equal photons lifts the filled wave to the middle of the stopband. There the line's impedance is a pure reactance of size one: nothing runs, the wave sloshes in place. It reaches $3.9\times10^{-13}$ m and lasts about $10^{-21}$ s. The second has to come within that. This is Grant's sloshing, and the window comes from the mismatch and not the other way round. For two packets head on, a late arrival only moves the place where they meet.
- **Polarization.** At the threshold the two fields have to be crossed. Then light's electric part and magnetic part lie along each other somewhere in the slosh. With equal polarizations they never do, and pairs are made only with some motion left over.
- **Not an amplifier.** The line's flux keeps one sign on both sides of the middle, so light *converts* filled waves and cannot build up. Without exclusion the signs differ and it would build up, like a backward-wave oscillator. The matching rule is the same in both.
- **Auto-resonance.** Strong light raises the electron's rest rate by $a^2/4$ of itself for each light, so the pair's line moves *up*, by $a^2$ of the rest rate for two equal lights. It also ties the two levels together by $a^2/4$ of the rest rate. So lights held at the faint-light line turn over at most $1/(1+2^2)=1/5$. A sweep upward through the line turns over a share $1-\exp(-2\pi G^2/\hbar R)$, with G the tie and R the speed of the sweep: everything, if slow. For two single photons a is about 0.03 and the pair takes up any excess as motion, so no tuning is needed there.
- **Phased array.** The net is already one. Each voxel is an element fed by the two lights. Their pushes add only if the phases line up over the pair's width, and that is the rule on F and K. Many beams do not lower the energy each pair needs; they raise the strength.
- **On the film.** An exact symmetry sorts all levels into plus and minus pairs, and misfits can only come with the square of the rest rate in voxel units. So Q300 to Q305 and Q307 should hold. They could fail if light's own pattern on the surface does not carry the charge that the static field shows.
- **One photon alone.** The saved outputs of the last step hint that light on this surface rolls off less than the electron's wave. Then a photon of high enough energy falls apart by itself, and the most energetic light seen puts a ceiling on the voxel. How large I do not know.

## 6. The lines, fixed before any is worked by script

- Q300: "the pair at rest: on the four-port film made for a share of 0.45 the two waves just above nought have one spin everywhere and the two just below have that spin turned half a turn about the outward direction, to better than 0.998 of each wave"
- Q301: "the line: on the four-port film made for a share of 0.48 the electron's wave follows the law of the unbalanced line, with the speed at two thirds of the surface speed, to 1 per cent in rate up to three times its rest rate along three directions"
- Q302: "a converter: on a stretch of the line with two lights head on, at every length and strength tried the share of a filled wave that comes out as an electron's wave is at most one, and on a line with the same law of rate against wavenumber but no exclusion it passes one"
- Q303: "strength: for two lights head on along a cube axis, with light's own pattern on the surface, the chance of a pair is the textbook's to 5 per cent at 1.05, 1.5 and 3 times the rest energy each on the film made for 0.48, and the largest misfit is four to ten times as large on the film made for 0.45"
- Q304: "angles and energies: on the film made for 0.48 the same holds to 5 per cent for two lights crossing at a right angle, for two head on with energies as two to one, and for two head on along each of the other two kinds of axis, all at 1.5 times the rest energy as seen where the pair's motions cancel"
- Q305: "polarization: on the film made for 0.48, at 1.02 times the rest energy each, two lights of the same polarization make less than a tenth of the pairs that two crossed ones make"
- Q306: "one photon alone: with the two speeds made equal at long waves, light on the matched four-port film runs ahead of the electron's wave at 0.2, 0.4 and 0.6 from the middle along three directions, so that above some energy a photon falls apart into a pair by itself"
- Q307: "the line moves up: on the film made for 0.48 two equal crossed lights head on, each of strength a, raise the rate that makes a pair at rest by a squared times the rest rate and tie its two levels together by a quarter of that, both to 5 per cent"
- Q308: "a held drive: in the harmonic balance of the line at a = 0.1, two lights each held at the rest rate turn over at most between 0.19 and 0.21 of the filled wave, and the same two lights moved up to the shifted line turn over more than 0.99"
- Q309: "a steady field: a chain of short sections whose stopband is tilted by a steady field passes a share exp(-pi E_S/E) to 5 per cent at fields E of 1, 0.5 and 0.3 times E_S, where E_S is the rest energy squared over light's speed, the charge and Planck's constant over two pi"

**What each outcome would show.** Q300 or Q301 failing: the circuit is not the film's. Q302 failing: the exclusion put in does not do its work. Q303 or Q304 failing: the matched surface makes pairs with the wrong strength and is out. Q305 failing: wrong symmetry of the pair at rest. Q306 *holding* is a mark against the surface and gives a ceiling on the voxel; *failing* means electrons shed light instead. Q307 or Q308 failing: my picture of auto-resonance here is wrong. Q309 failing: the line does not break down in a steady field as the electron's vacuum is expected to.

**What it cannot show.** Why the two speeds are the same. Where the wave, exclusion and the sea come from. What a voxel does inside. Nothing here follows a pair in time; that would be a run and needs Grant's word.

## 7. Sources

From the branch and the corpus:

- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:22: "The electron's weight has a plain meaning here: the mean bend of the surface."
- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:82: "Setting them equal is a number put in by hand"
- `research/2026-12-23_the-pattern-as-a-spinning-superconducting-ring-magnetic-flux-too-large-and-too-magnetic-electric-flux-at-the-electrons-length-a-pierced-voxel-only-the-seat-pair-making-a-gap_result.md`:55: "Making a pair is a gap being crossed."
- `research/2026-12-24_nothing-in-the-medium-sets-the-voxels-size-the-old-figure-is-a-right-ceiling-air-showers-lower-it-energy-is-the-better-handle-and-the-four-port-electron-needs-one-more-hop_result.md`:47: "light of 3.3 PeV does not part into electron and positron"
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/pair-production-axiom-derivation.md`:11: NOT Breit–Wheeler "photons collide, pair pops from vacuum,"
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/pair-production-axiom-derivation.md`:21: "both nodes saturated"
- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/autoresonant-dielectric-rupture.md`:14: "to sweep the driving laser frequency downward"
- `manuscript/ave-kb/vol4/simulation/ch15-autoresonant-breakdown/theory.md`:56: "the PLL natively slides its drive frequency upwards"

Looked up on 2026-12-24 (as summarized to me, not the full papers):

- Pairs from light meeting light: STAR Collaboration, <https://arxiv.org/abs/1910.12400>; <https://www.energy.gov/science/henp/articles/making-matter-collisions-light>
- A gamma ray and several laser photons: <https://www.osti.gov/biblio/491608>
- Gamma rays thinned out by starlight: <https://arxiv.org/abs/1812.01031v1>
- The lightest positronium's decay, measured and worked: <https://arxiv.org/pdf/hep-ph/0305251>
- The unbalanced line, its gap, and which tank rings with open and with shorted ends: <https://amsacta.unibo.it/id/eprint/590/1/GWM_OS_2.pdf>
- Many colliding pulses: from 40 kJ with two pulses to 5.1 kJ with twenty-four, for the first pair: <https://arxiv.org/pdf/1003.2623>
- The electron's shifted weight in strong light, and that it hangs on the pulse's shape: <https://arxiv.org/pdf/1203.6077>
- A rising sweep raises the number of pairs by three to four orders of magnitude, worked at about 0.14 of the critical field: <https://arxiv.org/abs/1811.12125>
