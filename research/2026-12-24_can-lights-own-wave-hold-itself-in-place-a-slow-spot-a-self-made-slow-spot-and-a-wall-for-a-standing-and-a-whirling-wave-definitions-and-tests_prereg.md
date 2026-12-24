# Can light's own wave hold itself in place? A slow spot, a self-made slow spot, and a wall, for a standing and for a whirling wave. Definitions and tests

**Date:** 2026-12-24, 20:05Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Six lines, numbered on from Q215. **None is worked by script at this commit; section 4 says what is expected by head.** Paper only: ringing rates of fixed shapes, one equation along a radius, least values of fixed functions, closed forms. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* light's own wave, held in one place. *Where:* a pattern about as wide as the electron's own length, some $10^{15}$ voxels, so the medium counts as smooth. *How fast:* one steady frequency. *How strong:* small signal outside the trap; inside it whatever the trap needs. *Depends on our net:* no.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the electron's weight. The electron's measured life is used as a test.
**Put in by hand:** that the wave in the trap is one quantum of light; in the wall lines, that a wall exists at all and what it costs.
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, by a tap at 20:00Z: "Try to trap light's own wave". The card said: on paper, with tests fixed first, I check whether light can hold itself in place on this surface under his rule that waves slow under strain. A go-ahead for this step on paper, not a ruling.

It follows from the last step. Of six reasons for the electron's top speed to be light's, one passed: that the electron is light's own wave, held in place. *Grant* had put it so himself at 19:08Z: "it's just a trapped standing wave, right?" Nothing there showed a trap.

An earlier step (12-23, a store that gives way) asked whether a field can hold a pattern by itself. Its finding on strength stands and is not worked again: the level at which the medium would have to give way, for a pattern that weighs one electron, is far below what measurement allows. What it left open was whether an oscillating pattern exists at all. That is asked here first.

## 2. The three ways to hold a wave

1. **A slow spot.** Light is slowed inside a round region, by some factor, however that came about. This is a lens or a glass bead: light goes round inside by reflection.
2. **A self-made slow spot.** The wave slows itself where it is strong, by *Grant's* rule that waves slow under strain. Outside it is weak, and the medium is as it always is.
3. **A wall.** Beyond some level the medium lets no wave through at all, as blocked ports would. The wave rings in a closed box. The wall costs something to keep: either so much for each bit of volume inside, which is an even push from outside, or so much for each bit of wall, which is a tension like a soap film's.

Two kinds of wave are tried in the box: a **standing** wave, whose electric part swings along one axis, and a **whirling** wave, whose pattern turns about the axis and carries one whole unit of spin.

## 3. How each is worked

- **The slow spot:** the exact ringing rates of a round bead whose electric store is raised and whose magnetic side is left alone, as on the matched surface. The bead slows light by the factor $n$; the *lowest wave* is the one of lowest rate. *Q* is $2\pi$ times the number of cycles in which the energy falls by the factor $e$.
- **The self-made spot:** one steady frequency, a round pattern, one number for the field (*mine*, simpler than light, which has two directions of swing). The field turns rather than swings, so there are no overtones to lose energy to; that is the kindest case. *Strength* $S$ is the extra store in the middle over the ordinary store. The store grows as the square of the level, $1 + f^2$, or by a rule that levels off at half speed, $1 + 3f^2/(3+f^2)$. The equation is solved from the middle outward and the tail is read off. *Tail* is the outside level times distance and wave number, over the level in the middle; for a weak wave it is 1.
- **The wall:** the box is a perfect reflector. The wave holds one quantum, so its energy is Planck's constant over $2\pi$ times its rate. The wall is slow against the wave and feels the push averaged over a cycle. The total is the wave's energy plus the wall's cost, at the best size for each shape. Shapes are round ones flattened or stretched along the axis. *Axis ratio* is length along the axis over width.
- **Inertia:** how the total answers a slow push of the whole trap, with the wall shortened as it moves.

## 4. Expected by head before this note was fixed

- **Slow spot and self-made spot: both leak, and I know why.** The medium has no stopband for light (last result but one). So outside the spot there is always a wave of the same frequency that can carry energy off. *Standard:* outside a patch, a field of one frequency that carries nothing away is nought everywhere. So no slowing by any finite factor closes the trap. Q216 and the main clause of Q217 can hardly fail; the numbers are not known to me.
- The self-made spot's tail can be estimated. Where the field is strong it falls off as distance to the power $-\tfrac23$, and as $-1$ where it is weak, so the tail should be near $S^{-1/4}$: about 0.3 at a strength of 100. So the second clause of Q217 can hardly fail either.
- For a bead the lowest ringing goes roughly as the cube of the slowing. The electron is known to live more than $6.6\times10^{28}$ years (from memory), which is $Q$ above $1.6\times10^{57}$. That would need a slowing near $10^{19}$.
- **The wall, round shape:** the lowest wave in a round box of radius $r$ rings at $2.744\,c/r$ (*standard*). With an even push the best total is $\tfrac43$ of the wave's energy, so total times radius is 3.66 in units of Planck's constant over $2\pi$ times $c$; with a tension $\tfrac32$ and 4.12. Q218 can hardly fail. The first figure is the known bag model's.
- **Flattening.** In a flat round box with an upright rim the lowest standing wave rings at $2.405\,c/$radius however thin the box is. With a rim that tapers, as here, a trial shape gives at most $2.90$. So a thinner box costs less wall volume at no charge in frequency, and with an even push the total can fall to nought. With a tension the flat double disk also beats the round box. In the round box the electric part pulls the poles in and the magnetic part pushes the waist out, so I expect it to start flattening at once.
- **The whirling wave** pushes the poles out instead. I expect it to stretch along its axis at first. From two flat-ended boxes I estimate the gain to be small. A flat disk is still lower for an even push, so any resting shape would be a hollow and not the lowest.
- **Inertia.** With an even push the total moves exactly as a particle does. That is Poincaré's old cure for the electron's missing third (*standard*). With a tension that has no inertia of its own the average is 8/9.
- From that figure Q219's push should end near 0.59 of the round one's and its tension near 0.83, so Q219 is an expected pass.
- **Not known:** the numbers in Q216, whether Q219 falls evenly all the way, and Q220.

## 5. The lines, fixed before any is worked by script

- Q216: "a slow spot: the lowest wave held by a round spot leaks for every slowing from 2 to 100 times; slowed ten times its Q is below 1000; and carried on by the law found there, a life as long as the electron's needs light slowed by between 10^18 and 10^21 times"
- Q217: "a self-made slow spot: with the slowing going as the square of the level, and with one that levels off at half speed, no round pattern of one frequency with a central strength from 0.1 to 100 dies away outside; the least tail found is above 0.001"
- Q218: "a wall, round shape: held by an even push or by a tension there is exactly one best size, with total times radius of 3.66 and 4.12 to 1 per cent"
- Q219: "a standing wave in a wall flattens its own trap: from round to ten times as wide as long the total at its best size falls at every step, for an even push and for a tension, and ends below 0.65 of the round one's for the push"
- Q220: "a whirling wave in a wall: the round shape is not at rest either; with an even push there is a resting shape longer along the axis than wide, by between 1.05 and 2 times, whose total is within 10 per cent of the round one's"
- Q221: "inertia: with an even push the trap's inertia is its rest energy over light's speed squared to one part in a million, whatever its shape and whichever way it is pushed; with a tension that has no inertia of its own it is 8/9 of that on average and differs by direction in a shape that is not round"

**What each outcome would show.** Q216 or Q217 failing: light can hold itself, and the one-wave electron has a trap. Q218 to Q220 holding: a wall can hold light at one size, but a standing wave squashes its own box, and only a whirling one may rest. Q220 failing: not even that. Q221 holding: the tie between the two speeds survives the wall only if the wall is an even push, or has the inertia light's speed asks for.

**What it cannot show.** What would make a wall, or shut ports, at so low a level. Where charge, half a unit of spin and exclusion would come from: a whirling quantum of light carries one whole unit. Whether a resting shape stands against every other change of shape: only flattening and stretching are tried. A ring-shaped trap.

## 6. Sources

From the branch:

- `research/2026-12-24_nothing-in-the-matched-surface-ties-the-electrons-top-speed-to-lights-of-six-reasons-only-an-electron-made-of-lights-own-wave-passes-and-that-wave-brings-no-charge-half-spin-or-sharpness_result.md`:110: "That light can hold itself in place on this surface, at any size."
- `research/2026-12-23_what-could-hold-a-pattern-of-the-electrons-size_result.md`:36: "a pattern weighing about one electron needs a level"
- `research/2026-12-23_a-trapped-wave-on-the-inner-voxels-surface-what-the-cage-picks-and-what-it-does-not_result.md`:179: "with the amount of wave kept, the least energy over the size gives weights"
- `research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md`:29: "Waves slow under strain: yes."

