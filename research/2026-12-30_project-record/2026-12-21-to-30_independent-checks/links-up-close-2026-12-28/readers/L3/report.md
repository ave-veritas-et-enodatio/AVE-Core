# L3: a bridge in flat space

Source: Maldacena, Milekhin, Popov, "Traversable wormholes in four dimensions", [1807.04726](https://arxiv.org/abs/1807.04726) (below: MMP).
Tags: **[exact]**, **[own]** = my computation, **[MMP]** = read in the paper, **[opened]** = another paper I opened, **[memory]**.

## Answers in brief

1. **What it needs.** Flat empty space (no cosmological constant), ordinary gravity, one magnetic field and particles that are charged under it and count as weightless. No exotic matter. For the known particles the field is hypercharge, and they count as 54 fermion waves per unit of charge (I recounted: 54).
2. **Sizes.** Mouth r = √π q l_P/g. Throat ℓ = 16 r³/(G q N). Binding energy G q²N²/(256 r³). These hold for mouths much closer than the throat is long. I rederived them, and solved the equation for any distance too.
3. **Known particles, the paper's own condition** (distance below 1/TeV = 2·10⁻¹⁹ m). Taken right at that edge with d = ℓ₀: charge q ≈ 1.7 million, mouth radius 7·10⁻²⁸ m, **0.9 kg per mouth**, held open by **0.29 J** (3·10⁻¹⁸ kg), through takes 8 times as long as round. It spirals together in **2·10⁻¹² s**.
4. **Never a shortcut.** Through is always longer than round, at best 2.35 times (their number; I get 2.347).
5. **Not all particles need to be weightless.** The authors themselves allow a version in which only the distance to the electron's Compton length (3.9·10⁻¹³ m) counts, but give no numbers. Mine: at that distance, 90 kg per mouth, 4.5 TeV holding it open, about 20 minutes of life. The electron alone is enough.
6. **What fits through.** A few charged particles, in their lowest state, one by one. Anything squeezed to the mouth's size already carries about 50 or more times the energy that holds the bridge open, so it would shut it.
7. **Since then.** I found nothing in print that finds it wrong and nothing that shows it stable. A September 2026 paper finds no growing wobble in the cases it could check and leaves the simplest one (all-round squeezing) open. Every *big* version needs unknown things (a dark sector and a fifth dimension).

---

## 1. What the paper needs and puts in

- **Universe: flat.** Empty and flat far away. Other surroundings are set aside: "such as putting it in AdS₄, etc, which we will not explore in detail here" [MMP, intro]. Nothing in the derivation uses expansion, and at 10⁻¹⁹ to 10⁻¹² m it wouldn't matter [own].
- **Ingredients.** "Einstein gravity plus a U(1) gauge field coupled to a set of massless Weyl fermions" [MMP, eq. 2.1]. Two almost extremal black holes with opposite magnetic charge q and −q, throats joined, no horizon.
- **How it works.** In the field of a charge q, each weightless fermion of charge 1 has q states of zero cost (lowest Landau level). Each runs along a field line like a wave on a string. The lines go through the throat and back outside, so they are closed loops, and a closed loop has negative Casimir energy. That holds the throat open.
- **No exotic matter.** "We should emphasize that this wormhole does not require any exotic matter." and "the ordinary matter of the Standard Model is enough!" [MMP, sect. 9].
- **Known particles.** "The U(1) gauge field can be considered to be the weak hypercharge gauge field." "The solution can be embedded in the Standard Model by making its overall size small compared to the electroweak scale." [MMP, intro and abstract]
- **Their numbers.** Charges with the smallest set to 1: −6, 3, 4, −2, −1. "the net contribution to the central charge is the same as if we had an effective number of flavors N_f = 54 of charge one" [MMP, sect. 8]. "the radius of the extremal black hole, r_e, is much smaller than the electroweak scale (say 1/TeV)", and the distance d must be below it as well, so that all fermions count as weightless. They give no kilograms, no coupling value and no q in the parts I read.

## 2. Derivation [own; every end formula agrees with the paper]

Units ħ = c = 1, G = l_P². Coupling g, charges whole numbers, N = number of charge-1 (Dirac) fermions.

**Radius.** Field energy of flux 2πq gives f(r) = 1 − 2GM/r + r_e²/r² with

    r_e = √π q l_P / g ,     M = r_e/G = √π q m_P / g      (eq. 2.3)

**Throat.** Let the mass sit slightly *below* extremal. Then f has no zero, and near r_e it is (ρ²+1)·r_e²/ℓ² with ρ = ℓ(r−r_e)/r_e². Reading off the constant: GM − r_e = −r_e³/(2ℓ²) per mouth. Light needs Δt = ∫ℓ dρ/(1+ρ²) = **πℓ** from mouth to mouth. ℓ is still free.

**Casimir energy.** qN waves on loops of length L = πℓ + d·f(ν), where d·f(ν) is the length of the outside field line:

    E(ℓ) = r_e³/(Gℓ²) + qN/(24ℓ) − (π qN/6)·⟨1/(πℓ + d f)⟩

- First term: stretching cost.
- Second: conformal anomaly. Its size is fixed because a strip of length πℓ in this throat must have zero energy.
- Third: the loops, averaged over all field lines.

**Close mouths (d ≪ ℓ).** E = r_e³/(Gℓ²) − qN/(8ℓ). The minimum is at

    ℓ₀ = 16 r_e³/(G q N) = 16 π^{3/2} q² l_P/(g³ N)
    E_min = −G q²N²/(256 r_e³) = −N² g³/(256 π^{3/2} q l_P)      (eqs. 5.31, 7.58)

**Check.** At the minimum, E = 2·(mass each mouth is short of extremal) + (Casimir energy lying on the outside lines), as an identity. So the two ways of counting the energy agree. [exact, given E(ℓ)]

**Any distance.** I traced the field lines numerically and solved dE/dℓ = 0:

| d/ℓ₀ | ℓ/ℓ₀ | binding / E_min | through / round |
|---|---|---|---|
| 0.01 | 1.05 | 0.94 | 331 |
| 0.1 | 1.31 | 0.73 | 41 |
| 1 | 2.60 | 0.32 | 8.2 |
| 10 | 10.4 | 0.063 | 3.3 |
| 100 | 78 | 0.0074 | 2.46 |
| → ∞ | grows with d | E → −0.047 qN/d | **2.347** |

The paper has the same end: πℓ grows linearly with d, "with a coefficient which is greater than one, and numerically of order 2.35".

**Approximations**

| Condition | Why | With numbers (known particles, q ≈ 10⁶) |
|---|---|---|
| d ≫ r_e | mouths count as points in flat space | r_e = 24 q l_P |
| d ≪ ℓ₀ | only for the simple formulas | ℓ₀ ≈ 4,300 q² l_P |
| d ≪ q^{5/2} l_P | else quantum jitter (≈ √(qN)/ℓ²) beats the stretching term | d < about 5,000 q^{5/2} l_P; for a tenfold margin 500 |
| d ≫ q^{5/3} l_P | orbiting must be slow: Ωℓ ≪ 1 | d ≫ 1,200 q^{5/3} l_P |
| q ≫ 1 | lowest Landau level only | fine |

The powers are the paper's (6.52, 5.43, 5.49), the coefficients are mine.

## 3. Known particles

**Count [own].** Charge × copies: e_R 6×1, lepton pair 3×2, u_R 4×3, d_R 2×3, quark pair 1×6. Sum 36, half of it 18, three families: **54**. Same as the paper.

**Coupling.** The paper wants "the hypercharge coupling evaluated at the scale of the magnetic field in the throat region". With charges in sixths, g = g′/6.
- I ran g′ up at one loop from 0.357 (at 91 GeV) to the throat's field, √B ≈ 10¹⁴ to 10¹⁵ GeV: g′ ≈ 0.43 to 0.44, so g ≈ 0.073.
- This assumes that no unknown charged particles sit in between.
- Without running, ℓ₀ comes out about 1.9 times longer and the weight 1.2 times larger.

**The distance doesn't fix the charge.** For one d there is a window of q. At **d = 1/TeV = 1.97·10⁻¹⁹ m** (once round takes 6.6·10⁻²⁸ s):

| | smallest charge (jitter margin 10) | d = ℓ₀ | d = ℓ₀/10 (simple formulas nearly fine) | largest charge (Ωℓ = 0.1) |
|---|---|---|---|---|
| q | 2.3·10⁵ | **1.7·10⁶** | 5.3·10⁶ | 2.5·10⁷ |
| mouth radius (m) | 9·10⁻²⁹ | **6.6·10⁻²⁸** | 2.1·10⁻²⁷ | 9.8·10⁻²⁷ |
| weight of one mouth (kg) | 0.12 | **0.89** | 2.8 | 13 |
| binding energy (J) | 0.09 | **0.29** | 0.21 | 0.06 |
| same in GeV | 5.6·10⁸ | **1.8·10⁹** | 1.3·10⁹ | 3.7·10⁸ |
| through (s) | 1.7·10⁻²⁷ | **5.4·10⁻²⁷** | 2.7·10⁻²⁶ | 4.7·10⁻²⁵ |
| through / round | 2.5 | **8.2** | 41 | 706 |
| time to spiral in (s) | 1·10⁻¹⁰ | **1.8·10⁻¹²** | 1.8·10⁻¹³ | 8·10⁻¹⁵ |

- "Much smaller than 1/TeV" really means less. At 0.1/TeV and d = ℓ₀: q = 5·10⁵, 0.28 kg, 0.9 J, 1.8·10⁻¹⁴ s.
- At the outermost, d = 1/(174 GeV) = 1.1·10⁻¹⁸ m and d = ℓ₀: q = 4·10⁶, 2.1 kg, 0.12 J, 6·10⁻¹¹ s.

**Do the formulas hold at d = ℓ₀?** Not the simple ones. The throat is 2.6 times longer than ℓ₀ and the binding is a third. The full E(ℓ) still holds up to d ≈ q^{5/2} l_P (times the coefficient above). Beyond it, the throat's length isn't a sharp number any more. At d = 1/TeV the corrections from weight (174 GeV × d ≈ 0.17) aren't tiny either.

**Is ℓ limited by the weak scale as well?** No. The Higgs field is zero in the throat [MMP, sect. 8], so all of them are weightless there however long it is.

## 4. Must all known particles count as weightless?

**What the authors say.** Right after the 1/TeV condition: "One could imagine also a configuration where the distance d is smaller than the Compton wavelength of the electron: 1/m_e. In this situation we can imagine that the two objects carry ordinary magnetic field." Then r_e should still be far below the weak scale, the SU(2) part is screened in the throat, and "near the mouth of each black hole we will have a condensate of W and Z bosons". No numbers, in the parts I could read.

**It works by my numbers. [own]** Heavier particles bounce where the Higgs field sets in. They then live on a strip instead of a loop and contribute almost zero (slightly against). Per unit n of ordinary magnetic charge (n = 6q) the electron counts 1, and all known particles count 9. I put in the electron's real weight along the outside path, and let the other 8 bounce.

| d | n | one mouth | r_e (m) | binding | through / round | spirals in after | jitter margin |
|---|---|---|---|---|---|---|---|
| 1.2·10⁻¹³ m (0.3 electron lengths) | 3·10⁸ | 27 kg | 2·10⁻²⁶ | 10 TeV | 6 | 400 s | 15 |
| **3.9·10⁻¹³ m (1 length)** | **10⁹** | **90 kg** | **7·10⁻²⁶** | **4.5 TeV (0.7 µJ)** | **6.9** | **1,300 s** | **85** |
| 7.7·10⁻¹³ m (2 lengths) | 10⁹ | 90 kg | 7·10⁻²⁶ | 0.43 TeV | 11 | 3 hours | 27 |
| 1.2·10⁻¹² m (3 lengths) | 3·10⁹ | 272 kg | 2·10⁻²⁵ | 76 GeV | 42 | 1 hour | 74 |

- There's no sharp end at the Compton length. The electron tunnels through the outside stretch. At a fixed charge the binding drops about tenfold per electron length (4.5 TeV, 0.43 TeV, 0.04 TeV at 1, 2, 3 lengths for n = 10⁹).
- Not counted: quarks (they'd help a little below about 10⁻¹³ m, but color makes that unsafe) and the electron's extra weight in strong fields.

**A finding that goes beyond the paper [own, needs a second look].** The 1/TeV condition looks too strict. A strong magnetic field pushes the Higgs field to zero well outside the mouth, up to √(n/2)·ħ/(m_H c) = 1.1·10⁻¹⁸ m × √n. That radius is in Maldacena's later paper ([2004.06084](https://arxiv.org/abs/2004.06084), opened: r_h = √(Q/2)/m_H), and he calls the modes there "exactly massless". For the 0.9 kg pair of section 3 this radius is 3.5·10⁻¹⁵ m, 18,000 times the distance d. So the whole pair sits in a region where all known particles are weightless anyway.
- Taking d = √n·ħ/(m_H c), about 37 percent of the lines lie wholly inside. With only those and d = ℓ₀: d ≈ 10⁻¹³ m, 390 kg, 540 TeV, 1.4 s of life. With the largest charge: d ≈ 2·10⁻¹² m, 1.4·10⁵ kg.
- So the largest bridge from known particles is of order **10⁻¹³ to 10⁻¹² m wide** by my estimate, not 10⁻¹⁹ m. The mouths themselves stay below about 10⁻²² m.
- I haven't found this estimate in print, and I only searched lightly.

## 5. Keeping it apart, how long, stability, birth, and what falls in

- **What keeps the mouths apart: orbiting.** They attract by gravity and by magnetism, equally strongly, so Ω = 2√(r_e/d³) [eq. 6.50, rederived]. "We can create a long lived solution if we imagine that they are rotating around each other."
- **How long.** They radiate. "We see that the electromagnetic emission dominates." The paper has lifetime ∝ d³/(q² l_P²). With the coefficient [own]: **d³/(32 r_e² c)**. In seconds this is very short in the 1/TeV version (10⁻¹⁰ to 10⁻¹⁴ s), but still 10¹⁰ to 10¹⁷ passages through the throat. That's what "long lived" means here.
- **Stability.** "The wormhole is metastable, it is a long lived solution, but it is not completely stable." At a given orbit two separate black holes are the preferred state for d < q³ l_P. Small orbit wobbles don't hurt while Ω stays below the throat's gap. "pair creation is always a possibility", if lighter magnetic charges exist.
- **What falls in.** "The configuration is rather fragile. If enough energy is sent through the wormhole mouth, a pair of horizons will develop." The limit is the binding energy (eq. 5.31).
- **How it forms: unknown.** "we did not describe a simple procedure for taking the system to that solution". Their sketch: make many monopoles, collapse them into two black holes, let these evaporate to near extremal, bring them together. "It is not clear how long this last step would take, or how to steer the solution into the wormhole." No known magnetic charge has ever been seen, so step one already lacks its material.
- **The largest thing that could go through.** Two limits: smaller than r_e, and lighter than the binding energy. They clash: "an object that has a Compton wavelength of order r_e outside the throat will already have this energy!", so "these wormholes are not safe for human travelers".
  - With numbers [own]: binding × r_e/ħc = N²g²/(256π) ≤ 0.02 for the known particles, whatever q is. In the d = ℓ₀ case it is 0.006.
  - So no wave squeezed to the mouth's size gets through. Only charged fermions riding a field line do, with a wavelength (over 2π) above about 50 to 160 mouth radii (a million in the electron version), and all together below 0.3 J (section 3) or 4.5 TeV (electron version). No atom, no nucleus.
  - To lift this limit one would need N·g′ above about 28, that is some 65 instead of 9 (per unit of ordinary magnetic charge).

## 6. In print since then (to December 2026)

| Paper | What it says | Needs something unknown? |
|---|---|---|
| [2008.06618](https://arxiv.org/abs/2008.06618) Maldacena, Milekhin, "Humanly traversable wormholes" [opened] | Bigger: r_e at least 1.5·10⁷ m, throat about 3·10³ light-years, traveller's time about 0.05 s, binding about 5·10⁹ kg. Says the earlier one gives only "microscopic wormholes". Must be kept extremely cold and clean. No way of making it. | **Yes**: a dark U(1), a dark sector, a curved fifth dimension (Randall-Sundrum) |
| [2609.33511](https://arxiv.org/abs/2609.33511), ripples of the MMP wormhole [opened] | "we find no growing mode at l=2,3,4", but "Stability of the wormhole as a whole is not shown." For l = 0: "We do not treat it here, and its stability is open." Rests on an assumed scaling. | No |
| [2606.12528](https://arxiv.org/abs/2606.12528), "How traversable is a traversable wormhole?" [opened] | Slow neutral waves mostly bounce. Charged weightless fermions "traverse the wormhole with essentially unit probability at low energies". Too much energy destroys it. | No |
| [2511.22671](https://arxiv.org/abs/2511.22671), echoes [opened] | "The stability of the wormhole itself is a separate question." Mouths of a centimetre (q = 10³³): crossing takes 5·10¹⁷ years, and the microwave background closes it in 10⁻¹⁶ s. | Its long-lived example does (dark-sector throat) |
| [2607.28738](https://arxiv.org/abs/2607.28738), obstructions in Einstein-Dirac theory [opened] | A no-go for a *different* set-up (neutral, classical Dirac field, no Casimir energy). Says of MMP only that a global solution is missing and that patching regions might overlook an obstruction. | – |
| [2511.21017](https://arxiv.org/abs/2511.21017), no-go theorems for wormholes as small changes of near-horizon regions | **Not opened, title only.** Whether it touches MMP I can't say. | ? |
| [2103.01920](https://arxiv.org/abs/2103.01920), force-free plasma [memory] | Uses plasma waves instead of fermions; the size stays strongly limited. | No |
| [1908.03273](https://arxiv.org/abs/1908.03273), [2012.07821](https://arxiv.org/abs/2012.07821) [memory] | Shorter transit, or several mouths; cosmic strings can hold the mouths. | Cosmic strings: yes |

**Bottom line.** Not refuted, not shown stable. The all-round squeeze (l = 0), a full solution in one piece, and any way of making one are open. Two things in it haven't been seen even in the "known physics" version: magnetic charge, and black holes this small.

## What it rests on, what I did not do

- **MMP:** read through an extraction tool (arXiv pdf and ar5iv, several passes), not as a clean full text. Formulas came through partly garbled. Where two extractions disagreed (5.23, 5.30, 6.52) I kept the version my own derivation gives. Quotes are the tool's quotes. Appendices B to G are mostly unread.
- **The six other papers marked "opened":** also only extracts, some cut off near the end.
- **Fetches:** 18 calls answered (7 papers), above the budget of 14. One more was refused because the shared hourly fetch limit was used up, so 2511.21017 stayed closed.
- **Searches for "wrong / unstable / better":** seven, in standard mode. No citation list was gone through. "Nothing found that refutes it" is therefore fairly sure (about 85 percent), not certain.
- **Not computed:** the W and Z region between the mouths, color effects on the quark waves, two-loop running, the difference between hypercharge and ordinary magnetic pull outside (up to 30 percent on the magnetic part), general-relativity corrections to the orbit.
- **How sure:** section 2 about 97 percent (the 2.35 came out independently). Section 3 about 90 percent as to factors of 2. Electron version about 75 percent as to factors of 3. The wider bridge in section 4 about 65 percent.

Scripts in this folder: `bridge.py` (field lines, throat length), `sm_numbers.py` and `tabs.py` (known particles), `electron.py` (electron alone).
