# Report, sheet F: a rule in time, and the other kinds of hardware

Worked 28 December 2026. Reading only: no computation of my own, no scripts.

## Answers in brief

1. **Blocks in layers of time.** With three directions and time, the count at large comes out as 4 (3.98 +/- 0.10 by size, 4.02 by random walk). With two directions and time it comes out as 3. A single instant is NOT an ordinary space: in the 3+1 case a walk on it sees about 1.5 directions; in the 2+1 case the instant has a local count of 2.9 to 3.1 instead of 2.
2. **What goes in:** four-dimensional blocks, layers, a fixed overall shape, Einstein's count, one coupling tuned to hold the size, and two more that must lie in the right region (a region, not a point).
3. **The common clock is not needed in 2+1.** There a purely local rule (each wall has a proper past and future) does the job, giving 2.85 to 3.00. For three directions of space I found no such run; the authors only conjecture it.
4. **Without any rule in time:** four directions have been claimed, with an extra weight that is tuned to the edge of a sudden jump. Two groups differ on blocks, weight and walk count. Not settled.
5. **Causal sets:** three directions have not been shown to come out. Most sets are three layers thick and look like no space. An action built from Einstein's suppresses those. The number of directions goes into that action, but weakly.
6. **Marks:** (a) put in; (b) by hand; (c) put in; (d) open; (e) open; (f) put in; (g) by hand; (h) put in. **None gets "comes out".** The nearest to it is (g), a matrix model from April 2026. No kind has shown "flat to a few parts in a thousand" as a result.

## How far to trust the quotes

I opened papers with a fetch tool. It gives me a reading model's answer with short quotes (at most 125 characters), not the raw page. So "opened" below means: seen through that tool. Two long papers came truncated. "Memory" means not opened today.

---

## Part 1

### 1. What comes out

| | 3 directions + time | 2 directions + time |
|---|---|---|
| Count by size (Hausdorff) | "dH = 3.98 +/- 0.10" [A] | with layers: volume profile matches a 3-dim. de Sitter universe [C]; without layers: 2.85 to 3.00 [D] |
| Count by random walk, large scale | fit "DS(s) = 4.02 - 119/(54 + s)" [B] | "compatible with the classical value of 3 on large scales" (cited in [C]) |
| Count by random walk, small scale | 1.97 +/- 0.27 in the repeat at about twice the volume [B]; the older 1.80 +/- 0.25 is from memory | not looked up |
| Settings | kappa0 = 2.2, Delta = 0.6 [A, B] | k0 = 0 to 5 in the good phase [C] |
| Largest size seen | 362,000 four-dimensional blocks [A] | 64,000 for the phase diagram, instants of 4,000 to 20,000 triangles [C]; 40,000 to 160,000 without layers [D] |

The scatter on the 4.02 was not in the text I got; I recall +/- 0.1.

**The shape that comes out is a de Sitter universe** (a four-dimensional ball surface in imaginary time), so it is curved on the scale of its own size, not flat. From memory: its radius is only some ten Planck lengths.

**Single instants, 3 directions + time.**
- Random walk: "Here we observe a spectral dimension D_S ~ 1.5 for the spatial slices" [E]. Instants there have about 2,000 tetrahedra.
- By the spectrum of vibrations: about 3 at very small scale, falling to about 1.5 at larger scale, then growing again at the largest [E]. The authors read this as thin substructures a few tetrahedra across.
- Count by size of an instant: about 3, from memory only. I looked for it in [A] and [B] and did not get to it.

**Single instants, 2 directions + time** [C].
- Good (de Sitter) phase: local count 2.91(5) at k0 = 0 and 3.10(4) at k0 = 5. No overall count could be assigned: "unable to associate a global Hausdorff dimension" there.
- Other phase (k0 = 8): 3.31(4) local, 3.30(2) overall. This behaves like the known two-dimensional random surface without time.

So the good count belongs to the whole history, not to an instant.

### 2. What is put in

- **Block shape:** two kinds of four-dimensional blocks, (4,1) and (3,2) [B]. "Four" is thus in each block. That it survives at large is the result, because other phases of the same blocks lose it.
- **Layers:** a common step of time in the standard version [B].
- **Overall shape:** a three-sphere or a three-torus at each instant, times a circle in time [B]. No change of shape allowed.
- **Einstein's count:** the action, with three bare numbers K0, Delta, K4 [A].
- **Tuning:** K4 is set to its critical value (this holds the size). "the two remaining bare coupling constants K0 and Delta can be freely adjusted" [A]. They must lie inside the good phase. Outside it: phase A falls into uncorrelated pieces, phase B puts "nearly all simplices" on one instant [A].
- **Not put in:** a background shape. "We did not put by hand any background." [A]

### 3. Is the common clock needed?

**In 2+1: no.** [D] drops the layers and keeps a local rule: at each spacelike line the light cones must be right ("link causality"). Extra block types are then allowed.
- Six good measurements "yield macroscopic dimensions between d = 2.85 and d = 3.00". The volume profile fits de Sitter except at the two ends.
- Their conclusion: the time slicing "is not an essential part of its kinematical set-up". The review [B] repeats this.
- Caveats: the overall shape is still fixed, with a first and a last point; it is not proven that the moves reach every net; the time label is defined afterwards, by distances to the two poles.

**In 1+1:** a paper on the same local rule exists (arXiv:1507.04566); I saw its title only. From memory, its count by size is above 2 and differs from the layered version.

**In 3+1: not done, as far as I found.** The authors say only that "it is plausible to conjecture" the same there [D]. My searches turned up no 3+1 run. I did not search citation lists.

### 4. No rule in time at all

**The plain version fails**, in three and in four dimensions: a crumpled phase and a tree-like phase, with a sudden jump between. For three: "standard DT features a first-order phase transition between two non-physical phases" [F].

**With an extra weight, four has been claimed.** [G]:
- Blocks: "degenerate" ones, where two blocks may share more than a proper net allows. The authors say this cuts size effects by about 10.
- Weight: each triangle's number of blocks to the power beta.
- Tuned: kappa2 and beta, right next to the line of sudden jumps, plus kappa4 for the size. The hope is "a possible critical endpoint".
- Size: up to 64,000 blocks. Count by size close to 4; by walk close to 4 at long distance. The shape approaches de Sitter as the steps get finer.

**A second group, proper nets and a weight on points instead** [H]: count by size "approaches D_H = 4 for large kappa", but walk count 3/2 at short distance; up to 32,000 blocks. Near beta = 0.25 the sudden jump "precludes a continuum limit". They state a tension with [G] on the walk count that needs larger sizes.

**Settled? No.** Different blocks, different weights, small sizes, transitions seen as sudden where checked. An earlier study with a weight like that of [G] (arXiv:1401.3299, title seen, not opened) found, as I remember it, no new good phase.

**For three dimensions without time** I found no version with three large directions. The newest I found [F] (2025) adds trees to the net and finds a third phase that "resembles that of a planar graph". It claims no three-dimensional phase and gives no count.

### 5. Causal sets

- **Do three directions come out? Not shown.** "Almost all causal sets look nothing at all like manifolds." [J]
- **What most look like:** three layers (Kleitman-Rothschild orders). For a large random set one is "overwhelmingly likely" to find that [I].
- **What has been added:** a sum over sets weighted by the Benincasa-Dowker action, a discrete form of Einstein's. It makes these "superexponentially suppressed" [I]; the later paper extends this to "almost all" non-manifoldlike sets [J], if the step size is above about 1.136 Planck lengths (for four dimensions).
- **What is still missing:** "there may well be other non-manifoldlike sets that survive as well" [J]. Space-like sets are "not eliminated", which is not the same as winning. The action is not derived from first principles.
- **Does the number go in?** Two ways. (i) Scattering points into a given spacetime: fully in. (ii) In the action: four is assumed in the version used in [I], but the suppression depends "only very mildly" on d [J]. So the action does not pick four either.

---

## Part 2. Marks

| Kind | Mark | Reason | Source | How sure | Next best |
|---|---|---|---|---|---|
| (a) smooth space without parts | **put in** | Three is chosen before the first equation. Flatness is a starting condition or is made by inflation; neither fixes the three. | memory | 95% | by hand |
| (b) lasting voxels that swap, four at each corner | **by hand** | Four at a corner = tetrahedron, so three is in each part. At large it is lost in the dice-thrown net and kept only with a rule in time, in a region of settings. | [A, B, D, F] | 60% | open |
| (c) neat rows | **put in** | The table of who touches whom is fixed as three-directional and never moves. | memory | 90% | by hand |
| (d) flashes | **open** | Bad sets are suppressed, but nobody has shown that three (plus time) wins. | [I, J] | 65% | put in |
| (e) only readings | **open** | Worked examples give 1 or 2, from states chosen to do so. No rule picks three. | [K, L] | 65% | by hand |
| (f) links first, holography | **put in** | The edge has its directions given; one more comes out, as scale. For three inside, two are given. The inside is anti-de Sitter, curved the wrong way. | [M]; rest memory | 75% | by hand |
| (g) strings, matrix models | **by hand** | Strings: nine or ten directions, the rest rolled up by choice. Matrix model: three do grow, but only in a changed model at one setting. | [N]; strings from memory | 55% | open |
| (h) flowing quantum liquid | **put in** | The vessel or room has the three. The same liquid in a thin film has two. | memory | 95% | by hand |

### Remarks on the harder ones

**(b).** What is worked in print is a relative, not the thing itself. In the layered models the blocks are pieces of history and do not last. I found no paper with lasting voxels, a fixed number of them, swapping in real time, with a count of directions at large. (This rests on three searches with titles only.) Taken strictly, that makes (b) "open". Taken for the net thrown with dice and no time rule, the mark is "fails".

**(d).** If "nothing between them" means also no before-and-after links, only a room can say where the flashes are, and the mark is "put in".

**(e).** [K] reads the number of directions off a table of relations. It gets 1 for a chain and 2 for a sheet, and says "We do not assume any particular Hamiltonian": the state is chosen. [L] sums over "2D-regular graphs", so the number of neighbors is set by hand; a third direction is argued for from how walks spread, at about 1,000 to 2,000 points and, in its own words, "still at a qualitative level".

**(g), the nearest to "comes out".** [N], April 2026, matrices up to N = 128:
- Three of the nine directions grow; the five-fold symmetry is "spontaneously broken to SO(3) at later times". Nobody wrote "three" into the matrices.
- But four of the nine directions are held down by an added mass (setting 12), and a second added mass (6) is needed. At 10, or without it, no three.
- A random start at 6 gave results like those at 10, so the state depends on the start.
- That second mass itself splits off a group of three directions. The paper, as read to me, doesn't say whether these are the three that grow. Someone should check this in the full text.
- Without added terms and without fermions: "we find no SSB of the rotational SO(9) symmetry". Flatness is not discussed. Taking the added terms away is left for later.
- If those terms can be removed with the three staying, (g) becomes "comes out".

### Where the marks don't fit well

- **"By hand" against "put in" is not clear for (c).** Without a room behind it, a lattice has its three in the wiring, that is in each part's list of neighbors. What tells them apart: can the parts lose the three? In (b) they can and mostly do; in (c) they can't.
- **"By hand" joins two things.** "It's in each part" is true of (b) and false of (g). For (g) only the second half fits ("only with a setting or in one model"). A separate mark, "comes out in one tuned model", would be fairer.
- **(f) is mixed:** two put in, one out.
- **"Fails" is a matter of how widely one draws the kind.** Plain nets of blocks fail; with a time rule they don't. Plain causal sets fail by counting; with an action they are open.
- **(e) and (g) overlap.** A matrix model is "matrices of numbers, no parts in a space". Counted under (e), it would lift (e) to "by hand".
- **The demand is three demands:** the number three, over all sizes, and flat. Nearly all the work is on the first. The layered models reach some tens of steps across (from memory), nowhere near a horizon, and come out curved. If the whole demand were applied, no kind could get "comes out", and even "by hand" for (b) and (g) covers only the number.

---

## Sources opened (through the fetch tool)

- [A] CDT in four dimensions (thesis): https://arxiv.org/pdf/1111.6938 (truncated before its chapter on instants)
- [B] CDT review, 2019: https://arxiv.org/pdf/1905.08669 (two parts read)
- [C] Instants in 2+1, 2022: https://arxiv.org/pdf/2208.12718 (not the last sixth)
- [D] 2+1 without layers, 2013: https://arxiv.org/pdf/1307.5469
- [E] Spectrum of instants, 3+1, 2018: https://arxiv.org/pdf/1804.02294
- [F] Tree-decorated nets in 3D, 2025: https://arxiv.org/pdf/2507.01604
- [G] No time rule, degenerate blocks, 2021: https://arxiv.org/pdf/2103.06973
- [H] No time rule, proper nets, 2022: https://arxiv.org/pdf/2207.12642
- [I] Causal sets, suppression, 2022: https://arxiv.org/pdf/2209.00327
- [J] Causal sets, overview, 2024: https://arxiv.org/pdf/2405.14059
- [K] Space from Hilbert space, 2016: https://arxiv.org/pdf/1606.08444
- [L] Networks as constituents, December 2025: https://www.arxiv.org/pdf/2512.17676
- [M] Entanglement renormalization and holography, 2009: https://pdf.arxiv.org/pdf/0905.1317
- [N] Lorentzian matrix model with deformations, April 2026: https://arxiv.org/pdf/2604.19836 (abstract page and two questions to the text)

## What I did not do

- No computation, no simulation.
- 18 fetches in all for 14 papers, over the "about 15" of the sheet. 18 searches; they return titles only, so "I found none" is weak.
- No source opened for (a), (c), (h), for the strings half of (g), or for the measured flatness of space.
- Not opened though relevant: 1401.3299 (weight without time, 2014), 1507.04566 (local rule in 1+1), 2604.25564 (another 2026 matrix-model paper), 2510.02159 (recent paper that came up in the search on layered models), 1604.08786 (torus instead of sphere).
- The Hausdorff count of an instant in 3+1, the +/- on 4.02 and the size in Planck lengths are from memory.
