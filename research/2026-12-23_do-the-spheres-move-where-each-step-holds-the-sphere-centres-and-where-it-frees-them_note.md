# Do the spheres move: where each step holds the sphere centres and where it frees them

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. A note on the branch's own
steps. Nothing is computed. Hypothesis level. Nothing here is a ruling.

**Tags.** Kind: an assumption, traced through every step. Where: every sphere of the
medium. How fast: this turns out to be the point (section 4, way C). How strong: any.
Depends on our net: no; the question is the same on any net.

**Labels.** *Grant*: his words. *Standard*: textbook. *Exact*: a count or a definition.
*Mine*: my argument, unaudited.

## 0. In plain words

**Yes, it is an assumption, and it has been a different one in different steps.** Every
step about light either held the sphere centres still or left the spheres' positions out
of the model altogether. The bulk-to-shear step freed them, because a strain *is* the
centres shifting. No one model on the branch does both.

**It was seen early and not settled.** The first derivation found the two-wave result
only with the centres held and wrote that down as a debt. Freeing the centres was put to
Grant on 2026-12-21 as one of three ways on; he chose another (a pattern at each contact).
That took the centres out of the model without anyone ruling on whether they move.

**Could it change the bulk-to-shear result?** It depends on which of three things "move"
means (section 3). Held instead of free: there is then no bulk or shear stiffness to
compare at all. Free and moving on their own instead of following the average strain:
that was not assumed on the five nets; it was solved for, and the result stands. Free
and unevenly packed: that is what lifts the ceiling in the published packings.

## 1. His words

*Grant*, spoken (machine-transcribed; may be misheard), 2026-12-23:

- 16:02:43Z: "Do the spheres move? Question mark."
- 16:02:54Z: "Sounds like this might be somewhere where we're making an assumption."
- 16:03:04Z: "And could that change the last results of the voltage shear modulus?" (read
  here as: of the bulk-to-shear modulus).

At 16:04:02Z he chose "Where uneven packings give 2" on the next-step question. That
reading had been begun as the recommended choice and is in
`research/2026-12-23_bulk-twice-shear-in-uneven-packings-what-published-simulations-give_note.md`.

## 2. Step by step: what was allowed to move

"Held" means each sphere's centre stays where the net puts it. "Free" means it may shift.
"Not in the model" means the step has no variable for where a sphere is.

| Step | Centres | Turning | What the step's own note says |
|---|---|---|---|
| Derivation 1, small-signal waves | both tried | free | free: always three long waves, one of them push-pull (fails for light); held, turning only, on srs: two sideways waves, the near miss |
| Derivation 1, second attempt (nets with no hand) | held | free | turning only |
| Derivation 2, first bend | held | free | "with centres held" in its pass rule |
| Derivation 3, far field of a winding | held | free | "Centres held; rolling contacts; linear throughout." |
| Derivation 4, turning lock, paper and the one run | held | free | "Centres held. As everywhere on this medium." |
| Stock-take of derivations 1 to 4 | names the debt | | holding the centres "pins every pattern to its site"; freeing them offered as way B |
| Contact-pattern medium, every step from 2026-12-21 to 2026-12-23 (waves and charge count, the lock, whole turns, one angle on each sphere, spin one-half, the sign, ring signs, a spin on each sphere, the big ratio, a ring that slips, what could hold a pattern) | not in the model | not in the model, or an angle or spin put on the sphere | "The spheres' positions do not enter this model at all." |
| The electron's object; the cage of seven round one; what picks one pattern | held | free (each sphere's frame is its orientation) | the arrangement of centres is fixed in the scripts; not stated as an assumption in the notes |
| The cage with rolling contact | both tried | free | held: exact for a turn of any size; free: the lock survives for the cage taken alone |
| What a locked cage can store | both tried | free | held: four kept states, each pressing on the hold; alone: none |
| Roll and agree together | held | free | "with centres held" in its tests |
| A trapped wave on the inner voxel | held | none | cage spheres rigid and still; the wave is on a surface |
| Bulk twice shear, the five nets | free | free | each sphere "free to shift and to turn"; its own motion solved for |
| Bulk twice shear, uneven packings (reading) | free | free | published packings of pressed beads |

So: light, charge, the lock and the cage were all worked with the centres held or absent.
Only the first derivation's failing case, two of the cage steps and today's two notes let
them shift.

## 3. Three things "move" can mean, and what each does to the bulk-to-shear result

1. **Held or free.** *Exact:* a strain is a shift of the centres. If they are held, the
   medium has no stiffness of its own against squeezing or shearing, and "bulk twice
   shear" says nothing about it. The result needs them free, and says so in its second
   assumption (Sources). This is the assumption he pointed at.
2. **Following the average strain, or moving on their own.** The ceiling of 5/3 belongs
   to following. On the five nets this was *not* assumed: every sphere's own shift and
   turn was solved for. On the three nets with one sphere to a cell they follow the
   average because the net's evenness leaves them nothing else to do. On diamond and srs
   they do move on their own, and that is in the figures. So freeing the spheres further
   cannot change the result on those five nets; there is nothing left to free.
3. **Regular or uneven.** In an uneven packing each sphere sits differently and moves
   differently, and the shear stiffness drops well below what the average strain gives
   while the bulk does not. This is what lifts the ceiling in the published packings.

**What he was answered, checked.**

- "For light we've held the centres fixed and let the spheres only turn or carry a
  pattern, because free centres gave a third push-pull wave." Right, by the table. In
  the contact-pattern medium the positions are simply absent, which is the same
  assumption left unsaid.
- "For bulk and shear stiffness the centres have to shift a little." Right, and *exact*.
- "The ceiling holds only where each sphere moves with the average strain." Right.
- "With spheres free to shift on their own ... there is no ceiling." Right for uneven
  packings. One precision: on the two regular nets where spheres do shift on their own,
  the ratio in single directions also has no ceiling (srs with no grip has no shear
  stiffness at all), yet with the net the same in every direction it is 2/3 or less.
  What lifts the ceiling for a medium the same in every direction is own motion
  *together with* unevenness.
- "Its ceiling rests on exactly that assumption." Not quite. Held-or-free is one
  assumption and following-or-not is another. The result on the five nets rests on the
  first (centres free), on regular nets, on equal rigid spheres and on small strain. It
  does not rest on the second.

## 4. One model has to say which (*mine*)

Three ways a single model could answer, and what each costs. None is chosen here.

- **A. The centres never move.** Something outside holds them, or a sphere's place is not
  a physical variable. Light, charge and the cage stand as worked. The medium then has no
  stiffness of its own, bulk twice shear has no meaning for it, and gravity has to come
  from something else (item 9 of the program, not reached).
- **B. The centres move freely.** The medium then has a bulk and a shear stiffness and
  carries its own waves: always three, one of them push-pull, wherever a sideways wave
  exists at all (Sources). At bulk twice shear the push-pull wave is 1.83 times faster
  than the sideways ones. If the sideways ones are light or gravity's waves, the faster
  one has to be accounted for; nothing observed travels faster than light.
- **C. It depends on how heavy the centres are.** If a sphere is heavy to shift and
  light to turn, a wave of turning passes with the centres hardly moving, as if held,
  while a steady load still shifts them. "Held" is then the heavy limit of "free", and
  both sets of results could belong to one medium. The cost: the material's own
  shift-waves would be slow, far slower than light, and gravity's waves are observed to
  travel at light's speed (*standard*; the 2017 neutron-star measurement, to about one
  part in $10^{15}$, from memory and not retrieved today). So they could not be those
  slow waves, and the stiffness ratio would show only in slow or steady gravity. By
  head; not worked.

## 5. Asked of Grant

1. Do the sphere centres move: never (A), freely (B), or heavily (C)? Or is a sphere's
   place not a physical thing at all?
2. If they move freely: is the faster push-pull wave accepted, as the corpus accepts it,
   or must something remove it?
3. If they never move: where does the stiffness ratio that gravity is said to need live?

## 6. Limits

- A reading of the branch's own notes. The contact-pattern steps after the first are
  classed by the first one's statement and by what their variables are; they were not
  each re-read line by line for this note.
- Spheres are rigid in every step. Whether a voxel itself gives (changes shape or size)
  is a further assumption, not looked at here.
- Way C is by head.

## Sources

- `research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`:26: "**If the sphere centres can move, there are always three long waves, not two.**"
- same file :44: "It needs the centres held. With three point contacts per sphere and the centres free, the"
- `research/2026-12-21_derivation-03-far-field-of-a-winding_result.md`:366: "- Centres held; rolling contacts; linear throughout."
- `research/2026-12-21_derivation-04-turning-lock_result.md`:131: "- **Centres held.** As everywhere on this medium."
- `research/2026-12-21_what-derivations-1-to-4-require-of-the-medium_note.md`:85: "**R5 against held centres.** Holding the centres removes the push-pull wave and pins every"
- same file :127: "- **B. Free the centres**, with something other than holding them to remove the push-pull"
- `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`:428: "6. **Centres.** The spheres' positions do not enter this model at all. Whether that removes"
- `research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_result.md`:54: "5. **The lock survives when the centres are free.** Seven round one, taken alone in"
- `research/2026-12-23_what-a-locked-cage-can-store-a-contact-that-re-seats-and-what-is-kept_result.md`:42: "2. **With its centres held it keeps four states, and each one presses on the hold.** No"
- `research/2026-12-23_a-trapped-wave-on-the-inner-voxels-surface-what-the-cage-picks-and-what-it-does-not_result.md`:344: "Contacts are points. The cage spheres are rigid and do not carry the wave."
- `research/2026-12-23_which-packing-gives-bulk-twice-shear-the-moduli-of-touching-spheres-on-five-nets_prereg.md`:46: "- **G2. The spheres.** Equal spheres of diameter $d$, each free to shift and to turn (six"
