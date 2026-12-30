# L5: can the count of links through a voxel's wall fix a voxel's size?

Worked 29 December 2026, about 20 minutes. Labels: **[exact]**, **[own]** = computed here, **[opened]** = page opened through a reading tool that returns a summary with short quotes, so never the whole text checked by eye, **[title]** = found in a search only, **[memory]**.

## Answers in brief

1. **The count for light on cubes is 2.465 nats per wall**: (a) 2.440 from both sides knowing the whole numbers, (b) 0.025 from the waves. If a horizon's area/4 were all of that, s = 2·√2.465 = **3.14 Planck lengths** (near π by accident).
2. **Only (b) is links: 0.025 nats = 0.036 of a link per wall, one link per 28 walls.** (a), 99 percent of the count, is a shared list. With true links only, s would be 0.32 Planck lengths.
3. **"All of a horizon's entropy is shared through it" is a reading, not a law.** It fails, in print and in exact cases, as soon as there is a bare 1/G or a tie such as ξRφ². The rule that holds is: area/4 = count + tie term + bare term.
4. **The count is not a second equation. The hand-set number comes back.** The resting state, and so the count, doesn't contain the tie at all, while 1/G does. Saying "all of it is count" is the same as setting tie + bare to zero by hand.
5. **A resting medium gives no reason of its own for area/4.** The reason is Einstein's law plus one horizon temperature for everything. A medium that shows both must show area/4, but that says nothing about what is being counted. With a visible preferred frame it breaks.
6. [Held back: a sum on a foam, kept for Grant. See CHECK.md, "One thing you had kept for Grant".]

**What the size does under choices nobody has fixed** (all [own], same hypothesis "all is count"):

| Choice | s in Planck lengths |
|---|---|
| Cubes, light, flat sheet | 3.14 |
| Same, true links only | 0.32 |
| Lines counted in thirds of e (quarks) | 3.78 |
| 1/105 at the shortest lengths in place of 1/137 (rough) | 3.05 |
| Cubes, averaged over directions of the sheet | about 3.8 |
| Cubes, all known fields (rough) | about 8.7 |
| Light on cubes, a tie of ±0.1 on the walls' electric rule | 2.0 to 4.0 |

So the idea gives "a few Planck lengths" and not a size.

---

## 1. The count on cubes

**Rests on: own computation** (`cubes.py`), checked by a second, independent code in real space (`foam.py cube`).

**Setting up.** g² = 0.0917 is weak, so the resting state is a bell curve in the whole numbers, wide enough that the steps hardly matter.

- Each wall's E spreads with ⟨E²⟩ = ⟨ω⟩/(3g²) = 2.3876/(3 × 0.0917) = 8.68, so about ±2.9 lines.
- The walls of one sheet are correlated. For a pattern of wave number k along the sheet, with k̂² = 4sin²(k_x/2) + 4sin²(k_y/2), the spread is
  C(k) = (k̂²/2g²) ∫dk_z/2π · 1/ω, with ω² = k̂² + 4sin²(k_z/2).
- (a) = ½ ∫d²k/(2π)² ln[2πe C(k)].
- (b): light's two waves are two rows of coupled springs for each k. In one of them the wall number itself is the middle spring. I fix it and count what is still entangled.

| | nats per wall | s from s²/4 = count |
|---|---|---|
| (a) shared whole numbers | **2.4400** | 3.12 |
| (b) wave without flux through the wall | 0.0243 | |
| (b) wave with flux, the numbers being known | 0.0007 | |
| (b) together | **0.0249** (0.0360 ebit) | 0.32 |
| (a) + (b) | **2.465** | **3.14** |

- **Converged** to about 0.0001 between grids of 64² and 96².
- **Dependence on 1/137:** (a) = ½ ln(1/g²) + 1.245 per wall. (b) doesn't depend on g. Even doubling 1/137 moves s by only 7 percent. So the count is a poor probe of 1/137, and s is stable against it.
- **Checks:** the same row method gives 0.0770 per site for a plain wave in two dimensions; the published value is about 0.077 [memory]. A box of 8³ cubes in the other code gives 2.395 and 0.023, and the first number is about what the grid result becomes with one wall's freedom removed per sheet (the total flux through a closed sheet is zero).
- **A slip I made and fixed:** the first run counted two ends of a finite row, which made (b) three times too large. The second code exposed it.

**Not in it:**
- The Hamiltonian as given has B², while whole-number E needs a periodic law. The correction is of order g² (own estimate: about 0.01 nats).
- Light only. A rough sum over everything known on the same cubes (`others.py`): lists 16.0 (hypercharge 3.8, weak 3.8, color 8.4), gauge waves 0.3, Higgs 0.1, 48 half-electrons 2.4. Total about 18.7 nats, s about 8.7. It treats walls as independent, puts fermions on in the simplest way and uses remembered couplings at the Planck scale. I'd trust it to perhaps 30 percent. It lands inside "7 to 12", but with this many free choices that is no confirmation.

## 2. Which part is links?

**(b) is links, (a) is a shared list. Quite sure.**

- Whoever works on one side alone, and keeps to the rule that lines end only on charges, can't change the number on the wall. So states with different numbers can't be brought into play against each other. What's left of (a) is a list both sides can read, like two copies of one newspaper.
- For given numbers the rest is a pure entangled state of the two sides. It can be turned into pairs. Because distant patches of the sheet are nearly independent, the yield is close to (b) for a large sheet (own argument).

**In print:**
- Soni and Trivedi, [arXiv:1510.07455](https://arxiv.org/abs/1510.07455v2) [opened, abstract]: the entropy "does not agree with the maximum number of Bell pairs that can be extracted".
- Van Acoleyen and others, [arXiv:1511.04369](https://arxiv.org/abs/1511.04369v2) [opened, abstract, paraphrased]: the usual entropy splits into an undistillable gauge part and a distillable part. For pure abelian theories the distillable part vanishes at zero coupling. That is no conflict with my constant 0.025: they treat the state exactly at zero, I treat the photon state at small g.
- Donnelly and Wall, [arXiv:1506.05792](https://arxiv.org/pdf/1506.05792) [opened]: the edge part is a classical sum over flux sectors plus a bulk term.
- Casini, Huerta and Rosabal (arXiv:1312.1183) [memory]: what lies in the "center" depends on which observables one gives to each side. So (a) is partly a convention. Here "both sides know the wall's number" fixes it.

**One loophole that matters for voxels.** If the rule "lines end only on charges" is itself only a habit of the hardware, somebody who can act below that rule could break it on one side. If each side also holds its own copy of the number, all 2.44 nats would become true links for them. For anybody living in the software they stay a list. (Own argument.)

## 3. Law, reading, or false?

**A reading. It's true in special cases, and known to be false in others.**

The rule that holds, for a cone of small opening angle around the horizon:

**1/(4G) = count per area + tie (contact) term + bare 1/(4G₀)**

| Case | Count = area/4? | Rests on |
|---|---|---|
| Bare 1/G₀ present | No, the count is short by it | exact, from the rule |
| N kinds of waves | The count grows with N, the 1/4 doesn't. Fine only if G shrinks along, so all of 1/G is made by the waves | Jacobson 1994, gr-qc/9404039; Dvali and Solodukhin, 0806.3976 [memory] |
| Plain waves, no tie, no bare term | Yes. Count and 1/(4G) are 1/(48πε²) each, for one wave with a smooth cutoff ε | exact, below |
| Tie ξRφ² | No. 1/(4G) = (1 − 6ξ)/(48πε²), count unchanged | exact, below |
| Light and other gauge fields | Depends on the cutoff, even in sign | Donnelly and Wall |
| Gravity made wholly by a strongly coupled system (holography) | Argued to be yes | Emparan, [hep-th/0603081](https://arxiv.org/abs/hep-th/0603081) [opened, abstract]: "can be exactly equated with entanglement entropy" |

**The contact term.** Bend space into a cone around the horizon, and the tip carries curvature, 4π(1−n) per area. A tie ξRφ² feels it and adds −2πξ⟨φ²⟩ to the entropy. That is the wave's noise sitting *on* the horizon. It counts no states and no pairs. For light a similar tip term turns up without being put in (Kabat 1995, hep-th/9503016 [memory]).

**In print:**
- **Frolov, Fursaev, Zelnikov**, [hep-th/9607104](https://arxiv.org/html/hep-th/9607104) [opened]. S_BH = S_SM − Q with Q = Σ 2πξ_s ∫⟨φ_s²⟩, where S_SM is the count of states. S_BH "cannot be represented as a pure statistical-mechanical entropy of the thermal gas around a black hole".
- **Cooperman and Luty**, [arXiv:1302.1878](https://arxiv.org/pdf/1302.1878) [opened]. The leading term is area/4 with the *measured* (renormalized) G: "The leading contribution to the entanglement entropy is then given by the Bekenstein-Hawking formula." The raw, cutoff-dependent part depends on ξ and can be negative. This helps nobody who wants the raw count alone, since a bare term has been absorbed. They also argue that terms sitting on the surface itself don't add to the entropy.
- **"Newton constant, contact terms and entropy"**, [arXiv:1502.03758](https://arxiv.org/html/1502.03758) [opened]. Contact terms "do not appear at all in the entanglement entropy". So where they are present, count and 1/G agree only with a bare term chosen to cancel them.
- **Donnelly and Wall**, [arXiv:1506.05792](https://arxiv.org/pdf/1506.05792) [opened]. The edge modes' entropy accounts for light's contact term. Its negative sign "is an artifact of the particular regulator scheme he used", and the running of G is "a scheme-dependent quantity".
- Not everybody agrees on whether the contact term should be *called* entanglement. All of these agree that the count without it isn't 1/(4G).

**Never measured:** a horizon's entropy or its temperature [memory]. What has been tested is that the area doesn't shrink when black holes merge (GW250114, 2025 [title](https://strathprints.strath.ac.uk/94252/)).

## 4. A second equation, or the same number again?

**The number comes back. Sure of this for the exact cases; I see no way out for voxels.**

**The short argument [exact].** In flat space R = 0, so a tie to R drops out of the law. The resting state is the same for every ξ, and the count is a property of that state alone. But 1/G depends on ξ. So the count can't know 1/G until ξ is given.

**Exact case 1: one free wave, smooth cutoff ε.**
- Count: 1/(48πε²) per area, for every ξ.
- Noise on the horizon: ⟨φ²⟩ = 1/(16π²ε²), so the tie term is −2πξ⟨φ²⟩ = −6ξ/(48πε²).
- Stiffness: 1/(4G) = (1 − 6ξ)/(48πε²). That is the sum of the two, for every ξ.
- So stiffness and horizon entropy are *one* equation, read twice. They're two readings of how the same action answers to curvature. It has two unknowns, ε and ξ.

**Exact case 2: the finite model of Frolov, Fursaev, Zelnikov.** 1/G = (1/12π)[Σ(1 − 6ξ_s) m_s² ln m_s² + 2Σ m_d² ln m_d²], all induced and nothing bare. For G to be finite one needs N_s + 2N_d = 6Σξ_s, so the ties *can't* be zero ("the finite gravitational constant is impossible ... without curvature couplings"). There "all of it is count" is simply false: the count is infinite and the tie term takes the infinity away.

**On the cubes [own].**
- One plain wave: total = 0.0243 − 1.430 ξ nats per wall. Per unit of ξ the tie weighs 59 times the count, and ξ = 0.017 already makes gravity's strength infinite (1/G = 0). At ξ = 1/6 it's −0.21.
- Light: suppose curvature shifts the walls' electric rule by ζ s² R. The resting noise holds 1.194 ħc/s per cell in E, so the total shifts by 4π × 1.194 ζ = 15 ζ nats, up to sign, against a count of 2.47. A tie of 0.1 moves s to 2.0 or 4.0. Equal ties on E and B cancel here, but nothing in a resting medium forces them to be equal.
- To get from 2.47 to the earlier 7 to 12 Planck lengths one needs 12 to 36 nats per wall. Then light's count on cubes would be only 7 to 20 percent of the horizon's entropy, and the rest would be tie, bare term or other fields.

**The list has the same trouble.** (a) adds ½ ln(1/g²) + a constant for each wall *at the horizon*. A factor per wall at the tip is exactly the form of a bare 1/G. A rule for how walls behave at a sharp bend could add or remove it, and no flat measurement would notice (own argument).

**What it's still good for.** "All of it is count" picks a value of the hand-set number: no extra rule at the bend. That is a cleaner choice than a free number, but it's a choice. It turns into a *test* only if somebody derives the tie from the walls' own law (how a stretched or sheared cell changes both terms), computes the stiffness from it, and finds the same s as the count. Two caveats:
- Case 1 has a cutoff that respects light's symmetry. On a resting net the two routes needn't agree even without a tie, because the leading term depends on the cutoff's details.
- I didn't do that computation.

**The nearest thing in print** is Fursaev, [hep-th/0602134](https://arxiv.org/pdf/hep-th/0602134) [opened]. He conjectures for lattice models near a critical point that entropy per area = 1/(4G) with G induced, and says it "does not hold for theories with fields which have non-minimal couplings to the curvature". That's this sheet's idea, with this sheet's hole named by its author.

I found nobody who fixed a cell's size from the whole-number count of light. That rests on one search aimed at it, so it is weak evidence.

A parallel: in loop quantum gravity the count of punctures is likewise set equal to area/4, and it fixes that theory's free number (Immirzi's) rather than testing anything [memory].

## 5. Why should a resting medium's horizons obey area/4?

**No reason from the medium. The reason comes from the software.**

- **Area alone is cheap.** Media with short-range ties, at rest, normally share an amount that grows with the surface. The **1/4** is the hard part.
- **Where the 1/4 comes from.** Einstein's law gives how mass and area change together, and the horizon's glow gives a temperature. Heat divided by temperature then gives area/4 [exact, textbook]. Jacobson 1995 (gr-qc/9504004) runs it backwards: area-entropy on every local horizon gives Einstein's law, with G set by the entropy per area [memory].
- **So for voxels:** if their software shows Einstein's gravity and the same temperature for every wave (lines 3 and 9 of the spec), area/4 follows as bookkeeping. It doesn't say that the states are links through walls.
- **Analog black holes** (sound in flowing fluids) glow but have no Einstein law. Visser, [gr-qc/9712016](https://www.arxiv.org/abs/gr-qc/9712016) [opened, abstract]: "Hawking radiation is a purely kinematic effect that is generic to Lorentzian geometries", while entropy is proportional to area "if and only if the dynamical equations are the Einstein equations". Their entanglement also follows area, with a strength set by the fluid's own graininess and not by any G [memory].
- **Theories with a preferred frame.** If two kinds of waves have different top speeds, a black hole has several horizons with several temperatures. Eling, Foster, Jacobson and Wall, [hep-th/0702124](https://arxiv.org/pdf/hep-th/0702124) [opened]: the link of entropy with area "becomes ambiguous since there are multiple horizons", and the second law for black holes fails. Dubovsky and Sibiryakov, [hep-th/0603158](https://arxiv.org/pdf/hep-th/0603158) [title, and cited in the former], build a perpetual-motion machine from it. Later work finds laws of this type for the innermost, "universal" horizon in some cases only ([1210.4940](https://arxiv.org/pdf/1210.4940) and [2310.01472](https://arxiv.org/pdf/2310.01472), titles only). I couldn't open the 2026 paper [2603.28851](https://arxiv.org/abs/2603.28851).
- **So for the voxels** the frame must be hidden at a horizon as well as line 3 asks elsewhere. The spec excuses waves as short as a part, and those are the waves that carry nearly the whole count. That is a gap: the count depends mostly on physics that the software's rules don't cover.

## 6. A foam in place of cubes

[Held back: a sum on a foam, kept for Grant. See CHECK.md, "One thing you had kept for Grant".]

## What I did not do, and how sure I am

- **Did not do:** the stiffness of the walls' law under bending; gravity's own waves; charges sitting in the cells; a full periodic (compact) simulation at g² = 0.0917; a cell pattern that flows; a real black hole in place of a flat sheet.
- **Reading:** the page-reading budget is shared and ran out several times. 10 pages were opened, 4 of them only as abstracts. Jacobson 1994 and 1995, Kabat, Casini-Huerta-Rosabal, and Solodukhin's review (1104.3712) are from memory.
- **How sure:** cubes, (a) and (b): 97 percent for the setting as given. List against links: 95. Tie comes back: 97 for the exact cases, 90 for voxels. All known fields: rough.

**Files** in `/home/user/audit56/run/L5/`: `cubes.py`, `foam.py`, `geo.py`, `mincut.py`, `others.py`, `sum.py` (table of foam runs), and the `.txt` outputs. `geo.py` and `mincut.py` print to the screen only; `lloyd7.txt` still holds the dropped sample. (The foam programs and outputs are held back here.)
