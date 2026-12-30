# Sheet E: who has tried it, in print?

Literature search, 28 December 2026.

## Answers in brief

1. **Nets of tetrahedra thrown with dice, 3D.** Two states: a crumpled one (everything close to everything) and a branched-polymer one (a tree). The jump between them is first order. Growth of distances, one study at 10,000 tetrahedra: about 5 (crumpled), about 4 (at the jump), about 2 (tree). No smooth three-dimensional state in the plain ("Euclidean") nets I read about. The one setting with a 3D-like state is *causal* triangulations, where a time slicing is put in by hand; there the random walk sees about 3 at large scale.
2. **Terms on points or edges.** Yes, since 1992. In 3D I found only *logarithmic* point terms (powers of the vertex order). They weaken the jump and seem to end it, but I found no established flat state. A squared deviation from the flat value was used in 4D, on *triangles* (wanted value 4.767). I found **no** 3D study with a squared wish for a number of neighbors at each point.
3. **2D, "wants six".** Done well, several times. In equilibrium no flattening transition at any finite stiffness: rough again at large scale. Cooled, it freezes as a glass with about 13 % defects. It doesn't fall apart (the moves forbid that).
4. **General graphs.** Two-dimensional surfaces come out (Conrady; Chen and Plotkin; Trugenberger), with the number of neighbors and more put in. I found nobody with a demonstrated flat 3D space. Two claims of "3" are of another kind (see section 4).
5. **2024 to 2026.** A 2025 paper on 3D nets still says that no critical behavior has been seen in plain ones; it finds a third state by adding trees. Several other recent papers I saw by title only.

**Nearest relative:** the 1997 pair of papers on 3D nets with a vertex-order term (hep-lat/9712011 and hep-lat/9710017). Same nets, a term at each point, but a logarithm with no wanted number.

"I found no..." means: not in the 47 searches and 16 opened pages listed at the end. It doesn't mean nobody has.

## How far to trust the quotes

arxiv.org was closed to the shell, so I couldn't download any PDF and read it whole. I used the page reader, which runs over the paper's text and hands back excerpts and paraphrase. So:

- **[opened]** = the reader went through the arXiv text and I saw its excerpts, not the full text. Words in quotation marks are as it returned them; I couldn't compare them with the page.
- **[abstract]** = only the abstract page, paraphrased.
- **[memory]** = title seen in the search list, content from my memory. Check before citing.
- **[title]** = title seen only, no claim about content.

## 1. Nets of tetrahedra thrown with dice, three dimensions

| Paper | What it says | Basis |
|---|---|---|
| [hep-lat/9512016](https://arxiv.org/pdf/hep-lat/9512016), Hagura, Tsuda, Yukawa | 10,000 tetrahedra. Crumpled (coupling 0): "V(D) ~ D^5 , or the Hausdorff dimension d_H ≃ 5"; at the jump (4.0): "d_H ≃ 4"; tree state (5.0): "d_H ≃ 2". They couldn't fix the order of the jump. No error bars were returned. | opened |
| [hep-lat/9712011](https://arxiv.org/pdf/hep-lat/9712011) | Without extra term: strongly first order, two metastable states. Points per tetrahedron go to 0 (crumpled) and to 1/3 (tree). | opened, paraphrase |
| [hep-lat/9910003](https://arxiv.org/pdf/hep-lat/9910003) | Random walk: "d_s = 4/3" in the tree state, rising "to d_s ≈ 2" deep in a third, "crinkled" state (with a changed measure). | opened |
| [2507.01604](https://arxiv.org/pdf/2507.01604) (2025) | "standard DT features a first-order phase transition between two non-physical phases"; "critical phenomena for the random 3-sphere triangulations have not yet been observed." | opened |
| [2208.12718](https://arxiv.org/pdf/2208.12718), causal triangulations | "a degenerate phase for k0 ≥ k0c and a de Sitter phase for k0 ≤ k0c"; the random walk is "compatible with the classical value of 3 on large scales" and 2 on short ones. Transition "appears to be a first- and not a second-order". Put in: sphere times a periodic time, every tetrahedron in a numbered time layer. | opened (first 100,000 of 120,000 characters) |

The crumpled value 5 is a fit at one size. "Crumpled" normally means the number keeps growing with size (memory).

**What this means for 14 neighbors** (own arithmetic, exact for closed 3D nets, `check.py`): neighbors = 2 x (tetrahedra per point) + 2. The tree limit of 1/3 point per tetrahedron is **8** neighbors; the crumpled limit is infinitely many; Kelvin's foam, at 1/6, has **14**. So 14 lies between the two states, in the range that a first-order jump may skip. That is my inference, not a statement in the papers.

**Smooth 3D state?** In plain nets: none found. With time layers put in: yes, by the random walk. One preliminary hint in plain nets with a point term: hep-lat/9710017, next section.

## 2. Terms on points or edges, three and four dimensions

### Three dimensions
- **[hep-lat/9712011](https://arxiv.org/pdf/hep-lat/9712011)** [opened, paraphrase]. Term: mu x sum over points of ln(o/4), with o = tetrahedra at the point. Up to 16,000 tetrahedra. For mu below about -1: always crumpled. The first-order line runs on to positive mu, is weak at mu = 2, and is not seen at mu = 4. Simplest reading for the authors: the line ends in a critical point; a split into two lines isn't excluded.
- **[hep-lat/9710017](https://arxiv.org/pdf/hep-lat/9710017)** [opened]. Same logarithmic term. "The phase transition turns into second order at the endpoint, beyond which it becomes a crossover." End point at mu* = 0.65 (10,000 tetrahedra) and 0.80 (20,000), so it still moves with size. "the fractal dimension at the fixed point is approximately three", but "The fractal dimension we extracted, however, is still preliminary". "A possible interpretation of the continuum theory is therefore the R^2 gravity."
- The two papers put the end at different mu (between 2 and 4; 0.65 to 0.80). I don't know if that is a matter of conventions or a real disagreement.
- **[hep-lat/9910003](https://arxiv.org/pdf/hep-lat/9910003)** [opened]. Weight = product over points of (order)^beta. A continuous transition from tree to "crinkled" state near beta = -1; the crinkled state is "probably ... some kind of non-generic branched polymers phase", with no sensible continuum limit expected.
- **[hep-lat/9802021](https://arxiv.org/pdf/hep-lat/9802021)**, multicanonical follow-up with "a new phase structure" [title]. **This should be read next**: it may confirm or withdraw the end point.

I didn't check the sign conventions of mu and beta against each other.

### Four dimensions
- **[hep-th/9208032](https://arxiv.org/pdf/hep-th/9208032)**, Ambjorn, Jurkiewicz, Kristjansen 1992 [opened, mostly paraphrase]. Term: h x sum over *triangles* of o x [(c4 - o)/o]^2, c4 = 4.767 = the value that would fill flat space. **This is a genuine wish for a number**, placed on the hinges (the counterpart in 3D is the edge, wanted value 5.104). 4,000 to 32,000 four-simplices. Found: for moderate h the same transition, only shifted; the average curvature falls with h but "remains positive even for h → ∞"; above h = 12 the distributions change in kind, not followed up. The authors "have found no way to repair this". No flat state reported.
- **[hep-lat/9210001](https://arxiv.org/abs/hep-lat/9210001)**, Bruegmann, power of the vertex order as measure; **[1307.2270](https://arxiv.org/pdf/1307.2270)** and **[1401.3299](https://arxiv.org/pdf/1401.3299)**, power of the triangle order [memory]. As I remember the last two: the enlarged diagram gives a "crinkled" region but no four-dimensional smooth state on large volumes. A line of work from Laiho and others ([1604.02745](https://arxiv.org/pdf/1604.02745), [2103.06973](https://arxiv.org/pdf/2103.06973)) argues that a tuned path along the first-order line does get there [memory].

### Is there a wish for a number of neighbors among them?
- Logarithm or power of the order: no wanted number. At a fixed average it only favors equal or unequal shares (own reasoning: the logarithm is concave).
- Square on hinges: yes, wanted value = flat value; 4D, on triangles, not at points.
- Square of (neighbors - wanted number) at points, in 3D: **not found.**

## 3. Two dimensions: "each wants six"

| Paper | Set-up | Found | Basis |
|---|---|---|---|
| [hep-th/9601069](https://arxiv.org/pdf/hep-th/9601069), Kazakov, Staudacher, Wynter 1996 | exact solution, curvature-squared cost (squares, flat = 4 at a point) | "No "flattening" phase transition is found"; "the infrared behaviour of the system is that of pure gravity for any finite R^2 coupling" | opened |
| [cond-mat/0311073](https://arxiv.org/pdf/cond-mat/0311073), Kownacki 2004 | sum (q-6)^2, torus, neighbor swaps, up to 12,500 points at zero temperature, 65,025 at finite | "the system is trapped in metastable states and never goes to its ground state"; frozen energy per point 0.1342(4), so about 13 % defects: "a sea of 6-vertices with isolated clusters of defects". No phase transition seen. Hot: d_H = 4 | opened |
| [cond-mat/0008039](https://arxiv.org/pdf/cond-mat/0008039), Davison, Sherrington 2000 | same energy, 9,900 cells, periodic | "it shows no tendency to crystallize"; out of equilibrium below T about 0.2; two-step relaxation; relaxation times follow an offset Arrhenius law | opened |
| [cond-mat/9807201](https://arxiv.org/pdf/cond-mat/9807201), Aste, Sherrington | the same froth model, earlier | glass-like transition | memory |
| [hep-lat/9608076](https://arxiv.org/pdf/hep-lat/9608076) and [hep-th/9605167](https://arxiv.org/pdf/hep-th/9605167), "minimal" triangulations | only 5, 6 or 7 neighbors allowed | large-scale behavior unchanged from free triangulations | memory |
| [0704.0976](https://arxiv.org/abs/0704.0976) and [1104.3048](https://arxiv.org/pdf/1104.3048), "A topological glass" | sphere; half the points want 5, half want 7 | slow, glass-like decay by moving defects | memory |

**In plain words.** Flat? Only in the limit of infinite stiffness; at finite stiffness flat patches up to some size, rough beyond. Freeze? Yes, on fast or deep cooling. Glass? Yes. Fall apart? Not possible with these moves, and not reported.

**Caution for 3D.** In 2D on a torus the average is six whatever happens, so the wish acts on the *spread* only. In 3D the average isn't fixed: a wish for 14 also picks the average. So the 2D results don't carry over by themselves.

## 4. Graphs in general

| Who | Put in | Comes out | Basis |
|---|---|---|---|
| Conrady, [1009.3195](https://arxiv.org/abs/1009.3195v3) | fixed number of edges, simple local energy | at low temperature triangulated **2D** surfaces; whether it's a true transition is discussed | abstract |
| Chen, Plotkin, [1210.3372](https://arxiv.org/pdf/1210.3372) | cost on (number of neighbors)^2 taken as infinite, so every point has 6 or 7; second term on the shape of the neighborhood; 100 to 2,000 points | "the low-energy states are almost triangulations of two-dimensional manifolds"; "The transition to an emergent manifold is first order"; many handles. The fit has the transition temperature going to 0 with size. Dimension about 3 at 2,000 points, but the best fit is logarithmic (small world) | opened |
| same paper, on 12 neighbors | nothing simulated, as far as the excerpts show | 12 "is compatible with the face-centered cubic lattice, which implies a three-dimensional emergent manifold": a **remark**, not a result | opened |
| Trugenberger (with Kelly, Biancalana), [2512.17676](https://arxiv.org/html/2512.17676v1), [2409.09385](https://arxiv.org/html/2409.09385v1) | Ollivier curvature as energy; exactly 2D neighbors; short loops may share at most one edge; D = 2 chosen | **2D** surfaces: Hausdorff dimension "between 2.1 and 2.2" up to 1,000 points. The "3" is argued on paper from random walks on a negatively curved surface; no simulated 3D space | opened |
| Kleftogiannis, Amanatidis, [2210.00963](https://arxiv.org/pdf/2210.00963) | no energy at all; uniform random graphs, edges per point 0.5 to 0.55, up to 200,000 points | a fit of about 3 to ball growth at large scale (about 2 at small). The 0.55 was picked because it matches 3 | opened |
| Biggs | - | five searches, nobody of that name found on this subject. **Not answered** | - |
| Quantum graphity, [0801.0861](https://arxiv.org/pdf/0801.0861); "Birth of geometry in exponential random graphs", [2102.11477](https://arxiv.org/pdf/2102.11477) | wanted number of neighbors plus loop terms | lattice-like pieces; no 3D space that I remember | memory |

On 2210.00963, my own judgment: about one neighbor per point is where a random graph only just hangs together. A fitted 3 there isn't a smooth space.

**Does a three-dimensional space come out for anybody?** Not that I found, in the sense of flat or smooth and shown at growing sizes.

## 5. Most recent, 2024 to 2026

- [2507.01604](https://arxiv.org/pdf/2507.01604), JHEP 08 (2025) 221: 3D nets carrying a pair of spanning trees, up to 6,000 tetrahedra in the scan quoted. New "triple-tree phase" besides crumpled and tree. The triple-tree/tree transition looks continuous (nu = 2.51 +- 0.12), "might well be". No dimensions given. No smooth state claimed. [opened]
- [2310.07372](https://arxiv.org/pdf/2310.07372) (2023): dice on triangulated 3-spheres with one point, to 250 tetrahedra; no term on neighbors. [opened]
- [2512.17676](https://arxiv.org/html/2512.17676v1): section 4. [opened]
- [2511.13423](https://arxiv.org/html/2511.13423v2) "Coherence-Curvature Model"; [2408.08963](https://arxiv.org/pdf/2408.08963) dark energy from 4D nets; [2509.26352](https://arxiv.org/html/2509.26352v1); [2510.02159](https://arxiv.org/pdf/2510.02159); [2604.05641](https://arxiv.org/abs/2604.05641) causal triangulations; [2611.16518](https://arxiv.org/pdf/2611.16518) counting triangulated 3-spheres. [title]

I found no paper of these years with a neighbor wish in 3D nets.

## Nearest to: "each voxel wants 14 neighbors, in three dimensions, with neighbors that swap"

1. **hep-lat/9712011 and hep-lat/9710017 (1997).** Same: closed nets of tetrahedra, dice, a term at every point on the number of corners there (which fixes the number of neighbors). Not: logarithm instead of a square; no wanted number; number of points free, so points come and go. On the topology I have nothing from the excerpts.
2. **hep-th/9208032 (1992).** Same: squared deviation from a wanted number, the flat one. Not: four dimensions, on hinges, not on neighbors of a point; weight on number of points too.
3. **cond-mat/0008039, cond-mat/9807201, cond-mat/0311073 (froths wanting six).** Same: exactly this rule, squared, fixed number of cells, neighbor swaps only, periodic. Not: two dimensions, where the average is fixed at six.
4. **hep-lat/9910003 (1999).** Same nets, a point term. Not: power law, no wanted number.
5. **hep-th/9601069.** The exact statement for the 2D cousin: no flattening. Not 3D, not a simulation.
6. **Chen, Plotkin 2012.** Same: wanted number of neighbors. Not: graphs without tetrahedra; the number is imposed; 2D comes out. Contains the 12-neighbor remark.
7. **Trugenberger and others.** Same: curvature costs. Not: the number of neighbors is fixed exactly, 2D chosen.
8. **2507.01604 (2025).** Same nets, most recent. Not: no neighbor term.

## Not done, and slips

- No paper read whole; several quotes are fragments. Hausdorff and spectral values have no error bars unless given above.
- Not opened: hep-lat/9802021, Bruegmann, the 4D measure papers, Aste and Sherrington, the "minimal" and "topological glass" papers, everything marked [title]. INSPIRE and journals not searched on their own; citation lists not followed.
- Foams in three dimensions with a purely topological energy: five searches, nothing on target. The search tool returns titles only, so a paper with an unlucky title would be missed.
- Page budget: 16 fetches against "about 15".
- **Slip against the rules:** my first command ran in the start folder /home/user/audit54/rerun/s, where a file `numbers.py` stood in for Python's own module of that name. It ran and printed about a dozen lines of somebody's numbers (among them 5.1043 and 13.397). I didn't open the file, and nothing here rests on that output; the flat values above are standard and recomputed in `check.py`. I haven't checked whether running it changed anything in that folder.
- No simulation of my own; `check.py` is arithmetic.

## Searches

47 web searches (43 standard, 4 extended), by subject: 3D triangulations and their states; vertex-order, edge-order and curvature-squared terms (3D, 4D); wanted coordination number in 3D nets; 2D froths, topological glasses, curvature-squared gravity; 3D foams with topological energy; random graphs with fixed neighbors or curvature cost; Biggs; causal triangulations; 2024 to 2026.
