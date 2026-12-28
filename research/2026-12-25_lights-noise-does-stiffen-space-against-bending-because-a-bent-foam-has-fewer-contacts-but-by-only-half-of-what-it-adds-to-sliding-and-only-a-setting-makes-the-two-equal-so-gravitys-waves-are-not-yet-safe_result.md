# Light's noise does stiffen space against bending, because a bent foam has fewer contacts. But that makes up for only about half of what it adds to sliding, and only a setting makes the two equal, so gravity's waves are not yet safe

**Date:** 2026-12-25, 23:22Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine*. Paper only: levels of nets that stand still, and closed formulas. No engine, nothing stepped in time, no file on `main` edited, no claim minted. No black holes.
**Corrected 2026-12-26, 02:58Z, after an independent check: section 13.** The verdict stands: light's noise does not give gravity's waves light's pace by itself. What changes: "half" is for voxels carried along evenly, and for a foam that goes on lying as it fell bending makes up at most 0.57 of sliding, so the waves lag by at least 1,400 to 2,300 times what is allowed; there is a way of evening the voxels that passes through a match; how much room a voxel has in bent space decides a lot; and all of it is for light alone. No person has checked it.

Prereg-file: `research/2026-12-25_does-lights-noise-stiffen-space-against-bending-as-much-as-against-sliding-on-a-foam-that-flows-or-does-it-slow-gravitys-waves-definitions-and-tests_prereg.md`
Prereg-commit: `6b62644bc` (Q1442 to Q1451, none worked by a script before it)

**Tags.** *Where:* the bulk vacuum. *How fast:* slow against a voxel's own beat, as every gravity wave is. *How strong:* small signal. *Depends on our net:* no; bubbles and four-port voxels on the same corners have the same rates (*an identity*). It does depend on how evenly the voxels lie, and that is the point.
**Inputs, named as *Grant*'s ruling asks.** **Planck's constant.** Light's speed, gravity's strength, 1/137, and how closely gravity's waves of 2017 kept pace with light. All measured, all put in.
**Put in, not derived.** Gravity's own law for long waves with its two terms, sliding and bending. One room for each voxel. The rule by which voxels lie. That they find their new places as space bends.
**Working assumptions.** *Grant*'s: no voxel has a state of its own, only the whole vacuum has one; voxels fill space as a foam does (a lean, 18:34Z). *The coordinator's, which Grant has not answered:* a contact stores by its area over its gap (question 210), and voxels may flow (question 220).
**Labels.** *Grant*: Grant's own words. *Standard*: textbook. *Published*: in print, and I opened the page. *Mine*: un-audited. *By head*: worked without a script. *Identity*: could hardly have failed. *Added after*: no line was fixed for it.

![Two charts against how strongly space is bent. Left, the contacts of a voxel fall from 15.1 by 0.98 for each step of bend. Right, light's noise a voxel falls from 21.3 beats by 2.21, and with whole lines on each wall from 16.9 by 1.70](2026-12-23_spherical-voxel-working-scripts/bending/a_bent_space_has_fewer_contacts_and_less_noise.png)

**Whose choice.** The coordinator's pick of 22:22Z, after the independent check of section 9WC. Not *Grant*'s, who can redirect it.

**Words.** *Sliding:* neighboring voxels pass each other, as in one half of each swing of a gravity wave. *Bending:* space is curved, as in the other half. *Foam that flows:* its voxels keep no neighbors and lie as they would have fallen there anyway. *Whole lines:* a wall holds a whole number of field lines, which matters on very small walls. *Beat:* $\hbar c/s$, with $s$ the side of a cube of one voxel's room; 903 J at $3.5\times10^{-29}$ m. *$Rs^2$:* how strongly space is bent over one voxel. *Sliding number $C$, bending number $-\kappa$:* what light's noise adds to each of the two, in units that make them equal if gravity's waves are to keep light's speed.

**Mended 2026-12-28, 04:47Z: a slip in `bd_bend.py`.** Its table of what whole lines take off a wall's noise stopped too early, and a wall under about a ten-thousandth of a voxel's width kept noise that it does not have. One such wall made a whole foam up to 40 beats a voxel too loud. *Found while going through the check of the voxel-size test (section 9LG).* All foams run again, `out/` holds the new figures, and the text below keeps the old ones. Bending with whole lines, and over sliding, in place of the table of section 4:

| | as they fell | a liquid of balls, 0.6 | 0.8 | 0.9 | 0.95 |
|---|---|---|---|---|---|
| old | 1.70 ± 0.04, 0.51 | 1.98 ± 0.18, 0.49 | 1.66 ± 0.09, 0.48 | 1.47 ± 0.08, 0.53 | 1.63 ± 0.10, 0.64 |
| mended | 1.67 ± 0.02, 0.50 | 1.72 ± 0.05, 0.42 | 1.62 ± 0.05, 0.47 | 1.49 ± 0.04, 0.54 | 1.55 ± 0.03, 0.61 |

So bending makes up at most 0.56 of sliding in place of 0.57, and gravity's waves lag by 2.0 to 3.0 thousand times what is allowed at $3.5\times10^{-29}$ m, where 2.0 to 2.9 stood (by the floor still at least 1,400 to 2,300 times). The tick that makes the two equal is 0.215 of a voxel's width in place of 0.214, and the noise as they fell 16.8 beats in place of 16.9. **No line and no verdict changes.**

## 1. In short

- **The sign is right.** Where space is bent like a ball's surface, voxels that lie as they fell touch fewer neighbors, one less out of fifteen for $Rs^2=1$. Then light has fewer waves and trembles less. So the noise stiffens space against bending, as gravity's own law does. The ordered net of the independent check had the wrong sign. It keeps its neighbors, and then the sign hangs on the pattern.
- **The size is not.** On voxels as they fell bending gets $1.70\pm0.04$ and sliding $3.34\pm0.04$. That is a half. Counted with plain springs bending gets 2.21, two thirds. *(For voxels carried along evenly. For a foam that goes on lying as it fell it is at most 0.57: section 13, 1.)*
- **Nothing makes the two one number.** Bending counts contacts. Sliding hangs on walls that are about to close: 81 per cent of it sits on walls under a fifth of a spacing wide. Lay the voxels more evenly, and sliding falls while bending stays: the ratio climbs from 0.49 to 0.64 and never reaches one before the liquid would freeze. *(With another way of evening it does: section 13, 3.)*
- **Left like that, gravity's waves lag.** At $3.5\times10^{-29}$ m by 6 to 9 parts in $10^{12}$, 2,000 to 2,900 times what the merger of 2017 allows. Those waves would have come 7 to 10 hours after the light. They came within 2 seconds. Finer voxels are worse. *(At least 1,400 to 2,300 times, and for light alone: section 13, 1 and 5.)*
- **By hand it can be done.** Two dials pass through a match: time cut into ticks of a fifth of a voxel's width, or a price of 2.3 to 3.3 beats on every contact. The dial has to be right to 1 part in 6,000 at $3.5\times10^{-29}$ m, 1 in $7\times10^{8}$ at $10^{-31}$ m, and 1 in $3\times10^{16}$ at a Planck length, and the same all the way across the sky. *(Ticks only by one way of counting: section 13, 7 and 9.)*
- **What would force it: a vacuum without a state of rest.** If nothing tells time from space at a voxel, the two are one number (*an identity*). It is the same demand that would give light and electrons one top speed (sections 9PC and 9PD, question 253). Nothing else found does it. Partners that cancel the noise can not: they can take the bending share away and never the sliding share.
- **Energy.** A mismatch loses nothing. The waves only come late. What nobody pays is the noise itself, some 15,000 J for each voxel.
- **Of ten fixed lines nine hold, one of them with a mark, and one fails.**

## 2. What bending does to the noise

Voxels were thrown at random into a closed, evenly bent space, none nearer than 0.8 $s$, 4,208 foams at six strengths of bending, and 600 into flat space. In each of them light is the circuit of section 9WC: a contact stores by its area over its gap, a seam springs by its length over the area of its triangle.

| For each voxel | in flat space | change for each $Rs^2$ |
|---|---|---|
| neighbors | 15.08 | $-0.98\pm0.01$ |
| waves of light | 6.54 | $-0.492\pm0.003$ |
| light's noise, plain springs | 21.3 beats | $-2.21\pm0.07$ |
| light's noise, whole lines on each wall | 16.9 beats | $-1.70\pm0.04$ |

- **It is the count.** A round space has less room round an edge, so fewer blocks fit. Strew points by plain chance and the count is a closed formula: 6.768 blocks a voxel, less 0.522 for each $Rs^2$. Divide the noise by the 4/3 power of the number of waves, and what is left changes it by $-0.07\pm0.07$ (whole lines: $-0.03\pm0.04$). So nothing but the lost contacts makes the sign.
- **Whole lines** (*added after*). I had fixed plain springs for bending and whole lines for sliding. Used for both, they lower the noise by a fifth, nearly all of it on small walls, and the bending number with it. I give both. No verdict hangs on it.
- **A net that keeps its neighbors has no fixed sign.** The independent check found the wrong one on a body-centered foam. On a cubic net with a wave along an axis it is the right one, and 1.54 times the sliding share (*added after*). So it takes a foam that flows to give an answer that does not hang on the pattern.
- *Published, for what it is worth:* a crystal whose slipped rows have become a liquid of their own loses its hold against sliding and keeps one against bending (Kleinert and Zaanen, 2003, with the constants put in).

## 3. What sliding costs on the same foams

$C=3.34\pm0.04$ on 320 foams of 125 voxels, $3.29\pm0.05$ on 80 of 216, as a mean over all five ways to slide. Section 9WC had 0.12 and 0.44 on a foam in good order. *(All this is for voxels carried along evenly. What a foam pays that goes on lying as it fell: section 13, 1 and 2.)* The difference is walls about to close. A wall narrower than a cut is taken out and put back by itself with whole lines; with the cut at 0.15, 0.2, 0.25 and 0.3 of a spacing it is 3.0, 3.3, 3.4 and 3.4.

## 4. The two side by side

| How the voxels lie | sliding | bending | bending over sliding |
|---|---|---|---|
| as they fell, none nearer than 0.8 | $3.34\pm0.04$ | $1.70\pm0.04$ | $0.51\pm0.01$ |
| a liquid of balls, 0.6 | $4.07\pm0.06$ | $1.98\pm0.18$ | $0.49\pm0.04$ |
| 0.8 | $3.46\pm0.07$ | $1.66\pm0.09$ | $0.48\pm0.03$ |
| 0.9 | $2.76\pm0.04$ | $1.47\pm0.08$ | $0.53\pm0.03$ |
| 0.95 | $2.55\pm0.05$ | $1.63\pm0.10$ | $0.64\pm0.04$ |

With whole lines for both. With plain springs for bending the ratio runs from 0.64 to 0.81. Hard balls freeze at 0.98.

| Time cut into ticks of | sliding | bending | bending over sliding |
|---|---|---|---|
| 0, smooth time | 3.37 | 1.70 | 0.51 |
| a quarter of a voxel's width | 1.30 | 1.45 | 1.12 |
| a half | 0.49 | 1.19 | 2.4 |
| one | 0.186 | 0.864 | 4.6 |
| two | 0.084 | 0.571 | 6.8 |

- **Ticks do not force a match.** They turn the ratio over, through one at 0.21 *(section 13, 7)*. A small wall's fast waves can not follow long ticks, so sliding loses its largest part.
- **Except where a tick is like a step in space in every way.** On a cubic net with ticks as long as a voxel is wide the two shares agree to 14 places for a wave along an axis, for time is then just a fourth axis of the net. With smooth time on the same net they are 0.043 and 0.067. That is the check of my formulas, and it shows what a reason would look like. Other directions I have not worked, and no symmetry speaks for them.

## 5. Why I see no reason for a match

- **The two numbers know nothing of each other.** One is how many contacts a voxel has. The other is how fast walls change that are nearly shut.
- **Nothing can set the dial.** Only long waves of gravity feel a mismatch. A voxel does not.
- **All kinds of waves have to match together.** Each kind has two numbers of its own. The sliding ones add up, since the cost of a slow change is never under nought in a lowest state (*standard*). With smooth waves of all known kinds, cut at one shortest length, sliding is 24 times light's (*added after*). The bending ones have both signs, light's and those of the filled seas, and nearly cancel: minus 0.4 of light's sliding share. So a match for light alone would not even be enough.
- *Published:* in theories without Einstein's symmetry the two terms come out with different coefficients, and with it they are tied (Nesterov and Solodukhin, 2010). For ordinary particles the same problem was put in 2004: a state of rest at the smallest scale shows at the largest, by about 1 per cent, unless the numbers are set very finely by hand (Collins and others).

## 6. What it means for gravity's waves

| Spacing | lag, bending counted | times what 2017 allows | how exactly a match has to be set |
|---|---|---|---|
| $3.5\times10^{-29}$ m | 6 to $9\times10^{-12}$ | 2,000 to 2,900 | 1 part in 6,000 |
| $10^{-31}$ m | 7 to $11\times10^{-7}$ | 2 to $4\times10^{8}$ | 1 in $7\times10^{8}$ |
| $2\times10^{-32}$ m | 2 to $3\times10^{-5}$ | 6 to $9\times10^{9}$ | 1 in $2\times10^{10}$ |
| a Planck length | the noise outweighs gravity's own terms | | 1 in $3\times10^{16}$ |

- *Measured:* gravity's waves may be slower than light by 3 parts in $10^{15}$ and faster by 7 in $10^{16}$ (the merger of 17 August 2017, 1.7 seconds after 130 million years).
- **This is worse than the independent check's 210 to 790 times,** because voxels as they fell slide 7.5 to 28 times harder than a foam in good order, and bending gives back only half.
- **It bears on the hold time as well** (*by head*). A pattern that lasts $N$ beats before voxels swap adds some $N/2$ or more to sliding. Nothing in this step gives bending the like. So a window for $N$ only exists once a match is forced.

## 7. The ways out, each with its price

| Way | What it gives | Price |
|---|---|---|
| no state of rest: flashes strewn alike in space and time (section 9PC) | the match, with nothing to set | no voxel lasts. Whether such a vacuum loses nothing is open (section 9PD) |
| a dial: ticks of 0.21, or 2.3 to 3.3 beats on every contact | a match | right to 1 part in 6,000 at best, everywhere, for nothing that feels it |
| gravity's own two terms set apart by hand, to make up for the noise | a match | the same number, put into the law instead |
| more even voxels | nothing | the ratio stays under one *(for balls packed more tightly; not for corners moved toward the middle of their rooms: section 13, 3)* |
| voxels in good order | sliding of 0.12 to 0.44 only | the pattern resists a standing slide as well, and its bending share has no fixed sign *(that is far worse than a lag: section 13, 12)* |
| partners that cancel the noise (section 9KD) | takes away the level | sliding shares add up, so it makes the mismatch larger |
| voxels wider than some $2\times10^{-27}$ m | a small enough lag without any match | four ports allow $3.5\times10^{-29}$ m |

*My reading:* the measured pace of gravity's waves speaks for a vacuum without a state of rest, or for one more number put in. It does not speak against voxels as such.

## 8. Energy ledger

| What happens | Energy in | Stored | Energy out | The gap, and who pays |
|---|---|---|---|---|
| light's noise at rest | nothing | 17 to 21 beats a voxel, 15,000 to 19,000 J at $3.5\times10^{-29}$ m | nothing | **not paid by anything found.** By the floor of section 9WC it does not weigh, and that is a rule put in |
| a gravity wave of strain $10^{-21}$ at 100 Hz | $5.3\times10^{-12}$ J/m³, from what set it going | half in sliding, half in bending, by turns. Of the sliding half the noise holds 4 parts in $10^{11}$, of the bending half 2 | the same | **no gap** |
| the mismatch | nothing | nothing | nothing | **no gap.** The wave lags and loses nothing on the way |
| space bent inside the Earth | the Earth's own fall together | the noise gives up $9\times10^{9}$ J/m³, 2 parts in $10^{11}$ of the rest energy there | | **no gap:** gravity's strength, as measured, has this share in it already |
| a voxel finds a new place as space bends | *not worked* | | | who lends the hump of a swap is open (section 9WC) |

## 9. The ten lines

- Frozen (Q1442): "smooth light in a closed, evenly bent space gives the bending share as 5/3 of the sliding share, with the right sign for a given shortest wave and with the wrong one for a given number of waves" **Holds,** with one mark. The first half does not depend on how the short waves are cut off. The second does: $-5/3$ with a sharp edge, $-2.0$ with a soft one.
- Frozen (Q1443): "bubbles thrown anew into the bent space have fewer contacts: the count of light's waves falls by 0.30 to 0.55 a voxel for each R s^2, against 0.52 by closed formula for plain chance" **Holds.** 0.492, and 0.522 for plain chance.
- Frozen (Q1444): "so light's noise falls, by 0.8 to 3.0 beats a voxel for each R s^2: the right sign, the noise stiffens space against bending" **Holds.** 2.21, and 1.70 with whole lines, by 32 and 42 errors from nought.
- Frozen (Q1445): "the lost contacts make the sign: with the noise divided by the 4/3 power of the number of waves, what is left changes it by less than 0.6 beat for each R s^2, either way" **Holds.** $-0.07\pm0.07$, and $-0.03\pm0.04$ with whole lines.
- Frozen (Q1446): "sliding costs 2 to 6 on the same foams in flat space, as a mean over all five ways to slide and with whole lines on the small walls, and over half of it sits on walls under a fifth of a spacing wide" **Holds.** 3.34, and 81 per cent of it.
- Frozen (Q1447): "so on voxels as they fell the bending share is 0.15 to 0.9 of the sliding share and not the same" **Holds.** 0.66, and 0.51 with whole lines for both.
- Frozen (Q1448): "the ratio of the two hangs on how evenly the voxels lie: between a = 0.6 and 0.95 it changes by more than a factor of two, and it passes through one somewhere from 0.8 to 0.95. So a match takes one setting" **Fails.** It changes by a factor of 1.3 only, and stays under one.
- Frozen (Q1449): "on a cubic net with ticks as long as a voxel is wide the two shares are the same for a wave along an axis, to 1 part in 1e3; with smooth time on the same net they differ by more than 30 per cent" **Holds.** To 14 places, and by 54 per cent.
- Frozen (Q1450): "on voxels as they fell ticks do not force it: at a tick of one voxel's width the ratio differs from one by more than a tenth" **Holds.** The ratio is 4.6 there.
- Frozen (Q1451): "left unmatched, the lag at 3.5e-29 m is over 1,000 times what the merger of 2017 allows, and no spacing from a Planck length to 3.5e-29 m passes without the setting" **Holds.** 2,000 to 2,900 times.

**By the rule I had fixed:** *the right sign,* yes. *They match by themselves,* no. For the evenness of the voxels it is *not even by hand, with this setting.* For ticks it is *only by hand.*

## 10. What I had wrong

- **Evenness is no dial for this** *(for balls packed more tightly: section 13, 3)*. I had thought that small walls would vanish from even foams. They do not. Even at 0.95 there are 0.56 of them for each voxel, against 0.71 as they fell.
- **"A net that keeps its neighbors has the wrong sign."** The cubic net has the right one along an axis.
- My first way to push balls apart got stuck, and a first formula for tiny triangles lost its digits. Both were put right before any figure here was made. The formula for ticks was checked against a chain of ticks worked by itself.

## 11. What it does not show

- That there are voxels, or why gravity is as strong as it is. **No support for voxels:** the smooth standard theory passes all of this with nothing to set.
- What the voxels' own trembling adds to either share, and how voxels get to their new places. In sliding they were carried along evenly. *(This should have stood in section 1: section 13, 1 and 2.)*
- The other kinds of waves on a foam. For them I have smooth space only.
- Strong bends, as at a black hole. That any foam with all known waves on it flows at all (section 9WC).
- Nobody but me has checked any of it. *(An independent check has since: section 13. No person has.)*

## 12. Files and sources

Scripts and stored numbers: `research/2026-12-23_spherical-voxel-working-scripts/bending/`. `bd_lib.py` (foams in flat and bent space), `bd_bend.py`, `bd_slide.py`, `bd_ticks.py`, `bd_smooth.py`, `bd_match.py`, `bd_pictures.py`, `bd_mknote.py`; *added after the independent check:* `bd_checks.py`, `bd_floor.py`; outputs in `out/`. Some 40 minutes on four cores.
*Checks of the scripts:* the solid with 120 corners in the bent space, all its measures by symmetry; faces, edges and corners counted against each other on every foam; five points give five blocks; light's waves counted against blocks; the cubic net by two separate formulas; ticks against smooth time.

Pages opened: Abbott and others, 2017, [arXiv:1710.05834](https://arxiv.org/abs/1710.05834) (the bound from the merger); Nesterov and Solodukhin, 2010, [arXiv:1007.1246](https://arxiv.org/abs/1007.1246); Collins and others, 2004, [gr-qc/0403053](https://arxiv.org/abs/gr-qc/0403053); Kleinert and Zaanen, 2003, [gr-qc/0307033](https://arxiv.org/abs/gr-qc/0307033). The independent check: `CHECK.md` of 25 December in the project's folder `independent-audit/noise-gravity-2026-12-25`.

## 13. What an independent check corrects (2026-12-26, 02:58Z by the clock)

The thread that checks this branch reran the scripts and worked the main points with code of its own, each of them twice (`CHECK.md` in the project's folder `independent-audit/bending-2026-12-25`). **The verdict stands:** light's noise does not give gravity's waves the pace of light by itself, and the bending share is right in sign and size, for a gravity wave too. I agree with every point below. Those with a star I have worked again myself, the others are the checker's.

| | I wrote | what holds |
|---|---|---|
| 1* | sliding costs 3.34, and bending makes up a half of it | 3.34 is for voxels that are carried along evenly. The foam of this note is meant to lie as it would have fallen there anyway, and an even carry does not keep it so. **Whatever the voxels do, a foam that goes on lying as it fell while space slides pays at least 2.97,** and 3.7 instead of 2.55 at an evenness of 0.95. So bending makes up **at most 0.57** of sliding, 0.74 with plain springs, and gravity's waves lag by **at least 1,400 to 2,300 times** what 2017 allows. How much more than that is not known, for nobody has an upper figure for such a foam. My own version of this floor, by other code and with a shorter list of 20 conditions, gives $2.42\pm0.01$ on 240 foams of 64 voxels. The check's own shorter list gives 2.49, and its longest, 65 conditions, 2.97. A floor can only climb as conditions are added, so the two agree as far as they go (`bd_floor.py`). By my list alone bending would make up at most 0.70 of sliding |
| 2 | (the note did not say it) | **What steers the voxels has to be said.** On the easiest road of all a slide costs only 0.27. Then bending would be six times sliding, and gravity's waves would come some 9 hours *early*. But a foam that slides so keeps a memory of its pattern, and it resists a slide that stands still. That is no way out: see 12 |
| 3 | more even voxels do nothing, evenness is no dial | True for balls packed more tightly. If each corner is moved toward the middle of its room instead, the ratio goes 0.5, 0.8, 1.07 and 1.4 after 0, 10, 60 and 200 moves, for voxels carried along evenly. So it is one more dial that would have to be set |
| 4* | one room for each voxel is put in | How much hangs on that I did not say. The noise in a given piece of space goes as the fourth power of one over a voxel's side. So a side that is **2.5 per cent shorter for each $Rs^2$ takes the sign away,** and one that is 2.4 per cent longer gives the match |
| 5 | the lag is 2,000 to 2,900 times what is allowed | For light alone. With all the known waves on the voxels it is 2 to 3 times more, and with the electron's row of waves 17 to 40 times (rough) |
| 6* | any dial moves one of the two and hardly the other (section 9UD) | My own table in section 4 says otherwise: from smooth time to ticks of two widths sliding falls by 40 and bending by 3. The strength of charge moves both as well. Only a price on each contact moves bending alone |
| 7 | ticks of 0.21 of a voxel's width make the two equal | That hangs on how states are counted from one tick to the next. With plain even counting there is no match at any tick tried. My way is the one that goes over into smooth time |
| 8 | (the note did not say it) | The ratio hangs on 1/137, since whole lines decide where small walls stop costing: 0.25 at a quarter of it, 0.49 as it is, 1.11 at eight times |
| 9* | a match has to be right to 1 part in 6,000 | That is how alike the two numbers have to be if the waves are late. If they are early it is 1 in 25,000, for on that side 2017 allows a quarter as much. As a setting of a dial it is 1 in 2,000 to 4,000 |
| 10 | with the lost contacts taken out nothing is left | That needs the 4/3 power of smooth light. By the plain number of waves the contacts make three quarters. The sign needs no such power |
| 11 | $3.34\pm0.04$, 42 errors from nought | Some 3.5 with every wall corrected. The errors are counting errors only |
| 12* | a pattern in good order resists a standing slide as well | That has a size, and it is far worse than a lag. At $3.5\times10^{-29}$ m no wave of gravity slower than some $10^{31}$ a second could run at all |
| 13* | the formula for ticks and the solid with 120 corners were checked | They were, by hand, and I had saved neither. Now both are (`bd_checks.py`): the solid agrees with its closed formulas to $4\times10^{-15}$, the formula for ticks with a chain of ticks worked by itself to $10^{-5}$ |
| 14 | the figures for $3.5\times10^{-29}$ m | They are for bubbles that wide. For voxels with four ports, that far apart, light alone lags 4.7 times less, 430 to 630 times what is allowed |

**The fixed lines.** Q1447 and Q1451 hold as they were written. Q1446 is for voxels carried along evenly. It stays at nine that hold and one that fails.
