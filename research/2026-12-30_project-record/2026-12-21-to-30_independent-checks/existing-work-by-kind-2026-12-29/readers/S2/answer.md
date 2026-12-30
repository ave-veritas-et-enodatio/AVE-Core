# S2 answers

Fetches used: 26 of 26. Every quote below came **through a summarizer**, so check it against the paper before printing it. Labels used:
- [read]: a fetched page says it.
- [listed]: seen only as a title in search results.
- [memory]: not checked today.
- [mine]: my own reasoning or arithmetic.

## Short verdicts
- "On a grid that stays put [gr-qc/9607034]": fair for a computing mesh. It is not evidence for a row of real parts. The inside of the hole is cut away, and gravity is solved together with the wave, not "put in on top".
- "One lets a wave through and one throws it back [2206.04138]": literally true, but it misleads. The wave in question runs AGAINST the lean. The wave running with the lean passes on both grids.
- 2104.03875 has no lean at all. Do not cite it for one.
- "Nobody has light, one electron and gravity on it together": **not safe as written**. 2305.11217 evolves two Dirac wave functions, a classical electric field and gravity together, and black holes form. The sentence needs further words (see A2).
- Weak unevenness fades for long electron waves in three dimensions. Rare strong spots are still disputed.
- Foams: only a "nominal" 2D result. Jammed packings: the best large simulation says NOT strictly even.
- More inner settings do not make a stuff set at zero temperature. For bosons they change nothing in the ground state. For fermions they push towards boson behaviour. Setting by many inner settings is a warm (entropy) effect.
- No published flowing stuff found with several clean light-like waves. Helium-3-A comes nearest.
- J0437-4715: 11.36 (+0.95/-0.63) km, 1.418 +/- 0.037 suns, 68%.

---
## A1. The four papers

### gr-qc/9607034, Marsa and Choptuik 1996, "Black Hole-Scalar Field Interactions in Spherical Symmetry" [read, two passes]
- **Grid:** one radial row, "on a uniform mesh with spacings Δr and Δt = λΔr" (Sec. IV).
- **Does it stand still?** In its own coordinate, yes. In the main version (MMIEF) the coordinate is shifted so that the horizon stays at a fixed place r_h, so the mesh is tied to the horizon. In the plain version (IEF, Sec. XI) the horizon grows over the mesh: "some of the inner grid points are 'lost' into the black hole and we simply stop applying our difference equations there."
- **Lean:** a shift β. Wave speeds are -1 inward and 1 - 2β outward (eq. 2.9). Where β > 0.5, "the outgoing characteristic speed is negative" (Sec. X). For a lone hole β = 2M/(r+2M), so the outward speed is (r-2M)/(r+2M) [mine, standard form].
- **Points inside:** cut away. "by excising the region of the black hole interior to the apparent horizon" (Abstract). "function values on the horizon can be advanced without use of any information defined at r < r_h" (Sec. IV).
- **Is the spacing physical?** No, a computing aid. Convergence factors "are approximately four throughout, indicating second order convergence" (Sec. VI), so the answer stops depending on the spacing. The summarizer notes that the paper does not state this in so many words.
- **What comes back:** nothing from the hole. There is some unwanted echo from the outer edge: "there is enough reflection from the outer boundary to cause the field to die off more slowly" (Sec. VIII).
- **Assumptions:** perfect roundness, one massless scalar wave, no light, no electron. The wave acts back on the geometry.
- **Is the text fair?** Half.
  - Right: unequal speeds at every point, and a mesh fixed in the coordinate.
  - Wrong or missing: gravity is evolved, not laid on top; the inside is cut out; a mesh link is not a physical link.
  - Inside a horizon nothing real can stand still at a fixed radius [mine, textbook]. So this mesh does not show that a row of standing parts could go on through the edge.
- Sure: high on the content, medium on exact wording.

### 2206.04138, Könye, Morice, Chernyavsky, Moghaddam, van den Brink, van Wezel 2022, "Horizon physics of quasi-one-dimensional tilted Weyl cones on a lattice" [read, three passes]
- **Grid:** fixed sites, continuous time. There are five models of two kinds (two 1D, two 2D, one 3D), not just "two small grids". The 1D example has about 1000 sites.
- **Lean:** a tilt term in the neighbour hopping. The hopping is the same strength both ways (each term has its mirror, "h.c."). It is **not one-way hopping**.
- **The two chains:**
  - H1 = (σx - t σ0) sin k, with two nodes (k = 0 and k = π).
  - H2 = the same + σz(1 - cos k), with one node.
- **What passes:** the packet starts where the tilt is small (about 0.2) and "propagates to the right towards the horizon".
  - H1: it comes back ("while the wave packet bounces back from the horizon"). At zero energy "the wave packet gets pinned to the horizon."
  - H2: "a finite energy wave packet will go through the horizon with a continuous change in momentum".
  - The other branch (blue band) is "completely transmitted".
- **Reason given:** "the band structure at large momenta, which allow for scattering to same-energy states in H2 but not in H1".
- **Smooth-space answer:** neither. For a linear tilt the packet creeps up to the edge for ever.
- **Assumptions:** massless, gravity fixed by hand, no light, no experiment proposed.
- **My check at fixed energy, nothing stepped in time** (`fixed_energy.py`, `lean_reversed.py`; ramps of 50, 400 and 2000 sites; energies 0.02, 0.1, 0.3):
  - H1 splits exactly into two separate chains with hopping (1-t)/2 and (1+t)/2 in size. The first is **cut** where t = 1. One of its two incoming waves is wholly thrown back and the other wholly passes (T = 1 of 2).
  - H2: the single incoming wave wholly passes (T = 1 of 1). At the edge its wave number is about 2E^(1/3), much shorter than smooth theory assumes, so this passage is a lattice effect.
  - With signs as printed, the thrown-back or let-through packet runs INTO a region that pushes everything out. That is the time-reverse of falling into a hole. The authors say "event horizon" and, per the summarizer, never "white hole".
  - Turning the lean round (true black-hole reading): on H2 the falling wave passes, and just as much must come OUT from inside. That grid's hole **leaks**. On H1 the k = 0 electron falls in and the edge is sealed for it, but its unwanted twin at k = π is thrown back.
  - General reason: a loss-free row has as many outward as inward waves at each energy. A strict one-way edge needs loss or an endless supply of short waves.
- **Is the text fair?** Literally yes. Better: "Of two kinds of small grid, one lets the wave that runs against the lean slip through, one throws it back. Smooth space does neither."
- Sure: high on the results, medium-high on the direction remark (it rests on the printed signs).

### 2604.16927, Lozande and Fajardo 2026, "Wave Packet Propagation in Tilted Weyl Semimetals for Black Hole Analog Systems" [read]
- **Grid:** 1D, fixed. "The spatial domain extends over L=4000 grid points with uniform spacing Δx=1" (Sec. IV). The points come from replacing derivatives by differences.
- **Lean:** a smooth tilt rising from 0 to 2, metric in Painlevé-Gullstrand form (Sec. III). No one-way hopping.
- **What passes:** "The first model exhibits complete wave packet reflection, effectively mimicking an impenetrable barrier"; "the second model permits wave packet transmission across the horizon" (Abstract). The same pair of outcomes as 2206.04138.
- **Assumptions:** massless, "within a fixed spacetime geometry" (Sec. I), no light. Some probability is lost, blamed on "dissipation into degrees of freedom beyond our 1D effective description" (Sec. V). Match with smooth space "only in the long wavelength limit" (Sec. IV.A).
- **Fair as a cite?** Yes, for "one passes, one throws back". It is a repeat, not independent proof. Sure: medium-high.

### 2104.03875, Morice, Moghaddam, Chernyavsky, van Wezel, van den Brink 2021, "Synthetic gravitational horizons in low-dimensional quantum matter" [read]
- **Grid:** a fixed 1D chain of N sites. The hopping strength changes along the chain as a power γ of position and dies at the origin.
- **Lean:** none. No tilt, no shift, no one-way hopping. The waves slow equally both ways.
- **What passes:** nothing crosses. "for γ ≥ 1, wave packets slow down and asymptotically reach the origin of the lattice"; for γ < 1 they "reach the origin and then start propagating away from it". In the long run "wave packets on the lattice completely disintegrate".
- **Assumptions:** massless Dirac waves, given 1+1 dilaton background, waves wide against the spacing.
- **Fair as a cite?** Not for a lean. Good for "waves slow down to a dead stop at an edge, on a standing row". Sure: high.

## A2. Has anybody put light, an electron, or both, near such an edge?

| Work | Electron | Light | Gravity | Grid | Status |
|---|---|---|---|---|---|
| 2305.11217, "Are Einstein-Dirac-Maxwell wormholes traversable?" [read, last sixth not seen] | two Dirac fermions, "first quantized wave functions" | classical field, only A_t and A_r | classical, evolved; shift set to zero | round, computer simulation; mesh details not seen | "black holes form that are connected by the wormhole" |
| 2607.26374, "Charged Dirac stars", 2026 [read] | classical Dirac field | classical, static | static, no horizon | radial | "a first step toward a fully dynamical treatment to be presented elsewhere" |
| 2601.02331, Schwinger model in an expanding 1+1 world [read] | quantum, staggered | gauge field has no waves of its own in 1+1 and is eliminated | fixed by hand, no horizon | lattice, tensor networks on an ordinary computer | curved-space lattice gauge theory "has, to the best of our knowledge, not been tackled" |
| 2312.14058, driven optical lattice [read] | quantum fermions (tight-binding) | none | fixed by hand, horizon | 1D and 2D lattice | proposal with simulations |
| 2206.04138, 2604.16927, 2104.03875 [read] | yes | none | fixed by hand | 1D and up | theory |
| 1911.12978 fermions on a staggered lattice, curved space; 2106.14595 horizons in Weyl layers; 2505.17176 Einstein-Maxwell with a charged scalar [listed] | - | - | - | - | not opened |

- **Verdict:** as written, "nobody has light, one electron and gravity on it together" can be knocked down with 2305.11217. That work has a Dirac field, an electromagnetic field and gravity evolved together, ending in black holes.
- It still falls short in four ways:
  1. It needs two electrons, since "spherical symmetry requires more than one fermion" (Sec. II).
  2. Its electric field only points in and out. Perfect roundness allows no travelling light [mine].
  3. Fields are wave functions or classical, not a full quantum theory.
  4. The grid is a computing mesh with no lean (zero shift).
- **Safe wording:** "We found nobody who has travelling light, a single quantum electron and a lean together on one standing row of real parts, or in a full quantum calculation. Computers have run round, classical versions with two electron waves, an electric field and gravity."
- Sure: high that the bare sentence is unsafe. Medium that the safe wording holds: my search was narrow, and full 3D simulations with Maxwell and Dirac fields may exist that I missed.

---
## B3. Weak random potentials for Dirac or Weyl waves in three dimensions
- **Weak disorder fades: yes.** The review 2102.02822 credits Fradkin 1986 with showing that "the semimetal is perturbatively stable to the inclusion of short-ranged disorder" (Sec. 1) [read]. Critical exponents near the strong-disorder change: z = 3/2 and ν = 1 at one loop, z = 1.46 ± 0.05 numerically (1505.07938) [read].
- **Mean free path [mine, golden rule; the fetched parts did not state it]:** for point-like random potential of strength γ and one Weyl node, 1/τ = γE²/(2πħ⁴v³), so the path is 2πħ⁴v⁴/(γE²).
  - The path grows as 1/E². Counted in wavelengths it grows as 1/E.
  - An unevenness in the speed or the lean carries one more power of E in its strength, so its rate goes as E⁴, like Rayleigh scattering of light.
  - All this assumes the unevenness has a short range. Long-range (Coulomb-like) unevenness is different.
- **Rare regions: they matter in principle, and it is disputed.** They "could induce a non-zero density of states at the Weyl node and make the system diffusive"; at weak disorder that density is "non-zero but exponentially small". On the other side, Buchhold and others "found an exact zero for the density of states in the semimetal phase". The review's own numerics "found a strong avoidance, inconsistent with a stable semimetal phase" (all 2102.02822) [read].
- **Random mass:** weak random mass is irrelevant at one loop; "there should be no such transition for mass disorder" (1505.07938) [read]. The summarizer also reports the same critical strength (about 2.55 t) for all three kinds in that paper's numerics. The two statements pull against each other, so read the paper before using it.
- **Random axial potential (opposite for the two halves):** 1505.07938 treats it and says axial and potential disorder should have identical critical properties [read]. For a massless electron each half feels only a random potential, and the sign drops out of the scattering rate. So: the same E² law and the same rare-region question [mine]. A mass mixes the halves and breaks this equality [mine].
- Sure: high on fading and E²; medium on rare regions (open dispute); medium-low on random mass at strong disorder.

## B4. Patterns without order whose unevenness evens out
- **Name:** "disordered hyperuniform". They count as disordered with a hidden order: "like perfect crystals in the way they suppress large-scale density fluctuations", yet "like liquids or glasses in that they are statistically isotropic with no Bragg peaks" (1801.06924, Sec. 1.1) [read]. "Stealthy" means S(k) = 0 for all wave numbers below a cut-off K; such patterns "completely suppress single scattering for these wave vectors" (Secs. 2.1, 2.2).
- **Transparent to long waves?** Yes for stealthy ones, within a sample length L.
  - 1510.05807 (Leseur, Pierrat, Carminati): "Transparency is observed provided that ℓ ≫ L", for frequencies "satisfying k0 < K/4" [read].
  - Limits: 2D numerics, scalar waves, small dipole-like scatterers.
  - Simple geometry alone would give k0 < K/2 for single scattering [mine]; the paper's own bound is the stricter one.
  - Only single scattering is switched off, so a small multiple-scattering loss can remain.
- **If S(q) falls only as q^α [mine]:** the single-scattering rate gains a factor E^α. Light: E^(4+α). Electron with random potential: E^(2+α). Longer paths, but not perfect clearness.
- **Foams:** 2101.06235 (Chieco and Durian 2021), real 2D foams of 1099 to 2767 bubbles [read].
  - Counted by bubble area, the spectrum falls roughly as q^4.2 (about 4 expected).
  - Only one decade of data; the authors call it "nominal hyperuniformity" that "may not truly be representative".
  - Counted by plain bubble centres it is NOT even: Poisson-like at long distance.
  - 3D foams are left as future work. The foam is called "visually disordered".
- **Jammed packings:** the older claim was S(k) going linearly to zero, exponent 1 (Donev, Stillinger, Torquato 2005, cond-mat/0506406) [listed; exponent from memory].
  - 1701.00936 (Ikeda, Berthier, Parisi), up to 4,048,000 spheres in 3D, disagrees: "randomly jammed packings are not strictly hyperuniform"; S(k) "becomes nearly constant or even increases slightly with decreasing k even further"; "appears analytic and not hyperuniform" [read].
- **Warmth spoils it:** a small rise in temperature "will destroy perfect hyperuniformity" (1801.06924, Sec. 5.2) [read].
- Sure: high on names and stealthy clearness; medium on foam (2D only); medium-high that jammed packings are not strictly even.

## B5. Field theory on random lattices
- **Fixed net or averaged?** Averaged. Christ, Friedberg and Lee average over random nets, which is what gives back turning and shifting symmetry [memory; I opened only a later paper]. In 9307011 (Griffin and Kieu 1993, hep-lat): quantities are "measured on a random lattice then averaged, either quenchedly or annealedly" (Sec. 1) [read].
- **One fixed net is different:** "By construction, the lattice violates translational invariance" (Sec. 2). A single frozen net then acts like the frozen unevenness of B3 [mine].
- **Fermions:** free ones look good, "the doublers are well suppressed at large distances" (Sec. 4). With gauge fields the unwanted twins return: "there are doublers on random lattices when gauge invariance is maintained at finite lattice spacing" (Sec. 6).
- So a random net does NOT cure the twin problem once light is on it. Sure: medium-high (one paper read; sister papers hep-lat/9211022, 9210005, 9412048 and 0602021 only listed).

---
## C6. Do more inner settings make a stuff set at zero temperature?
**Short answer: no. At zero temperature the push is absent (bosons) or towards flowing (fermions). At finite temperature it can be towards solid.**

- **Bosons:** with forces that ignore the inner setting, the fully lined-up state "minimizes the energy regardless of symmetry restriction" (Eisenberg and Lieb, cond-mat/0207042) [read]. So the ground state of many-setting bosons has the energy and shape of the one-setting case. Settings add only equal-energy copies.
- **Bosons against tellable-apart particles:** "there is absolutely no difference between the ground state wave function"; but warm, "unlike their Bose counterpart, distinguishable particle systems undergo thermo-crystallization above a liquid ground state". Helium-4 without exchange "would not escape crystallization at low pressure and finite temperature" (Boninsegni, Pollet, Prokof'ev, Svistunov, 1203.4447) [read]. This is the cleanest published case of "many settings favour the solid", and it holds only above zero temperature.
- **Fermions:** at fixed density the Fermi energy falls as N^(-2/3) [mine]. With as many settings as particles, the boson ground state is allowed. Removing the exclusion cost helps the liquid more than the solid, whose atoms sit apart anyway [mine].
- **SU(N) gases:** ytterbium-173 has 6 settings, strontium-87 has 10.
  - The 3D gas is "expected to behave like spinless bosons in the large N limit", approaching with "a 1/N scaling" (1912.12105, ytterbium, T/T_F 0.55 to 1). No solid or liquid is reported [read].
  - Weakly interacting SU(N) gases are "(N-1)-fold more repulsive" than SU(2) (review 2408.05359, Sec. 2.1) [read].
  - **On an optical lattice:** more settings help reach the state with one atom per site, because each loose spin carries entropy ln N (Pomeranchuk cooling; 2408.05359 Sec. 3.1.1). That lattice is made by lasers, so it is not a stuff setting by itself. The magnetic pattern tends to melt with N: large-N models can have a valence cluster state or a chiral spin liquid (Sec. 3.3) [read].
- **Helium-3 against helium-4:** both stay liquid to absolute zero at low pressure. Helium-3 needs more pressure to freeze (about 34 against 25 bar) [memory], but mass and statistics both differ, so it is no clean test of the number of settings. Its solid gains from spin entropy when warm: "driven by fast spin entropy increase (up to ln 2 per particle) in the crystalline phase" (1203.4447) [read].
- **Spinor gases and large-N fluids:** beyond Eisenberg and Lieb I opened nothing. No paper found that raises N in a dense self-bound liquid at zero temperature and watches for freezing. 2006.01156 varies the mass of helium-like bosons and does not discuss settings [read].
- Sure: high for bosons; medium-high for fermions (reasoned, supported by the gas data); the dense liquid case is untested as far as I found.

## C7. A flowing stuff with several kinds of light-like waves at once?
- **Nearest: superfluid helium-3-A.** Its parts do flow. Volovik, cond-mat/9802091 [read]:
  - "Orbital waves (photons) are propagating oscillations of the direction of the l vector";
  - "some collective modes of the order parameter (the spin-orbital waves) behave as SU(2) gauge bosons" (Sec. VI);
  - "Clapping modes (gravitons) are out-of-phase oscillations of the diad".
- **Why it falls short:** light speed along the axis "is about 3 orders of magnitude larger than that in the transverse direction". Maxwell's equations appear only where the light-like fermions dominate. The coupling runs with a logarithm. Clapping modes have a gap in the real liquid, so they are not light-like at low energy [memory].
- **String nets:** Levin and Wen, hep-th/0507118 [read]. The parts sit on a **fixed cubic lattice** and do not flow; the "quantum string liquid" is a liquid of strings, not of parts. The worked model gives one light (U(1)) plus electrons. Other gauge groups are said to be possible in general, but SU(2) gauge bosons and neutrinos are not reached (chiral-fermion problem). Photon and electron speeds match only if tuned.
- **Foams:** none found with emergent light of any kind.
- **Verdict:** no published flowing foam, liquid or string net found that carries several clean light-like waves at once. Say "we found none", not "there is none". Sure: medium (three searches, two papers opened).

---
## D8. Pulsar J0437-4715, arXiv 2407.06789 (Choudhury, Salmi, Vinciguerra and others, 2024) [read]
- **Radius:** "R = 11.36 (+0.95, -0.63) km". **Mass:** "M = 1.418 ± 0.037 M⊙".
- **Confidence:** 68% credible interval (16% to 84% quantiles). This is not a 95% bound.
- **The mass is mostly put in, not found:** it comes from a radio-timing prior of 1.418 ± 0.044. Without it the X-ray fit gives about 1.07 suns, against the radio value.
- **The radius depends on choices:** 11.01 (+0.51/-0.48) km without background limits; 10.04 (+0.67/-0.57) km in a joint fit with XMM, used only as a cross-check. It also rests on the chosen hot-spot shape (CST+PDT) and a hydrogen atmosphere.
- Sure: high on the headline numbers.

---
## What I could not settle
- Mesh details in 2305.11217 (the end of the page was not read).
- The mean-free-path law in a paper's own words (derived here instead).
- What Christ, Friedberg and Lee themselves write about averaging (from memory).
- Whether 3D simulations with travelling light, Dirac waves and evolving gravity exist.

## Sources
Read: [gr-qc/9607034](https://arxiv.org/pdf/gr-qc/9607034), [2206.04138](https://arxiv.org/pdf/2206.04138), [2604.16927](https://arxiv.org/pdf/2604.16927), [2104.03875](https://arxiv.org/pdf/2104.03875), [2305.11217](https://ar5iv.labs.arxiv.org/html/2305.11217), [2607.26374](https://arxiv.org/pdf/2607.26374), [2601.02331](https://arxiv.org/pdf/2601.02331), [2312.14058](https://arxiv.org/html/2312.14058v4), [2102.02822](https://ar5iv.labs.arxiv.org/html/2102.02822), [1505.07938](https://ar5iv.labs.arxiv.org/html/1505.07938), [1510.05807](https://arxiv.org/pdf/1510.05807), [1801.06924](https://ar5iv.labs.arxiv.org/html/1801.06924), [2101.06235](https://arxiv.org/pdf/2101.06235), [1701.00936](https://ar5iv.labs.arxiv.org/html/1701.00936), [hep-lat/9307011](https://arxiv.org/pdf/hep-lat/9307011), [cond-mat/0207042](https://arxiv.org/pdf/cond-mat/0207042), [1203.4447](https://arxiv.org/pdf/1203.4447), [2006.01156](https://arxiv.org/pdf/2006.01156), [1912.12105](https://arxiv.org/pdf/1912.12105), [2408.05359](https://arxiv.org/html/2408.05359v1), [cond-mat/9802091](https://arxiv.org/pdf/cond-mat/9802091v6), [hep-th/0507118](https://arxiv.org/pdf/hep-th/0507118), [2407.06789](https://arxiv.org/pdf/2407.06789).
Files: /home/user/audit57/run/S2/fixed_energy.py, fixed_energy.out, lean_reversed.py, lean_reversed.out.
