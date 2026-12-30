# Audit of Q850-Q859, "what is the vacuum's coat made of" (section 9HF)

Order kept: test note, own work, own_verdict.md, saved scripts and rerun, result note, living document. Not blind to one thing: the task text, one grep of the living document and one file name showed "176 dB" and "2 parts in 10,000" early.
Files: own/ (my code), rerun/ (copies of the saved scripts, logs, rerun/cmp.py, saved outputs in rerun/saved).

## What I ran
- own/rge.py, t1.py: Standard Model running with 1, 2, 3 loops. Benchmark at the Planck scale against arXiv:1307.3536: lambda -.01437 (-.0143), yt .3824 (.3825), g .6153/.5054/.4873 (.6154/.5055/.4873).
- own/match.py, t2.py: strong quartic at the cutoff, with the one-loop Higgs mass matching. bhl.py, pairsN.py: pair condensates. q850, q852, q855, q856, q857, gauge_share, lat, misc.
- own/hands2.py, hands3.py: the four-port "pairs of the two hands" on finer nets, using the author's own matrices.
- own/unk_var.py, bigN.py: the author's unknown-pairs scan with the right top Yukawa, with the weak push of the new strands, and with up to 400 strands.
- All six saved computing scripts rerun: 771 saved numbers, none differs by more than 1e-6, except three entries in check.json (the quark lane's own script, which wants a file outside the two folders I copied). My two-loop code gives the same -0.0041147.

## The lines
| line | mine | verdict |
|---|---|---|
| Q850 | loads and cubic hands at twice the gap to 1e-12 (an identity of the ladder sum); threshold 9.8e-19 | fails in one case, as reported; the figures given for that case are wrong (F2) |
| Q851 | top 244.6, ripple 279-280; table of Bardeen, Hill, Lindner reproduced to 2 GeV | holds |
| Q852 | .303 / .384 (top only); raw log .36 / .48 | holds in the author's definition |
| Q853 | -0.0041 (2 loops), -0.0035 (3), +-0.0027; 126.4/126.2 and 128.8/128.5 GeV | holds as measured |
| Q854 | 204 and 174; 195 with a push of 2 | holds |
| Q855 | 14.142, 22.627, 5/3 | figures hold; last clause only for a store that stiffens a little (F3) |
| Q856 | -176.03 dB, 397 eV, 4.2e8 voxels for a box average (1.3e8 is the width of a bell-shaped one) | holds |
| Q857 | 1.25-1.40e-7; 1.07-1.56 TeV | holds |
| Q858 | 1067 (2 sigma), 1092 (95 %), 1382 (one-sided), 858 (cut at 1) | holds by the plain count |
| Q859 | 10^10.43 (2 loops), 10^10.59 (3); 7.6e9 to 1.1e10 GeV | holds as measured |

Could have failed: Q850's four-port half, the figures of Q852, Q854, Q855, Q856. The rest is identity, arithmetic or published.

## Faults
**F1 (medium). "156 GeV or more, whatever their number of strands".** st_unknown.py fixes the top quark's pull by y^2 V^2/2 = m^2 at m = 172.57, i.e. y = 0.991. The author's own starting value (st_growth.start, published) is 0.9326. The ripple's downward pull goes as y^4. With 0.9326 the same script gives 140.6 / 140.6 / 141.1 GeV for 80 strands at the three spacings, not 155.7 / 156.2 / 157.9; with 120 strands 138.4, inside the note's own 15 GeV cut (140.1). "186 or more" for parts over 100.8 GeV becomes 174. More than about 36 strands (24 at the Planck length) make the weak push boundless below the voxel's scale, and parts that light are excluded anyway. Within that range the least ripple is about 146 to 148. So pairs stay out; the number and "whatever their number" do not stand.
Also: the reason "parts of 62.6 GeV" uses ripple = 2 x gap, which the note's own top pairs break (280/245 = 1.14).

**F2 (medium). "1.5, 11, 62 and 237 per cent above twice the gap" is the coarseness of the 24^3 sum.** The sum never samples the light wave's zero, so the lowest loose pair lies above twice the gap by 1.5, 11, 69 and 352 per cent in that sum; the "ripple" found sits just under that false edge. With 48^3: 0.4, 2.9, 20, 130. With 72^3: 0.2, 1.3, 10, 75. With points crowded near the zero the root disappears for gaps 1, 0.3 and 0.1. Converged: 1 - pull x answer at twice the gap is +0.37, +0.14, +0.05 from the sum (0.27, 0.11, 0.04 with a small width), so there is no sharp ripple at or below twice the gap, only a broad bump inside the loose pairs (about 1.5 to 2.7 times twice the gap for 0.3; 1.9 to 3.3 for 0.1), further off the smaller the gap. "Does not ring at twice the gap" stands, "never below" stands, the percentages do not. The check script did not look at this.

**F3 (medium). "The second unit has to cost the same as the first to 2 parts in 10,000".** Right for a store that stiffens a little (delta = lambda/45.3; mine 0.9e-4 to 1.8e-4). As a statement on "one voxel" it is not general: lambda depends on matrix elements as well as on costs. A thing of fixed length (the author's own formula, step .5/.5) whose second unit costs exactly the same as the first has lambda = 11.3 and would ring near 200; one whose second unit costs nothing has lambda = 0. So equal cost is neither enough nor needed. Nothing is learnt on sixth and higher powers. The central value is negative: taken alone such a store has no lowest level.

**F4 (medium). "So no single voxel turns an electron's left half into its right one".** Does not follow from the noise. The turning is linear in the coat, and every voxel contributes the same average share, 246 GeV, whatever its noise. No voxel does it alone because the electron is spread over some 8e14 voxels each way; that would be so with no noise at all. The dB figure is 20 log10(246 GeV x d / hbar c) + 8 dB, true of any field whose level lies far below its cutoff. It restates the known hierarchy and says nothing new on the electron. It stands in bold in the front answer.

**F5 (medium). 176 dB in the title belongs to an example spacing that the document rules out for that net.** Worked on the four-port net at 5e-28 m, while the living document gives 3.5e-29 m as the ceiling for the four-port net. There it is 199 dB, and more for finer voxels (326 at the Planck length). The section gives both; the title, the "last updated" line, the front answer, row 125 and the table row give 176 only.

**F6 (medium). The title claims more than the lines show.** All exclusions by the ripple rest on "nothing unknown over nine powers of ten". One heavy scalar joined to the coat lowers the low-energy self-push by lambda_mix^2/(4 lambda_s) at its threshold; 0.21 is enough to bring 203 GeV to 125. Not covered either: seesaw partners, near-conformal strong forces with a light ripple, two coats (the 322 GeV brother is mentioned, not tested). A cancelling second push is mentioned by head (1 in 3,400). The living section says the assumption plainly; the title and the plain-word bullets of "In short" do not.

**F7 (medium). "To 0.1 GeV [the top's weight] would say how fine the voxels of a linear coat can be".** The strong push alone moves the weight asked for by 0.33 GeV, and from 10^14.5 GeV to the Planck scale it changes by only 0.2 GeV in all. The two measured weights are also of different kinds (simulation mass and pole mass); that is not said.

**F8 (low). "The rest is there at the voxel's scale".** The W's and the Z's trembling is left out. In the usual (Landau) gauge it takes away about as much as the top adds: 90 per cent, not 70, is there. The split hangs on the gauge. The verdict "a stuff of its own" only gets stronger.

**F9 (low). 6.3e7 GeV** is section 9DI's limit for voxels of the Planck length. At 5e-28 m, the spacing used here, that section gives 1.8 GeV. Not said in either text. The exclusion only gets stronger, and it leans on an un-audited section.

**F10 (low). "An average over 130 million voxels each way"** is the width of a bell curve; a plain box needs 420 million.

## Answers to the questions put
- 203, 173, 126.4, 128.8: reproduced. "Give or take 1" is fair at 5e-28 m: top .54, strong push .61, three against two loops .2, and a net of spacing d corresponds to a minimal-subtraction scale of 3.6/d (four-port, one boson loop), which adds .4 GeV; for the strong case it takes off 3 to 5 GeV. Published theory error .3.
- The quartic at 5e-28 m is negative at 1.5 (2 loops) or 1.3 (3 loops) uncertainties; with the pole mass 172.1 +- 0.6 it is about nought.
- A linear coat at the Planck length misses by 3.3 uncertainties (author's own figure, in the result note, not in the living section).
- Fine tuning 5.3e-18: reproduced with yt at the voxel's scale and a sharp cutoff; an order of magnitude, since it hangs on how the sum is cut.
- Top for no self-push: 171.9 / 170.8 (2 loops), 172.0 / 170.9 (3).

## Verified directly
All figures named above, the 0.166 eV and 243 dB at the electron's length, the ball of 2.65e-25 m, 1 in 3,400, 14 voxels.
## Only inferred or read
6.3e7 GeV and 1.8 GeV (read in section 9DI's note), Hall-Harigaya and the layer lead (published, not worked), direct searches. The size of the bump for real gaps (extrapolation).
