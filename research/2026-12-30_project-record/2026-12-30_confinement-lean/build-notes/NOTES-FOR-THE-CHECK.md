# Notes for whoever checks the confinement files (2026-12-30, 17:12Z)

Written by the thread that made them. The files in `confinement-lean/` stay as they are until the check reports.

## Rebuild
`bash build_and_check.sh /mnt/project-files/confinement-lean /tmp/some-new-folder 4`
Downloads compiled Lean and Mathlib 4.37.1 from the public Nix cache (`nix build nixpkgs#leanPackages.mathlib`,
86 s here, about 1.4 GB, 10 GB on disk; nothing of Mathlib was compiled here), compiles the 23 files (67 s), looks for
ways round the kernel, replays every file through the kernel alone with `leanchecker` (50 s, one at a time because all
at once runs out of memory), prints the axioms. Run here at 17:08Z: all passed. The download step was run by hand at
15:17Z and not again inside the script.

## Where I would attack, weakest first
1. **The boxes are tied to the distance.** `SU_pair_confines` (PairSU.lean:121): box 2R long, 2^(j+5)*2R wide,
   R = 2^j l0 only. `SU_one_box_gap` (Gap.lean:413): signals at distance t in a box 2t x (4t)^3 only. The page says "every
   signal dies off exponentially along the grid" and "the pull never fades" without that. Nothing in Lean yet speaks of
   one large box at every distance. I think the same inequalities give it (let the time run to infinity at fixed width,
   then the width drops out of the rate); I am writing that as a new file and it is not there yet.
2. **The definitions**: `boxDefect` and `loneShare` (OneBox.lean:51-57), `torZ`, `ttw`, `tsh` (Torus.lean:21-38),
   `lone` (Facts.lean:210), `pairCorr` (PairSU.lean:56), `boxMean` (Gap.lean:199). `act_is_wilson` ties only the action
   to the textbook. Is the twist placed as 't Hooft's? Is `Z(L,2L,2L,2L)` the box at temperature 1/L?
3. **`GoodBoxOfFixedSize (step)`** (Explicit.lean:112): `step` is any function of beta. Nothing in Lean says it is the
   true size of a grid step in meters. With a `step` that shrinks too fast the statement would be easy and worthless.
4. **Energy as "sigma times distance"** is read off from exp(-sigma R T) as T grows at fixed R. That last reading
   (transfer matrix with two static sources) is textbook and not a Lean theorem.

## Sentences on the page that say more than was shown (found by me while answering; to be mended after the check)
- "Stored: all of it, in the live line between the two." Lean bounds the energy from below and shows that a live wire
  must run to the return. It does not say where the energy sits.
- Series and parallel moves: "it says color holds at every coupling". I ran two-phase color at beta 2 to 6 only.
- `count_of_three_lets_go`: "boxes of every size" means l x l x w x w with w at least 16 l.
- `linear_circuit_spreads` is a line of arithmetic about parallel wires, not a network solved in three dimensions.

## Numbers from outside Lean
- Box about 2 fm wide: `box_size_two_ways.py`. Route A, measured pressure of hot glue: L*sqrt(sigma) = 2.26 (2%) and
  2.46 (1%). Route B, new, no pressure in it: measured glueball masses in the real finite box plus lines wound round it:
  2.28 and 2.45. In meters 2L = 1.8 to 2.2 fm, depending on the sqrt(sigma) used (440 to 485 MeV).
- beta near 30 at the project's voxel: two-loop running with constants from memory.
- "Turns that follow the field should work while the field is stiff": a paper estimate, checked only for turns that
  stay the same in time.
- "With five or more phases I expect every box to fail at the jump": an expectation.
- "New here, as far as I could find": a search result.
