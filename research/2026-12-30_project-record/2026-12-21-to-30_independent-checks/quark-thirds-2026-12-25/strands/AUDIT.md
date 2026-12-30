# Audit of the two steps "four strands" (Q727 to Q736) and "the ground" (Q737 to Q744)

Order kept: test notes, own work (`own/`, `own_verdict.md`), saved scripts (`rerun/`), result notes, living document 9GD and 9GE (9GF to 9GH read for what they take over).
One leak: a grep showed the table row "ten lines fixed beforehand, all hold" for the first step before my verdict was written.

## 1. Verdict in short
- Every saved number I reran comes back, and my own code gives the same numbers. No high fault.
- The counting is right: 9 of 21 carriers, 32 of 344 supplies, 256 of 1,920 circuits. What the counts are said to mean is too much in two places (F2, F3).
- "26 of 100 media" depends on what counts as a medium. Where the energy has a floor to fourth order it is 5 (F1).
- "None of a million" and "400 of 400" are theorems of the set-up, not findings about media. The author gives the right reasons, but the living document drops the conditions (F4).

## 2. Line by line
| line | own result | saved | verdict |
|---|---|---|---|
| Q727 | 21 -> 12 with the pairs -> 9 with the tie; charges right; 0 of 1,000 wrong | same | confirmed, could not fail |
| Q728 | 32 of 344 (16 + 16); 40 with eight and one but wrong charges | same | confirmed. Of 64 pairs of opposite hand, left out by definition, 8 pass too; of 56 spin-1 pairs none |
| Q729 | 24.1 (1e6 draws on a library of minima), 25.0 (author's script, 900 new media) | 26 | number confirmed under its definition, see F1 |
| Q730 | +3/8, -5/8; even spread has no net load | same | confirmed, could not fail |
| Q731 | Smith form: leftover Z2 with pairs, none with single ends; six misfits by charge | same | confirmed. The half unit is put in by the rule, only the survival of the yes or no follows |
| Q732 | shares and cancellation right; one turn makes 1/2, not 1 | 1 | F7 |
| Q733 | 4 and 2 | same | confirmed |
| Q734 | 2.56, 0.243, 0.689; 0.12 eV; masses read in the paper | same | confirmed, arithmetic |
| Q735 | pull 3.86; 0.330, with jump 0.285 | 0.33, 0.29 | confirmed |
| Q736 | 0.145; jump at or below 0.11 (own variational state) | 0.144, 0.108 | confirmed. A pull twice as strong plus the jump gives 0.08, under the line's 0.1 |
| Q737 | 14 further grounds: 12 break the phases, 2 take light, 1 (left neutrino) free | same | confirmed |
| Q738 | 256 of 1,920 by voltages | same | confirmed as counted, see F3 |
| Q739 | 0.707; 2.1e-4 to 7.0e-4; formula and limits read in the paper | same | confirmed |
| Q740 | 5.34e-21 m; 1.62e-20 first order; 3.75e-16 with ground | same | confirmed |
| Q741 | +0.049, -0.107, -0.154 | same | confirmed, one pull left out, F8 |
| Q742 | 0.83 and 2.18, own 24-way medium (it gives 9CE's 0.33 and 0.21 ends) | same | fails on the dear side, as the author says |
| Q743 | 0 of 1e6, exact identity | same | fails, as the author says; a theorem |
| Q744 | 400 own media: 0 three-against-one, none below the bound | same | holds; a theorem |

## 3. What I derived
- **Q743.** g_like = 0.1 v(1,1) + 0.5 v(15,1) + 0.2 v(1,3) + 0.2 g_unlike, shares add to one (the author's 1/8, 1/8, 3/8, 3/8 is another such average). On a half-full net of two halves, loads that take turns answer as strongly as pairs (0.4545 both). So like pairs can never be strictly first. It is net and filling: with loads answering 0.8, 0.5, 0.3, 0 times as strongly as pairs, like pairs come first in 0.02, 1.2, 6, 37.5 of 100.
- **Q744.** Energy = sum over eight kinds of k(r_j) + sum over orders of v_c |R_c|^2 >= sum of [k(r_j) + v_min r_j^2]. Every order has a form with all eight kinds alike, so the bound is reached there. Three-against-one is never lower. For like pairs alone the even spread gains 8 times what one strand gains. Needs: forces on one grain between two ends, mean field, and for loads half filling.
- **Directional orders.** The author kept 400 of 520 drawn media (those with a direction first were dropped). I ran his free-block script on six of the dropped kind: all end with all eight kinds held alike and all strands alike. The restriction does no harm.
- **Q740.** Six Dirac kinds, no thresholds, no scalars. 3 per cent on the start strength (with its distance moved along) shifts it between 2.4e-21 and 1.2e-20 m. If the ten-by-three pair field were itself light and not in step, first order gives about 9e-17 m.
- **Trembling of the carriers.** Own code: one strand, one label, one hand lowest; margin 5.9e-4; 3/4 (1 - r) exact.

## 4. Faults
- **F1, medium.** "26 of 100 media" (9GD, note sections 2 and 4). In 311 of the 400 saved media the least energy at fixed size is negative, so to fourth order there is no floor and no lowest state. Neither note says so; only a script's comment says the size is held. Of the 89 with a floor 8 settle; with 900 new media added 17 of 311; with 1e6 draws 5.0 of 100. There the commonest state is even over four strands (53 of 100), so "the most frequent outcome" turns round. With 1,300 media it is not the commonest in all media either (25.3 against 26.9). The way of drawing matters too: 15 to 30. The same holds for "half of 360" (hands): 11 of 41 with a floor.
- **F2, medium.** "Light is the one wave this filling does not feel" (9GD; note section 1). After the filling alone 12 of 21 waves are left: eight strong, three of the left label and one that is not light. Light comes only with the second supply, which 9GD does not name there.
- **F3, medium.** "Of 1,920 circuits 256 do this" (9GE). Voltages see five of 21 carriers. If the tie sits on one strand, as the line says, and all 21 are kept, only the 64 circuits with tie and ground on the same strand keep eight strong carriers; the other 192 keep five in all. If the tie has no strand, as in the step before, the 256 are 64 counted four times. As voltages they are 16.
- **F4, medium.** Title "the medium's own ends cannot make the ground by themselves" and 9GE "Like pairs never come first" carry no condition. Shown for forces on one grain, in mean field, on a half-full net of two halves. The author's own case without twins has like pairs first in 6.6 of 100. 9GE names "two ends on one grain" but not mean field or half filling.
- **F5, low.** "An electron is a quark whose wire is grounded." By the note's own table the neutral wire stands at -1/2; what is grounded is one terminal, the neutrino's. Fair for why it is free, not for its voltage.
- **F6, low.** "No strength enters, and that is why charges are exact" (9GE). It says that the unbroken generator leaves the vacuum alone. Exact balance also needs that the four shares add to nought, which is put in; the result note says so, 9GE does not.
- **F7, low.** Q732: one turn of the weak twist draws one end for each strand, not one of each label. The electron and neutrino alone give half a unit, not one. The note says how it counts. The cancellation is not touched.
- **F8, low.** Q741 leaves out an end with a mirrored end of the same hand: -0.209, 34.8 times too weak, where the line says at least 35 and the note 47.
- **F9, low.** Note section 5: "46.5 in 100 on one strand" is set beside "17 in 100", which asked for strand, label and hand. Like with like it is 30.4 against 17.
- **F10, low.** "Not of left-hand ends: the W would weigh 0.71" is about such pairs as the tie, not as the ground. As ground the left hand is only the other name for the right one, as the author's own count of 256 says.

## 5. Directly verified, inferred, not checked
- Directly, own code: Q727 to Q733, Q735 to Q744, trembling, seesaw arithmetic.
- By rerun only: the drawing on both hands, plain units, twinless media, one free block, how the block settles.
- Read at the source: weights at 1e12 GeV, v_t limits and rho, lumps against pairs, odd number of colors, Akhmedov's parity sentence, Wen's sentence, Hoshino's sentence.
- Inferred: that media without a floor would need sixth-order terms to have a lowest state; that the Q744 reason covers directional orders (six media tried, no proof).
- Not checked: limits on double beta decay, K_L to mu e, right-handed W, the claim that the fifteen by counting is unpublished. Not rerun: fw_check, the draws of fw_lock, gr_plain at full size, 9 of 10 free blocks.
