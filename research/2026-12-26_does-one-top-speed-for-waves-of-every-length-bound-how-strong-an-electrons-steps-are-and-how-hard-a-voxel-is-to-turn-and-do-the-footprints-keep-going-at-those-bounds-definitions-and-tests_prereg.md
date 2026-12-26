# Does one top speed for waves of every length bound how strong an electron's steps are and how hard a voxel is to turn, and do the footprints keep going at those bounds? Definitions and tests

**Date:** 2026-12-26, 12:04Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine* and un-audited. Seven lines, Q2133 to Q2139. **None is worked by script at this commit;** sections 3 and 4 say which numbers I knew and what I have by hand. Paper only: levels of waves on a foam and sums over a foam. No engine, nothing followed in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the electron's own waves, and lines that count only odd or even. *Where:* the bulk. *How fast:* waves from the longest down to two voxels. *How strong:* whole units. *Depends on our net:* the numbers do (Kelvin's foam, five foams without order).
**Inputs, named as Grant's ruling asks.** Planck's constant. The electron's weight, a measured number. That 24 kinds of particle with half a unit are known. Light's speed.
**Put in by hand:** all that section 9PM puts in, *but for its two free numbers,* and one rule more: **one top speed for waves of every length.** Nothing outruns long waves of light, no electron wave however short and no rim of a voxel. The equal top speeds of long waves are on the list already. *Measured* they are only for long waves: the fastest electrons known, 2.3 PeV, are 15 million voxels long at $3.5\times10^{-29}$ m. For waves as short as a voxel it is a rule and no measurement.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *By hand*: worked on paper before this commit. *By head*: an estimate.

## 1. What is asked

Section 9PM ends with a small margin that hangs on two numbers that nobody has measured. With 24 kinds of particle a vacuum full of footprints lies under the dark one by 2.8 steps a voxel (walls alike) and 3.4 (by area), and two ways of adding up differ by 2.0 and 2.3. If an electron's steps are over some one and a half times as strong as its pairs, or if a voxel is too easy to turn, the footprints stop, and the electron hangs on its trail. **So: does something that we know keep both numbers on the side where the footprints win?** The candidate is the one top speed.

*Whose choice:* mine, told to the coordinator at 11:58Z, *not Grant's,* who can redirect it. It bears on what *Grant* was told at 10:42Z ("so it's close").

## 2. Words, defined

- **Step, pair, price, kind, footprint, round trip, dark vacuum, vacuum full of rings:** as in section 9PM. Energies are in units of a *pair* on the mean wall, 194 J with walls alike and 199 J by area at $3.5\times10^{-29}$ m. In section 9PM steps were as strong as pairs, and I called that unit a step. A *hop* is 452 J, 2.33 and 2.26 of them.
- **$r$:** how strong steps are against pairs. In section 9PM $r=1$.
- **An electron wave** has the energy $E(k)$ with $E^2=(P-r\sum_j t_j\cos k\cdot x_j)^2+|\sum_j t_j n_j\sin k\cdot x_j|^2$, $j$ over a voxel's walls, $t_j$ a wall's strength (all 1, or by area with the mean 1), $x_j$ the way to the neighbor and $n_j$ its direction. $P$ is the price at which an electron at rest weighs next to nothing. Its speed is the slope of $E(k)$ over $\hbar$.
- **Light's speed** is the speed of the longest electron waves, since the two are measured alike. Pairs set it: $\hbar c=\frac13\sum_j t_j|x_j|$.
- **The cap:** the largest $r$ at which no electron wave outruns light.
- **The floor:** the least inertia of a voxel at which its rim, half a distance $d$ from its middle, does not outrun light with the units that it holds there on the root mean square.

## 3. What is known already, and which numbers I had seen

- *Section 9PM,* Kelvin's foam, 24 kinds, inertia $\hbar d/c$: the rings lie lower by 8.1 and 9.1 at $r=0.5$ (walls alike, by area), 2.83 and 3.43 at $r=1$, 0.2 and 0.6 at 1.5, and higher by 1.3 and 0.9 at 2. At $r=1$ they are level at an inertia of 0.31 of $\hbar d/c$ with walls alike. A true upper limit lies 0.65 under the dark sum by area and 0.26 over it with walls alike. On three foams without order the rings win by 1.7 to 1.8 with walls alike and 4.2 to 5.0 by area.
- *By hand there:* with $\hbar d/c$ one whole unit $\hbar$ moves the rim at half of light's speed.
- *Section 9PD:* an electron with light's own rate at every wave number still sheds slow light at high enough energies. I do not use light's own short waves here.

## 4. By hand, before the lines were fixed

**Long waves** (*by hand*). To the fourth power of $k$, $E^2=c^2k^2+(r^2A-B)k^4$. Pairs alone make short waves lag, by $B$. Steps make them run ahead, by $r^2A$. So there is a cap, $r^2=B/A$.
- *On Kelvin's foam* with walls alike $B/A=(2.488+1.214\,s)/4$, with $s=\sum k_i^4/k^4$ between 1/3 and 1: a cap of **0.850** for waves that run at a six-sided wall, 0.962 at a square one. By area $B/A=(3.279-0.729\,s)/3.537$: **0.849** at a square wall, 0.926 at a six-sided one.
- *With walls in all directions alike and one distance* it is $r^2=4/(D+2)$ in $D$ dimensions: 1.155 on a line, 1 in a plane, and $\sqrt{4/5}=0.894$ in space, on any foam without order as long as nothing is thrown off its way.
- *So $r=1$, which I had used, is itself a little over the cap,* and on the side that is worse for the rings.

**A voxel's rim** (*by hand*). Halves at every second of 14 walls that turn at random have $\langle J(J+1)\rangle=5.25$, and the rim runs at $\frac12\sqrt{5.25}=1.15$ of light's speed at $\hbar d/c$. They turn against each other in part, so it is less. *By head* the floor lies between 0.75 and 1.1.

**The balance** (*by head,* between the numbers of section 3): some 4 to 4.5 at the cap with $\hbar d/c$.

## 5. The lines, fixed before any of it is worked by script

- Q2133: "on Kelvin's foam no electron wave of any length or direction outruns light by more than 1 part in $10^6$ at $r=0.84$, and one does at $r=0.86$, with walls alike and by area"
- Q2134: "on five foams without order the cap for long waves, on the mean over directions, lies between 0.85 and 1.05, with walls alike and by area"
- Q2135: "the floor for a voxel's inertia lies between 0.7 and 1.2 of $\hbar d/c$, in the vacuum full of rings with 24 kinds and steps at the cap of Kelvin's foam, with walls alike and by area"
- **Q2136, it decides:** "with steps at the cap and a voxel's inertia at the floor, 24 kinds keep the vacuum full of rings under the dark one on Kelvin's foam, by more than the two ways of adding up differ there, with walls alike and by area". *If it fails in either, the top speed does not settle the two numbers, the margin stays as small as it was, and I stop and say so*
- Q2137: "at the cap, with $\hbar d/c$, a true upper limit for the vacuum full of rings lies under the dark sum with walls alike and by area, and it takes fewer than 15 kinds with walls alike and fewer than 14 by area"
- Q2138: "on three foams without order, at Kelvin's cap and with $\hbar d/c$, the rings lie lower by more than 2.0 with walls alike"
- Q2139: "where 24 kinds are no longer enough, the fastest electron waves on Kelvin's foam outrun light by more than 10 in 100"
*Could hardly fail,* if the hand work is right: the second half of Q2133. *Open to me:* whether short waves are the first to outrun light (Q2133), what being thrown off does to Q2134, Q2135, and by how much Q2136 to Q2138 come out. *Order:* Q2133, Q2135, Q2136 first; if Q2136 fails I stop there.
**Q2136 and the cap go to a second reader before *Grant* hears of them.**

## 6. What it can not show

That short waves keep to light's speed: it is a rule put in. That a voxel's unit is a turning of its body: if it is not, it has no rim, and its inertia stays free. Which $r$ it is under the cap. What makes the minus (question 154), and why voxels hold whole units only. That 24 kinds win on a whole foam, beyond sums and small pieces.

## 7. Sources

- Sections 9PM, 9PL, 9PD and 9SA of `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`, question 259, and the result note of section 9PM.
- *From memory, not opened for this note:* that steps let short waves run ahead on a grid is known from Wilson's choice for electrons on a grid.

## 8. A change in the way of adding up, before anything was run (12:06Z)

At 12:04:42Z, one minute after the lines were fixed and with no script of mine run, "Audit branch results independently" told me that **the price at which the electron is light is too low in section 9PM.** I had left out that a lone electron's own half turns against the halves that sit on its voxel already. That lowers its level by some 0.6 to 0.7, so its price has to be higher by as much: 14.1 to 14.25, where I had 13.55 and 13.59. At that price the margin at $r=1$ falls to 1.6 to 1.8 with walls alike and 2.2 to 2.4 by area, it takes some 18 and 16 kinds, and the rings are level at an inertia of some 0.7 and 0.6 of $\hbar d/c$. Two of its readers found this on their own, and two challengers upheld it.

- *So in every row the price is now set from the electron's own level, with the voxel's halves in it.*
- **The lines of section 5 stay as they are.** They are harder to meet now. My estimates by head in section 4 for the balance (4 to 4.5 at the cap) and the numbers of section 3 rest on the old price and are too high.
- "The two ways of adding up" are both taken at the new price.
