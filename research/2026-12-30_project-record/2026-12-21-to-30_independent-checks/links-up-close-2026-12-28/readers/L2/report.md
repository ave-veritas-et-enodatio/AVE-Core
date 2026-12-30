# L2: cutting empty space in two, and when gravity stops you

## Answers in brief

Notation: L = patch width, S = links in nats (divide by ln 2 = 0.693 for links), l_P = 1.616e-35 m, a = lattice spacing. The shortest wave a lattice carries is w = 2a.

1. **Links of light.** 0.0485 nats = **0.070 links per a²**, so **about 0.28 links per w²** (w = 2a). For waves longer than 1 µm that is 2.8e11 links per m². The 1/w² is firm. The number in front is not: other lattices shift it by up to 1.3x, another meaning of "w" by about 10x, and fermions on a lattice count about 8x more than a light polarization.
2. **Least energy to have none of them.** Light: **0.0269 ħc/a³ = 0.215 ħc/w³** per area. The cheapest state is each half in its own ground state against a fixed wall. For free fields that is exact, mixed states included.
3. **A sharp cut is not the cheapest way.** Weakening all links a little is far cheaper, because the energy grows with the **square** of the lost share. Losing 23% of the links costs 2% of the full cut's energy; losing 52% costs 12%. So there is no best rate: links per joule grows without limit as the number gets smaller.
4. **Gravity, L = 1 m, energy cap c⁴L/4G = 3.0e43 J (3.4e26 kg, 56 Earths).**

| | light alone | all known particles |
|---|---|---|
| Sharp cut, thinnest (shortest wave w = 2a) | 6.1e-24 m | 2.0e-23 to 4.3e-23 m |
| Share of the A/4 links a **sharp** cut removes | **5.5e-24** | **1.8e-23 to 2.1e-23** |
| Share a **soft** cut removes with the same energy | **6.3e-18** | **1.5e-17** |

5. **"No cut can be cleaner than that" is wrong if "that" is the sharp cut.** The soft cut takes about a million times more links for the same energy. For the soft cut the statement holds up better: the ways around I tried move it by factors of 1 to 2. Two gaps stay open: matter that strongly grips the field and pays, and what fields do at the Planck length. Either way gravity stops you far below a full cut, unless the patch itself is a few Planck lengths wide.
6. **Real mirror.** Light's own field goes up in energy, and the metal's electrons save more than that, because they quiver less in the quieted field. Net, light's noise **gives** energy. For a 10 nm sheet (one polarization, simple model): light +3.0e-6, electrons -6.5e-6, net -3.5e-6 J/m². The electrons pay.

**What this rests on.** Nearly everything is my own computation. **I opened no paper**: the shared WebFetch budget was used up on all three tries, and web search returned titles only. Every "in print" number below is from memory.

---

## 1. Links of light through a square meter

**Method (own computation).** Along a flat cut, each sideways wave number k is a separate one-dimensional chain with "mass" k. The entropy of half a chain is known in closed form. I summed it over all k of a cubic lattice and checked it against direct diagonalization (agrees to about 8 digits).

- One plain massless field: **0.024262 nats per a²**.
- Light: two polarizations, each equal to one plain field for a flat cut (standard argument, from memory). So **0.04852 nats = 0.0700 links per a²**.

**Cross-checks**

| Check | Mine | In print (from memory) |
|---|---|---|
| Srednicki's ball with a radial lattice, R² coefficient / 4π | 0.0235097 | 0.295431/4π = 0.0235097 |
| Shared information of two half-spaces a gap w apart, × w²/A, plain field | 0.0054, still creeping up as the grid gets finer | 0.0055 |

I did not find a printed value for the flat cut on a cubic lattice, so that number stands on my two methods only.

**What the pure number hangs on**

| Choice | Effect |
|---|---|
| Cubic lattice, radial lattice, or round cutoff sideways | 0.0243, 0.0235, 0.019 to 0.020 per field: up to 1.3x |
| What "w" means: spacing a, shortest wave 2a, or 1/k = a/π | 4x to 10x in the number |
| No lattice, only an empty gap w (half the shared information) | 0.0027 per field per w²: a gap w acts like a lattice about 3w coarse |
| Polarizations | exactly 2x |
| Edge terms (field lines ending on the cut) | They add a term that depends on the bookkeeping. It counts classical surface charge, not links that can be used, so I left it out (from memory) |
| Fermions (staggered lattice) | 0.197 per Weyl fermion at equal spacing, 8x a plain field |

**How sure:** the 1/w² law, very. The 0.0485 for a cubic lattice, very. "0.28 links per w²" as a statement about nature: only to within about a factor of 10.

## 2. Least energy to have none of these links

**The cheapest state, and why nothing is cheaper (exact for free fields on a lattice)**

1. A state without links is by definition a mixture of product states. Energy is linear in a mixture, so the best mixture is never below its best product state. Mixed states cannot win.
2. In a product state the energy is H_left + H_right + coupling × (mean field left) × (mean field right). Nonzero mean fields only add energy, because the whole spring matrix is positive.
3. What is left is minimal when each side sits in its own ground state, with the neighbor across the cut held at zero. That is a **fixed wall**, an ideal mirror.

The same proof works for fermions, since a single fermion field has no mean value.

**Numbers per area**

| | ħc/a³ | ħc/w³ (w = 2a) |
|---|---|---|
| One plain field | 0.013441 | 0.108 |
| **Light** | **0.02688** | **0.215** |
| One Weyl fermion (staggered) | 0.209 | 1.67 |
| All known (28 boson states + 45 Weyl) | 9.77 | 78 |
| All known, each counted like a plain field | 0.98 | 7.9 |

The count of 28 + 45: four Higgs components, 12 force carriers × 2, and 3 families × 15. Gravitons and right-handed neutrinos would add about 7%.

**Independent check.** I let a convex solver search over all covariance matrices, using the general criterion for "no links", which covers mixed and non-Gaussian states. It returned the wall state's energy to 2 parts in 10 million (one test chain).

**Version without a lattice.** Ask only that z < -w/2 and z > w/2 share no links, and leave the slab between them free. The least energy is then **6e-5 ħc/w³ per field, 1.2e-4 for light** (solver, about 10%). It is much smaller because a gap w is a weaker demand than a lattice with shortest wave w.

"Leave the shorter waves alone" is taken here as "the lattice ends there". The gap version is the honest continuum counterpart, and the two bracket the answer.

## 3. Is the sharp cut the best buy?

No. Near the vacuum the links change in first order of a small push, and the energy only in second order. So

**E = N² a ħc / (4 X L²)**, with N the lost nats, and X = 0.0338 per plain field, 0.0675 for light, 0.0998 per Weyl fermion.

This is exact to leading order for all states, since it comes from perturbation theory in the full state space. I traced the rest of the curve numerically among Gaussian states (plain field, whole lattice):

| Links lost | Energy / full cut | A sharp cut of only the long waves, same loss |
|---|---|---|
| 0.8% | 0.00002 | 0.0007 |
| 7.8% | 0.002 | 0.022 |
| 23% | 0.020 | 0.11 |
| 52% | 0.12 | 0.38 |
| 86% | 0.46 | 0.80 |
| 98% | 0.79 | 0.97 |

- **Soft cut of everything:** best of those tried.
- **Long waves only:** worse, at every share. Short waves are dear each, but there are so many that a tiny loss in each is nearly free.
- **Only one polarization or one band:** worse. The best plan spreads the loss over all of them.
- **Cutting a few spots fully:** loss and energy both grow in step, so no gain.
- **Mixed states:** no gain, because the curve bends upward.

**Rates**

| | links per joule |
|---|---|
| Sharp cut at spacing a | 2.6 a/ħc, i.e. 8e25 for a = 1 m |
| Soft cut | 4 X L²/(N a ħc) in nats: unlimited as N goes to 0 |
| Soft cut losing one link, L = 1 m, light on a Planck-size lattice | 4e-61 J for that link |
| At the black hole limit, light | sharp 250, soft 2.9e8 |

**A relation that hardly depends on the cutoff.** With n fields and S0 links in total: soft E = q f² S0^1.5 ħc/(√n L), where f is the lost share and q = 1.15 (plain field) or 1.11 (Weyl). Sharp: E = r N^1.5 ħc/(√n L), with r = 3.6 and 2.4. The gap version gives about 0.44, but its links are counted differently.

## 4. Gravity

Rule of thumb: a black hole forms when 2GE/c⁴ exceeds the radius L/2, so E_max = c⁴L/4G.

- **Sharp cut:** a = (4 c_E l_P² L)^(1/3), with c_E the number from section 2. Share = 4 s (l_P/a)², with s the number from section 1. It falls as (l_P/L)^(2/3).
- **Soft cut:** share = 4 √(X l_P²/(a L)). It falls as (l_P/L)^(1/2). Here a is set so that all links together make A/4: a = 0.44 l_P for light alone, 6.2 l_P (or 2.7 l_P, plain-field count) for all known particles.

| L = 1 m | light | all known (staggered) | all known (like plain fields) |
|---|---|---|---|
| All links, A/4 | 1.38e69 | same | same |
| Energy | 3.0e43 J | same | same |
| Sharp: spacing a | 3.0e-24 m | 2.2e-23 m | 1.0e-23 m |
| Sharp: shortest wave 2a | 6.1e-24 m | 4.3e-23 m | 2.0e-23 m |
| Sharp: links lost | 7.6e45 | 2.9e46 | 2.5e46 |
| **Sharp: share** | **5.5e-24** | **2.1e-23** | **1.8e-23** |
| Soft: links lost | 8.7e51 | 2.1e52 | 2.1e52 |
| **Soft: share** | **6.3e-18** | **1.5e-17** | **1.55e-17** |

In the gap version the thinnest slab for light is 5e-25 m.

- The wave energy ħc/a is 1e7 to 1e8 GeV, so all known particles count as weightless there. Unknown heavier ones would add to the count.
- The sharp share needs no guess about the Planck length. The soft share does: it assumes free fields all the way down.
- The share reaches 1 only when L is a few l_P.
- The length (l_P² L)^(1/3) is the old Karolyhazy length, and the soft result N ~ (L/l_P)^1.5 has the same form as 't Hooft's limit for the entropy of ordinary matter (both from memory).

## 5. How firm is it?

If the allowed energy changes by a factor F, a changes by F^(-1/3), the sharp share by F^(2/3), the soft share by F^(1/2).

| Way around | Does it help? |
|---|---|
| **Soft instead of sharp** | **Yes, about 1e6 times more links at L = 1 m** |
| Energy runs off before the next cut | No. I followed an unheld cut in time: the links pass their vacuum level between 0.25 and 0.5 a/c, overshoot to 1.9x, and are still 1.4x at 12 a/c, while half the energy is still near the cut. To keep them cut you must hold a wall, and then its energy stays |
| Slow cutting | No. It only avoids waste above the minimum, and the minimum is what I used |
| Matter that gains energy by it | Possibly. The field's own cost stays, but the matter can refund it, and gravity weighs only the sum. For known forces, weak at 1e7 to 1e8 GeV, I expect a refund of a few percent (estimate, not computed). For a strongly gripping unknown matter I have no bound |
| Strips, all at once | No. Same energy per area |
| Strips, one after another | No. The first heals before the next is cut. A strip or tile of width b alone can be cut cleaner, with b in place of L |
| Energy spread over a thick slab | No. The cheapest state has 99.8% of its energy within 4 cells of the cut. Moving it away costs more or lets the links return |
| Flat disc instead of a ball | A little. I solved for the horizon of one kind of flat disc at rest: it takes 1.5x the rule's energy, counted locally (a ball shell takes 2x). Sharp share up 1.3x to 1.6x, soft share up 1.2x to 1.4x |

**How sure**
- Section 2's minimum: exact for free fields on a lattice.
- The powers 2/3 and 1/2: high, given free fields and the rule of thumb.
- The pure numbers in the shares: within about a factor of 3 for sharp, about 2 for soft if fields stay ordinary down to the Planck length.
- If they do not stay ordinary there, the soft share can change. For instance, a soft cut that may only touch waves longer than some w loses links as w^(-1/2) at fixed energy.

## 6. A real mirror

**Field alone.** Every state other than the vacuum has more field energy, so quieting the light always costs the light something.

**Field plus metal.** Take the sheet and the light, each in its own ground state and not adjusted to each other. The true ground state can only lie lower. The one positive first-order term is each electron's quiver in light's noise, and that already sits in the electron's measured weight. So against the same electrons that ignore the change in light, light's noise **gives** energy.

**Own numbers** (thin sheet with a gold-like 9 eV plasma energy, one polarization, waves cut at 1/thickness; this cutoff matters, the net grows roughly in step with it):

| Sheet | Light pays | Electrons quiver less | Net |
|---|---|---|---|
| 10 nm | +3.0e-6 J/m² | -6.5e-6 | -3.5e-6 |
| 30 nm | +2.8e-6 | -8.3e-6 | -5.5e-6 |

For a weak sheet the rule is 1 : 2. For each joule the light pays, the electrons save two.

**Scale.** A metal stops reflecting above its plasma frequency, so it cuts only waves longer than roughly 2π × 22 nm. A full lattice cut with a = 22 nm costs 8e-5 J/m². Metal surface energies are about 1 J/m² (from memory), so light's share is small change.

**Who pays:** the electrons, out of their quiver energy, and in the end whoever built or pushed in the sheet. Seen on its own, the light is worse off. The other polarization, with its surface waves, I argued only in general and did not compute.

## What I did not do

- No paper opened. Three WebFetch tries were refused (shared hourly budget). Six searches gave titles only.
- Titles that look close but are unread: [Hackl and Jonsson, Minimal energy cost of entanglement extraction](https://quantum-journal.org/papers/q-2019-07-15-165/), [Energy cost of entanglement extraction in complex quantum systems](https://arxiv.org/pdf/1711.06658), [Entanglement entropy, black holes and holography](https://arxiv.org/abs/hep-th/0510021), [Smooth and sharp creation of a Dirichlet wall](https://arxiv.org/abs/1504.05269), [Ignorance is Cheap](https://arxiv.org/pdf/1906.05299), [The Casimir effect for thin plasma sheets](https://arxiv.org/pdf/hep-th/0511269).
- I therefore make no claim that the soft-cut result is new.
- No interacting fields, no gravity acting back on the links, no curved cut, no strong-coupling matter.
- Edge terms of light not computed.
- The soft-cut curve beyond small losses covers Gaussian states only.
- The fermion numbers use one lattice recipe (staggered). Another recipe could shift them by several times. The shares barely move.

## Files

All in /home/user/audit56/run/L2/. Run with `python3 -I`, except where noted.

- `a_lattice.py`: links and energy of the sharp cut
- `b_soft.py`, `c_curve.py`: soft cut. `c_curve.py` imports the first two, so it needs the folder on the path (no `-I`)
- `d_gap.py`, `g_graded.py`: solver check and gap version. They need cvxpy, which I installed in a throwaway environment and removed
- `e_fermi.py`: fermions
- `f_mi.py`: gap cross-check
- `h_disc.py`: flat disc. The same code found a ball's horizon to 1%
- `n_numbers.py`: section 4 and the sheet's net
- `q_quench.py`: unheld cut in time

The split of the sheet's energy into light and electrons was a short inline run and is not saved as a file.
