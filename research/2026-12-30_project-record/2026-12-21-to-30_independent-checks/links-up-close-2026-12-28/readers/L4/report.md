# L4: does gravity come out of links, and in whose universe?

**How to read the tags.** [E] = paper opened; I read an extract made by a reading tool, never the whole text, and long passages came back paraphrased. Words in quotation marks are the ones the tool gave as verbatim. [T] = only the title was seen in a search; the content is from memory. [M] = memory. [O] = own computation (`calc.py`, `calc2.py`, outputs `calc.out`, `calc2.out` in this folder).

## Answers in brief

1. **Einstein's law does follow from links, in about a dozen papers, but always with something put in that already goes by surface.** The full law comes out only where space is already there (1995, 2015). Where space comes out, it's shown to first order in general, and to second order for a class of cases (one 2018 paper goes further by assuming the area rule for every shape). All of that is in the kind of universe that pulls together.
2. **Two kinds: fair, with exceptions.** In the first kind the *equation* comes out and space doesn't. "Gravity is equivalent to a balance rule on a space that's already there" is defensible. "Gravity comes out of links" says too much for it.
3. **The surface/volume sentence is half true.** A volume count does pick a state of rest (short proof below, given two assumptions). A surface count proves nothing: a plain lattice has one, with a rest frame. Its count even depends on how the cut lies: 0.0243, 0.0281, 0.0308 per a² for three directions [O]. I found no parts shown to carry a finite count of *links* that's the same for every observer. The nearest is a random throw of events, and there it's a count of event patterns.
4. **Our sign: no worked-out version of "space from links" covers it.** There are toy models in 3 dimensions or fewer, proposals, and one way around it (a level that rolls down from a theory of the other sign), which data can test now.
5. **"Empty space is the state with the most entropy" is shown at a fixed level of dark energy, with that level put in.** It doesn't pick our sign or our number.
6. **Marks (3, 6, 9, 10).** Space already there: in, in, in, in. Space comes out: in, open, in, in. The two "in" marks on gravity have caveats that matter (section 6).

## 1. The ways in print

| Way | Put in | Comes out | Matter | Sign of empty space | Basis |
|---|---|---|---|---|---|
| Jacobson 1995, heat through local horizons | Curved space with light cones; no preferred frame; Unruh's temperature; entropy = fixed count × area, for every horizon; heat = T dS; energy conserved | Full law; the level Λ is a free constant | Any, as plain energy flow | Any | [M] |
| Eling, Guedens, Jacobson 2006; Padmanabhan 2009 on; Parikh & Svesko 2017 | As above, with other surfaces, or extra entropy made inside | Same law, or versions with higher curvature | Any | Any | [M] |
| [Jacobson 2015](https://arxiv.org/pdf/1505.04753), small balls | Curved space with quantum waves on it; "The area density of vacuum entanglement entropy η is finite and universal"; entropy greatest at fixed volume; every point and "all timelike unit vectors" | Full law at each point, from a first-order change of the state; "undetermined cosmological constant Λ" | Weightless waves: yes. Others: "modulo a conjecture" | Any | [E] |
| [Casini, Galante, Myers 2016](https://arxiv.org/pdf/1601.00528) | A test of that conjecture | Holds for Δ > d/2; at or below d/2 the results are "in conflict with the form assumed" | See "Which matter" below | – | [E] |
| [Speranza 2016](https://arxiv.org/pdf/1602.01380) | Same test, by perturbation | Can be saved if Λ may depend on the size of the ball | Same | – | [E] |
| [Varadarajan 2016](https://ar5iv.labs.arxiv.org/html/1602.00106) | Coherent states of a free wave | They carry energy with no change of entropy; first order survives; small but finite changes are left open (paraphrase) | A clean classical wave | Not limited to one | [E] |
| [Bueno, Min, Speranza, Visser 2016](https://arxiv.org/pdf/1612.04374) | A different entropy rule | A different gravity (first order) | As 2015 | Any | [T] |
| [Kumar 2024](https://arxiv.org/pdf/2404.16912); [2510.24491 (2025)](https://arxiv.org/abs/2510.24491v3), "Quantum Relative Entropy implies the Semiclassical Einstein Equations" (v1 title) | Horizons, area rule, quantum waves | The law with averaged quantum matter, by the titles | not checked | not checked | [T] |
| Lashkari, McDermott, Van Raamsdonk 2013; Faulkner and others 2013 | A theory on the *edge* with its full stretching symmetry; entropy of an edge ball = area of a surface inside | Law to first order around empty space | Gravity alone | Pulls together only | [M] |
| [Swingle & Van Raamsdonk 2014](https://arxiv.org/pdf/1405.2933) | Same, plus links of the waves inside | First order with matter as source | Matter at first order | Pulls together | [T] |
| [Faulkner and others 2017](https://arxiv.org/pdf/1705.03026) | Edge theory with C_T = a*; space inside is "an auxiliary construct"; "We make no assumptions about AdS/CFT duality" | Law to second order | Waves for each source switched on | Pulls together | [E] |
| Lewkowycz & Parrikar 2018 | Area rule for every shape of region | Beyond first order, given the area rule | Matter through its links | Pulls together | [M], medium sure |
| Verlinde 2010, force from entropy | Screens with bits ∝ area, Unruh's temperature, equal sharing of energy | Newton's law; Einstein's by a 1995-like step | Weights | Not tied to one | [M] |
| [Carney and others 2025](https://arxiv.org/html/2502.17575v1) | Explicit quantum parts that make such a force | Newton's force, with extra noise that can be looked for | Slow weights | – | [T] |
| [Verlinde 2016](https://arxiv.org/pdf/1611.02269) | Our sign; a count by surface *plus one by volume* | An extra pull at galaxy edges, no full law | Slow, round bodies | Ours | [T] |
| [Cao & Carroll 2017](https://ar5iv.labs.arxiv.org/html/1712.02803) | Quantum parts without a place, a special "redundancy constrained" pattern of links; "the overall theory is Lorentz-invariant in an appropriate limit" | Space, its number of directions, and the law for weak fields | Weak sources | Near flat; small regions | [E] |

**Which matter, in our four dimensions** (Δ counts how fast a quantity grows as you zoom in; the line is d/2 = 2):
- *Weightless waves:* fine at first order.
- *Weights of electrons and quarks:* their mass term has Δ = 3, above the line, so fine by the 2016 test. [O, from their rule]
- *A Higgs-like wave:* its mass term φ² has Δ = 2, exactly on the line, where the 2016 tests found the conflict (a term with the log of the ball's size). So the one kind of known field that breaks the simple form is the Higgs. [O, from their rule]
- *A radio wave:* weightless, but as a clean wave it has energy and no extra links. The first-order argument covers only faint mixtures of it. Its full weight isn't derived. The balance isn't violated either: the total entropy then drops, as a maximum allows. [O + Varadarajan]

**Check of the 2015 step [O].** For a ball of radius R at fixed volume, the area shrinks by 4πR⁴/15 × G₀₀ (numerically right to 1 part in 10⁵ at small curvature), and the matter's links grow by 2π × 4πR⁴/15 × T₀₀. Balance gives G₀₀ = 8πG T₀₀ if the count is 1/4G per area. That's 9.57e68 nats, or **1.38e69 links per m²**.

## 2. Are there two kinds?

**Fair as a first sorting.** One kind starts from curved space (Jacobson and followers). The other starts from quantum parts, with space as their pattern (the edge theories).

**Between the two:**
- Cao & Carroll: space comes out, but the surface rule and Lorentz symmetry are put in.
- Faulkner 2017: the inside space is a bookkeeping tool, and the paper says it "should not in general be thought of as a genuine holographic dual to the CFT state."
- Verlinde 2010: one direction of space comes out, the screens are given. [M]

**Outside of both:** Sakharov 1967 (gravity as the stiffness that waves lend to space, no entropy needed); building gravity from a spin-2 wave in flat space (Feynman, Deser); network codes, which give space but no law of motion. [M]

**Does "gravity comes out" hold for the first kind?**
- *Strongest case for yes:* nobody writes down a field equation. One number per area, the same everywhere, plus the known behavior of the vacuum gives the full law. It also gives Λ as a free constant, so a uniform vacuum energy doesn't pull. Newton's constant becomes a count.
- *Strongest case for no:* once a curved space with moving geometry, no preferred frame and energy conservation are in, there's almost nothing else the law could be (Lovelock: in four dimensions only Einstein's law plus Λ, at second order [M]). The rule "entropy ∝ area" is what tells Einstein's law from its rivals. Put in another entropy rule and another gravity comes out (Bueno and others). So the area rule *is* Einstein's law in another language.
- **My verdict:** it's a restatement with content. It explains why the law looks like heat. It doesn't explain space, the four dimensions, the light cones, or why the count is finite and equal. The second kind explains more, but its area rule rests on edge theories with very many, strongly coupled parts.

## 3. Preferred frame

**With space already there, no preferred frame is put in twice:** once with the space, once by asking for the same count for every "timelike unit vector". No mechanism is offered; the 2015 paper only says the entropy "should be cut off at the Planck scale."

**"A count by surface picks no state of rest, a count by volume does."**

*First half: false as a conclusion.* The ground state of an ordinary lattice goes by surface and has a rest frame. For one massless wave on a cubic lattice (spacing a) I get [O]:

| Cut lies along | Entropy per a² (nats) | Ratio |
|---|---|---|
| a face (100) | 0.02426 | 1 |
| (110) | 0.02806 | 1.156 |
| (111) | 0.03075 | 1.268 |

So the count isn't even equal for observers who are only *turned*. (The entropy formula was checked by brute force on a chain to 9 digits. The size agrees with Srednicki's old 0.30 R²/a², which is 0.024 per a² [M].) Ripples 10 spacings long travel at 95.1% of full speed, and 2 spacings long at zero. The frame shows in how things move, not in whether the count goes by surface.

*Second half: true, with two assumptions.* Assume the vacuum is the same for every steady observer, and that entropies obey strong subadditivity (a theorem of quantum theory). Take four slabs of the same large face: one of thickness R, one of thickness r, and two moving ones with ends on the same light rays, each of thickness √(Rr). Then

2·S(√(Rr)) ≥ S(R) + S(r).

A volume count, S ∝ thickness, needs 2√(Rr) ≥ R + r, and that's false whenever R ≠ r. The same goes for any growing power of the thickness. A surface count gives 4 = 4, exactly on the edge. [O; the method is Casini and Huerta's, and [Casini, Teste, Torroba 2017](https://arxiv.org/pdf/1704.01870) do it for balls. My attempt to open that paper failed, so that link is [T].] A warm bath shows it directly: a slab of fixed own length holds 124, 140 and 193 units at rapidities 0, 0.5 and 1; the cold vacuum holds 5.99 at all three. [O]

*So:* a volume count rules out sameness for every observer. A surface count only *allows* it.

*A second warning about volume counts [O].* Spread our horizon's entropy over the volume inside, and temperature × entropy density comes out as 5.25e-10 J/m³, all of dark energy. If that were ordinary heat, its pressure would be about 0, not −ρ. A volume count for our empty space can't be ordinary heat.

**A random throw of events** is the case the sentence misses:
- It counts by *space-time* volume, which every observer agrees on, and picks no rest.
- [Barton and others 2019](https://ar5iv.labs.arxiv.org/html/1909.08620): the expected number of event patterns ("horizon molecules") on a horizon is "the area of the horizon in discreteness units, up to a dimension dependent factor of order one", in the limit of fine events and "under certain assumptions". [E] So a finite count per area with no state of rest exists, on average.
- But it's a count of patterns, not of links, and without a dynamics.
- [Sorkin & Yazdi 2016](https://ar5iv.arxiv.org/html/1611.10281) computed the entropy of a wave on such a throw: "a (spacetime) volume law instead of the expected (spatial) area law." The surface law returns only when "one truncates the commutator function". They call the result "finite and of a Lorentz invariant nature." [E] That cut is made by hand.

**Has anybody shown parts that do it?** For links that carry the area count, the same for every observer, at every place: I found nobody. Partial cases: the random throw (above), and edge theories, where the covariant area rule works, but for surfaces hung from the edge [M]. One general obstacle: a finite number of states per cell can't carry an exact change of speed, because that symmetry has no finite unitary representations [exact, M].

## 4. Our sign

Our numbers [O]: Λ-horizon at 1.659e26 m (17.5 billion light-years), 3.31e122 nats = 4.77e122 links, at 2.2e-30 K.

| Version | Put in | How far | Against it | What it would show |
|---|---|---|---|---|
| **A level that rolls down** ([Van Raamsdonk & Waddell 2025](https://arxiv.org/html/2505.10662v2)) [E] | A theory whose true level is negative, and a scalar field that starts high and rolls | Fits of a straight-line slope to supernovae and DESI DR2, not the oldest light. "naively a > 5σ discrepancy with ΛCDM", about 4σ after mock data, about 3σ by Δχ² = −13.7 | Leans partly on nearby supernovae; w stays ≥ −1, while many fits prefer below −1; no edge theory that gives our cosmos | Dark energy changing by order one per expansion time, later a stop and a collapse |
| **A bubble of our kind inside the other kind** ([Freivogel and others 2005](https://arxiv.org/pdf/hep-th/0510046); [Sahu and others 2023](https://arxiv.org/pdf/2306.13143)) [T] | Both levels in one theory, a thin wall, a black hole outside | Solutions of Einstein's law; the bubble sits behind a horizon | The outside theory sees a mixed state. The 2025 dispute on whether an edge theory holds a closed universe at all applies here too | Nothing known from inside, perhaps curvature |
| **Bubble in our kind, on two screens** ([Irakleous and others 2025](https://arxiv.org/pdf/2509.19423)) [E] | Larger Λ outside, thin wall, the screen rule | Geometry and areas only | Many limits listed: time-symmetric, stability unchecked, the screen's evolution isn't loss-free | Nothing named |
| **We live *on* the bubble's wall** ([dark bubble](https://arxiv.org/abs/1907.04268v2), 2018 on) [T] | A decaying 5-dimensional space of the other sign, strings, a wall | Our kind of growth on the wall; [gravity's waves](https://arxiv.org/pdf/2202.00545) studied | Whether ordinary 4-dimensional gravity really holds on the wall is disputed [M] | [Weaker gravity at microns](https://arxiv.org/html/2511.21362v1), by the title |
| **A horizon with finitely many states** (Banks & Fischler, 2000 on [M]; [TT̄+Λ₂ 2021](https://arxiv.org/pdf/2110.14670) [T]) | The finite number, which *is* Λ; or an edge theory with a bending rule | The 2021 work counts the horizon's entropy in 3 dimensions, with gravity alone [M] | [Goheer, Kleban, Susskind 2002](https://arxiv.org/abs/hep-th/0212209): finite entropy and the full symmetry of this space don't go together [T]. Matter and 4 dimensions are only sketched | In principle, returns after unimaginable times |
| **Two walls instead of one patch** ([Banihashemi and others 2026](https://arxiv.org/html/2604.10267v1)) [E] | Time-like walls, a finite spectrum of energies | Reaches beyond one horizon | The sum over geometries isn't well defined, by their own words (paraphrase) | Left for later |
| **Closed universes** ([Zhao 2026](https://arxiv.org/html/2602.05939v2) [E]; [Engelhardt & Gesteau 2025](https://arxiv.org/pdf/2504.14586) [T]) | The sum over geometries, and an observer | Such a universe has one state seen from nowhere; "quantum mechanics appears only for observers who are part of the universe" | The model is one-dimensional; "A major open issue": the sum "may not be well defined in higher-dimensional theories" | Nothing named; limits on how exact any measurement can be |
| **Edge in the far future** (dS/CFT, Strominger 2001 on; [2511.07915](https://www.arxiv.org/abs/2511.07915)) | Edge theory with no time in it and complex counts | Worked cases in 3 dimensions and with towers of spins [M]; I didn't check the 2025 paper | Entropy turns complex, so "links" loses its meaning | Shapes in the oldest light [M] |
| **SYK at infinite temperature** (Susskind; Narovlansky & Verlinde; [comments](https://arxiv.org/pdf/2312.04097)) [T] | Many randomly coupled electron-like parts | 2 or 3 dimensions, matching correlations | The dictionary is disputed; no gravity's waves | Nothing |
| **Small balls (2015)** [E] | Space, area rule, Λ | Covers our sign with no change | Doesn't bring space out; Λ is free | Nothing beyond Einstein |
| **Volume count (Verlinde 2016)** [T] | Our sign, a volume count | A formula for galaxies | Mixed tests: [first lensing test](https://arxiv.org/pdf/1612.03034) friendly, [clusters](https://arxiv.org/pdf/1905.03832) and [dwarf galaxies](https://arxiv.org/pdf/1706.00785) less so [M]; see also section 3 | Extra pull without dark matter |

**Sum:** the sign is covered where space is put in. Where space comes out, our four-dimensional empty space with its matter hasn't been derived from links by anybody I found. A string road to our sign exists as [candidates (2024)](https://arxiv.org/pdf/2406.13751) [T], but no edge theory for them is worked out as far as I know [M].

## 5. "Empty space with our sign has the most entropy"

| Who | Put in | What's shown | Basis |
|---|---|---|---|
| Gibbons & Hawking 1977 | Einstein's law, waves on a fixed space | Horizon entropy = area/4G; any weight inside shrinks it | [M] |
| [Bousso 2000](https://arxiv.org/abs/hep-th/0010252) | The entropy bound on light sheets, round shapes | What one observer can see is bounded by the empty horizon's count | [T] |
| [Bousso, DeWolfe, Myers 2002](https://arxiv.org/abs/hep-th/0205080) | Extra dimensions with flux | The bound *fails* in general: "Unbounded entropy in spacetimes with positive cosmological constant" (title) | [T] |
| Banks & Fischler | Finitely many states | Assumed, not derived | [M] |
| [Chandrasekaran, Longo, Penington, Witten 2022](https://arxiv.org/abs/2206.10780v3) | Our kind of empty space as fixed background, very weak gravity, an observer with a clock | The observer's algebra has a state of greatest entropy, and it's empty space (paraphrase). Entropy only up to a constant, so the 10¹²² isn't counted | [E] |
| [Jacobson 2015](https://arxiv.org/pdf/1505.04753), [Jacobson & Visser 2018](https://arxiv.org/abs/1812.01596v3) | Fixed volume, area rule | Balance for small balls of *either* sign; a maximum is the hypothesis | [E], [T] |

[Chen & Penington 2024](https://www.arxiv.org/abs/2406.02116): with a slowly rolling level there's no state of greatest entropy, as I remember it [M], medium sure. That would matter for the rolling version.

**Check [O].** A black hole in our kind of empty space, both horizons added: entropy falls to 0.962 at a tenth of the largest possible mass, 0.823 at half, and 2/3 at the largest. It never exceeds 1.

**What it doesn't say:** the maximum is at a *fixed* level. The empty horizon's entropy goes as 1/Λ, so if the level could move, "most entropy" would drive it to zero, not to 5.25e-10. It explains neither the sign nor the number.

## 6. Marks

| Line | Space already there (Jacobson 1995 for the law, 2015 for the links) | Space comes out (edge theory with a space that pulls together, AdS/CFT) |
|---|---|---|
| 3. No preferred frame | **in**: put in with the space, and again as an equal count for every observer; no parts shown that do it | **in**: the edge theory's symmetry is put in, and one light cone inside follows for very many, strongly coupled parts; not shown for our sign |
| 6. Reads only differences | **in**: a uniform level drops out by itself, but 5.25e-10 is a free constant set by measurement | **open**: the finished version has the wrong sign; the rolling one is a fit, not a derived theory |
| 9. Gravity | **in**: the area rule and one number give the full law, so equal fall, light's slowing and two waves follow. If the heat must be *links*, it drops to **hand**, because of the Higgs-like wave and the clean radio wave | **in**: two waves and Einstein's law follow for special edge theories; first order in general, second order for C_T = a*; none of it with our matter |
| 10. Links | **in**: quantum theory is put in whole, so 85 in 100 follows | **in**: quantum theory is put in on the edge, so 85 in 100 follows; space from links adds no new number |

**Least sure:** line 9, left ("in" or "hand" depends on what counts as the best version), and line 6, right (someone strict could say "fails", since the finished version's empty space has the wrong sign).

## What I did not do, and how sure I am

- 13 pages opened. Three more were refused because the shared fetch budget ran out: Casini–Teste–Torroba, 2510.24491 and the TT̄+Λ₂ paper. I didn't retry.
- No paper was read whole; most were cut off by the tool after about 100,000 characters.
- Search results showed titles only. Everything marked [T] or [M] needs a look before it's quoted.
- 2512.17961, 2511.17098 (time-like links), 2511.07915 and 2608.15862 look relevant by title or listing and weren't read.
- "I found nobody" on parts with an equal count of links rests on one direct search plus the causal-set papers. About 80% sure.
- "Nobody has our four-dimensional empty space from links" rests on about eight searches and four opened papers. About 90% sure.
- The slab proof assumes exact sameness for every observer and entropies that belong to regions. It says nothing on a frame hidden below what's measured.
- The lattice numbers are for one massless wave, not for the full set of known fields.
