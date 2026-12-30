# Independent check of step "twins" (Q825 to Q833), result note results/twins.md, and what the page takes from it

Order kept: test note, own work, own_verdict.md (stamped), saved scripts, result note, page. Memory tools not used, nothing under src touched.

## Short answer
The numbers are right. All saved scripts that were rerun give the saved numbers, and my own code from scratch gives them too.
Seven lines (Q825 to Q829, Q831, Q832) stand. Most of them could not have failed.
**The headline that carries the next step does not stand as worded: "With a label that is spread over several voxels they never arise" / "The other way round works on a net" / page: "the unseen waves never arise".**
What was worked is one hand operator that is not a true projector, in a given, smooth push, on a net whose end state is not the state it began in. With a true projector the count comes out zero, by a theorem. With a rough turn of the label that goes round nothing, a quarter of all levels fall to within a quarter hop of the middle. The published experience with such models is that the extra waves come back once the quaternions move freely, and the note does not say so.

## 1. What I ran of my own (own/)
* net.py, fast.py: cubic net, half a turn through each square, 1 number a voxel x 2 label values. Free levels sqrt(sum sin^2 k), hop unit as in the note.
* Q830: flow.py, t1.py (N=6,8; radii; profiles; five ways to read the hand), t3.py and t8.py (true projector, steepness), t2.py and t6.py (rough turns), t5.py (N=10, 12), t7.py (centre on a voxel, on a contact, on a square).
* Q831: q831.py (sum over wave numbers), q831b.py (same from the plain net, equal to 5 digits).
* Q828: q828.py, q828run.py (own coat, own random fields; Lanczos gives upper bounds on the lowest level; one case checked by sparse inversion to 6 digits), q828sea.py.
* Q825, Q829: q829_825.py. Q826, Q827: counts.py. Q832: q832.py. last.py: small arithmetic.

## 2. Line by line
| line | verdict | numbers of my own | could it have failed? |
|---|---|---|---|
| Q825 | holds | far side: 1 right; 4 right + 3 left; 1 right one sheet in. Net +1 each time | no: a row of links for each wave number, net count is topological |
| Q826 | holds | 116.6 and 360.1 GeV | no, arithmetic. "360 at most" hangs on the cut: 657 at twice, 522 at three times, 431 at five times the weight. The 1,045 GeV limit is for pairs with a weight of their own (note says so in its sources) |
| Q827 | holds as sums | +2, -2, 0, 0; each strand 1/2, -1/2, 0, 0; all differences 0; every push's own sums 0 | no, counting |
| Q828 | holds by a wide margin | knows nothing / 0.2: at most 0.023 hop (N=6, 8; 3 draws; 8 grips); step 1.000; 0.90 on N=8: 0.668 | at grip 1/4 no (level cannot exceed the grip); in the middle yes |
| Q829 | holds | exact: E = -g(C2 of five - C2 of four): -88, -85, -80, one wave -78; full diagonalisation for 1, 2, 3 kinds | no, group theory |
| Q830 | numbers hold, reading does not | see 3 | the +2 yes; "label on the voxel: same number" no |
| Q831 | holds | 0.0287 hop, 2.18e10 GeV, 1 part in 7.3e16 | that it costs: hardly; the window is a factor 500 wide |
| Q832 | holds | 720 ways, colours alike 1, both alike 1 | the count yes. "Without the neutrino's right half no way" no: 15 is not a multiple of 4 |
| Q833 | quotes check; "no paper found" can not be checked | 1994, 2601.04304, 2603.15985, 2611.13886 exist and say what is quoted | literature |

## 3. Q830 in detail
**Hand operator.** G = i C1 C2 C3, on a plane wave +-|cos k1 cos k2 cos k3|. (1-G)/2 is a projector only at the eight corners. P^2-P reaches 0.249 of at most 0.25 (N=8). 82 of 100 waves have a hand under one half. Averaged over all waves the right-handed ones feel the push with 0.37 of the strength of the left-handed ones (P^2 weight 0.152 against 0.410). So "the quaternions act on left-handed waves only" is true only for long waves. The test note says "soft for short waves"; the result note does not say it.

**Is the label a symmetry?** With all quaternions at rest the three label charges PL tau PL commute with H, but do not close among themselves (PL^2 is not PL). With neighbours turned differently there is no turn, on the voxel or spread, that takes H back. So the label is not conserved there.

**Is the end the beginning?** The quaternions at the end can be undone voxel by voxel. The Hamiltonian can not. Lowest level N=8 0.538 -> 0.269; N=10 0.466 -> 0.311; N=12 0.406 -> 0.328; N=16 (saved) 0.3193 -> 0.3168. The sea ends 3.84, 4.51, 5.17 hops higher (N=8, 10, 12), growing with the size. In fairness: the light levels do come back to their places as the net grows (N=16 within 0.009 hop), as they should for a smooth push. The filled sea as a whole does not. In nature the end is the same vacuum. If the two ends were equivalent, the number of levels below the middle would have to be equal: "two more below the middle" IS the failure of the label to be a symmetry. The note's words "the round ends where it began" and "this is what nature does" pass over this; it does say that the medium is not indifferent and gives the hops.

**The theorem.** If both hands are read by true projectors, H_end = S diag(H_left, H_right) S^dagger with S square. By Sylvester's law the number of levels below the middle is then the same as at the start, for any round, as long as S can be inverted. Checked on N=8: sign of G as the hand: 512 and 512, lowest level 0.009, 34 levels within a quarter hop of the middle where there were none. Steepness scan G/sqrt(G^2+e^2): +2 for e >= 0.05, 0 for e <= 0.03. So the count is owed to the short waves that have no definite hand. (A true projector is not short-ranged, so it is no better medium; the point is that the count does not measure "no twin".) The W^2 price is also zero for a true projector.

**Other fair choices.** Equally soft hands (three other formulas, one path order in place of six): +2. Radius 2 to 6 voxels, two profiles, centre in a cell, on a voxel, a contact, a square, flattened: +2. Radius 1.5: 0. Other way round -2. Half amplitude 0. So for soft hands the count is robust.

**Rough turn that does not go round.** Label on the voxel: nothing changes, exactly. Spread label, N=8 (1,024 levels, none within a quarter hop at rest): turns of 0.5 rad lowest 0.39; 1 rad 0.20 and about 42 within a quarter hop; any turn at all 256 to 272 within a quarter hop and about 100 within a tenth; the count is then 0 or -2 (once +2 on N=6) by accident. The sea is up to 0.2 hop a voxel higher.

**What the published experience says.** hep-lat/0011027 (Golterman's review): the triangle comes out right "for smooth gauge fields"; the unphysical turns couple to the waves where the hand term breaks the symmetry; then "the doublers come back, and the gauge theory is vector-like!" That is this model. Q830 tests the part that always worked and not the part that failed. Dilemma for this road (argument, not proof): leave the price 0.0287 hop and the quaternions fall in step with a W of 2e10 GeV; tune it away and nothing keeps the turns smooth. The published third way (2601.04304) is a different thing: there the spread charge is an exact symmetry that short steps bring onto the voxel. It is done for the rest of the charge only.

**Right-handed clause.** Read as fixed it fails on N=8 to 12 (levels nearest the middle have hand 0.2 to 0.26 at the end). Saved N=16: 128 levels, 64 of each hand, right-handed waves off by at most 0.0084 hop. Rerun of the 16 case: see 5.

## 4. Q828: do still, random quaternions answer the question?
They answer the slow case only, as the note says. Two things more:
* Random quaternions are not what a slow supply would choose. Sea energy on a 4x4x4 coat at grip 1, per seam voxel above "in step": random 0.144 hop, agreement 0.5 0.092, longest turn 0.058, by turns plus and minus 0.228. A slow supply falls in step. To stay out of step it has to be shaken hard by its own quickness, and that is the fast case.
* The case that counts (as fast as the waves, grip about a hop) is closed only by the count of Q827, so Q827 carries the headline and Q828 adds little.
**'t Hooft's rule excludes:** all twins heavy AND label, rest of the charge and total count all kept. **It does not exclude:** the label itself in step (there all twins are heavy and every count is kept: that is the standard theory's Higgs field; the light thing is the label's soft wave, taken up by the W); the count in step (soft wave, named by the note); weightless composites. It is silent on whether a node does the job. The note's sentence "at any speed ... so something light is left: a twin, or a soft wave of the count" leaves out the first.

## 5. Reruns (copies in rerun/)
| script | ran | agrees with the saved output |
|---|---|---|
| tw_seal, tw_count, tw_price | yes, 6 + 2 + 23 s | to 1e-14 |
| tw_seam 6 (step, 0, 0.2, 0.8), 8 (step, 0, 0.2, 0.9) | yes | every digit; 0.4 and 0.6 not rerun |
| tw_spread 8, 10 (whole), 12 (first and last step) | yes | counts and sea to 1e-13. Which of two levels at plus and minus the same height is listed differs, nothing else |
| tw_big 1 (16 voxels, end of the round) | yes, 265 s | to 1e-13: 4098 below of 8192 |
| tw_voxel | cut at 535 s, in the last rotor cases | all lines printed agree. Its own iteration for eight kinds had not settled (miss 0.63 and 0.94), -87.9996 and -77.997; the exact -88 and -78 come from the symmetry, which I derived |
| tw_check | yes, 260 s | all four second ways as saved: coat of 4 voxels to 1e-12, 495 states, price on whole nets, pull 0.095, 0.058, 0.037 on right-handed waves |

The code computes what the lines say. The coat, the round and the hand are the same as I built from the test note.

## 6. Faults
F1 (high) title, In short 6, section 6, page "Nothing may be missing": see 3. True as stated: the free net is built without a labelled twin, and in a smooth given push the long waves of one hand flow. Not shown: that no twin arises once the push is free.
F2 (medium) The hand is not a projector and the +2 comes from that. Not said in the result note.
F3 (medium) Published objection to exactly this construction is missing in the row "Do not make them" of section 7 and in section 11, though the same authors are cited against the first way.
F4 (medium) "All three ask for the whole family ... the smallest set with an electron is the family". Not by the three conditions listed. An electron strand and ONE strand of share 1/2 (charges 1 and 0, a proton and a neutron) has shares adding to nought, an even count, all sums zero and a^2 b adding to nought. Three of the electron's kind and one with charges 2 and 1 does as well. Three quark strands come only with the further demand that no plain term joins two strands, which section 7 does not name. Page: "only adds up if the electron comes with a neutrino and with quarks in three colors" has the same slip: the sums ask for partners, nature's are these.
F5 (low) "At any speed": the exception of a label in step is not named (see 4).
F6 (low) "360 GeV at most" depends on the cut (522 at three times).
F7 (low) Q828 at a grip of 1/4 and Q832's last clause could not fail; section 2 counts Q828 whole among those that could.
F8 (low) By its own rule fixed beforehand the third road is not earned, since Q830 fails in a clause. The note says so and goes on. Stated openly, but the title is then built on the line that failed in part.

## 7. Page
* "Nothing may be missing. If no single voxel holds the tag, the unseen waves never arise ..." Not shown (F1). Fair wording: "One way out may be a tag that no single voxel holds. Then the unseen waves are not put in. Whether they stay away once the weak force moves freely nobody has shown, and simple models of the kind failed." "The right half is the partner that the left half needs" is fine for electric charge (standard).
* "On any grid, a tag that sits on single places brings extra waves": standard, for waves that do not act on each other. OK.
* "The left half cannot be alone. The weak force only adds up if ... quarks in three colors": first sentence right; "only" too strong (F4).
* "Three ways are published, and none is finished in three dimensions": agrees with what I looked up.
* "If ... the coat that takes it up", "The tag, and the coat" as put in by hand: right.

## 8. Direct, inferred, not checked
Direct: sections 2 and 3, numbers in 4. Only argued: that the extra waves come back when the quaternions move (published for sister models, not worked here); the dilemma price/rough. Not checked: the search behind Q833's "no paper"; section 10's lines on 9DH and depth; section 12; the papers of Butt et al., Korthals-Altes et al., CMS, Lu et al.; Eichten and Preskill row.
