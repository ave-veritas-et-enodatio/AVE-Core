# WORK, blind second reader, parts 1, 2, 5 and last paragraph

Opened so far: QUESTION.md only (once). Nothing else read. Folder made 14:15:55 UTC 2026-12-27.

## 0. GUESS, before any sum on paper or machine (Sun Dec 27 14:17:19 UTC 2026)

From the question's words and the formulas in my task only (thought through in the head for a few minutes, nothing computed, setting sheet not yet read).

Part 1.
- Long waves, one unit S, alike in all directions: pair term is a polynomial in (S.k) times T with coefficients that depend on k^2. To first order in k: c0 T + c1 (S.k) T, nothing else (only one vector operator inside one S).
- Exclude: E^2 = xi^2 + |c0 + c1 m k|^2. Share: E^2 = xi^2 - |c0 + c1 m k|^2.
- Light AND one speed AND holds: two sorts only. (A) share + plain pull, price next to the pull, ANY S. (B) exclude + pull along the seam, price next to what steps give back, S = 1/2 only (speeds go as |m|/S; S=1 has a state that stands still, 3/2 has 1 : 1/3).
- Exclude + plain never light (E >= |c0|). Share + along never light (gives way at a middling wave).
- Needs that c0 is forbidden for (B): mirror (with the pair odd) or mirror x C. C alone forbids nothing. T alone does not either: T allows c0 a quarter cycle apart on the seam.
- (S.n)^2: nothing new for S = 0, 1/2; for S>=1 splits speeds in (A), so there "one speed" is put in by hand (blind step), not a result.
- More states than one unit needs: one speed needs three anticommuting matrices, i.e. a hidden half unit: 1/2 x anything. Units 0 and 1 together, excluding, can be light with one speed. So "only S = 1/2" fails for ends of several units. Wall signs (staggered) make S = 0 excluding ends light on a cubic net.
Part 2.
- No trace ties the sign: share <-> whole S, exclude <-> half-odd S. Left: S=0 share plain, S=1 share plain (if blind), S=1/2 exclude along; S=3/2 nothing at one speed.
- Electron: one input less only if "no trace" is counted as already paid for elsewhere; otherwise a swap of inputs. "exclude" alone then gives half-odd, "one speed" picks 1/2.
Part 5.
- Exclude: in step on the seam: E^2 = xi^2 + c0^2 + c1^2 k^2, nothing light. Quarter cycle apart: E^2 = xi^2 + (c0 +- c1 k)^2: one handedness can get light at a finite wave k = c0/c1 (a whole shell), other hand stays heavy.
- Share: in step: light at longest wave, speed^2 lowered by c1^2 m^2 (one speed still for S=1/2, not for S>=1). Quarter apart: gives way at finite wave.
Last paragraph.
- "Light" and "one speed" have own reasons (electron is light; both spin states same speed) but "one speed" for (A) is a free gift of blind steps; W is not light (its weight is 157000 electrons) and not a free level, spin 1 with mass from elsewhere: fair only as "a share end of unit 1". The core is in print: spin-statistics theorem (Pauli 1940), its lattice/no-Lorentz loopholes, spin-1 fermions in crystals, staggered fermions.

## 1. Setting sheet read (14:18 to 14:20 UTC): 9CU, 9CX, 9QB (and 9QC, start of 9QD, which stand in the same file)
Seen there and NOT my own finding (counts as seen beforehand): 9CU already says "light + turning tied to motion in first order + vacuum holds => ends that share are out", "with plain pairs ends that share are light on Kelvin's foam at 28 steps", and "in just four of 16 cases a pair comes out of nothing and the seam closes, and those are nature's". So parts of the answer of part 1 and 2 are in the setting. My guess above was written before I read it.

## 2. HAND WORK, part 1
Notation: D(k) = pair matrix with T split off, a+_k D(k) T b+_-k. xi(k) = price - steps. Rotation U: U T U^t = T, so U D(k) U^-1 = D(Rk).

(H1) Completeness, one unit S. At fixed k, D(k) commutes with S.k/|k|, whose 2S+1 values are all different. So D(k) = sum_{l=0}^{2S} c_l(k^2) (S.k)^l and nothing else: 2S+1 complex functions. To first order in k: c0 + c1 S.k (S=0: only c0). PROVED for: one irreducible unit, charge kept (a+b+ only), waves (net alike everywhere or averaged), short reach, turning acts on states and space together. Steps: same list with real numbers t_l.
(H2) Splits by m along k. Exclude E_m = sqrt(xi^2+|D_m|^2), share E_m = sqrt(xi^2-|D_m|^2), D_m = c0 + c1 m k + ... If prices/steps of a and b differ: +-(xi_a-xi_b)/2 is added, cost of a PAIR unchanged. So electron = positron is not needed.
(H3) Electron for positron. T^t=(-1)^{2S}T and T S^t T^-1 = -S give for every l: [(S.n)^l T]^t = (-1)^{2S} (-S.n)^l T, i.e. M^t(n) = (-1)^{2S} M(-n). So a->b, b->z a with z = (-1)^{2S} x (+1 share, -1 exclude) is ALWAYS a symmetry of the pulls. It forbids nothing. z = +1 for (share, whole) and (exclude, half), z = -1 for the other two.
   Corollary: ends that are their own opposites (a=b): a pair a+M a+ survives only if z = +1, for every form of pull. So for those, exclude <-> half, share <-> whole follows from turning alone, no light, no mirror, no trace.
(H4) Mirror: D(k) -> eta D(-k), eta = +-1 the pair's own sign: only even l or only odd l. Mirror x electron-for-positron: the same. 
   Time backward: S.k -> S.k, numbers conjugated: all c_l in one phase IN k SPACE. Between l=0 and l=1 a seam's e^{ikn} puts an i, so ON THE SEAM: a quarter cycle apart.
   Mirror x time: c1 real, c0 imaginary, ON THE SEAM: in step.
   So only mirror or mirror x C forbids plain beside along. T alone leaves c0 real, PT alone leaves c0 imaginary, C nothing, CT = T, CPT = PT.
(H5) Exclude, light at k=0: needs xi0 ~ 0 AND c0 ~ 0. Then E_m^2 = M^2 + c1^2 m^2 k^2: speeds c1|m|. One speed for all m <=> |m| all alike <=> S = 1/2. S=0 has no speed; whole S has a state m=0 with none; 3/2 has 3:1.
(H6) General content (several units, copies, two sorts of ends): one speed at first order <=> V_i V_j^+ + V_j V_i^+ = 2 delta_ij for the vector matrices V_i. Then V_iV_j^+ make a set of Pauli matrices sigma, and J - sigma/2 commutes with sigma: content = (half unit) x L. So {1/2}, {0,1}, {1/2,3/2}, {1,2} ..., copies of them. Never {0}, {1}, {3/2}, never an odd number of states. PROVED. So "only 1/2" holds for one unit per end; in general "a half unit is always inside".
(H7) Share, light and holding. K(k) = [[xi, D],[D+, xi]] has to be >= 0 for all k. If c0=0: E^2 = (M+tk^2)^2 - c1^2 m^2 k^2: holds only for M >= c1^2 S^2/(4t). And even with a strong step there is no window with E = ck: c^2 = 2Mt - c1^2m^2 <= 2Mt, so at k = M/c already t k^2 >= M/2. If c0 != 0: at M->0 one null vector per m; K>=0 forbids a term linear in k; what is left is E^2 = M^2 + k^2 (q0 + q2 m^2) by turning. S = 0, 1/2: one speed by itself. S >= 1: only if q2 = 0, which the blind step PUTS IN.
   Holds on any net if price >= sum of steps + sum of pulls at each corner (diagonal dominance; rooms: with the weights root(room)).
(H8) Plain pull + blind step has the symmetry U(2S+1) (a->Ua, b->T U* T^-1 b): it is 2S+1 copies of S=0. Its levels can not tell S = 1 from three sorts of S = 0. Also in a magnetic field: magnet nought, for any S.
(H9) (S.n)^2 in steps or pulls: nothing new for S=0, 1/2 ((S.n)^2 = 1/4). S>=1 share: q2 != 0, speeds split. S>=1 exclude: no change of first-order speeds; but if the pull has l=2 and c0 (mirror even), not light or (traceless part only, S>=1) light with E ~ k^2, no speed.
(H10) On a CUBIC net (not alike in all directions for the states) S=3/2 has two first-order forms, S_i and S_i^3. Guess: 7/3 S_i - 4/3 S_i^3 obeys the rule in H6 (Gamma_8 = E x half unit). To test.
(H11) For ends that exclude, b+ may be renamed a': then a pull is a step between two sorts with opposite price. So "pull" and "step" are one thing there; not for ends that share. Odd steps S.n (mirror broken) make a light one without any pull (Weyl).

## 3. PROGRAMS (all one thread, seconds each; nets.py helper; outputs *.out). Units: pull g = 1, step .75 unless said
c1 (14:22): number of forms per order in k: S=0: 1,0 ; 1/2, 1, 3/2, 2: 1,1 ; units 0+1: 2,3 ; 1/2+3/2: 2,4. Rule H3 to 9e-16. H10 HOLDS: 7/3 S - 4/3 S^3 anticommute to 2e-15 (guess right; the other root 13/6, -2/3 fails).
c2 (14:22): exclude+along speeds on cubic / diamond / Kelvin: S=1/2 all alike 2 / .5774 / .4714; S=1: one state stands still; S=3/2: 1 : 1/3. Three directions alike. exclude+plain: longest wave >= 4 pulls (Kelvin). SLIP in my guess: "never light" is only true for the longest wave. At price near nought waves of the grain (a whole surface in k) go to 0 on all three nets. share+plain: holds, one speed for S = 0..3/2.
c3 (14:23): 0+1 and 1/2+3/2 excluding: one speed for all states, cubic and Kelvin: H6 right. Wall signs on the cubic net: S=0, exclude, eight light states, one speed. S=3/2 with (S.n)^3: one speed on the cubic net. FAILURE: Kelvin with (S.n)^3 gave nonsense speeds (5658), because the sum of (S.n)^3 over a corner's four seams is not nought there, the longest wave is no longer free (level .0958 at k=0 for weight .3, c4). So that way round works on the cubic net, not on Kelvin's foam as tried. FAILURE: (S.n)^2 on Kelvin was run at the wrong edge price (vacuum had given way); redone in c4.
c4 (14:24): (S.n)^2 in step or pull splits the speeds of S=1 share (cubic 4.40 / 4.67 / 4.67; Kelvin 1.065 / 1.086 / 1.086), comes back to one if x = -y (tuned). S=1/2 untouched. Share+along on Kelvin (not my part, by the way): least weight 1.013, .950, .767 pulls for S=1/2, 1, 3/2 at step .75; goes as (2/3)/step for strong steps (hand 2/3).
c5: both pulls on one seam, Kelvin. Exclude: in step lowest level 4c0 at k=0 (.2, 1.2) for S=1/2; quarter apart: 0.00000 at |k|=.423 (hand .424), other hand .3985 (hand 8c0=.4). Share: in step holds and light at longest wave, S=1/2 one speed (.951), S=1 two or more (.956,.964,1.068), 2x pull along: S=1/2 gives way first at a finite wave by .012; quarter apart: gives way before light, by .034 at c1=.3, .37 at c1=1.
   SLIP: Nelder-Mead printed "9.0" for S=1, 3/2 in step because the price ran out of my window +-1; the search is not good there. By hand level^2 = xi^2+c0^2+c1^2m^2k^2 near k=0. NOT redone yet.
c6: part 2: crossings with X^2=p, trade s: a corner can be handed over to a tetrahedron only for p=s (128 states without a trace, straight way = way round); for p=-s every round of three squares to -1, no state at all.
c7 (14:34): redo. Exclude, in step: at price near the steps the lowest level is 4c0 at k=0 for S=1/2; for S=1, 3/2 it sinks to .13 to .75 only at waves of the grain with the price one pull off (window edge), nothing goes to nought. Symmetries as in H4: mirror keeps plain alone or along alone, breaks both mixtures; time keeps "quarter"; mirror x time keeps "in step"; electron for positron keeps ALL. Own-opposite ends: share only whole S, exclude only half S, for plain and along alike.
  NOT DONE: the "magnet" line of c7 is hand only, the little field box there was set up and not used. In a field the blind plain end has no magnet: the field enters the steps and pulls, none of which sees m.

## 4. HAND, part 2
Let X_e be the crossing of seam e (X once more = dark again). Turned end for end a tied pair counts p = (-1)^{2S}; trade at a shared corner counts s. One corner: way in by e out by f against the reverse: s. Same after one inner seam is put in between: p^3 x (trades) = p. Fixed hand-over => p = s. Needs only one corner becoming two; no triangle. PROVED given: seam counts alike from both ends, nothing on the lit seam but the pair, trade sign the same at all corners.
Way round, by hand: an arrow on every seam (a crossing counts +i along it, -i against) turns the two wrong cases into the two right ones exactly. So "a seam counts the same from both ends" is a real input. (9CU says the same in its way.)
What is left: exclude: S=1/2 (one unit), and 1/2+3/2 together; share: S=0, S=1 (blind). Out: 1/2 and 3/2 share, 0 and 1 exclude, 0+1 exclude. S=3/2 exclude fits "no trace", is light and holds, but has speeds 3:1.
For the exclude box of one unit "no trace" does nothing: S=1/2 alone was there already. It cleans the share box and strikes 0+1.
Input count: before: half unit + excludes. Light, one speed, holds leave ONE choice of two boxes, with three names: excludes / pull along the seam / half unit (the last only with "no trace", since share S=1/2 is light too). So one less, not two, and the choice itself is not explained.

## 5. HAND, part 5
In step on the seam: exclude E^2 = xi^2+(4c0)^2+(c1 v m k)^2, not light. Share: E^2 = M^2+(c^2-c1^2v^2m^2)k^2, light at longest wave, one speed for S=1/2 only.
Quarter apart: exclude E^2 = xi^2+(4c0 +- c1 v m k)^2: one handedness light on a shell of waves k=4c0/(c1 v m), if the price fits there; other hand 8c0. Share: least M = 4c0 c1 v S/c (hand edge .0343 for c1=.3, program .0342).
W/pair and electron/pair: see next line of output (7.3e-12 and 4.6e-17; W's weight from memory, 80.4 GeV).

## 6. PRINT (read through a page reader that gives short excerpts; quotes as it gave them)
- Pauli 1940, ADS abstract https://ui.adsabs.harvard.edu/abs/1940PhRv...58..716P/abstract : half units exclude because energy must be positive; whole units share because measurements far apart must not disturb each other. (summary, not a quote). So in the old theorem the two halves fail for DIFFERENT reasons; "vacuum holds" alone forbids only half+share, never whole+exclude.
- Bradlyn et al. https://ar5iv.arxiv.org/html/1603.03093 : "our three-fold fermion is a fermionic spin-1 generalization of an ordinary Weyl fermion"
- https://ar5iv.labs.arxiv.org/html/1512.07460 : "The steeper dispersion is |P| while the flat dispersion is |P|/3." (S=3/2)
- Hsieh, Liu, Fu https://ar5iv.labs.arxiv.org/html/1407.4809 : S=3/2 with two vector matrices on a cubic crystal; "In a special limit to be discussed later, Eq.(1) reduces to two identical copies of Dirac fermions." = my H10, in print.
- Dirac-Kaehler page https://en.wikipedia.org/wiki/Dirac%E2%80%93K%C3%A4hler_equation : "it is equivalent to four copies of the Dirac equation"; staggered = its net form.
- Gaiotto, Kapustin https://ar5iv.labs.arxiv.org/html/1505.05856 : needing a spin structure so that a cut does not show is "a lattice analog of the spin-statistics relation". Closest to part 2.
- Johnson-Freyd https://arxiv.org/pdf/1507.06297 : positivity under mirror gives spin-statistics in topological theories.
- Schwinger bosons (S=1/2 share, singlet pull) https://arxiv.org/pdf/1207.4058 : "N flavors of spin-1/2 bosons (spinons)"; bond operator is the plain pull. Dispersion formula NOT found on a page I read.
- wall 1407.0796 "Violation of the Spin Statistics Theorem and the Bose-Einstein Condensation of Particles with Half Integer Spin" (title/abstract only).

## 7. GUESS AGAINST RESULT (Sun Dec 27 14:35:02 UTC 2026)
Held: list of forms, levels, two sorts, hidden half unit, what each symmetry forbids, p = s, both parts of part 5.
Too strong in the guess: "exclude + plain never light" (only for the longest wave); "share + along never light" (weight goes as 1/step, a strong step makes it small, but never with E = ck). Not guessed: S=3/2 on a cubic net; own-opposite ends need no "no trace"; an arrow on each seam undoes part 2.
A second try to get the Gaiotto-Kapustin sentence in full was refused by the reader tool; the short quote stands from the first reading. Read-Chakraborty 1989 (scilit abstract, paraphrase): the spinons are neutral spin-1/2 bosons.
No answer of the asker was seen. ho_net.py was not needed and not opened.
