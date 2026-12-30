# Audit: is half a unit left at the electron, exactly, and what puts it there? (section 9PL)

Order kept: QUESTION.md -> own work -> own_verdict.md (09:15Z) -> test note, scripts, outputs -> result note -> living document.
Units: 1 hop = 452 J = c (price scale of a voxel), K = hold, 16.9 to 18.25 hops in the notes.

## Answer
Yes, with this ring current. The half is COUNTED IN by three things put in by hand: two halves on every lit wall, a ring current that
carries them along, and the rule "a voxel holds whole units only". Odd number of lit walls -> odd number of wall halves -> one more half.
Rename "lit with tied pair" as "lit": rings, steps and pairs are then word for word those of a bare line whose ends own a half. Nothing
else could have come out while halves cost nothing. What could have failed: the voxel's cost, the size of K, a ring current of another kind.
All three were checked here and none breaks the answer. "Exactly" is right for one end alone (time reversal), not for two ends near each other.

## What I ran (all own code unless said; folder own/)
- a_algebra.py  signs on Kelvin 54 and foams without order of 32, 40 voxels.
- b_tetra.py    uneven piece of 4 voxels, all states of every lit wall, voxel's cost on: one end standing, moving, two ends.
- b_kinds2.py   kind of step and pair against K/c.      b_far.py  5 voxels: ends side by side against ends without a common wall.
- b_place.py    differences from voxel to voxel on foams of 125 voxels.
- c_cluster14.py, c_inuse.py  one voxel with all 14 walls (36 seams spread evenly over the pairs of walls, neighbors held in the ring state).
- d_blind_small.py (4 whole units, 6 walls), d_blind_order.py (order at rest on Kelvin and on foams without order).
- e_mixed.py    paired and bare rings together.          f_two.py  threshold for two ends to bind on the 14-step table.
- check_theta.py, check_cost_comm.py use a COPY of the notes' rg_corner.py.

## (a) What commutes with what
Taken literally (minus only between halves of one voxel) X on two walls that share a voxel anticommute, and XXX needs a factor i and an
order. The notes' script counts a minus between ALL halves in one long row; then all X commute and XXX is fine. Both give the same moves,
because every permitted move has an even number of halves on each voxel (their `act` checks that). Ring moves commute with each other, with
steps and with pairs: confirmed on foams without order, every closed set of seams (326, 212, 265) can be in step. Three steps at one voxel
in the two orders differ by a minus: ends exclude.
Ring moves do NOT commute with the voxel's cost (largest entry 2.36 hops) nor with the line's cost (1.16), in the notes' own code.

## (b) Exactness with the cost
Time reversal (flip all halves, mend with (-1)^lit walls and i^ends) commutes with rings, steps, voxel's cost in the notes' own code
(1e-15) and squares to -1 on what belongs to one end. So one end by itself has every level twofold, on any foam, standing or moving.
Checked: 1e-9 at K = 0.5, 1, 2 (cost far too large on purpose), moving too, as long as a trip round a seam gives +1 or -1. With a quarter
turn a seam (what is left without the minus) the levels split: 0.0032 hop at K = 1.
Two ends in one box: the square is +1, no exactness. Notes' own numbers: 0.024 to 0.029 hop = 11 to 13 J side by side. Mine: 0.3 to
0.5 c^2/K side by side, 0.2 c^3/K^2 without a common wall (at K=16: 0.8e-3 hop = 0.4 J). It falls by roughly c/K times a number for each
wall more, so nothing is left at any distance that is measured.
Kinds: step plain, pair half-turned to second order; first turn in third order, 8 deg (c/K)^3 a seam on an uneven piece = 0.0016 deg at
K = 17. g = 2 is not claimed in the note; the form of the table that gives it survives to that order (inferred, no magnet was put on).
Place to place: price of an end moves by +-0.14 c^2/K = +-4 J on foams without order, first order the same everywhere.

## (c) Size
14 walls at K = 16.9: untied share of lit walls 1.5e-4 (with an end 2.4e-4). The notes' small piece (each wall has 2 of its 4 to 6 seams)
gives 5e-4 to 1.3e-3, so it errs on the safe side. Even at K = 1 hop only 2 percent. 1.5 hops a lit wall is right (5.1 hops a voxel in
all). Tipping point for that cost alone: K about 0.39 hop.

## (d) Blind
Half lost, confirmed (levels with two ends and with none agree to 0.002 contacts at K = 10 contacts). What the note leaves out: the units then
order. Kelvin: layers, wave (0,1/2,1/2)2pi/a, -3.667 against -2.333 for all alike. Foams without order: frozen without pattern, mean arrow 0.01
to 0.16, many nearly equal lowest states. Such a vacuum has directions of its own and tells time forward from backward. (Classical arrows;
that whole units with ~15 neighbors do order is inferred.)

## (e) In between
A seam switches three paired or three bare walls, never a mix, only because of the whole-units rule. Two kinds of line, two kinds of end.
Whoever has the stronger rings has free ends; the other kind's ends go on a leash. For the half it is a jump, not a dilution. Threshold 0.43 hop =
2.3 to 2.5 percent of K: confirmed. In my small piece at K_b = 0.5 K_p 1 percent of walls are bare and ends with a half still cost 0.3 hop.
Drop the whole-units rule and an end without a half exists, 340 J cheaper, without spin and without exclusion, and lone halves run free.

## (f) Two ends on one voxel
1.5 hops = 677 J to first order, 1.39 hops = 628 J with 14 walls at K = 16.9. Same for two electrons and electron with positron. Binding from 27.0
steps (30 with the wave weights), saving 3.5. No pair, no danger; the light point moves by 0.1 step and is set by hand anyway.

## Faults
- H1 medium. "Exact", "alike to the last digit", "ring moves trade places with everything", "leaves nothing behind" are argued only for halves that
  cost nothing. The same note charges 2,400 J a voxel for them. The conclusion for one electron alone survives by time reversal, which the note
  does not give; for two ends near each other it is false by its own output (13 J).
- H2 medium. The rule "a voxel holds whole units only" is as needed as the pair, yet it is missing in the title, in section 1, in the list of what is put
  in (section 7), in "what stays open" and in section 12, and in the living document's "Put in". It stands only among "the parts" in section 6.
- H3 medium. "Six hold": the test note itself marked four of these six (Q2117, Q2119, Q2122, Q2123) as hardly able to fail. Of the four open ones two
  failed. The result note does not repeat that. Q2123 (1e-13) is a check of the script, not evidence that a half "comes out".
- H4 low. "Without that minus there is no ring current to begin with": the test note and the living document add "unless every seam picks left or right";
  the result note drops it. My piece without the minus has a working ring current. What breaks is the end's trip round a seam.
- H5 low. "Such moves on different walls trade places freely" holds in the script's bookkeeping, not under the rule as worded (minus inside a voxel only).
- H6 low. "It need not be all or nothing" is about the ring current; for the half it IS all or nothing. Reads the other way.
- H7 low. The blind row of the table says the electron runs free and stops there; that this vacuum orders is not said.

## Direct / inferred / not checked
Direct: all numbers above. Inferred: behavior of a whole foam from pieces of 4, 5 and 1+14 voxels; quantum order of blind units; g = 2; the way
the two-end splitting falls beyond two walls. Not checked: where K = 17 comes from, line costs, the leash of contacts, the second reader's exchange,
a foam that flows.
