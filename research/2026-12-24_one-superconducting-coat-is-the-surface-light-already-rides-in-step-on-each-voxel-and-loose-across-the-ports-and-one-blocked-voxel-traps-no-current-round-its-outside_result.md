# One superconducting coat with a break in it: yes, it is the surface light already rides, in step on each voxel and loose across the ports; one blocked voxel traps no current round its outside, so the current belongs on the center's own skin

**Date:** 2026-12-24, 04:55Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level. Paper only: counts of independent loops on a fixed net, one small circuit, one rate. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_one-superconducting-coat-over-every-voxel-and-port-with-a-break-in-it-is-that-the-surface-light-rides-and-can-a-break-trap-a-turn-definitions-and-tests_prereg.md`
Prereg-commit: `2bb508046100d452ae45bf1acbd6731a3c86c786`

**Tags.** *Kind:* a kept phase on the voxels' skins and across their ports. *Where:* the whole net with a few voxels blocked. *How fast:* at rest. *How strong:* full scale.
*Depends on our net:* the four-port net, as his working assumption has it.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the grain bound $d<5\times10^{-28}$ m.
**Labels.** *Grant*: his words. *Standard*: textbook, from memory. *Mine*: un-audited.

---

## 1. The answers

*Grant*, 04:47Z: "Like, are we just saying the same thing?" **Yes, for the most part.** The lossless surface that light rides and the superconducting skin can be one coat, in two states.

| where | state of the coat | what it does |
|---|---|---|
| on each voxel's own surface | in step | gives the voxel its one angle, which the model already has; can keep whole turns round its ports |
| across the ports, in empty space | loose | lets light and charge pass; light stays free |
| across the ports, if in step everywhere | would be one continuous superconductor | **stops light**, as a superconductor does |

So the skin is not a new ingredient. It is the inside of the one angle each voxel already has, looked at closely. Nothing has to be switched at the electron's voxel, because every voxel's own skin is already
in step. *Mine:* what is still added is that the phase may turn round a port on that skin.

*Grant*, 04:49Z: "for a soliton to form, it would have to be a discontinuity in that. Something has to break that surface of superconduction. To cause recirculation." **A break is needed, and the place matters.** One blocked
voxel cannot trap a current that runs round its outside: in a solid the loop slides off it. The break that works is at the ports themselves: a turn on the center's skin that its neighbor's skin does not
share. That is a mismatch of phase at the port, it is what shuts the port to charge, and the turn is kept because the port is a hole. A break lets a current be kept. It does not start one.

## 2. The lines

- Frozen (Q69): "one break: with a single voxel blocked every closed path through open ports is still a sum of six-rings, so in a coat that is in step all over a single blocked voxel traps no turn round itself" **Holds.**
- Frozen (Q70): "a closed loop of breaks: blocked voxels in a closed loop do trap a turn once the net can pass through the loop; no loop of six does it, and some loop of twelve or fewer does" **Fails.** No loop of six does, and no loop of twelve or fewer does either. One of fourteen does.
- Frozen (Q71): "lossless is not enough: round a ring of loose ports no steady current runs and nothing stays trapped; round a perfect conductor with no kept phase any amount of flux stays, not whole units; only a skin in step keeps whole turns" **Holds** (textbook).
- Frozen (Q72): "one coat, two states: a voxel's own skin in step with loose ports between voxels leaves light free and keeps whole turns round the ports on each voxel's own skin, so nothing has to be switched at one voxel; the coat in step across the ports as well, everywhere, gives light a rest rate, and to stay under the measured bound of 10^-18 eV the ports would have to be weaker than 10^-70 of the grain's own level" **Holds.** The first half is carried from the step with one angle on each voxel; the strength is $1.6\times10^{-76}$.

## 3. What was found

**One break (Q69).** The net of 432 voxels in a repeating box has 864 six-rings, and every closed path is a sum of them. With one voxel blocked that is still so.

**A closed loop of breaks (Q70).** Every loop of voxels up to twelve long was tried, by shape: 1 of 6, 1 of 8, 3 of 10, 7 of 12 voxels. None traps a turn, because none leaves the net a way through. *Added after:* the outline of four six-rings
round one contact, fourteen voxels, does trap one. That is a small closed vortex ring with a blocked core. It would cost some fourteen locks, and the last result's lock costs about $10^{15}$ electrons.

**Lossless is not enough (Q71).** The current that a steady push drives round a ring of loose ports falls to nothing as the push gets slower, since each port passes it only through a capacitor. A perfect conductor keeps whatever flux it
had. Whole turns need a kept phase.

**In step everywhere (Q72).** Light would have a rest energy of $7.9\times10^{19}$ eV at a port strength of one $\hbar c/d$. To pass under $10^{-18}$ eV the ports' hold would have to be under $1.6\times10^{-76}$ of that. So empty space is loose across
its ports, for any purpose here.

## 4. What is not shown

What starts a circulation. That the phase may turn round a port. Whether a loose port next to a blocked one stays loose.

## 5. Sources

- `research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md`:71: "| a sphere with its angle | an island with a phase | | exact |"
- `research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md`:127: "Light is free and Coulomb's law holds. So the vacuum is not in step."
- `research/2026-12-24_a-locked-center-with-four-neighbors-trapped-turns-can-shut-it-exactly-the-caught-charge-is-pointlike-the-neighbors-keep-three-ports-open-and-a-constant-pressure-sets-a-size-but-locks-no-voxel_result.md`:50: "Turns shut a port (Q60, Q61). Give a contact a rim, and let the phase turn by a different whole number on its two sides."

