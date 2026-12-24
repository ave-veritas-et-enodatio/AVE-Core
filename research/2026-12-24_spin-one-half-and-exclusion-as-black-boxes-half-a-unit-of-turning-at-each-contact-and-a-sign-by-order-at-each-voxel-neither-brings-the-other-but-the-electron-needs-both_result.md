# Spin one-half and exclusion as black boxes: spin is half a unit of turning at each contact, exclusion is a sign by order at each voxel, and at the ports neither brings the other, though the electron cannot do without either

**Date:** 2026-12-24, 15:39Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, un-audited. Paper only: symmetry counts, levels of fixed nets, hops of two units on a small star, static sums, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_spin-one-half-and-exclusion-as-black-boxes-what-must-the-ports-do-definitions-and-tests_prereg.md`
Prereg-commit: `dab0565aeda7302b37e75e7177a3597c9f63c84c`

**Tags.** *Kind:* the wave at one contact, and the order of hops at one voxel. *Where:* bulk, the same at every voxel. *How fast:* near one operating frequency. *How strong:* small signal for spin; whole units for exclusion. *Depends on our net:* the numbers do; the sorting needs only ports that a voxel's turns carry into each other.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Put in by hand:** the half unit of turning at a contact, and the sign by order at a voxel.

*Grant*, spoken, machine-transcribed, 15:25Z: "Okay, let's pursue this same analysis, but for these", of spin and exclusion as black boxes. Not a ruling.

## 1. In short

- **Spin one-half can be read off at a single contact.** Turn the voxel about that contact's axis by a third of a turn, three times. If the wave there comes back upside down, everything at the voxel does. That is what half a unit of turning about the contact's axis means, and nothing need be known of the inside.
- **It takes two parts at each contact,** half a unit one way round and half a unit the other. With one part the electron's speed is very uneven, down to nothing along the contacts.
- **Exclusion can be read off at a single voxel.** Make two hops through two of its ports in one order, then in the other. If the results differ by a sign, two units that change places come back with a sign, and no two can share a state.
- **At the ports neither sign brings the other.** All four combinations can be written down.
- **But the electron we have cannot do without exclusion.** Its waves have levels below the working point as well as above, and those have to be full. Without exclusion every unit falls to the lowest level, 3.5 hops below the sea's average, and no electron is left. So exclusion is *required* by the form. It is not *explained* by it.
- **Light is the same trick with a whole unit in place of a half.** Two sideways parts at each contact, one set of modes open and its partner shorted, give light's pattern: two crosswise waves at one speed every way. There is a mark against using it as our light (section 3).

**In circuit words.** Spin is a small-signal property, so it belongs in the Thevenin equivalent. Exclusion does not. A linear box answers two signals by adding them, whatever their order. So exclusion sits in the part of the box that his picture leaves unknown, and it shows only when two whole units meet at one voxel.

## 2. The frozen lines

- Frozen (Q155): "the turn test: for ports that pass a wave with no turning, one unit or half a unit about the contact's axis, a full turn of the voxel flips the sign of every wave at its ports exactly when three third-turns about one contact flip it at that contact, which is for the half unit only" **Holds.** Bookkeeping, as said.
- Frozen (Q156): "one part is not enough: with one part at each contact, carrying half a unit or one and a half about its axis one way round, no pairing of an open and a shorted mode gives four parts with one speed in every direction, the speeds differing between directions by more than 5 per cent, while two parts, one each way round, do give it" **Holds.** The faster wave's speed differs by 60 and 58 per cent between directions, and along a contact the slower one stands still. With both ways round it is 1/3 every way.
- Frozen (Q157): "light by the same trick: with two sideways parts at each contact, one set of three modes open and the other set shorted gives exactly two waves each way at one speed in every direction, crosswise, and two lengthwise that do not move at first order" **Holds.** One half every way, crosswise to rounding.
- Frozen (Q158): "the two speeds: with equal slopes in all modes light runs at one half and the electron at one third of the speed of a plain line along a contact, so nothing at the ports makes the two alike and one of them has to be set" **Holds.** One half and one third.
- Frozen (Q159): "the swap test: on a star of one voxel and its neighbors two units exchanged by hops through three ports come back with a minus sign exactly when hops through two ports of one voxel count opposite by their order, and this holds with the half unit and without it, so that all four combinations of spin one-half and exclusion exist and at the ports neither brings the other" **Holds.** All four combinations, on 50 random settings of the star each.
- Frozen (Q160): "why the electron needs exclusion all the same: in this morning's medium at a swap of 1 and a leftover of 0.01 the half-full sea is the lowest state only with exclusion; without it every unit falls to the lowest level, more than 3 hops a unit below the sea's average, and no electron is left" **Holds.** By 3.48 hops a unit.

**All six hold, and that says less than it seems.** I had worked most of them by head beforehand and said so. Q155 and Q159 could hardly fail: the first is counting and the second follows from the sign rule found on 22 December. Q156, Q157 and Q160 could have failed.

## 3. Spin and light at the ports

| At each contact | A full turn gives | Waves when one mode set is open and another shorted |
|---|---|---|
| one number | upright | none worked here |
| one part, half a unit one way round | upside down | uneven: from 0 to 0.79 of a line's speed, by direction and wave |
| **two parts, half a unit each way round** | **upside down** | **the electron: 1/3 of a line's speed, every way** |
| **two sideways parts, one unit each way round** | **upright** | **light's pattern: 1/2 of a line's speed, every way, crosswise only** |

*A line's speed* is that of a plain line along a contact, with such lines meeting at joints that store nothing. The two speeds were also read off that net directly (*added after*) and agree.

- **The two speeds differ by a factor of 1.5 on like lines.** So the ports do not explain why light's speed is the electron's top speed. One of the two has to be set. This is the same loose end as before, now with a number.
- **A mark against using this as our light** (*added after the lines were fixed*). Light has to reach down to zero frequency. There a box without loss has every mode either open or shorted, so the pair of modes that should be neither has to join a side. Then a third wave moves and the speeds run from 0 to 0.71 of a line's, by direction. Above zero frequency the trick is sound, but such a wave rides on a carrier and is not light as measured. The branch's light still comes
  from the flow rule at the contacts.

## 4. Exclusion at a voxel

- **The sign belongs to the voxel, not to the wave.** With a half unit or with none, the swap gives minus one when hops through two ports of one voxel count opposite by order, and plus one when they do not.
- **A voxel that merely refuses a second unit is not enough** (*by head*). Two hops through different ports then still give the same result in either order, and the swap gives plus one.
- **Published:** units on a net that come in pairs at the ends of a string can have this sign, read off from their hops in the same way. Such units always feel a field of force. So a medium built of parts with no such sign can have it. That is the known way for it to come from the medium, and the branch already leans on it.

## 5. Does one bring the other?

- **At the ports, no.**
- **For a pattern in a continuous field, it can.** *Published:* there a swap of two can be undone into a full turn of one. Our electron is a small wave shared over very many voxels, not such a pattern. So this does not reach it as it stands.
- **With light's speed as a limit and energy above zero, yes.** *Published:* Pauli's argument of 1940 says half units must then exclude. Q160 is that argument acted out on our medium.
- **A charge with a whirl round it** has both, by the work of 22 December, but only if the whirl *ends* there, which is a magnetic pole. It was far too heavy. A whirl that closes on itself gives no half unit.

## 6. What this leaves

The electron's form now rests on two short statements about hardware, and they can be stated without an inside:

1. **A contact passes a wave with half a unit of turning about its own axis, either way round.**
2. **Two hops through different ports of one voxel count opposite by their order.**

*What would have to be true for the first to come from the medium:* a voxel would have to tell one full turn from none, though it looks the same after it. A body held to its neighbors by ties can do that: one turn leaves the ties twisted and two do not (*from memory, not looked up*). So the sign is allowed for a voxel in contact with its neighbors. It is not forced, and this is not worked.

**What this does not show:** why either statement is so; what holds the leftover that sets the weight; anything about size or weight.

## 7. Sources

From the branch:

- `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md`:37: "are made in, exactly when their contacts share a sphere."
- `research/2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md`:45: "A pair with no net pole has no half unit."
- `research/2026-12-24_the-voxel-as-a-black-box-open-to-one-mode-and-shorted-to-another-at-one-frequency-gives-exactly-one-electron-whatever-is-inside-and-nothing-at-small-signal-holds-the-balance_result.md`:19: "Then there is exactly one electron, alike in every direction, whatever is inside."
- `research/2026-12-24_defects-in-a-four-port-net-no-missing-voxel-slip-or-whirl-is-the-electron-but-a-port-turned-the-wrong-way-makes-a-pair-of-opposite-whole-charges-heavy-until-shared-over-the-net_result.md`:21: "A whirl carries no charge, and nothing in the net protects it."

Looked up on 2026-12-24, after the lines were fixed (abstracts or summaries only, not the full papers):

- Pauli, 1940: positive energy requires exclusion for half-integral spin: <https://ui.adsabs.harvard.edu/abs/1940PhRv...58..716P/abstract>.
- Finkelstein and Rubinstein, 1968: for patterns in continuous fields the tie between spin and exchange "follows from continuity alone": <https://scilit.com/publications/908e142f942e1a7c08dd6084d355775c>.
- Levin and Wen, 2003: on a net the sign is read off from the hops, and such units come in pairs and feel a field: <https://arxiv.org/abs/cond-mat/0302460>.
