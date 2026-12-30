# Challenge of the check of 9PH, 2026-12-26, 06:45Z to 07:30Z

Own scripts: cs.py, ex.py, t1 to t16 (outputs in out/). Net and saved search routines: copies in rerun/ (te_common.py copied from run/reruns, it is not in src). Nothing stepped in time, no engine.

## ANSWER: partly upheld
Inside the class: proof redone by hand (Cauchy-Schwarz on U[x] and its image; Lieb's square-root trick) and counted: part with own states, alike, acting on numbers or on steps: 0 exceptions in 812 vacua (t5). Lemma "no level at nought": from h u + Y w = 0 and Y+ u = h w follows u+Y+u + w+Y+w = 0; real part positive, so u = w = 0. Right for a given tie. It says nothing about the full counting; there only this holds: a lone end is never lighter than half a foursome, 2E(1,0) >= E(1,1)+E(0,0) (0 of 200 violate it, t14). So a filling comes no later than a light end.
Outside: open. One sentence of the answer is wrong: "with knocks no answer reaches one". At price 4 with push 100(1-0.9cos): arrow 1.107, right sign 1.085 (216 waves: 1.107, 1.084).
Swap that keeps the whirl plus a shared part: 0 exceptions in 200 (t14).

## SH-1: upheld
Glossary: shared part = "anything that both wires touch and that has a state of its own: a common core, a voxel that gives way ...". Section 1: "A voxel that turns along with its ends does make fillings lopsided". So the title is false by the note's own words. Section 2 names two exceptions (push, voxel with a turn of its own) as if the list were complete.
Narrower in one point: the turning voxel IS a part odd under the film (it couples to S1 - image of S2), so that class was looked at in one example.
Wall gate, own code: 2.876 (film-even, plain) against 3.712; one-sided vacuum 0.351 / 0.176 (t6).

## SH-2: partly upheld
-a1 + 1/(4a1) = 34.25 at 1/137; ratio 4,695. Reading under which the note is right: a light that feels the line's end only (that is what its 45 to 90 J count, cq.md line 70 "their pull"). With partner ends the proof runs in neither reading: read for like ends (item 6), the electric part has the wrong sign (1 part in 4,700) and the two kinds of end see each other's partner charge.
A covered example would be mutual capacitance with the mutual inductance that goes with it, between two wires with a light of their own each: the cross term pulls opposite ends together at both the line's and the partner's end.

## SH-3: upheld
9PI bullet and pi.md line 27 have it wrong; pi.md line 93 ("never with the right sign, by a proof") and living line 5318 ("does tie them, but in quadrature") have it right. Charged part: level at rest 3.426, 0.356 at dial 0.9, 0.014 at 1.0.

## SH-4: partly upheld
Between the wires only: one-sided 7.006 against 0.324. The test note defines room as "a voxel that can hold only so many ends", which counts all ends. Then, with the ladder of a wire's own ends worked separately and exchange counted, I get 0.374 and 0.378 at 6.5 (not 0.005), still below one, so the note's line stands there. But these are larger than the tie's 0.324, and at 5, 4.6, 4.5, 4 they are 0.88, 1.12, 1.18, 1.59 against 0.76, 0.98, 1.04, 1.42. So also "enough below 4.3 and there it picks an arrow" is not settled (own reckoning, no second reader).

## SH-5: upheld
Code line read. Own count (t4): pull 2 on numbers and push 2 on cuts: film-even first in 40 of 40, by up to 22 parts in 100; pull and pull: 0 of 40. The very same run had 1,039 exceptions in 1,040 for a shared push.

## SH-6: upheld, and stronger
Bare 0.02973 / 0.02744; with knocks 0.2169 / 0.2104 at 6.5, 0.9254 / 0.8990 at 4; 216 waves the same. New: at price 4, push 100(1-0.9cos), worked to the end (t10): right sign -0.595 steps a voxel, free search from chance ends at 92 to 96 parts in 100 right sign with -0.582 and -0.589, still sinking. Pure room: right -1.75, arrow -2.35, so there the note is right. But the core gives way by itself: 1.25 (own full sum). About 400 shapes tried at 6.5 and 4: right sign never ahead of both the other ties and the no-tie answer (best 0.997, 0.994).
A right-sign tie from room takes the level at rest from 3.43 to 0.03 to 0.7 at 0.25 steps (t9), unlike the one of the turning voxel (3.33). So this way can not be closed by "even the right sign is not enough".

## SH-7: upheld. 10.171 with the part's own state, 20.342 only between the wires, first tie 12.045.

## SH-8: partly upheld
Saved routine run on kernels where a film-even tie is truly first (t8, t11). Kelvin: it finds it (miss 2.0), since the symmetric start runs dry and the routine restarts by chance. Foams without order: it misses it (21.291 reported, 21.165 is there, miss 2e-11). So the check could not fail in 72 of 84 cases, and could in 12.

## SH-9: partly upheld. Even tie: sqrt(E^2+F^2), pairs stay. But a tie that comes by itself on an uneven foam is always uneven, so only the word "whatever" is too wide.

## SH-10: upheld. Answer one at 4.26 (both signs) and at 4.56 (only levels above nought).

## SH-C1: partly upheld. Part on steps, alike: covered (0 of 412). Charged under both: escapes.
## SH-C2: upheld, with counter-examples now: a part with a fixed sense, alike in both wires: own image beaten in 39 and 48 of 400 (numbers), 226 and 233 of 400 (steps), by at most 4 parts in 100. With half-turn flux, which the film keeps, 1 of 400 each. The note names a turn of its own and unlike wires as not covered, but not in the headline.
## SH-C3: refuted. "Nothing shared" means just that no push acts between the wires; the note says "if the wires do not notice each other", and cq.md says each wire has its own light.

## NEXT: upheld, with additions: do not quote "8 to 10 steps" without a push inside each wire (NEW-1); the turning voxel belongs to the film-odd parts.
## WAYS
1 open, no example (every part tried orders by itself first). 2 open, the nearest race. 3 open as something built in, closed as something that comes by itself: other sign gains more (2.96 against 1.63 per dial^2 at 0.3; 4.22 against 2.92 at 1). 4 "strengthened by a push" is not general: weakened in 40 of 40 two-place vacua (t15). 5 proof fails for sure, but a fixed sense breaks the film symmetry, so up and down part, and they are measured alike to 2.4e-41 J: closed by measurement unless the sense averages out. 6 open; unlike wires closed by cp.md (3 parts in 10^16). Swap plus shared pull: covered.

## NEW-1: least pull (section 3, Q2075, Q2078, ledger rows 1 and 3)
The pull counts every pair of ends of the two wires in a voxel. Its direct effect on the price is left out. t3: at an effective price of 6.5 a voxel holds about 1.5 ends of each wire; the vacuum gives way from a pull of 1.72 steps (0.86 with the core's own state); from bare price 6.5 there is no standing vacuum at 0.75 steps or more. At 8.807 steps two ends of each wire in every voxel cost 26 and win 35.2. The proof is not touched, the numbers are.
## NEW-2: section 4 "the right sign is 14 to 15 parts in 100 weaker": the arrow is 14 to 15 stronger, the right sign 12 to 13 weaker.

Not checked: corner and fading pulls, Weaire and Phelan's foam, joules, sources on the web, the ring of ring2.py (read only).
