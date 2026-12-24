# Spin one-half and exclusion as black boxes: what must the ports do? Definitions and tests

**Date:** 2026-12-24, 15:35Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Six lines, numbered on from Q154. **None is worked by script at this commit; section 4 says what is known by head, which is most of it.** Paper only: symmetry counts, levels of fixed nets, hops of two units on a small star, static sums, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the wave at one contact, and the order of hops at one voxel. *Where:* bulk, the same at every voxel. *How fast:* near one operating frequency. *How strong:* small signal for spin; whole units for exclusion. *Depends on our net:* the numbers do; the sorting needs only ports that a voxel's turns carry into each other.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, spoken, machine-transcribed, 15:25Z: "Okay, let's pursue this same analysis, but for these." *These* are spin and exclusion. Recorded just before as his words, in speech and not checked: "What other ways can we look to do something similar with exclusion and spin? By treating it as a black box."

So: say what a voxel's ports have to do for each, with nothing assumed inside. In the black box of this morning both were put in: a port passed a wave of two parts, and the sea was filled one unit to a level.

A colleague's leads, to be checked: that for defects a swap of two can equal a full turn of one, so that one sign might bring the other; and that a charge bound to a quantum of circulation is a known way to both.

## 2. Two tests that can be made at the ports

- **The turn test, at one contact.** Turn a voxel about the axis of one of its contacts by a third of a turn. The other three ports change places, and this one stays. Do it three times and everything is back. Does the wave at that contact come back as it was, or upside down? Upside down is spin one-half. *What it measures:* how much turning the wave carries about the contact's own axis. Whole units come back
  upright, half units upside down.
- **The swap test, at one voxel.** Send one unit out by one port and bring another in by a second. Then do it in the other order. If the two results differ by a sign, two units that change places come back with a sign, and no two can share a state. That is exclusion. The branch found this rule on 22 December: two hops count opposite, by their order, exactly when their contacts share a voxel.

Neither test asks what is inside.

## 3. The waves that can meet

As in the black box step, a wave that moves needs a mode that is open and a mode that is shorted at one frequency, and the two have to be coupled by a step along the net. What the modes are depends on what each contact passes:

| At each contact | Turning about its axis | Modes of a voxel |
|---|---|---|
| one number | none | 1 + 3 |
| two parts, sideways, as light has | one unit, either way round | 3 + 3 + 2 |
| two parts, as this morning | half a unit, either way round | 2 + 2 + 4 |
| one part | half a unit, one way round only | 2 + 2 |

## 4. Known by head before this note was fixed

- **The turn test at one contact settles spin for the whole voxel,** since three third-turns are one full turn (*bookkeeping*).
- **One part with half a unit is not enough,** I think. It can hold two pairs of levels, but the pair that would make one speed in every direction needs both ways round.
- **The same trick gives light.** With sideways parts, one set of three open and the other set shorted has the pattern of light's own equations: two sideways waves at one speed. The two lengthwise ones do not move at first order.
- **On like lines the two speeds are not alike.** By head, light runs at a half and the electron at a third of the speed of a plain line along a contact.
- **Neither sign brings the other at the ports.** One can write down a medium with either, both or neither.
- **But the electron's form asks for exclusion.** Its two modes both store a positive amount (every resonance rises), so there are levels below the meeting, and they have to be full. Without exclusion the units all drop into the lowest level. *Standard:* this is Pauli's argument.
- **A charge with a whirl round it.** From 22 December: a charge near a pole, the end of a whirl, has both signs, but it carries the pole and is far too heavy. A pair with no net pole has no half unit, so a closed loop of whirl does not help.
- **Open:** whether the one-part wave really fails; the two speeds; how far the sea falls without exclusion.

## 5. The lines, fixed before any is worked by script

- Q155: "the turn test: for ports that pass a wave with no turning, one unit or half a unit about the contact's axis, a full turn of the voxel flips the sign of every wave at its ports exactly when three third-turns about one contact flip it at that contact, which is for the half unit only"
- Q156: "one part is not enough: with one part at each contact, carrying half a unit or one and a half about its axis one way round, no pairing of an open and a shorted mode gives four parts with one speed in every direction, the speeds differing between directions by more than 5 per cent, while two parts, one each way round, do give it"
- Q157: "light by the same trick: with two sideways parts at each contact, one set of three modes open and the other set shorted gives exactly two waves each way at one speed in every direction, crosswise, and two lengthwise that do not move at first order"
- Q158: "the two speeds: with equal slopes in all modes light runs at one half and the electron at one third of the speed of a plain line along a contact, so nothing at the ports makes the two alike and one of them has to be set"
- Q159: "the swap test: on a star of one voxel and its neighbors two units exchanged by hops through three ports come back with a minus sign exactly when hops through two ports of one voxel count opposite by their order, and this holds with the half unit and without it, so that all four combinations of spin one-half and exclusion exist and at the ports neither brings the other"
- Q160: "why the electron needs exclusion all the same: in this morning's medium at a swap of 1 and a leftover of 0.01 the half-full sea is the lowest state only with exclusion; without it every unit falls to the lowest level, more than 3 hops a unit below the sea's average, and no electron is left"

**What each outcome would show.** Q156 failing: spin one-half with a single number at each contact, and half of what is put in would go. Q157 holding: electron and light are the two simplest two-part waves a contact can pass, half a unit and one unit about its axis. Q158 failing with equal speeds: light's speed as the electron's top speed would be explained. Q159 failing: exclusion would come free
with spin.

**What it cannot show.** Why a contact would pass half a unit of turning. A lead for that, by head and not worked: a voxel held by its contacts cannot undo one full turn but can undo two, so a sign for one full turn is *allowed* there and not forced.

## 6. Sources

From the branch:

- `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md`:37: "are made in, exactly when their contacts share a sphere."
- `research/2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md`:45: "A pair with no net pole has no half unit."
- `research/2026-12-24_the-voxel-as-a-black-box-open-to-one-mode-and-shorted-to-another-at-one-frequency-gives-exactly-one-electron-whatever-is-inside-and-nothing-at-small-signal-holds-the-balance_result.md`:46: "each port passes a wave of two parts"
- `research/2026-12-24_defects-in-a-four-port-net-no-missing-voxel-slip-or-whirl-is-the-electron-but-a-port-turned-the-wrong-way-makes-a-pair-of-opposite-whole-charges-heavy-until-shared-over-the-net_result.md`:21: "A whirl carries no charge, and nothing in the net protects it."

