# If the boundary differs from place to place: what light and the electron would do, and how much difference measurement leaves room for. Definitions and tests

**Date:** 2026-12-24, 23:33Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Six lines, numbered on from Q239. **None is worked at this commit; section 5 says what is known or expected.** Paper only: levels of waves on fixed surfaces, arithmetic, and published measurements. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the electron's wave and light on the voxels' surface. *Where:* bulk, with the surface changing slowly or at random from place to place. *How fast:* from long waves to the fastest that have been measured. *How strong:* small signal. *Depends on our net:* the two lines worked on the surface are for the four-port net; the limits are not.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight, and the equality of the two top speeds.
**Put in by hand:** the two-part wave with spin tied to motion, what light is on the surface, and every difference from place to place that is tried here.
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script.

---

## 1. What is asked

*Grant*, typed at 22:01Z, about how voxels might differ from place to place: "What if they don't, and it's just the boundary conditions that differ?" This step takes that up. If the boundary differs, what would light and the electron do, and what has been measured?

He has not chosen this step. It is the one recommended on the card of 22:13Z, worked while he is away; it is paper work and can be dropped.

## 2. What can differ

The boundary has four numbers that can change from one place to the next without cutting or joining it:

| What differs | What it moves |
|---|---|
| the mean bend | the electron's weight, and not light |
| the sheet's store | light's speed, and not the electron |
| the speed along the surface | the electron's top speed |
| the spacing, with the rest held | light's speed, as the square root of the spacing |

**Patches.** Regions of a given width that differ at random by a given share. Three widths matter: smaller than the wave, larger than the wave, and as large as a galaxy.

## 3. The rules used

- **Patches smaller than the wave** scatter it. *Standard:* light is turned out of its path once in a length $6\pi/(4\delta^2a^3k^4)$, for speeds that differ by $\delta$ in patches of width $a$. *By head,* an electron near its top speed is scattered by differences of its weight once in $2\pi/(\mu^2a^3k^2)$, with $\mu$ the difference in rest energy over $\hbar c$. The first grows as the fourth power of the wave number and the second as the square.
- **Patches larger than the wave** bend its path, each by about $\delta$. Many of them turn it by $\delta\sqrt{L/a}$ over a way $L$. This blurs a picture as long as the patches are narrower than the beam, about $10^7$ m for the widest telescopes.
- **The electron averages the bend.** In the long-wave description a bend $h(z)$ is a rest rate that differs along the way. Where it changes over less than the electron's own length, only its average is left.

## 4. The surface used

The plain formula of the four-port net, with its level let vary along one cube axis: $c_0+c_1\cos(2\pi z/\ell)$. How the mean bend goes with the level was taken from even films beforehand:

| Level | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 |
|---|---|---|---|---|---|
| Mean bend | 0.072 | 0.146 | 0.224 | 0.310 | 0.406 |

From that table alone the long-wave description gives these levels, *worked by script before this note was fixed*. They are what the surfaces themselves are then held to:

| $c_0$ | $c_1$ | Length, cube edges | Mean bend | Bend runs from | to | Lowest level expected | Next |
|---|---|---|---|---|---|---|---|
| 0.15 | 0.15 | 2 | 0.110 | 0.000 | 0.224 | 0.106 | 0.540 |
| 0.25 | 0.25 | 4 | 0.189 | 0.000 | 0.406 | 0.128 | 0.330 |
| 0.00 | 0.25 | 4 | 0.000 | -0.185 | 0.185 | 0.000 | 0.301 |

## 5. Known or expected before the tests

- *On record here:* patches of one voxel at $5\times10^{-28}$ m may differ in light's speed by $1.9\times10^{-13}$ at most (Q631). So the first half of Q242 is known.
- *From memory, not looked up:* the electron's weight against the proton's has been found alike to about one part in $10^7$ in a galaxy some seven billion light-years off, and to about one in $10^8$ in clouds of our own. Q244 is largely known.
- *From memory:* the top speeds have been found equal here on Earth to about one part in $10^{15}$, and at the Crab Nebula to $2.45\times10^{-20}$.
- *By head:* stored electrons of 104.5 GeV live for hours, a way of some $6\times10^{12}$ m. That holds random differences of the bend to about $4\times10^{-11}$ of the voxel's scale at $5\times10^{-28}$ m. The electron's own bend is $4\times10^{-16}$ on that scale.
- A wall between regions of opposite bend carries waves without weight. That is *standard* for such a wave along a line; the surface could still spoil it.

## 6. The lines, fixed before any is worked

Levels are in surface speed over voxel radius $R$; wave numbers in $1/R$.

- Q240: "the electron averages the bend: on the surface whose level is 0.25 + 0.25 cos over four cube edges the lowest level at the middle is 0.128 to 5 per cent, a third under the mean bend; on the one with 0.15 + 0.15 cos over two edges it is 0.106 to 5 per cent"
- Q241: "a wall where the bend changes sign: on the surface whose level is 0.25 cos over four cube edges the lowest level is under 0.01 and the next is 0.301 to 5 per cent, and at a wave number of 0.1 along the wall the lowest is 0.067 to 5 per cent"
- Q242: "light: patches one voxel across, at 5e-28 m, may differ in light's speed by less than 1e-12, and patches of any width from 1e-22 m to 1e7 m by less than 1e-18"
- Q243: "the electron's weight, voxel by voxel: stored beams hold random differences of the bend to between 1e-11 and 1e-10 of the voxel's scale at 5e-28 m, which is more than ten thousand times the electron's own mean bend"
- Q244: "the electron's weight, region by region: against the proton's it is alike to one part in a million or better in a galaxy more than five billion light-years off, and to one in ten million or better within our own"
- Q245: "the spacing: if it alone differed the two top speeds would part by half the relative difference, and the equality measured here and at the Crab Nebula holds the spacing at the two places alike to one part in 1e13 or better"

**What each outcome would show.** If Q240 and Q241 hold, the slow differences of the boundary act on the electron as a rest rate that differs along the way, and nothing finer is needed. If Q242 to Q244 hold, the boundary is very nearly the same everywhere, by measurement and not by choice. If Q243 holds, the electron says little about single voxels, since it averages over so many.

## 7. What is left out

One variation of clocks and light from place to place is measured, near masses. Whether the boundary carries it is the gravity step, which Grant set aside. It is named here where a limit meets it and not worked.

## 8. Sources

From the branch:

- `research/2026-12-24_the-boundary-alone-carries-the-results-how-it-connects-gives-lights-two-waves-symmetry-gives-one-speed-every-way-the-electrons-weight-needs-its-shape-and-of-the-inside-light-tells-only-that-one-side-is-open_result.md`:49: "The weight is the mean bend to 0.003,"
- `research/2026-12-24_a-melted-skin-does-not-keep-a-black-hole-black-by-itself-a-medium-that-stands-still-loses-nothing-and-is-in-good-order-is-a-mirror-and-one-of-the-three-has-to-give_result.md`:74: "carried light at speeds that differ by more than two parts in $10^{13}$, light of 2.5 PeV"
