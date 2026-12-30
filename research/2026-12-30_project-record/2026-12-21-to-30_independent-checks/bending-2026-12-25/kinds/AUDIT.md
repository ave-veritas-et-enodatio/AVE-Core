# Do the other known waves change the ratio of bending to sliding? An independent check
Folder: /home/user/audit15/run/kinds . Order kept: test note, own work, own_verdict.md (00:11Z), then scripts, result note, living document.

## Answer in one paragraph
Yes. Every kind has its own ratio, and in matter the bending share has the opposite sign to light's. In smooth space the bending shares of all known kinds almost cancel; whether a little plus or a little minus is left is not settled. On voxels as they fell a tied electron softens space against bending and makes it a little harder to slide. One tied electron for each of 24 kinds changes little (ratio 0.51 -> 0.47). A row of 14 places for each takes the ratio to about nought, a row of 28 to about -0.4. So the other kinds do not repair the mismatch. They make it larger, and any setting that repairs it then depends on the whole list of kinds.

## What I ran (own code, own nets)
| file | what |
|---|---|
| smooth.py | level sums on the closed even space for light, a half, a plain wave; three soft cuts by rate and by wave number; sharp cut with the count held; angular averages for sliding |
| foam.py | random corners (least distance 0.8), walls, gaps, rooms in a flat box and on the ball surface; rooms add up to the whole to 1e-11, walls close to 1e-15 |
| electron.py, bend_run.py | tied electron, four levels a voxel; 450 bent foams at N = 100, 250, 500, 1000 and 60 flat ones of 500 |
| slide_e.py | sliding of the electron, all pairs of a filled and an empty level, five ways to slide, 54 foams |
| light.py, flatlight.py, slide_l.py | own light circuit: bending on 400 bent foams, sliding on 44 flat ones, whole lines put in contact by contact |
| plain.py, tie2.py | plain waves; the tie by area over gap |
| after.py | made after reading the result note: pair of light and one half, other laws of rates, sums with the note's own light numbers |
| rerun/ | copy of bd_smooth.py: output identical to the saved one |

## (a) Smooth space
Unit u = K^2/(480 pi^2), K = the largest rate (sharp cut).
| kind | bending share, one shortest wave | the same, count of waves held | sliding | ratio |
|---|---|---|---|---|
| light | +20 | -20 | 12 | +5/3 or -5/3 |
| weightless half | -5 | +5 | 3 | -5/3 or +5/3 |
| plain wave, no coupling to curvature | -5 | +5 | 1 | -5 or +5 |
| plain wave, coupling 1/6 | 0 (cut by rate), -10 (by wave number) | 0 | 6 or -4 | 0 or 2.5 |
- Soft cuts (three tried) leave the ratios alone, if the same weight is used in both sums and the waves run straight up to the cut.
- If the rate is no longer in proportion to the wave number, light's ratio moves: 1.08 for 2 sin(k/2), 0.35 for a law that flattens, 7.9 for one that steepens.
- A cut that treats time as it treats space (proper time) gives the ratio 1 for every kind by itself, in amounts 1 (plain, no coupling) : 1 (half) : -4 (light). There light's two shares are both negative.
- Known kinds, bending over light's sliding share: 45 halves -0.42; 48 halves -1.67; 45 with the Higgs coupled at 1/6 +1.25; 48 with it 0.00. With the count held all signs turn. Without a state of rest the sum is +1, +4, -3 or 0 in the unit of a half. So: a near cancellation, sign NOT settled. Sliding: 23.6 to 26 times light's by rate (21.9 to 22.7 with coupling cut by wave number).

## (b) On voxels as they fell (0.8), beats for each voxel and each R s^2
| kind | -kappa (bending) | C (sliding) | ratio |
|---|---|---|---|
| light, plain springs in bending, whole lines in sliding | 2.17 +- 0.07 (theirs 2.21) | 3.46 +- 0.06 (theirs 3.34) | 0.63 |
| light, whole lines in both (their number, not mine) | 1.70 | 3.34 | 0.51 |
| electron, tie 1 | -0.061 +- 0.001 (+-0.003 with a curved fit) | 0.0160 +- 0.0001 | -3.8 |
| electron, tie 0.5 | -0.017 +- 0.001 | 0.065 | -0.26 |
| two halves without a tie (with false copies) | +0.008 a half | - | - |
| one place in the middle of a row (own model: mass 0.9, step 1) | -0.061 | 0.0207 | -3.0 |
| plain wave | +0.0116 +- 0.0002 | 0.0024 | 4.8 |
- Transport checked first: levels 1.48, 2.46, 3.47 over the radius at 300 voxels, 1.49, 2.48, 3.50 at 900, 4, 12 and 24 fold (exact 3/2, 5/2, 7/2). The other sense of turning fails this.
- The electron's sign does not hang on mean room or own room, nor on tie by area or by area over gap (all -0.06).
- Reason (tested on the foams, not a proof): the tie sets the filled levels by wall area over room. In bent space a cell of given room has less wall: 2.797 falls to 2.712 at R s^2 = 2.03. So the filled levels lie less deep and bending costs energy there where gravity's own law gains.
- So the smooth answer with the count held (plus for matter) does NOT carry over to a tied electron on voxels, and the smooth sum "24 times light" does not either: on the foam all known kinds slide 12.1 times light's cost with one place each, 14 times with rows of 14, 16 with rows of 28.

## (c) Rows, with the note's own light numbers (whole lines)
| | bending | sliding | ratio | lag at 3.5e-29 m | times 3e-15 |
|---|---|---|---|---|---|
| light alone | 1.7 | 3.3 | 0.51 | 8.8e-12 | 2,900 |
| 12 kinds like light | 20.5 | 40.0 | 0.51 | 1.05e-10 | 35,000 |
| + 24 electrons, one place | 19.0 | 40.4 | 0.47 | 1.15e-10 | 38,000 |
| + 24 rows of 14 | -0.1 | 47.0 | 0.00 | 2.5e-10 | 84,000 |
| + 24 rows of 28 | -20.6 | 54.0 | -0.38 | 4.0e-10 | 133,000 |
With plain springs in bending: 0.66, 0.66, 0.62, 0.13, -0.27. Electrons do not outweigh light in sliding (7 or 14 against 40). In bending they do from 14 places (whole lines) or 18 (plain springs) on. Each place is counted as a place in the middle of a row; ends not worked.

## (d) Can a set of kinds match by itself?
- Smooth space, waves straight up to one shortest wave: bending less sliding = 8 (light) - 8 (half) - 6 (plain). So **light and one half together match exactly: 20 - 5 = 12 + 3.** That is the pair of supersymmetry whose noise cancels. The saved out/smooth.json says the same: 0.0037414 - 0.0009354 = 0.0022448 + 0.0005612. With plain waves coupled at 1/6 and cut by their static operator the rule reads: as many waves of one sort as of the other, the first of Pauli's and Sakharov's sum rules. Without coupling the plain wave spoils it.
- CORRECTION of my own_verdict.md: there I wrote that the sum rules do not make a match for a cut with a state of rest. In smooth space, for the conformal kinds and straight waves, the first one does. I had the formula and missed what it says.
- Known kinds: 96 against 384. No match.
- With the count of waves held, or with rates that bend, the pair does not match (-15 against 15; 0.65; 0.21; 4.7).
- On a net: if partners have exactly the same rates on every net, flat or bent, level and bending go to nought and the two sliding costs add. Then the note's sentence is right. On my foams light lacks 1.29 (1.63 with whole lines), a tied electron lacks 0.077 to 0.082, only a plain wave has 0.009 to spare. No mix of known kinds matches at this evenness.
- Theorem that forces it: only a cut that respects Lorentz symmetry, and then each kind matches alone. None forbids it otherwise. Collins et al. 2004: without such a symmetry it is a fine-tuning. Supersymmetry forbids the low Lorentz-breaking terms (Groot Nibbelink and Pospelov 2004: lowest dimension five) if long waves really have it; it does not follow for a net that keeps only its energy part.

## (e) For gravity's waves
Worse, as far as worked: with all known kinds the lag is 12 to 46 times what the note gives for light alone (12 to 61 with plain springs in bending). Open: other evenness for the electron, the ends of a row, four-port voxels, ticks for the electron, the voxels' own trembling.

## Faults
- **K1, medium.** In short, bullet 6; section 7, row "partners"; 9UD "What does not help". "Partners that cancel the noise can not [force it] ... makes the mismatch larger." True on a net for partners with exactly equal rates. Not true in smooth space with one shortest wave, by the note's own saved numbers: light plus one half has bending 15 = sliding 15. The condition is not said.
- **K2, medium.** In short, bullet 4; section 6 table; section 7 last row; 9UD. The lag (6 to 9e-12, 2,000 to 2,900 times) and the spacing 2e-27 m count light alone, one kind of twelve. The text says itself that all kinds add. With all twelve it is 24,000 to 35,000 times, and the spacing 5.5 to 6.5e-27 m; with rows up to 133,000 times and 1.3e-26 m. The figures are a floor and are given as the lag.
- **K3, medium.** Section 5: "minus 0.4 of light's sliding share". Holds for 45 halves, a Higgs not coupled to curvature and a cut by rate. None of the three is in the text but the common shortest length. With 48 halves (the project's own rows have both halves of 24 kinds) -1.7, with coupling 1/6 +1.25 or 0. "Nearly cancel" is safe, the sign is not.
- **K4, medium.** Section 9, Q1442: "The first half does not depend on how the short waves are cut off." It does: 5/3 needs waves that run straight up to the cut and one weight in both sums. A cut without a state of rest gives 1, with both of light's shares negative; other laws of rates give 0.35 to 7.9.
- **K5, low.** Section 5 and 9UD: "the cost of a slow change is never under nought (standard)", "sliding shares only add up". Needs levels that feel the shape only and not the rate of change. A Higgs coupled to curvature at 1/6 has -4 u in smooth space (cut by wave number) and -0.017 on my foams. Its size is small.
- **K6, low.** Tag "Depends on our net: no". True for light. Not for the filled levels, on which section 5 leans: saved clear/out/sea.json has -5.8 beats for each bubble and -78.5 for each four-port voxel at tie 1.

## What I checked directly, and what not
Directly: every number in the tables above under my name; bd_smooth.py read line by line and rerun; light's bending and sliding on own foams; the three smooth rows of "kinds".
Inferred: rows as places times a middle place (three wave numbers along the row, my own mass 0.9); the shift for a coupled Higgs on foams from <phi^2>; lag for all kinds as a sum of independent kinds at first order; the general rule "as many as" from three kinds of waves, not from a proof.
Not checked: stirred foams for matter, whole lines in bending (their 1.70), ticks, the cubic net, four-port electrons, Nesterov and Solodukhin beyond the abstract.
