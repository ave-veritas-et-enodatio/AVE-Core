# A three-phase voxel cancels the first and second tie between the electron's halves and leaves the third. The neutral current. Result

**Date:** 2026-12-25, 22:03Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` · **Lane class:** result note, paper only, nobody else has checked it. Test note with eleven lines (Q1678 to Q1688): commit `567c367`. Scripts and outputs: `2026-12-23_spherical-voxel-working-scripts/neutral/`.
**Whose idea.** *Grant's,* typed on 2026-12-25 at 21:39Z: "think through neutral current from single phase supplies, the harmonics cancel right?" and "that could explain the weak coupling for the electron".
**Outcome.** All eleven lines hold. That says less than it sounds: the size for the smoothest pattern and its slow-down were worked by hand before the lines were fixed. New by script are the window-shaped patterns, the longer rows, the walls of Kelvin's foam and the law that picks three phases.
**Added 22:41Z the same day: marked as out for the weights.** The cancelling stands. But a tie strong enough to give the weight slows its own particle, the only way out needs a match between beat and wall that has to be put in, and the definition of time does not bring it. See `2026-12-25_a-pattern-at-rest-always-slows-its-own-particle-and-only-walls-that-act-once-a-beat-as-short-as-they-are-wide-slow-none_result.md` and `2026-12-25_once-a-beat-comes-with-the-definition-of-time-but-the-length-of-the-act-does-not-so-the-third-harmonic-is-out-for-the-weights_result.md`.
**Added 2026-12-26, 02:32Z: a second reason.** The windows are laid here on smooth space, and I had not named that as an input. The pattern is the same at every voxel. So if each half has only one place in a voxel, an electron at rest meets $2x(1+\omega+\omega^2)=0$ and has no other wave to go to. Then no number of crossings gives it weight. The cube of the swing needs in-between waves of 7.7 beats, finer than a voxel. See section 4 of the corrected note `2026-12-26_a-voxel-that-lasts-can-tell-its-own-next-beat-from-a-neighbor-three-nets-in-good-order-can-not-and-one-of-them-pays-two-debts-of-three-and-spoils-gravitys-waves-and-what-makes-a-space-is-the-mark-that-spoils-one-top-speed_result.md`.

## In short

1. **The form works.** In a neutral with three balanced phases the fundamental cancels and the third harmonic adds. The same happens to a tie that picks up 0, 120 or 240 degrees at a window that faces along x, y or z. One crossing cancels exactly, two cancel exactly, three arrive in step.
2. **The tie then goes as the cube of the voxels' swing.** The electron needs a swing of 0.065 to 0.075 beats, some 7 per cent. Its 111 dB shrink to 23 dB. The small number is made larger, not explained: nothing here says why 7 per cent.
3. **It needs three phases, not two.** With plus and minus the third cancels together with the first.
4. **Kelvin's foam can hold three phases in balance,** and a simple law picks them: the three axes inside a voxel push each other apart at least two thirds as strongly as neighbors at a corner do.
5. **Muon and tau** would need swings of their own, 0.39 to 0.44 and 1.0 to 1.1 beats.
6. **The heaviest price is the top speed.** The pattern slows the halves by up to 0.011 times the square of the swing. Electron, muon and tau then need three separate trims, to 1 part in 5e14, 2e8 and 1e6.
7. **The two partner halves are not helped.** They stay weightless.

![Three phases](2026-12-23_spherical-voxel-working-scripts/neutral/out/neutral.png)

## Words

**Phase of a wall:** an angle that a wall adds when it turns a left half into a right one. It is fixed in place. **Step:** one such crossing. **Swing** $x$: root mean square of the tie in beats (5.64e12 GeV at a spacing of 3.5e-29 m, Planck's constant is an input). **Labels:** winding 1 carries the weak label on both halves, winding 2 on neither, the middle crossing carries the 174 GeV field. Measured inputs: the weights over 174 GeV, 2.94e-6, 6.07e-4 and 1.02e-2.

## 1. What cancels and what adds (Q1678, Q1681 hold)

The electron's left half sits in winding 1, its right half in winding 2: left 1, right 1, left 2, right 2. From end to end that is three crossings.

Suppose two things. The law does not care about the absolute phase, so a tie of $n$ steps turns by $n\alpha$ when all phases turn by $\alpha$. And a move of the pattern carries each phase into the next. Then the average tie has to be equal to itself turned by $n\cdot120$ degrees. So it is zero unless $n$ is a multiple of three, at every order.

| Tie | On the pattern |
|---|---|
| one step (three-phase) | under 1e-15 |
| two steps | under 1e-16 |
| three steps | $C\,x^3$, power 2.999 |
| three steps, plus and minus only | under 1e-18 |

| Pattern | $C$ |
|---|---|
| smoothest | 0.0098 |
| three axes inside each voxel | 0.0070 |
| square windows, four shapes | 0.0071 to 0.0105 |

Second way: a sum over the pattern gives the same to four digits (for the thinnest windows 0.0071 instead of 0.0065, there the first way has too few waves).

A weight joins a left half to a right one, so the number of crossings has to be odd. What can add is the 3rd, the 9th, the 15th. That is the engineer's own row for loads without even harmonics.

**Two conditions, said plainly.**
- If the law itself prefers three directions of phase, a direct tie is allowed too, at full strength, and nothing is gained. It has to be blind to the absolute phase.
- The phases have to be frozen in place. In a real neutral the third harmonic is still an alternating current, and its mean in time is zero. A weight is a steady thing.

## 2. Is there a reason in the foam? (Q1679, Q1680 hold)

- **Voxels:** no. Four voxels meet at a corner and all touch. Three phases can not be all different there, so at most half of the seams are balanced (reached by 8 of 27 regular orders).
- **All walls:** yes in Kelvin's foam. Squares at 0, six-sided windows at 120 and 240 in turn: all seams are balanced. But the two sorts of window are not equal, so this balance is not protected. By area 16 per cent is left over. It needs windows with an even number of sides, so a foam with five-sided ones can not have it.
- **The square windows alone:** yes, and protected. The turn by 120 degrees about a body diagonal carries x to y to z. The three comes from the three directions of space.
- **What picks it:** neighbors at a corner that prefer to be opposite give plus and minus voxels (−6 against −3 a voxel, in units of that preference). If the three axes inside one voxel push each other apart by more than two thirds of it, 0, 120 and 240 lies lowest, in all 60 searches at each of three strengths. That push is put in.

## 3. What electron, muon and tau need (Q1682, Q1683 hold)

| | Swing, middle tie = field × swing | Swing, middle tie = field at full strength |
|---|---|---|
| electron | 0.065 to 0.075 | 0.017 to 0.020 |
| muon | 0.39 to 0.44 | 0.24 to 0.29 |
| tau | 0.99 to 1.13 | 0.99 to 1.21 |

They can not share one swing on a longer row. With 3, 4 or 5 windings every weight that appears goes as $x^3$: the halves in between are weightless at rest, and the three-step tie joins those first. So each particle needs windings and a swing of its own. With three windings no half is left over, but then there are three particles of one weight, and one of them carries the weak label on the wrong half.

## 4. The Higgs measurements (Q1684 holds, by argument)

If the swing is the voxels' own, the weight goes with the first power of the 174 GeV field. A ripple of the field then moves it one for one. Measured: tau 0.95 give or take 0.12, muon 1.14 give or take 0.25. That fits. If the field also made the swing, the weight would answer four times as strongly, and that is out by some 11 and 25 uncertainties. For the electron nobody has measured it. The textbook gives one for one as well, so this is no support.

## 5. The price: top speed (Q1685 holds)

The halves run slower by 0.006 to 0.011 times $x^2$, the same in all directions to $10^{-14}$.

| | Slower by (smoothest) | Measured to run as fast as light to about | Trim by hand |
|---|---|---|---|
| electron | 5.0e-5 | 1e-19 | 1 part in 5e14 |
| muon | 1.7e-3 | 1e-11 | 1 part in 2e8 |
| tau | 1.1e-2 | 1e-8 | 1 part in 1e6 |

So the neutral trades one small number for three fine trims. That is a worse bargain unless something slows everything alike. The general rule behind it: a pattern that ties at the cube shows up in the speed at the square.

## 6. The rest (Q1686 to Q1688 hold)

- **Misfit.** Phases off by an angle tie halves one step apart, by 0.15 to 0.55 times swing times angle. To stay under the electron's weight the angle has to be right to 2e-15 to 8e-15. So the balance must come from a move of the pattern. That is the same demand as for plus and minus.
- **A new weightless wave.** If the law is blind to the absolute phase, all phases can turn together at no cost. That wave grips the electron with 4e-15 to 2e-14 at 3.5e-29 m. Red giants allow 1.3e-13 to 1.6e-13. It passes, by a factor of 6 to 40. If quarks took part as well there are sharper tests, not worked here.
- **Partners.** Right 1 and left 2 are one step apart. They stay weightless at every order. A direct tie in the middle would give them some 174 GeV, and that is out as well (Higgs measurements, earlier step).
- **Trembling** of the phases lowers the swing that counts. It does not undo the cancelling.

## 7. Energy

- **In and out:** nothing flows once the pattern stands.
- **Stored:** at a swing of 0.07 beats the filled waves would lie lower with one sign everywhere by some 0.0005 to 0.01 beats, that is 0.5 to 9 J a voxel. The two preferences have to give at least that. The electron's own 511 keV sits in the three-step tie.
- **What pays for the gap:** not worked. Both preferences are inputs.

## 8. What this does not say

Not that voxels have such phases. Not why the swing is 7 per cent. Not that the foam is Kelvin's: a loose foam has five-sided windows and no turn that carries x to y to z, and there the balance is only as good as chance. The hand of the order (0, 120, 240 or 0, 240, 120) was not followed any further. The mechanism itself is known: a small tie as a power of a swing, held off by a phase count, is the idea of Froggatt and Nielsen (1979). New here is only what plays the phases.

## The eleven lines

| Line | Result |
|---|---|
| Q1678 | holds |
| Q1679 | holds |
| Q1680 | holds; new: a push inside the voxel above two thirds picks three phases |
| Q1681 | holds: 0.0098; 0.0070 to 0.0105 |
| Q1682 | holds |
| Q1683 | holds; also because six steps join two left halves |
| Q1684 | holds, by argument |
| Q1685 | holds |
| Q1686 | holds: 2e-15 to 8e-15 |
| Q1687 | holds: 4e-15 to 2e-14 |
| Q1688 | holds |

## Sources

- Neutral current: Electrical Contractor, "Triple play" ("the triplen harmonics are additive"), and the general article on harmonics in electrical power.
- Top speeds of electron, muon and tau against light: Altschul, hep-ph/0610324 (1e-15, 1e-11, 1e-8). The electron's 1e-19 is from the Crab, as in the notes before.
- Red giants: Capozzi and Raffelt, arXiv 2007.03694 ("$g_{ae} < 1.6 \times 10^{-13}$", 1.3e-13 with omega Centauri).
- Higgs answers of tau and muon: earlier step of this branch (9HE).
