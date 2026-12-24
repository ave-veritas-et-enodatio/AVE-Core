# The books' heat, entropy and growth of the universe, checked against themselves and against measurement (Volumes 3, 4 and 9): definitions and tests

**Date:** 2026-12-24, 20:00Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note for a review, hypothesis level. Ten lines, Q610 to Q619 (Q600 to Q609 are in the test note on the yield level, beside this one). **None is worked by script at this commit; section 4 says what is expected by head, and that is nearly all of it.** Paper only: arithmetic, closed formulas, one check on a matrix. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* books' statements about heat, entropy and growth, and the bookkeeping they imply. *Where:* bulk, from one cell to the whole visible universe; the edge of a black hole. *How fast:* from one second after the start until now, and on. *How strong:* the thermal ripple is small signal; melting is large. *Depends on our net:* no.
**Inputs, named as Grant's ruling asks.** Light's speed, the strength of gravity, the electron's weight and charge, Planck's constant and Boltzmann's. The books' cell is $\ell_{node}=3.86\times10^{-13}$ m; Grant ruled on 2026-12-21 that this is the electron's own length and not the grain, so the figures are also given at $5\times10^{-28}$ m where they change.
**Put in by hand:** nothing new. The books' own formulas are used as printed.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *The books*: the volumes and the knowledge base on `main` @ `f16a83e`. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, 19:21Z: "Yes, but also review the thermodynamic process of the universe within AVE and if there's any notation of it in volume nine, believe volume four also be good to look at".

Cosmology was set aside on 2026-12-21 and has been opened since only for single steps. This request opens it for this review.

**Where it is written.** Volume 3 holds most of it: chapter 11 (heat and entropy), chapter 4 (how the universe forms and grows), chapter 21 (inside a black hole). Volume 9 holds the ratings (chapter 2), the temperature laws (chapter 6), the cosmological data (chapter 12) and the phase diagram (chapter 14). Volume 4 holds losses (chapter 1), heat's hold on quantum states (chapter 10) and semiconductor tests (chapters 11 and 19). "Volume four" may also mean chapter 4 of Volume 3, so both are covered.

## 2. The story as the books tell it

1. Before the crystal there is a hot parent medium without order, inside a black hole of a parent universe.
2. Where the strain reaches one, a seed crystal forms. A front runs out from it at light's speed.
3. About a second in, the heat falls through the melting temperature, $5.93\times10^9$ K.
4. The crystal goes on growing, and gives off a latent heat into the oldest light. That heat is what the books call dark energy. The growth settles at 69.32 km/s/Mpc.
5. Knots of the crystal are matter. They gather. Where the strain reaches one again, at $7GM/c^2$, the crystal gives way, the knots come undone, and what they carried is lost.
6. The edge only grows, and leaks a little.
7. The light cools to a floor near $10^{-30}$ K, and there is no heat death. A black hole's inside may seed the next universe.

So it is a cycle: melt, freeze, grow, tear, melt.

## 3. How each is worked

Every line takes a printed formula or figure, works it as written, and sets it beside a published measurement or beside another printed line. Q613's second half multiplies the update rule of a lossless grid by itself read backwards, on small nets with random ties; it is a matrix check and nothing is run. For the fourth line of Q618 the ratio of heat held in a quantum crystal to equal sharing is taken as printed there, $\frac{\pi^4}{5}(T/\Theta)^3$ for each mode.

**The twelve printed figures for Q618.** (1) $B_{snap}=1.892\times10^9$ T, `02_absolute_maximum_ratings.tex`:37. (2) 1.6 MeV and $2.3\times10^{10}$ K for one and the same cut-off, `06_temperature_characteristics.tex`:188. (3) Heat held today "below equipartition by $\sim$28.5" powers of ten, :189. (4) The most a mode can hold, "$=\hbar\omega$", `11_thermodynamics_and_entropy.tex`:198. (5) The last temperature, $\sim10^{-30}$ K, `04_generative_cosmology.tex`:138. (6) $R_H/c\approx14.5$ billion years, :552, with 69.32 km/s/Mpc. (7) Edge entropy at one sun, $\sim10^{36}\,k_B$, `four-entropy-distinction.md`:112. (8) The first law's shortfall, $7\log2/\xi\approx3.2\times10^{-44}$, :129. (9) A collider fireball at $\sim10^{-3}$ of the melting temperature, `02_absolute_maximum_ratings.tex`:72. (10) The strongest laser at $\sim10^{-8}$ of the field rating, :72, and at $\sim10^{-3}$, :140. (11) Dark energy's density, $9.03\times10^{-27}$ kg/m³, `cosmological-constant-closure.md`:16. (12) A diode's barrier from 1.0504 to 1.0482 V over 800 K, `11_experimental_falsification.tex`:552 of Volume 4, from the silicon stretch printed at :541.

The bulk law of Q617 is the one in `src/ave/core/cavitation_flow.py`:22, $c_{bulk}^2=c_0^2\,(1+\bar\rho/(1-\bar\rho^2))$, which softens to nought at $\bar\rho=-0.618$. The books call it a candidate and flagged it for another derivation on 2026-08-11, so Q617 is a statement about that law only.

## 4. Expected by head before this note was fixed

I have been through all ten by head, so this note protects the choice of figures and the bounds. Three numbers were already printed by script earlier today: $\ell_{node}$, the medium's density $7.9097\times10^6$ kg/m³, and the pressure at which the books' bulk law gives way, $-0.377$ of the medium's energy density.

- **Heat shared equally among cells is out by 30 powers of ten.** The books print both answers, one in chapter 2 and one in chapter 6 of Volume 9.
- **The melting temperature is not a melting temperature.** Nature passed it when helium was made and passes it by hundreds of times in colliders, with electrons in the debris. It is where pairs are made in plenty, which is something else.
- **The latent heat cannot go into light.** The oldest light has too clean a spectrum.
- **The entropy sum runs the wrong way,** and a lossless grid can be run backwards. The books' better sentence is the one about probability.
- **The second law fails at the books' edge** and holds at the standard one. *Standard:* the books' own temperature and energy rule already fix the entropy.
- **69.32 is set beside the wrong rate.** It is the rate of the far future and is compared with today's.
- **New to me:** a freezing gives off about one unit of entropy for each piece that joins. The growth of the vacuum gives off next to none. So whatever adds voxels, it is not a freezing, and new ones have to arrive cold and in order.
- **Also new to me:** growth at a steady density pays for itself if the medium is under a tension equal to its energy density. The books' own bulk law gives way well before that.
- **Printed figures:** I expect the second, fourth, seventh, eighth, ninth and tenth to miss.
- **What I expect to survive:** heat as scramble and not as loss; an arrow that comes from counting; growth at steady density as what is called dark energy; an edge that only grows; thermal noise.

## 5. The lines, fixed before any is worked by script

- Q610: "equal sharing: if every cell mode held its share of heat at 2.725 K, as Volume 9 chapter 2 prints for the crystal below melting and Volume 3 chapter 11 gives a formula for, the vacuum would hold more than 1e29 times the energy of the oldest light and would expand more than 1e12 times as fast as it does"
- Q611: "melting: the printed melting temperature, 5.93e9 K, is passed more than 300 times over in both measured collider fireballs, and at the freeze-out that set helium by about two, with electrons about on both occasions; so a melting of the medium, if there is one, lies above 2.6e12 K"
- Q612: "latent heat: the spectrum of the oldest light lets latent heat feed it with less than 2e-8 of dark energy's density; and even if the heat arrived in the right colors, the temperature measured at redshift 0.89 leaves it less than a fifth of the light's energy, where the books' smaller figure, a ten-thousandth of dark energy, would make up nine tenths of it or more"
- Q613: "the entropy sum, minus the sum of ln(1 - |G|^2) over the steps, falls and does not rise when one sharp step is smoothed into many small ones, as one over their number; and the update rule of a lossless grid read backwards is the same rule, to rounding, on nets with random ties"
- Q614: "the second law at the edge: with the books' count, k_B A ln2/l_node^2 and either of their two radii, a hole of ten suns that swallows one sun of ordinary gas (1e58 units of k_B) lowers the total entropy by more than 1e22 times what it gains; the books' own temperature and energy rule fix the entropy at A/(4 l_P^2), which is one bit a cell for cells 2.7e-35 m across, and more than 1e14 units hidden in each voxel of 5e-28 m"
- Q615: "the rate of growth: 69.32 is by the books' account the rate of the far future; with the measured matter added, today's would be 78 to 80 against 67.4 +- 0.5 and 73.0 +- 1.0, and the far-future rate that goes with 67.4 is 55 to 57"
- Q616: "freezing: shared over the cells that have formed inside what we can see, the entropy of the oldest light comes to less than 1e-27 k_B for each at l_node and less than 1e-70 at 5e-28 m, where a freezing metal sheds about one"
- Q617: "who pays: growth at a steady density pays for itself only under a tension equal to the whole energy density, while the books' own bulk law gives way at 0.38 of that; without such a tension the bill for the medium's own density is more than 1e6 W for each cubic meter, more than 1e30 times what dark energy's density asks"
- Q618: "printed figures: of the twelve listed in section 3, at least six miss their own formula, or the measured value they name, or each other, by more than a tenth, or by more than three times where only a power of ten is printed"
- Q619: "quanta: the printed ceiling on a mode's energy is 2.7 times the rate times Planck's constant and not once, so quanta do not come out of it; and light held to at most one, or at most two, quanta a mode would carry 7/8 or 26/27 of Planck's energy, where the measured spectrum allows less than 1e-4 off"

**What each outcome would show.** Q610, Q611, Q612, Q614 *holding:* that part of the story has to go. Q613 *holding:* the arrow has to rest on counting. Q615 *holding:* the match of 69.32 with today's rate is a match with the wrong thing. Q616 *holding:* growth is not a freezing in the ordinary sense. Q617 *holding:* the books' medium cannot pay for its own growth by its own law. Q618 says how far printed figures can be used without working them again. Q619 *holding:* Planck's constant stays an input, as Grant ruled.

**To be reported and not tested.** Places where the books contradict each other, by file and line. The figures for the present store of entropy and where it sits. What a working account of the universe's heat in this medium would need, as a list with numbers. Volume 4's own statements on heat.

**What it cannot show.** Whether the vacuum grows by adding voxels at all, or what drives it. What a black hole's inside is. Whether the universe had a parent. The review finds what is written and does not prove that nothing else is.

## 6. Sources

The books, on `main` @ `f16a83e`:

- `manuscript/vol_9_vacuum_datasheet/chapters/02_absolute_maximum_ratings.tex`:91: "Below $T_{melt}$, the vacuum-lattice heat capacity is Dulong-Petit-flat (every node mode equipartitioned)"
- `manuscript/vol_9_vacuum_datasheet/chapters/02_absolute_maximum_ratings.tex`:136: "no laboratory has reached $E_S$, $B_{snap}$, or $T_{melt}$."
- `manuscript/vol_3_macroscopic/chapters/11_thermodynamics_and_entropy.tex`:68: "Entropy is a monotonically non-decreasing functional of lattice relaxation."
- `manuscript/vol_3_macroscopic/chapters/11_thermodynamics_and_entropy.tex`:44: "it is the physical impossibility of reversing spherical FDTD wave propagation."
- `manuscript/vol_3_macroscopic/chapters/11_thermodynamics_and_entropy.tex`:48: "The probability of this precise geometric reversal occurring naturally is effectively zero."
- `manuscript/vol_3_macroscopic/chapters/11_thermodynamics_and_entropy.tex`:201: "\textbf{Energy quantisation $E = n\hbar\omega$ is not an axiom; it emerges from the saturation ceiling of the LC lattice.}"
- `manuscript/vol_3_macroscopic/chapters/04_generative_cosmology.tex`:57: "During lattice genesis, the phase transition continuously expels a latent heat of fusion"
- `manuscript/vol_3_macroscopic/chapters/04_generative_cosmology.tex`:110: "$\rho_{latent}$ carries \emph{no} derived numeric value"
- `manuscript/vol_3_macroscopic/chapters/21_black_hole_interior_regime_iv.tex`:162: "interior is a dissipative sink: EM/topological information is erased at"
- `manuscript/ave-kb/vol3/cosmology/ch05-dark-sector/cosmological-constant-closure.md`:83: "$w_{\text{vac}} \approx -1.0001$ (slightly above $w = -1$ pure de Sitter)"
- `manuscript/ave-kb/vol3/condensed-matter/ch11-thermodynamics/four-entropy-distinction.md`:131: "**The first law is violated by a factor of $\sim 10^{-44}$.**"
- `manuscript/ave-kb/common/retention-transition-split.md`:36: "the arrow comes from **mode-count or a click, never a valve**"

Published:

- The oldest light: <https://arxiv.org/abs/astro-ph/9605054>, <https://arxiv.org/abs/1807.06209v3>; its warmth at redshift 0.89, <https://web3.arxiv.org/abs/1212.5456>, <https://arxiv.org/pdf/2509.20760>. Today's rate from near by: <https://arxiv.org/abs/2112.04510v3>.
- Collider fireballs: <https://portal.fis.tum.de/en/publications/temperature-measurement-of-quark-gluon-plasma-at-different-stages/>. Helium: <https://pdg.lbl.gov/2025/reviews/rpp2025-rev-bbang-nucleosynthesis.pdf>.
- Entropy's budget: <https://arxiv.org/pdf/0909.3983>. Entropy of an edge: <https://inis.iaea.org/records/500pc-ndp67>. Entropy given off by a freezing metal: <https://www.ornl.gov/publication/atomistic-origin-entropy-melting-inelastic-neutron-scattering-and-machine-learned>.
- Waves run backwards: <https://www.institut-langevin.espci.fr/IMG/pdf/2004_time_reversal_of_electromagnetic_waves.pdf>. The strongest laser: <https://www.eurekalert.org/news-releases/809614>.

*From memory:* the Sun's entropy, about $10^{58}\,k_B$; the radius of what we can see, 46.5 billion light years.
