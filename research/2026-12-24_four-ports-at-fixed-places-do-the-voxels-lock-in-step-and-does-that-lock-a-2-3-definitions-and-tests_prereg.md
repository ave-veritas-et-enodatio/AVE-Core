# Four ports at fixed places: do the voxels lock in step, and does that lock a (2,3)? Definitions and tests

**Date:** 2026-12-24, 04:09Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Five lines, numbered on from Q34. **None is worked at this commit.** Paper only: counts, a static
response, sums over fixed arrangements, a list of single changes each with its cost. No engine, nothing stepped in time, nothing relaxed, no file on `main`
edited, no claim minted.

**Tags.** *Kind:* which way each voxel sits. *Where:* one contact, then a patch of any width. *How fast:* at rest. *How strong:* small signal for
Q36; full scale for the rest. *Depends on our net:* yes, on the four-port net (diamond) with the twisted background; one clause of Q37 is on ours.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the electron's weight, the grain bound $d<5\times10^{-28}$ m. **Dials of the
medium:** the contact's grip on twist $K$, at its least value from line Q23; the hold $P$ of a port on its contact.
**Labels.** *Grant*: his words. *Standard*: textbook, from memory. *Mine*: un-audited. *Bookkeeping*: could not have failed.

---

## 1. His words

Asked whether a voxel's ports are fixed places on it, he said at 04:03Z on 2026-12-24 (spoken, machine-transcribed): "Are these ports in phase space
or real space? Either way, I think. Fixed makes sense." Taken as his answer to question 43 and as the working model from here. He did not say
whether the fourth port is open (question 42).

**Real space or phase space (*mine*).** Real: a port is a place on the voxel's surface, where it touches a neighbor. What it does to the
other space is to thin it out. A smooth voxel may be turned any way; one with four fixed ports may sit in only twelve ways.

## 2. Definitions

**Port.** One of four places fixed on a voxel, at the corners of a regular tetrahedron. A contact is made port to port.
**Seat.** A way of turning a voxel that puts its four ports on its four contacts. **Calm:** every contact at its own rest twist of 120 degrees.
**Off by.** The turn that would bring a contact from where it is to its rest.
**Hold.** The cost $\tfrac12P$ times the square of a small turn away from a seat. **Strict seats:** the hold so large that only seats occur.
**Cost of a contact off by an angle.** $K(1-\cos)$ of it, as on this branch; Q38 asks for less than that.

## 3. Known or worked before this note was fixed

- By head, Q35: the twelve turns of a tetrahedron are none, eight thirds and three halves.
- By head, Q36: $d\sqrt{2K/3P}$. At $P=4\times10^{-26}K$ that is $4\times10^{12}d$, against $8\times10^{14}d$ for the electron's length. That the reach is
  $\hbar c$ over the waves' rest energy is an identity for waves at light's speed.
- By head, Q37: axes of a tetrahedron and of a flat three-pointed star. *Standard.*
- By head, Q38: along a cube axis every voxel of diamond has two contacts forward and two back. So the foremost voxel of a finite patch has at least two calm
  neighbors. Putting it in the calm seat saves at least as much there as it costs behind.
- By head, Q39: 6 and 8 $K$; and three in twelve turns about a contact make a half turn, so 12 in 44.
- **No lean:** the last clause of Q39.

## 4. The lines, fixed before any is worked

- Q35: "seats: with four fixed ports a voxel has twelve seats; beside a calm neighbor one of the twelve costs nothing, eight are a third of a turn off and three a half turn; so the whole net has twelve calm arrangements, and the levels of a charge that rides are the same in all twelve; about one contact the ports allow three steps of 120 degrees and cost the same for each, so the ports give the steps and the contact's own twist picks which one"
- Q36: "reach: with a hold P a small turn of one voxel fades over d times the square root of 2K/3P, within 3 per cent for holds of 0.05 and 0.02 of the grip, read between 4 and 10 diameters; at the hold of 4e-26 of the grip that takes the soft waves away this is under 1/100 of the electron's length at the coarsest grain; to reach the electron's length the hold must be so weak that the waves' rest energy, for waves at light's speed, is no more than the electron's own"
- Q37: "two and three: a whole turn made of equal steps from seat to seat about one axis is either two half turns, about three axes, or three third turns, about four axes, and nothing else, and each brings a spin-half back reversed; a voxel with the three flat ports of our net has the same two counts and no others, so the pair two and three does not tell the nets apart"
- Q38: "nothing finite is locked: with strict seats and a cost that depends only on the angle off and is for a half turn no more than twice that for a third of a turn, any finite patch of wrong seats in a calm net can be undone one voxel at a time from an edge with no step that costs, so the seats hold no finite pattern, a (2,3) among them; shown step by step for the (1,1) and the (2,3) knot rounded to seats on at least 3000 voxels"
- Q39: "a wrong seat: one voxel in a wrong seat costs 6 or 8 grips by the cosine law, more than 10^16 electrons at the least grip; and of the 44 contacts of the eleven wrong seats 12 stand at exactly half a turn, where the short way round has no answer, at least one of them in every wrong seat"

**How much of it is a test.** Q35 and Q37 are bookkeeping once seen. Q36 I expect. Q38 I believe I have shown by head; the listing checks it. The last
clause of Q39 is open.

**What each outcome would show.** Q38 holding: fixed ports lock the background harder but do not make a lock for the electron. Q38 failing: some patch
is held, and its shape would be the first held thing on this branch that is not a count. Q39's last clause holding: the rule for a charge's sign,
the short way round, is incomplete with fixed ports and needs one more statement.

**What it cannot show.** What makes a port. Whether the fourth is open. Anything on a hold that is neither weak nor strict.

## 5. Not done here

Whether a charge is caught by a wrong seat. Patches that fill half of space. No run, no engine.

## 6. Sources

The corpus:

- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/finkelstein-misner-spin-half-derivation.md`:60: "the rotation group of the K4 tetrahedral lattice is $T = A_4$, order 12"

Carried from the branch:

- `research/2026-12-24_the-three-extra-waves-do-not-kill-the-twist-a-charge-that-rides-its-voxel-feels-none-the-oldest-light-leans-against-free-ones-and-four-fixed-ports-take-them-away_result.md`:95: "- *So ports fit.* If a voxel touches only at four places fixed on it"
- `research/2026-12-24_the-three-extra-waves-do-not-kill-the-twist-a-charge-that-rides-its-voxel-feels-none-the-oldest-light-leans-against-free-ones-and-four-fixed-ports-take-them-away_result.md`:101: "- *With ports the twist comes in steps.* Each voxel has twelve ways to sit and nothing between."
- `research/2026-12-24_the-three-extra-waves-do-not-kill-the-twist-a-charge-that-rides-its-voxel-feels-none-the-oldest-light-leans-against-free-ones-and-four-fixed-ports-take-them-away_result.md`:100: "need be only $4\times10^{-26}$ of $K$ at the coarsest grain."

