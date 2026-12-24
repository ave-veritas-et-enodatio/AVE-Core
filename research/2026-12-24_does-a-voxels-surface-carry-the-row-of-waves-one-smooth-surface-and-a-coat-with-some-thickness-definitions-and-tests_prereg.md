# Does a voxel's surface carry the row of waves? One smooth surface, and a coat with some thickness: definitions and tests

**Date:** 2026-12-24, 16:33Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Eight lines, numbered on from Q169. **None is worked by script at this commit; section 5 says what is known by head.** Paper only: patterns on a sphere, levels of fixed nets, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* waves that live on the voxels' surfaces, and what the ports pass of them. *Where:* bulk, alike at every voxel. *How fast:* at rest, near one operating frequency. *How strong:* small signal. *Depends on our net:* the numbers do.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, by a tap at 16:29Z on a card asking for the next step: "Look for the row on the surface". A go-ahead for this step on paper, not a ruling. Two earlier things of his bear on it:

- His ruling of 21 December: the electron is a "Pattern, which can only exists on surfaces of voxels".
- Spoken, machine-transcribed, 04:49Z today: "the surface of all the voxels and the ports connecting them together was all a superconducting material, or flux, that would evenly coat every single voxel and port out there, right? So it would be continuous." An idea, not a ruling.

The last step found that one electron is held light if each port passes a *row* of waves side by side: each keeps to its own place in the row from voxel to voxel, and one hand steps up the row while the other steps down. My lead was that the patterns on one surface, sorted by how many nodes they have, are such a row. This step tests that lead, and then a coat with some thickness.

## 2. The wave on one surface

A two-part wave on a sphere's surface, with its spin tied to its motion along the surface. *Standard:* its levels are $\pm1,\pm2,\pm3,\dots$ in units of (speed over radius), holding 2, 4, 6 ... states each. A pattern is named by its total turning $j=\tfrac12,\tfrac32,\dots$. Two voxels meet at a port, either at a point or over a round patch, and the wave passes there with its spin unchanged.

**What is put in:** that the surface carries such a wave. Half a unit of turning is in it from the start (question 48 of the living document).

## 3. The coat

$n$ sheets, one behind the other, each a surface like the one above. In the even medium's own letters, with $h_p$ its four-port hop, $\tau_z$ the two lowest patterns and $\tau_x$ the spin along the outward direction:

- on sheet $l$: a store $M_l\tau_z$, and the hop $h_p$ through the ports, if the coat runs on through them;
- from sheet $l$ to sheet $l+1$: a step $w\,\tau_z\tau_x$, in which spin outward goes outward and spin inward goes inward, and a leak $c\,h_p$ of the port into the next sheet.

*Touching coats:* only the outermost sheet has a hop. *Continuous coat:* every sheet runs on through every port into its own continuation.

**An assumption, said plainly.** This gives the *surface* a thickness. It says nothing of what lies under it.

## 4. The lead that goes with it

Sheets further out are larger, and a wave on a larger sheet has a lower level, as one over the radius. So the balance between store and ports need not be set at all. **Somewhere in the depth of the coat it is exact, and the wave would sit there.** Q177 tests this.

## 5. Known by head before this note was fixed

- **Q170 by hand, up to signs.** The two patterns with $j=\tfrac12$ are even and odd under turning inside out and have levels $\mp1$. At a point contact they give hops of opposite sign and a swap steered by spin.
- **One sheet has room for one wave of each kind.** At one frequency a wave on a surface has one wavelength, so round a contact there is one wave in and one out for each amount of turning.
- **My lead is in trouble.** Four alike ports have no mark of first degree, which is what would tie each pattern to its neighbors only. Their first mark is of third degree.
- **The step with $w$ alone holds nothing;** the leak $c$ is needed as well, and the balance has to lie within $8c$ hops. With $c=0.1$ and $w=0.5$ I expect the leftover to fall to about 0.46 for each sheet.
- **Not known:** whether the balance point on one sheet gets less sharp with more patterns; how touching coats do; how well the tapered coat holds.

## 6. The lines, fixed before any is worked by script

- Q170: "the medium from the surface: the two lowest patterns of a two-part wave on a sphere, with spin tied to motion, joined at four points with spin unchanged, are the even medium of section 9AG exactly, with two inside states of opposite sign in level and in hop and a spin-steered swap of 1, to 1e-10, once one of the two patterns is counted a quarter turn later"
- Q171: "one sheet, no label: on one sheet with patterns up to j = 7/2 and round patches of 30 degrees at the four ports, nothing but the total is kept both by the wave's own motion on the sheet and by what each port passes, so no place in a row can be named that a wave would keep from voxel to voxel"
- Q172: "my lead: the lowest mark that four alike ports put on a voxel ties the pattern j = 1/2 to 5/2 and 7/2 and not to 3/2, and a point contact joins every pattern to every other with a strength that does not fall as they grow further apart, so patterns sorted by nodes are not a row"
- Q173: "more patterns do not hold the balance: on one sheet with patches of 30 degrees, and patterns up to j = 1/2, 3/2, 5/2, 7/2 and 9/2 in turn, ports made 10 per cent stronger or weaker than the balance leave more than 0.03 of the lowest level every time"
- Q174: "coats that only touch: with a store of 4.2, w = 0.5 and hops on the outermost sheet only, the leftover is over 0.1 hop and changes by less than 5 per cent from 4 sheets to 16"
- Q175: "a coat that runs on through the ports: with a store of 4.2, c = 0.1 and w = 0.5 there is one electron, its leftover falls by a factor between 0.4 and 0.55 for each sheet from 4 sheets to 16, and so 35 to 55 sheets reach the electron's weight"
- Q176: "what the steps need: for c of 0.05 and 0.1, w of 0.25, 0.5 and 1 and stores of 3.4, 3.7, 4.3 and 4.6, the leftover falls by more than ten times from 40 sheets to 120, or is under 1e-12 already, exactly when the store is within 8c of 4; otherwise, and always at c = 0, it changes by less than a third"
- Q177: "the coat finds its own balance: with c = 0.1, w = 0.5 and a store falling as one over radius from 5.4 at the innermost sheet to 4.0 at the outermost, 48 sheets leave under 1e-6 hop; and with every store raised or lowered by 2 per cent it is still under 1e-6, while one hand's place in the coat moves by more than a sheet"

**What each outcome would show.** Q170 failing: the medium's two states and its steered hop stay put in by hand. Q171 or Q172 failing: one surface could carry the row. Q173 failing: many patterns on one sheet would do the job in some other way. Q174 failing: touching voxels would be enough. Q175 failing: a coat does not hold the electron either. Q177 failing: the coat needs a setting too.

**What it cannot show.** That the coat has sheets, how many, or what they are made of.

## 7. Sources

From the branch:

- `research/2026-12-24_what-holds-the-balance-not-a-regulator-but-a-flip-hardware-that-only-flips-gives-at-least-four-electrons-and-one-is-held-by-two-hard-stops-on-one-rail-or-some-thirty-waves-side-by-side_result.md`:83: "a surface can carry many patterns side by side"
- `research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`:1: "but the voxel has to be given two inside states"
- `research/2026-12-24_one-superconducting-coat-is-the-surface-light-already-rides-in-step-on-each-voxel-and-loose-across-the-ports-and-one-blocked-voxel-traps-no-current-round-its-outside_result.md`:18: "The lossless surface that light rides and the superconducting skin can be one coat"
- `research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md`:292: "which can only exists on surfaces of voxels"

