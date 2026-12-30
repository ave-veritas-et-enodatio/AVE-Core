# Sheet L1: what does a link cost?

Marks used below: **[exact]** a proven statement or a few lines of algebra from one. **[own]** my own sum (script named). **[opened]** a paper I fetched; the fetch tool returns extracts, never the whole text to me. **[memory]** not looked up today.

Unit used all through: one "nat" of the bound = energy × distance × 2π/(ħc). One link = ln 2 = 0.693 nats.

## Answers in brief

1. **Least energy for one more link:** each side needs at least E = ħc ln 2 /(2πx) of positive energy at distance x or nearer. At x = 1 m that is **2.18 × 10⁻⁸ eV (3.49 × 10⁻²⁷ J)**. The same number is kT ln 2 at the local Unruh temperature, 0.364 mK at 1 m.
   - What is bounded is one side's *energy times distance* (its boost moment). It isn't the whole energy.
   - If the whole state is pure, **both sides have to pay**, each from its own account. Together that's 4.35 × 10⁻⁸ eV.
   - The *net* energy can be far less than that sum, because negative energy may sit at the plane, where it counts almost nothing in the moment. Spread over many field channels, the net energy for one link goes to zero.
2. **There is no price for each further link.** Two electrons with linked spins cost exactly as much as two with parallel, unlinked spins: difference **0**, by symmetry. There is only a ceiling on the whole count. For one electron at 1 m it is 2.3 × 10¹³ links. As x grows, the least energy falls as 1/x, the ceiling rises as x, and the electrons' link still costs 0.
3. **The bound counts both, added together**, out of one allowance per side. Links and disorder differ in *who* pays: disorder on one side needs an allowance on that side only, and links need it on both. So the testable sentence for links is: *added links ≤ the smaller of the two sides' moments /ln 2*. It follows in three lines (below).
4. **Yes, the count can go below that of empty space.** Then one side's account may go *negative*, down to a refund of kT ln 2 per link and no further. The whole energy still goes up. Negative energy on a side always means missing links. Taking all links out would cost infinite energy at the plane.
5. **The books close exactly for the apparent horizon** (14.5 billion light years), with kT = ħc/(2πR) and the energy of matter only, (ρ+p), flowing through the horizon held at fixed size: 1.715 × 10⁵² W on both sides. That is Einstein's (Friedmann's) equation rearranged. ħ cancels. It tests nothing about temperature, about area/4 as a count, or about links. For the event horizon the same recipe is off by a factor of 4 to 5; it closes to first order only with the boost-weighted energy.
6. **Yes, the vacuum's links are distillable**, proven for any two spacelike-separated regions. But few can be had at a finite distance: at most about **0.008 links per gap² of area** for light. Two 1 m² walls of detectors 1 m apart share less than a hundredth of a link. Two compact detectors of size D share at most about 2 × 10⁻³ links at gap D/2, 3 × 10⁻⁵ at gap D and a few 10⁻⁸ at gap 2D. **Nobody has taken one out.** Correlations of the vacuum field outside the light cone have been measured.

---

## 1. One more link, starting from empty space

**The exact statements**
- Bisognano and Wichmann: empty space, looked at on one side of a plane only, is a thermal state of K = (2π/ħc) ∫ x T₀₀ over that side. [exact; memory for the original, form confirmed in Casini]
- Relative entropy to the vacuum is never negative: **ΔS ≤ ΔK**, with ΔS and ΔK that side's entropy and moment above the vacuum's. [exact]
- Casini, *Relative entropy and the Bekenstein bound*, [arXiv:0804.2182](https://arxiv.org/abs/0804.2182) [opened, extract]: "Our version of the Bekenstein bound then reads S_V ≤ K_V", with K = 2π∫dxdy∫₀^∞dz z H(x,y,z,0). On why one subtracts: "Thus one should subtract from the system entropy the entropy in the vacuum state".

**The number** [own, `a_numbers.py`]. Put ΔS = ln 2. If everything on that side lies within distance x, then x × (positive energy there) ≥ the moment ≥ ħc ln 2/(2π). So

| x | least positive energy on each side |
|---|---|
| 1 fm | 21.8 MeV |
| 0.1 nm | 218 eV |
| 1 µm | 0.022 eV |
| **1 m** | **2.18 × 10⁻⁸ eV** (a photon of 57 m) |
| 1 km | 2.2 × 10⁻¹¹ eV |

**Can it be reached?** Only as a limit. One soft mode of the field costs 1.00 nat for the first link (44% above the least), 10 modes sharing the job 0.718, 100 modes 0.696, against ln 2 = 0.693. The formula is N(2^(1/N) − 1). [own]

**One side or the whole?** One side, and it is the moment, not the energy.
- In a pure state both sides have the same entropy, so ΔS is the same on both, and each side's own bound applies. Both pay. [exact]
- The net energy is another matter. In a 1+1-dimensional conformal field theory (central charge c, waves going both ways, nothing changed beyond ±X), the least *whole* energy for a gain ΔS at the cut is 2πEX/ħc = **6 ΔS²/c**. I got it from the sharpened null energy condition 2πT ≥ S″ + (6/c)S′² with a triangular profile. For c = 1 and one link that is 2.88 nats, *more* than the naive 2 ln 2 = 1.39. For c above 2.08 it is *less*, and it goes to zero as the channels grow.
- The same bound, for waves going one way, stands in a paper of October 2026, [arXiv:2610.03576](https://arxiv.org/pdf/2610.03576) [opened, extract]: E_net ≥ 12ΔS²/(πcT) (its Eq. 56). With T = 2X it is my formula. Its caution: outside the saturating classes the sharpened condition "remains an explicit assumption". My "many channels" states are inside the class, so that they *exist* doesn't hang on this.
- Checked on a lattice [own, `c_chain.py`: free-fermion chain, 1600 sites, X = 200; the tip was rounded, so ΔS comes out a bit under ln 2]:

| channels sharing one link | ΔS one side | moment K, one side | whole energy × 2πX | naive "both sides" 2ΔS |
|---|---|---|---|---|
| 1 | 0.636 | 1.312 | 2.668 | 1.27 |
| 4 | 0.606 | 0.768 | 0.654 | 1.21 |
| 10 | 0.595 | 0.657 | **0.259** | 1.19 |
| 30 | 0.589 | 0.608 | **0.086** | 1.18 |

- So ΔS ≤ K holds on each side every time, and the whole energy still drops far below the naive sum. The reason is general: the vacuum is the minimum of the energy, so a small change costs energy only in second order, while it changes the entropy in first order. In real space there are about (area/x²) channels, so a wide enough patch of plane does it.

**How sure:** the one-side bound, the number, and "both pay" 99%. "The whole energy isn't bounded that way" 95%.

## 2. Matter already there: two electrons

Each electron: 511 keV at 1 m → allowance 2πmc²x/ħc = 1.63 × 10¹³ nats = **2.35 × 10¹³ links**. [own]

**The energy of the link** [exact, by symmetry]. Compare ↑↑ (along the line joining them) with the fully linked (↑↑ ± ↓↓)/√2.
- ↑↑ and ↓↓ are mirror images, so they have the same energy.
- They differ in spin about the axis (+1 and −1), so no rotation-symmetric energy has a cross term between them.
- So the mean energy is the same to all orders. So is the moment on each side. The entropy of each side differs by ln 2 (up to the tiny overlap through the plane).

Other pairs differ only through the ordinary magnet–magnet force. At 2 m its unit is μ₀μ_B²/4πr³ = 6.7 × 10⁻³⁶ eV: −2 units for ↑↑ and for (↑↑ ± ↓↓); +2 for ↑↓; 0 for the singlet; +4 for the third triplet state. The linked ones lie on both sides of the unlinked ones, so this isn't a fee for the link. (For scale: the electrons' repulsion is 7.2 × 10⁻¹⁰ eV, the same in all cases.)

**What does change:** the distance to the vacuum in the sense of relative entropy, K − ΔS, falls from 1.63 × 10¹³ by 0.693. The link uses up allowance. It isn't billed.

**So is there a price for each further link?**
- No. There is a ceiling on the whole count by the whole moment. Below it the price of a further link is whatever the carriers' levels ask, and that's 0 when the levels have equal energy.
- One exception, close to empty space. For *small* changes of the vacuum itself the bound is an equality ("first law": δS = δK), so there kT(x) ln 2 is a true exchange rate of the moment, in both directions. [exact]
- As x grows: least energy ∝ 1/x → 0; ceiling ∝ x; the actual extra cost stays 0. The same pair, looked at with another plane, has another "price". So the price belongs to the vacuum and the cut, not to the link.

**How sure:** 98%.

## 3. Linked or just in disorder?

**The bound counts both.** It only sees the state of one side, and that is the same in both cases. An electron whose spin is linked to the far side and one whose spin was set by a coin have the same ΔS = ln 2 and the same K.

**But they can be told apart exactly.** [exact given section 1; own derivation, and I didn't find it written this way]
1. Any state is a mixture of pure ones ψᵢ. In each, the two sides have equal entropy, so ΔSᵢ ≤ K_right(ψᵢ) and ΔSᵢ ≤ K_left(ψᵢ).
2. K is linear, so averaging gives: average added entropy ≤ K_right and ≤ K_left of the whole state.
3. The smallest such average is the *entanglement of formation*, an upper limit on the links anybody can distil. So

   **added links × ln 2 ≤ min(K_left, K_right)**, and on each side **(links) + (disorder) ≤ K of that side**.

A second exact line, from adding both sides: added mutual information /2 ≤ (K_left + K_right − S_total)/2. Disorder of the whole is subtracted from the budget for links.

(In the continuum the vacuum's own entropy is infinite. All this is for differences with a regulator; I didn't do the operator-algebra version.)

**Check on one pair of field modes** [own, `e_two.py`, mode energy = 0.1 kT]

| what is done | ΔS right | ΔS left | K right | K left | S of the whole | change in ½ mutual information |
|---|---|---|---|---|---|---|
| more linking, pure | 0.693 | 0.693 | 1.00 | 1.00 | 0 | **+0.693** |
| random kicks on the right only | 0.693 | 0 | 1.00 | **0** | 6.61 | **−2.96** |

Same entropy and same moment on the right; the disorder even spoils links that were there.

**How to test "E at x counts for at most 2πEx/ħc" for links:**
- Measure *both* halves and the whole: S_right, S_left, S_whole, and the energy profile of both sides. S_right alone can't decide.
- What would break it for links: added distillable links with one side's moment at zero, or more of them than the smaller moment allows. What would *not* break it: entropy rising on one side while the other side's moment is zero. That's disorder.
- Where: a quantum simulator (ions, cold atoms), where halves and whole can both be measured. That tests quantum mechanics and the thermal form of K on the simulator, not the vacuum.
- In the real vacuum an ordinary linked pair is no test at all. A photon with a wavelength equal to its distance has an allowance of 57 links and uses 1. A 1 µm photon at 1 m has 5.7 × 10⁷. To come near the bound one needs waves of about 57 times the distance, spread over many modes. [own]

**What came after Casini:** Hayden and Wang, *What exactly does Bekenstein bound?*, [arXiv:2309.07436](https://arxiv.org/abs/2309.07436), Quantum 2025 [opened, extract]. The bound limits what can be *read out* on one side (classical and quantum capacity), but "zero-bits and their associated information processing capability are generally not constrained by the Bekenstein bound". With links shared beforehand the capacity goes over the naive bound by log d, and the books close once those links are counted in. That fits: links already there must be counted too.

**How sure:** the split 95%. That nobody has published the min(K_left, K_right) form: unknown. I made two searches (entanglement of formation + boost energy; Bekenstein-type bound + distillable + both wedges) and only saw titles.

## 4. Taking links away

**Below empty space?** Yes. The bound still reads ΔS ≤ K, now with ΔS negative. So K *may* be negative, but no lower than ΔS: **at most a refund of ln 2 nats per link taken.** Read backwards: a side with negative moment must be missing at least |K|/ln 2 links across the plane. Blanco and Casini, *Localization of negative energy and the Bekenstein bound*, [arXiv:1309.1121](https://arxiv.org/abs/1309.1121) [opened, extract]: "negative energy in A must be accompanied by a decrease of the entanglement entropy of the state".

**What it costs.** One side may gain; the whole never does, because empty space is the lowest state.
- Conformal 1+1 case: the same 6 ΔS²/c as for adding. For one link, c = 1, X = 1 m: 9.1 × 10⁻⁸ eV, and less with more channels. [own]
- Chain, 10 channels: ΔS = −0.576, moment of one side **−0.511** (above −0.576, as it must be), whole energy **+0.254**. The positive part sits at the plane, the negative lumps at ±X. For adding a link it's the other way round. [own, `c_chain.py`]
- Taking a clean pair out and leaving unlinked modes behind: Hackl and Jonsson, *Minimal energy cost of entanglement extraction*, [Quantum 3, 165 (2019)](https://quantum-journal.org/?p=3558), arXiv:1904.06246 [opened, extract]: for a mode pair of equal excitation energy ε, ΔE_min = ε(cosh 2r − 1). For one link I get **0.59 ε**. With ε about ħc/x that's roughly 10⁻⁷ eV at 1 m (the ħc/x is my estimate, good to a factor of a few). They add that "extracting larger amounts of entanglement becomes increasingly expensive": it grows exponentially per pair.
- All links gone: the empty state of a uniformly accelerated observer. For light the energy density is −11ħc/(240π²x⁴) on both sides (−1.5 × 10⁻²⁸ J/m³ at 1 m) with an infinite positive wall on the plane. [memory for the formula]

**Known statements on negative energy**
- Total energy ≥ 0, and the sum along a full light ray is ≥ 0 (averaged null energy condition). [exact; memory]
- At a point: T_kk ≥ (ħ/2π) × (second change of the entropy per area) (quantum null energy condition). Negative energy is allowed only where the entropy curve bends down. [exact; memory]
- It can't be parked far from its positive partner: "negative energy cannot be isolated far away from positive energy in a conformal field theory" (Blanco and Casini).
- Ford and Roman's inequalities: the deeper the dip, the shorter it lasts. [memory]

**How sure:** 95%.

## 5. The horizon of our universe today

H₀ = 67.4 km/s/Mpc, Ω_m = 0.315, flat, constant dark energy. [own, `b_horizon.py`]

| | apparent horizon, R = c/H | event horizon |
|---|---|---|
| size (billion light years) | 14.51 | 16.68, heading for 17.53 |
| kT/k with T = ħc/(2πkR) | 2.66 × 10⁻³⁰ K | 2.31 × 10⁻³⁰ K |
| entropy, area/4 | 2.27 × 10¹²² (3.3 × 10¹²² links) | 2.99 × 10¹²² |
| growth of R | 0.473 c | 0.150 c |
| kT × dS/dt | **1.715 × 10⁵² W** | 0.543 × 10⁵² W |
| 4πR²(ρ+p)·v, energy out | **1.715 × 10⁵² W** (v = HR = c) | 2.27 × 10⁵² W (v = c) |
| ratio | **1.0000** | **0.24** (0.21 with v = HR) |

**What has to be taken**
- *Horizon:* the apparent one.
- *Temperature:* ħc/(2πR), as if R stood still. The dynamic (Hayward) temperature is lower by 0.764 today. With it one needs another energy (the growth of the energy inside, less a work term). [memory for that version]
- *Energy:* what passes through a sphere of fixed R, so matter and radiation with ρ+p. Dark energy as a constant has ρ+p = 0 and carries nothing.
- Cai and Kim, [hep-th/0501055](https://arxiv.org/abs/hep-th/0501055) [opened, extract]: −dE = A(ρ+p)H r̃_A dt = T dS, with the radius "regarded to have a fixed value". Their own caveat: "the first law of thermodynamics may hold only approximately for the dynamical apparent horizon."

**Exact, first order or by definition?**
- *Apparent horizon:* exact, at every time and not only for small flows, **because it's an identity**. T dS/dt = (c⁴/G) dR/dt, and dR/dt = 4πG(ρ+p)R²/c⁴ × c is Friedmann's equation plus energy conservation. Given Einstein, nothing is left to agree. Read the other way, one assumes the heat rule and gets Friedmann out.
- *Event horizon:* the momentary rates don't match even to first order. I get exactly **1/4** in the late universe (matter thins out as fast as the horizon reacts) and 0.24 today. The reason: it grows *ahead* of the matter that will cross it. The books close over the whole future with the boost-weighted energy ∫(λ−λ₀)T_kk, the same moment as in section 1: it gives 1.0105 times the area growth from today on, and the surplus of 0.0105 is just what the second-order (focusing) term takes away; I computed that one separately. So: first order, 1% off today, better later.

**What it tests:** that the expansion slows as the matter in it says, dR/dt = (3/2)Ω_m c for flat space. That's a test of Einstein's equation, and a real one if Ω_m and the slowing come from separate data.

**What it doesn't test**
- *The temperature.* ħ cancels in kT × S. Make T ten times larger and S ten times smaller and nothing changes. Only the product κ·dA/(8πG) appears, and that's classical.
- *Area/4 as a count,* or that what is counted are links. "6.7 × 10¹⁰⁴ links per second" is a translation of the area growth and not a finding.
- *Any kind of hardware.* Anything that gives Einstein's equation passes.

One pleasing fact with no extra content: kT ln 2 of the horizon (1.6 × 10⁻³⁴ eV) is the price of section 1 with x = R.

**How sure:** 99% for the arithmetic, 95% for the reading.

## 6. Is the vacuum's entanglement usable?

**In principle yes.** Verch and Werner, [quant-ph/0403089](https://arxiv.org/abs/quant-ph/0403089) [opened, abstract extract]: vacuum and thermal states are "distillable over subsystems separated by arbitrary spacelike distances". For two regions that touch at the plane the supply has no upper limit. And van Luijk, Stottmeister, Werner and Wilming, [arXiv:2401.07292](https://arxiv.org/abs/2401.07292) [opened, abstract extract]: "relativistic quantum fields are universal embezzlers", which gives "an operational characterization of the infinite amount of entanglement present in the vacuum state." It isn't free: section 4 gives the bill.

**How many at a distance?** Keep everything within g/2 of the plane out of reach, so the detectors leave a gap g. Half the mutual information is an upper limit on distillable links; so is the logarithmic negativity. [own, `d_gap.py`: massless scalar in 3+1, summed over sideways waves, 3 lattice sizes]
- Mutual information I = 0.00553 × area/g² (the known value is 5.54 × 10⁻³ [memory], so the method works).
- Upper limits on links: 0.0040 × area/g² from I/2, and 0.0041 from the negativity.
- Light counts as two such fields (up to edge subtleties [memory]): **≤ 0.008 links × area/g²**, or one link per 125 g² of plane at the very best.

| gap | links per m² (light, at most) | time before signals can cross |
|---|---|---|
| 1 m | 0.008 | 3.3 ns |
| 1 mm | 8,000 | 3.3 ps |
| 1 µm | 8 × 10⁹ | 3.3 fs |

**Two compact detectors**, cubes of side D, faces parallel, one scalar field [own, `f_cubes.py`, `f2.py`, up to 12³ points each]

| gap/D | ½ mutual information (links) | negativity (links) |
|---|---|---|
| ¼ | 0.061 | 0.013 |
| ½ | 0.013 | 0.002 |
| 1 | 0.0023 | 3 × 10⁻⁵ |
| 1½ | 0.0008 | ~10⁻⁶ |
| 2 | 0.0003 | ~3 × 10⁻⁸ |

- Plain correlation falls as a power of the distance, usable linking far faster (about exponentially). The negativity column still moves by tens of percent with the grid at ½, and by more beyond 1. All are upper limits; how much a real protocol gets, I didn't compute.
- Klco, Beck and Savage, [arXiv:2110.10736](https://arxiv.org/abs/2110.10736) [opened, abstract extract], find the same in 1D: the links gather in a few core pairs, and "Accessible entanglement within these core pairs exhibits an exponential hierarchy."
- A way out: if somebody *measures the gap in between* and tells both sides, more can be had. Steane and Ishizaka, [arXiv:2605.08076](https://arxiv.org/abs/2605.08076), May 2026 [opened, extract]; theory for ion chains, no run reported. My limits are for a gap left alone.

**What has been measured**
- Correlations of the electric vacuum field between two spots outside each other's light cone: Settembrini and others, [Nature Communications 13, 3383 (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9192708/) [opened, extract]. Probes 50 µm apart, 195 fs pulses, 5 ± 1 V²/m². They call the correlations "a proof of entanglement outside the light cone", but only "If we accept that the state that we measure is the quantum vacuum, a pure state." So correlation is measured; linking is inferred.
- Vacuum part and source part told apart: Herter and others, [Nature Communications 17, 2863 (2026)](https://link.springer.com/10.1038/s41467-026-69142-4) [opened, extract]. It names "entanglement harvesting from the vacuum" as future work.
- The thermal form of one side, with a temperature that falls with the distance from the cut, in a "51-ion programmable quantum simulator": Joshi and others, [arXiv:2306.00057](https://arxiv.org/abs/2306.00057), Nature 2023 [opened, abstract extract], confirming "the fundamental predictions of quantum field theory by Bisognano and Wichmann" adapted to a lattice. That's a spin chain and not the vacuum.
- **Not measured:** a link taken from the vacuum, the count per area, the 0.364 mK at 1 m. I made one search for a harvesting experiment (2025–2026) and found proposals, not a result.

**How sure:** distillable in principle 99%; the 0.008 as an upper limit 90% (the factor 2 for light is from memory); no extraction so far 85%.

---

## Not done, and weak spots
- No whole paper read; every paper was seen through the tool's extracts. (The shared fetch budget ran out several times, but in the end every page I wanted came.) Fetches that gave a page: 14. Bisognano–Wichmann, the null energy conditions, Ford–Roman, Hayward's version and the Rindler energy density are from memory.
- The whole-energy result (6 ΔS²/c) is for 1+1 conformal fields. For 3+1 I only argue it (many sideways channels, second order against first order).
- min(K_left, K_right) is my own short derivation, with a regulator understood. Not checked by anybody.
- The electrons are treated at rest as wave packets. Their spreading costs energy, the same with and without the link.
- No lower limit (what a real protocol gets) for section 6, and light isn't computed directly, only as two scalars.
- Nothing here separates the kinds of hardware. All of it is known software: quantum fields plus Einstein.

Scripts, all in `/home/user/audit56/run/L1/`: `a_numbers.py`, `b_horizon.py`, `c_chain.py`, `d_gap.py` (output `d_gap.out`), `e_two.py`, `f_cubes.py` (output `f_cubes.out`), `f2.py`, `g_misc.py`.
