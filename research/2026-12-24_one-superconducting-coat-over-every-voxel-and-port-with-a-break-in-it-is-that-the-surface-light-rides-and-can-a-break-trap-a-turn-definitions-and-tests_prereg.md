# One superconducting coat over every voxel and port, with a break in it: is that the surface light rides, and can a break trap a turn? Definitions and tests

**Date:** 2026-12-24, 04:53Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Four lines, numbered on from Q68. **None is worked at this commit.** Paper only: counts of independent loops on a fixed net, one small
circuit, one rate. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* a kept phase on the voxels' skins and across their ports. *Where:* the whole net with a few voxels blocked. *How fast:* at rest. *How strong:* full scale.
*Depends on our net:* the four-port net.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the grain bound $d<5\times10^{-28}$ m.
**Labels.** *Grant*: his words. *Standard*: textbook, from memory. *Mine*: un-audited.

---

## 1. His words

Spoken on 2026-12-24, machine-transcribed. Ideas and questions, not rulings.
- 04:47Z, on whether the lossless skin of the last result is a new ingredient: "What were we talking about carrying the waves on the boundary conditions anyways? Like, are we just saying the same thing?"
- 04:49Z: "Yeah, I guess if in theory you were to say that the surface of all the voxels and the ports connecting them together was all a superconducting material, or flux, that would evenly coat
  every single voxel and port out there, right? So it would be continuous. And for a soliton to form, it would have to be a discontinuity in that. Something has to break that surface of
  superconduction. To cause recirculation."
- Typed, 2026-12-23, 18:20Z, his standing picture of light: "photons on such ride the surface of the voxels, or add constructive interference losslessly to the surface waves of the voxels".

## 2. Definitions

**In step.** A skin on which one phase is kept, so that a current follows from its slope. This is what superconducting means here.
**Loose.** A port that light and charge pass, across which no phase is kept. It passes a slow push through its capacitor only.
**A break.** One or more voxels with all ports blocked, in a coat that is in step everywhere else.
**Trapped round a break.** A closed path through open ports that is not a sum of the net's own six-rings, so it cannot be slid off the break one ring at a time.

## 3. Known or worked before this note was fixed

- By head, Q69: in a solid a path can be slid past a point. *Standard:* a vortex in a superconductor is a line that closes on itself or ends at a surface, and never a point.
- *Standard:* Q71. *Carried,* for Q72: with one angle on each voxel and those angles not in step with one another, light is free; in step all over, light is stopped.
- **No lean:** how many blocked voxels the shortest loop in Q70 needs.

## 4. The lines, fixed before any is worked

- Q69: "one break: with a single voxel blocked every closed path through open ports is still a sum of six-rings, so in a coat that is in step all over a single blocked voxel traps no turn round itself"
- Q70: "a closed loop of breaks: blocked voxels in a closed loop do trap a turn once the net can pass through the loop; no loop of six does it, and some loop of twelve or fewer does"
- Q71: "lossless is not enough: round a ring of loose ports no steady current runs and nothing stays trapped; round a perfect conductor with no kept phase any amount of flux stays, not whole units; only a skin in step keeps whole turns"
- Q72: "one coat, two states: a voxel's own skin in step with loose ports between voxels leaves light free and keeps whole turns round the ports on each voxel's own skin, so nothing has to be switched at one voxel; the coat in step across the ports as well, everywhere, gives light a rest rate, and to stay under the measured bound of 10^-18 eV the ports would have to be weaker than 10^-70 of the grain's own level"

**What each outcome would show.** Q69 holding: his break cannot be a blocked voxel with the current running round its outside. Q72 holding: the skin is not a new ingredient but the inside of
the one angle each voxel already has, and the turns belong on the center's own skin, round its ports.

**What it cannot show.** What starts a circulation. What a skin in step on one voxel is made of.

## 5. Sources

Carried from the branch:

- `research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md`:80: "| spread state / in-step state | insulating / superconducting state of the array"
- `research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md`:127: "Light is free and Coulomb's law holds. So the vacuum is not in step."
- `research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md`:77: "| $\sqrt{J/\rho}$ | plasma frequency: light's rest frequency in the in-step state"

