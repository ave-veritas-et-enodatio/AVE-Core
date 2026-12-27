# Gravity and the hardest cosmic ray leave one voxel size only by hand. Handed on as cleanly as can be, light still falls behind on a liquid that trembles; handed on across the nearest walls alone, it runs ahead, and then a thin strip is left at best

**Date:** 2026-12-27, 08:51Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and read by nobody else yet. Levels of foams that stand still, sums over them, closed formulas. Nothing is stepped in time. Not the AVE engine. No file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-27_one-voxel-size-for-gravity-and-the-hardest-cosmic-rays-does-light-still-fall-behind-on-a-liquid-whose-voxels-tremble-and-hand-its-fields-on-definitions-and-tests_prereg.md`
Prereg-commit: `77fe9e8` (Q2553 to Q2568). Beside them the nine lines of the older note, fixed on the 26th by another thread and never worked: `research/2026-12-26_how-do-light-and-an-electron-run-on-a-liquid-whose-voxels-swap-every-few-beats-does-light-still-slow-at-short-waves-do-the-waves-keep-one-top-speed-and-is-any-voxel-size-left-definitions-and-tests_prereg.md` (Q1463 to Q1471)

**Tags.** *Kind:* light, with a plain wave and an electron beside it. *Where:* everywhere alike, a quiet liquid. *How fast:* waves far longer than a voxel, on voxels that tremble as fast as light's shortest waves. *How strong:* small signal. *Depends on our net:* no; bubbles with some 15 neighbors, three kinds of foam.
**Inputs, named as *Grant*'s ruling asks.** **Planck's constant.** Also: light's speed, gravity's strength, the weights of a nucleon and of the electron, 1/137, how a nucleus takes a hard blow (measured), and the measurements in section 12.
**Working assumptions (*Grant*).** No voxel has a state of its own (2026-12-25). Voxels fill space as a foam does (a lean, 2026-12-25). New voxels can form, and gravity reads only changes from the vacuum's resting level (2026-12-27, 05:48Z).
**Put in by hand:** a wall stores by its area over its gap (question 210); voxels last, and may slide past each other (question 220); walls carry light and little else (question 214); each voxel sways by itself; a voxel's inertia; **the rule by which a field is handed on.** The last one turns out to decide.
**Labels.** *Grant*, *the coordinator*, *standard*, *published*, *mine*, *by head*, *arithmetic*. *Added after:* not among the fixed lines.

**Whose choice.** *The coordinator's*, 07:37Z: test 10 of the plan that *Grant* was told of at 05:20Z. *Grant* has not spoken on this test. The plan's words: "Gravity on a liquid vacuum wants voxels at least 12, maybe 200, Planck lengths wide. The hardest cosmic ray wants under 3, if light falls behind at short waves there. Work out whether it does. If so, one of the two pictures sinks."

## 1. In short

- **The two meet only by hand.** Gravity wants voxels at least 12 Planck lengths wide, or 56 to 206 if only its bending is matched. Where short waves of light fall behind, the hardest cosmic ray leaves 0.3 to 2.6 if it was an iron nucleus, and 5 if it had one error less energy. Nothing lies between.
- **On voxels that stand still light always falls behind.** On all 60 foams of the liquid and on all 36 of a more even kind.
- **On a liquid whose voxels tremble it is not the liquid that decides, but how the vacuum hands light on when a voxel moves.** As cleanly as can be, across the whole neighborhood of the voxel that moves: light still falls behind, a little less. Across the nearest walls alone: it runs ahead. *My guess that it falls behind with every such rule was wrong.*
- **Not handing it on at all is out.** Light's own top speed would then double while an electron's grows by 3 to 4 per cent. The two are known to agree to better than 6 parts in $10^{20}$.
- **Running ahead is hardly a way out.** Then the ray itself comes apart: iron leaves 16 to 28 Planck lengths, 6 to 10 if quarks run ahead as light does. That is a thin strip above gravity's 12, for a ray at least as heavy as iron.
- **By hand it goes.** Light's slowing has to be brought to nought to 1 part in about 100 to 700 at 12 Planck lengths if the ray was iron, and to 1 part in 100 million if it was a proton. Then voxels of up to 440 Planck lengths are open.
- *Of 25 lines fifteen hold and ten fail. Most of the ten are my picture of the trembling. The numbers for the two ends hold, but not how fast a ray would lose its energy.*

## 2. The picture

![Bars on one scale of voxel widths from 0.1 to 10 million Planck lengths. Gravity on a liquid vacuum: from 12 up, darker from 56 and from 206. The hardest cosmic ray where light falls behind: up to 0.3 to 2.6 for an iron nucleus, 4 to 34 if it was as heavy as lead. Where light runs ahead: up to 16 to 28 for iron, 6 to 10 if its quarks do so too. With the slowing set to nought by hand: up to 440 for a proton and 30,000 for iron. A dashed line marks the voxel of the examples, 3.5e-29 m, at 2 million](2026-12-23_spherical-voxel-working-scripts/onesize/out/sizes.png)

*Calculated, not measured. A voxel $3.5\times10^{-29}$ m wide, the one used for examples on this branch, is 2.2 million Planck lengths. For it the slowing would have to be nought to 1 part in $3\times10^{12}$ even for iron. That such voxels are far too coarse for this ray was known since section 9PD.*

## 3. Does light fall behind?

The pace of a wave of wave number $k$ is its top speed times $1-b\,(ks)^2$, with $s$ the width of a voxel. $b$ over nought: short waves fall behind.

### At rest

| foam | light | of it lent by the short waves | plain wave | next term, with the fourth power |
|---|---|---|---|---|
| liquid, 60 foams of 24 to 64 voxels | **0.0266** (foams 0.0220 to 0.0304, single waves 0.016 to 0.046) | 0.39 (0.33 to 0.45) | 0.0382 | 0.0037 |
| more even, 36 foams | **0.0145** (0.0139 to 0.0151) | 0.18 | 0.0316 | 0.0003 |
| Kelvin's, in good order | 0.0103 to 0.0145, by direction | | 0.029 to 0.034 | |

The number does not move with the size of the box, from 24 to 64 voxels.

### On a liquid that trembles

For an inertia of 0.9 to 3 beats over $c^2$ each voxel sways by 0.23 to 0.17 of its width in each direction, at a rate of 10.3 to 5.6 $c/s$. When it moves, its walls and seams change under the wave. $b$ at three inertias, liquid:

| what happens to the wave's values when a voxel moves | 0.9 | 3 | 12 |
|---|---|---|---|
| nothing: they stay on wall and seam | +0.048 | +0.041 | +0.033 |
| handed on by the least change, counted in energy | −0.216 | −0.075 | −0.007 |
| handed on across the nearest walls, the best such rule | **−0.125** ± 0.006 | **−0.040** ± 0.002 | +0.003 |
| handed on across the whole neighborhood, the best such rule | **+0.006** ± 0.002 | **+0.018** ± 0.001 | +0.023 |
| *a plain wave, handed on by rooms* | −0.002 | +0.019 | +0.031 |

![Slowing b against the inertia of one voxel from 0.9 to 12. Not handed on at all: 0.048 falling to 0.033. Voxels at rest: 0.027. Handed on across the whole neighborhood: 0.006 rising to 0.023. Handed on only across the nearest walls: from minus 0.125 rising to 0.003](2026-12-23_spherical-voxel-working-scripts/onesize/out/slowing.png)

- **What a rule has to do.** An even electric field and an even magnetic field have to come out even again. A rule that does both exists, by an identity: what the lines at a voxel sweep over equals what the seams of its walls sweep over. With such a rule the trembling leaves light's top speed alone, to 2 parts in $10^7$ and better the longer the wave.
- **What is left over takes off, and never adds** (section 3 of the test note). So a rule can only push $b$ down from its value at rest. *A perfect rule would leave it there:* $b=+0.027$ (*by argument*). The best rule that reaches across the whole neighborhood takes 0.020 off at an inertia of 0.9, the best one across the nearest walls 0.15.
- **The reach.** *Nearest walls:* a line takes only from triangles of its own four-voxel block. *Whole neighborhood:* from every triangle of the blocks that meet at the moved voxel, some two widths across. Both were fitted on nine directions and tried on three others: the same to 1 per cent.
- **The same on all three foams.** Nearest walls, 0.9 and 3: more even foams −0.084 and −0.029, Kelvin's −0.074 and −0.027. Whole neighborhood: +0.005 and +0.010; +0.002 and +0.007.
- **It takes little to spoil a clean rule.** Beside the best wide one, a change at random of 3 to 20 per cent of the least change's size turns the sign at 0.9.
- **And a clean rule for long waves is not all one could ask.** One that spares the *short* waves in place of the long ones, so that a voxel moves as lightly as it can, runs ahead even across the whole neighborhood: at 0.9 on all three foams, at 3 on the liquid.
- **Nothing found so far says which rule the vacuum has.** That is the open question here.

### What it says of a voxel's inertia (*partly added after*)

Light itself lends a voxel an inertia, the more the rougher it is handed on. In beats over $c^2$; on uneven foams by the mean of the inverse, for the plain mean grows without end there (walls that nearly vanish count without limit).

| rule | Kelvin's | more even | liquid |
|---|---|---|---|
| held | 0.91 | 3.5 | 12 |
| least change | 2.6 to 3.0 | 6.8 to 7.5 | 18 to 21 |
| nearest walls: lightest voxel, best for long waves | 1.9, 3.2 | 2.2, 12 | 2.9, 56 |
| whole neighborhood: lightest, best for long waves | 0.003, 0.04 | 0.003, 3.3 | 0.01, 21 |

- **The 0.9 that this branch has used since section 9WC is Kelvin's foam with values held.** Handed on across the nearest walls it is 2 to 3.5 times that, which by the rule of thumb of section 9WC is close to freezing. Across the whole neighborhood it can be next to nothing.
- **With the inertia that light alone lends, both signs come out:** −0.20 to +0.021 on the liquid with the near reach, up to +0.025 with the wide one. So the rule sets the inertia as well, and the inertia is no way to fix the sign.

## 4. The ray's end

Widest voxel, in Planck lengths, on which a ray sheds fewer than ten hard waves of light on its way. Ranges: ways from 300 pc to 10 Mpc, three readings of how rarely a nucleon in a nucleus carries more than its share, and $b$ from +0.0065 to +0.048.

| the ray | 3.2e20 eV | one error lower, 2.26e20 | 1e20 eV, dozens of rays |
|---|---|---|---|
| proton | 0.0009 to 0.0026 | 0.005 | 0.010 to 0.026 |
| helium | 0.004 to 0.014 | 0.03 | 0.04 to 0.14 |
| iron | **0.34 to 2.6** | 5.1 | 3.4 to 26 |
| lead | 4.5 to 34 | 67 | 45 to 340 |

- **At 12 Planck lengths such an iron nucleus would not arrive as it did.** It would lose 22 to 53 per cent of its energy in the first meter. Then it sheds more slowly, for the light it gives off falls behind by less. At the end of its way it would have 19 to 46 per cent left, 10 to 23 J of 51.
- **If light runs ahead** (*the ray's own end added after*). The hardest light, 3.7 PeV, would split into three: that allows 500 Planck lengths at $b=-0.01$, 250 at $-0.04$, 140 at $-0.125$. *The ray is stricter.* The glue in it lives on walls and seams as light does and runs ahead as well, so a hard nucleon weighs more than its softer pieces and falls apart. Iron leaves 28 at $-0.04$, 16 at $-0.125$, 12 at $-0.216$. If quarks run ahead alike, 10, 6 and 4. A proton leaves less than 0.02.
- **Without these rays the window is wide open.** The hardest electrons, 2.3 PeV, leave 10,000 to 27,000 Planck lengths, if they do not fall behind themselves.
- **What the ray was, nobody has measured.** Above $10^{20}$ eV no kind is known. One array's showers fit iron best and the other's fit protons with few events.

## 5. Gravity's end

A slide costs at least 2.97 (section 9UD) where gravity's own law has $s^2/16\pi$, with $s$ in Planck lengths. Finer voxels make the vacuum too stiff for gravity as strong as it is.

| what is matched by hand | narrowest voxel |
|---|---|
| sliding, bending and growth, all three | 12.2 Planck lengths |
| bending alone; growth against pull as measured directly, two errors | 56 |
| bending alone; the closest published limit, worked in a theory whose sign is the other one | 206 |
| nothing | none: gravity's waves would not keep pace with light |

New voxels that come in as space grows can only raise this end: their neighbors have to make room (*by head*).

## 6. The verdict

- **By hand,** by the rule fixed beforehand: $b$ goes through nought, and the rule by which light is handed on is the dial. *By the letter,* the least change by itself, my first choice, runs ahead at every inertia, and that alone would have read "a size is left by itself". I do not claim it. Another rule that keeps the same demands turns the sign, and what running ahead leaves is a strip of 12 to 20 at that $b$.
- **Which picture rests on less.** That light handed from voxel to voxel feels their width needs only that light lives on walls and seams. That voxels last and slide past each other needs questions 214 and 220 on top, and gravity's terms matched by hand. *If one has to go, it is the lasting voxels.*
- **The ways that are left:** (1) a number set by hand, to 1 part in 94 to 730 for iron at 12 Planck lengths, 1 in 2,000 to 16,000 at 56, 1 in 27,000 to 210,000 at 206, and a million times closer for a proton; (2) a hardest ray well heavier than iron, with all three terms matched; (3) the strip, if light runs ahead; (4) voxels that do not last and mark no state of rest. Then nothing tells a fast wave from a slow one, $b$ is nought because no wave is the fast one, and gravity's end may go as well (*by head only;* each such net found so far pays another debt, section 9DT).

## 7. The lines

*The older note*

- **Q1463** "on the liquid's foams at rest light falls behind at short waves in every single foam, by b = 0.018 to 0.045 in the mean, and a plain wave by 0.03 to 0.10" **Holds.** 0.0220 to 0.0304 and 0.0337 to 0.0419, 60 foams.
- **Q1464** "between a fifth and four fifths of light's slowing there is lent by the short waves, and is what a foam that changes quickly can take away" **Holds.** 0.39, by foam 0.33 to 0.45.
- **Q1465** "trembling raises the top speed of all three waves; with light's own spring and drag, 95 beats/s2 and 0.9 beat, the square of a plain wave's goes up by 0.2 to 0.7 and of light's by 0.2 to 1.0" **FAILS for light.** It goes up by 3.2, a plain wave's by 0.37, an electron's by 0.06 to 0.09. *Over a half, so a rough guide only.*
- **Q1466** "and not alike: light's gain differs from a plain wave's by over a tenth of it, and an electron's is under half of light's" **Holds.**
- **Q1467** "at an inertia of 3, the heaviest voxel with which light alone is still a liquid, trembling takes away between a tenth and three quarters of light's slowing, and light still falls behind" **FAILS.** With values held the slowing grows, from 0.027 to 0.041. Light does still fall behind.
- **Q1468** "gravity's end: at least 200 Planck lengths with bending alone matched by hand, at least 11 with all three terms; the ray's end, with light falling behind as found: at most 4; so no size is left" **Holds, as it says, where light falls behind.** 206, 12.2 and 2.6.
- **Q1469** "to leave a size at gravity's lower end by hand, light's slowing has to be brought to nought, to 1 part in 50 or closer of what is found if all three terms of gravity are matched as well, and to 1 in 10,000 or closer with bending alone, if the ray was iron; if it was a proton, a further 10,000 times closer or more" **Holds.** 1 in 94 to 730 and 1 in 27,000 to 210,000; a proton a million times closer.
- **Q1470** "if light runs ahead instead, by b = -0.01, the highest light seen, 3.7 PeV, leaves sizes up to 0.5 to 2e-31 m, so a size is left" **FAILS in its number.** Falling into a pair leaves $1.5\times10^{-31}$ m, but splitting into three $8\times10^{-33}$ m, and the ray itself less than $10^{-33}$ m.
- **Q1471** "the top speeds of light and an electron would have to be set equal by hand to 1 part in 10^19 or closer on a liquid, where a foam at rest gives them equal by itself but for light's noise" **Holds** (*arithmetic*). An electron may be faster by $2.5\times10^{-20}$ at the most, light by $5.6\times10^{-20}$. *That is for values held.* Handed on without a flaw the top speeds stay where they are.

*Handing light on*

- **Q2553** "with light's fields handed on by the least change that keeps an even electric and an even magnetic field even, trembling leaves light's top speed alone to 1 part in 100,000, and a plain wave's as well if it is handed on by the change of rooms" **Holds.** To 2 parts in $10^7$ at a wave number of 0.01, and falling with its square and more; a plain wave's to 5 parts in $10^6$.
- **Q2554** "handed on so, light still falls behind at every inertia from 0.9 to 3, by b = 0.005 to 0.03 in the mean over the liquid's foams; trembling takes off between a tenth and two thirds of its slowing at rest" **FAILS.** It runs ahead. Counted in energy by 0.216 to 0.075. Counted alike there is no steady mean at all (−14 ± 8 at 0.9): walls that nearly vanish rule it.
- **Q2555** "the rule's freedom does not turn the sign: least change counted in energy, in place of least change counted alike, moves b at an inertia of 0.9 by less than a factor of two, and it stays over nought" **FAILS.** The rule's freedom does turn the sign. That is the main finding.
- **Q2556** "the inertia that light itself lends a voxel is less when its fields are handed on: 0.1 to 0.6 beat in place of some 0.9; with that inertia alone light still falls behind" **FAILS.** On Kelvin's foam 2.6 to 3.2 in place of 0.91. With the wide reach it can be less, down to next to nothing.
- **Q2557** "a plain wave, handed on, falls behind at every inertia from 0.9 to 3, by 0.01 to 0.09" **FAILS at the light end.** −0.002 at 0.9, 0.008 at 1.5, 0.019 at 3.
- **Q2558** "a sloppy rule can make light run ahead: added at random, with the even fields still exact, it takes a change once to five times as large as the least one to bring b to nought at an inertia of 0.9; so what fixes the sign is how well light is handed on, and not the liquid" **FAILS in its number, and its last clause is right.** The least change is past nought by itself. Beside the best wide rule 3 to 20 per cent of its size is enough.

*The two ends*

- **Q2559** "the hardest cosmic ray, 3.2e20 eV, as an iron nucleus, leaves at most 0.2 to 3 Planck lengths with the slowing found, and at most 6 if it had one error less energy; as a proton under 0.003" **Holds.** 0.34 to 2.6, 5.1, 0.0026.
- **Q2560** "if the hardest rays were nuclei as heavy as lead: at most 3 to 40 Planck lengths, and at most 80 with one error less energy" **Holds.** 4.5 to 34, 67.
- **Q2561** "rays of 1e20 eV, of which there are dozens, leave at most 2 to 30 Planck lengths as iron and under 0.03 as protons" **Holds.** 3.4 to 26, 0.026.
- **Q2562** "gravity's end: 12 Planck lengths at the least, with all three of gravity's terms matched by hand; with bending alone matched 56, by the direct measurement of growth against pull at two errors, and 206 by the closest published limit; with nothing matched no size at all" **Holds** (*arithmetic*, on section 9UD's number).
- **Q2563** "so no size serves both: with bending alone matched not for any nucleus up to lead at the energy given, and with all three matched not for iron or anything lighter; only nuclei well heavier than iron would leave one" **FAILS in part.** Right where light falls behind (lead 34, iron 2.6). Where it runs ahead iron leaves a strip, 12 to 28.
- **Q2564** "by hand, if the ray was iron: light's slowing has to be brought to nought to 1 part in 50 or closer of what is found at 12 Planck lengths, 1 in 1,000 or closer at 56, 1 in 10,000 or closer at 206" **Holds for the slowing at rest:** 1 in 94, 2,000 and 27,000 at the kindest. *Of the least slowing found,* 0.0065, a quarter of that.
- **Q2565** "with that set, the next term, which goes with the fourth power, leaves sizes up to 300 Planck lengths or more even for a proton, so a size is left then" **Holds.** 440 for a proton, 30,000 for iron.
- **Q2566** "if light ran ahead instead, by b = -0.01, splitting into three leaves sizes up to 500 Planck lengths, so a size is left, but not the 0.5 to 2e-31 m of Q1470" **Holds.** 499. *The ray itself, which I had not thought of, leaves 20 to 56 if iron.*
- **Q2567** "without cosmic rays the window is open: the hardest electrons seen, 2.3 PeV, leave sizes up to 5,000 Planck lengths or more with light's slowing as found, for an electron that does not fall behind itself" **Holds.** 9,900 to 26,900.
- **Q2568** "an iron nucleus of 51 J on voxels of 12 Planck lengths would shed most of its energy as light within a metre: 51 J in, 51 J out, no gap" **FAILS in its number.** 47 to 78 per cent is left after a meter, 19 to 46 at the end of its way. The books close all the same.

## 8. Energy ledger

- **Light that falls behind or runs ahead:** in nothing, stored only its own energy, out nothing. A trembling voxel takes a share of the wave and gives it back. Nothing is lost while the liquid is quiet.
- **An iron ray on voxels of 12 Planck lengths, light falling behind:** *in* 51 J, *stored* nothing, *out* 28 to 41 J as hard light on the way and 10 to 23 J still in the nucleus when it arrives. *Light running ahead,* past the strip: 51 J in, 51 J out as softer pieces of the nucleus. **No gap.**
- **The trembling holds** 8 to 15 beats a voxel, half in the swing and half in the spring: 7,600 to 13,900 J at $3.5\times10^{-29}$ m, 1.3 to $2.5\times10^9$ J at 12 Planck lengths. *In:* nothing. *Out:* nothing, it is the lowest state. **Not paid by anything found.** Like light's noise it belongs to the resting level, of which gravity is taken to read only the changes (*Grant's* assumption).
- **Handing an even field on costs nothing:** the same field in the same room, before and after. What a flawed rule stirs up is lent and comes back within a beat, as the inertia of section 3.

## 9. What it does not show

- **How a field is really handed on when a voxel moves,** or when two voxels lose their wall. The rules here are chosen for what they do, not derived.
- What a sum beyond the second order gives. Voxels tremble by a fifth of their width, and with values held the sum is far out of its depth.
- Sways that belong together. Each voxel sways by itself here, with one spring, 95 beats over $s^2$ (section 9UE).
- An electron that is handed on. Only its held top speed was worked. Quarks' own slowing.
- That there are voxels. That voxels which do not last leave gravity as it is.

## 10. For *Grant*

- **The model needs one more number set by hand here, or a rule that says how a moving voxel hands light on.** It counts as "set by hand" on the scorecard and not as a pass.
- *Next, on record:* **what sets how light is handed on?** If the least reflection rule of question 300 holds for it as well, light is handed on as cleanly as can be, and it falls behind. Then nothing is left for iron without the number set by hand.
- **Nothing here waits on *Grant*.**

## 11. How it was checked, and what slipped

- **The sum:** against one trembling voxel and two waves with all their states kept (0.6 per cent); its quick end against plain matrices of the whole foam, for every rule and for the electron (0.002 to 3 per cent).
- **Light at rest:** the independent check's figures on Kelvin's foam to all their digits, and 1/24 on cubes (0.0415 for light on cubes shaken by a thousandth, 0.04167 for a plain wave).
- **The rules:** even fields stay even to $10^{-11}$. What a real wave misses falls with its wave number. The best rule found by one big table and by conjugate gradients: the same to 6 digits. The held drag on Kelvin's foam gives section 9WC's 0.91 again.
- **The two ends:** the shares inside a proton read back from the published limits add up to 0.0053, where the source has 0.0055. For iron the check of section 9PD has 2 to 14 times $10^{-36}$ m at $b=0.056$ to 0.083; my program has 4 to 15.
- **What slipped.** (1) I had kept the smallest walls off nought at a hundred thousandth of a voxel's store. A few of the liquid's walls lay under that, and even fields were not kept even there; the check on the top speed showed it. All runs were made again with a floor a thousand times lower. (2) The wide rule fitted on three directions served those three and no others. (3) I had an iron ray shed nearly all its energy within a meter, for I had taken its first rate for the whole way. Followed down it keeps about half, and that sank Q2568.
- Nobody else has read it.

## 12. Scripts and sources

Scripts and outputs in `research/2026-12-23_spherical-voxel-working-scripts/onesize/`. oz_all.sh runs all of it, some five minutes on four cores: oz_ident.py (the identity), oz_check.py (the checks), oz_rest.py (at rest), oz_moving.py (held, least change), oz_best.py and oz_spare.py (best rules), oz_sloppy.py, oz_top.py (top speed), oz_drag.py (inertia), oz_electron.py, oz_ends.py (the two ends), oz_lines.py (these verdicts), oz_picture.py, with oz_lib.py under them.

Branch sections 9PD, 9UD, 9UE, 9WB, 9WC, 9WE, 9DT, 9LA. The independent check of section 9PD.

*Published:*

- Hardest rays: 320 (+92 −94) EeV and 244 ± 29 (+51 −76) EeV, kind unknown. Over 100 EeV: [19 events at one array](https://arxiv.org/pdf/2605.19553), [showers up to 100 EeV that fit iron at the other](https://arxiv.org/html/2504.11985v3), [whether the two hardest were heavier than iron](https://arxiv.org/pdf/2611.00205).
- [Hardest light, 3.7 PeV, and what it says of light that runs ahead](https://arxiv.org/pdf/2611.14028).
- [Limits on slower and faster light from a hard proton, and the shares of its parts](https://arxiv.org/pdf/hep-ph/0404196) (Gagnon and Moore).
- Growth of space against gravity's pull: [direct, 1.011 ± 0.018](https://arxiv.org/pdf/2407.15553), [closest limit, 0.0035](https://arxiv.org/pdf/2005.14705).
- [Sound in liquid helium runs ahead at short waves](https://arxiv.org/pdf/2012.09067).
