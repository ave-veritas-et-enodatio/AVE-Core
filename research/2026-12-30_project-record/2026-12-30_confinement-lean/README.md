# Color confinement: one box decides (Lean 4)

The page that explains this in plain words: https://claude.ai/artifact/FWiNjU4FqdPGb7t2zc5yn9

**What this is about.** The standard grid model of color: pure SU(n) lattice gauge theory in four
dimensions, Wilson's action, periodic boxes, no quarks, one coupling beta at a time. Nothing here is
about voxels, and the limit of an infinitely fine grid is not taken.

**What is proved.** If one box of even size L has `boxDefect < 1/50`, then

* there is a tension sigma > 0 such that a static lone phase and its return at EVERY distance R up to
  half the box have a correlation of at most `12 n^2 exp(-sigma R T)`, in boxes that grow with the time T
  and are as large as you like (`SU_pair_everywhere`). As time and box grow together, the free energy per
  step of time is at least sigma R (`pair_energy_in_growing_boxes`);
* any two readings of the space links, each on one time slice, lose touch exponentially with the distance
  between the slices, in every box of side `2^(k+1) L` (`SU_gap_everywhere`).

Such a box exists for 0 <= beta <= 1/250000 (`box_passes`).

With no hypothesis at all:

* color is held at every coupling, or there is a coupling above zero at which zeros of the box partition
  functions close in as the box grows, and color is held at every coupling below it
  (`color_held_or_zeros_close_in`). Both can be true at once. `color_first_zeros` says the same with the
  first such coupling, which Lean does not exclude to be zero. For the count of three alone the zeros do
  close in (`count_of_three_zeros_close_in`);
* one mass gap in meters serves for all fine grids; or the zeros of ever larger boxes close in on some
  coupling; or on ever finer grids they come inside the line `33/(8 pi) (1 + 0.352/beta - kappa/beta^2)`,
  for every kappa (`gap_in_meters_or_poles_inside`). "Meters" means the textbook's two-loop grid step,
  which is borrowed. The gap holds in large enough boxes, and how large may depend on the grid without limit
  in meters. This gives the gap in meters, not the pull;
* the open statement can be said in the words of network theory (`open_step_tfae`): one over the side of a
  passing box has a passive (positive-real) floor in the grid step. That is a way of speaking and no step
  forward, because a straight line in the step is passive and will always do. Is there a reason for passivity,
  as a network without a battery has one? With continuous time, for every energy level by itself, yes, in the
  coupling (`level_passive`). For the gap between two levels, no (`splitting_not_passive`).

**What is not proved.** Where the zeros are. There is a real reason to doubt that color's stay outside the
line: a second resting state of the whole box would turn sooner than the signal and could bring them in. If
it does, this road gives no gap in meters, and the gap can still be there. Also not proved: that a passing box
exists at the couplings of a fine grid. That is the definition `GoodBoxOfFixedSize` in `Explicit.lean`, with
`twoLoopStep` from `Refinement.lean` put in for the grid step. It is a statement, not a theorem.

## Where to look

| File | Holds |
| --- | --- |
| `Main.lean` | imports everything, prints the axioms of each headline theorem |
| `Kernel`, `Chain`, `Recursion`, `Scales`, `Area` | the inequalities (Cauchy-Schwarz for a symmetric kernel, then doubling) |
| `Lattice`, `Slices`, `Torus`, `Facts` | the grid, its links, the twist, cutting a box into slices |
| `OneBox` | definitions `loneShare`, `boxDefect`; theorem `one_box_confines` for any compact group |
| `SU` | SU(n), its phases, `wilson`; theorem `SU_one_box` |
| `Pair`, `PairSU` | two lone phases, half a box apart: `SU_pair_confines` |
| `Gap` | the mass gap at half a box: `SU_one_box_gap` |
| `LongChain`, `EverySignal`, `EveryPair` | the same at every distance: `SU_gap_everywhere`, `SU_pair_everywhere`, `SU3_pair_explicit` |
| `Strong` | the test passes for 0 <= beta <= 1/250000: `box_passes` |
| `Explicit` | numbers, and the open statement `GoodBoxOfFixedSize` |
| `Refinement` | the open step as a law about refining the grid once: `good_box_of_refinement`, `color_at_every_coupling` |
| `Margin` | zeros of the box sums at complex coupling: `color_held_or_zeros_close_in`, `color_first_zeros`, `color_held_of_margin` |
| `Rate` | how far they keep away sets the size of the gap: `leak_rate`, `gap_everywhere_of_margin`, `gap_in_meters_of_poles`, `gap_in_meters_or_poles_inside` |
| `Passive` | the open step in the words of network theory, a way of speaking: `half_is_kept`, `open_step_tfae`, `textbook_rate_not_passive`; and whether there is a reason for passivity: `level_passive`, `splitting_not_passive`, `rate_not_passive_in_stiffness` |
| `Critical` | `SU_first_failure`, `count_of_three_melts`, `grid_turn` |
| `Count`, `Decoy` | counting thirds only: `count_of_three_lets_go` |
| `Network`, `Balanced` | the three-phase line: `lone_phase_needs_wire`, `reads_zero_iff_balanced` |
| `Circuit` | ordinary current, not color: `resistor_grid_lets_go`, `threshold_grid_holds`, `threshold_needed`, `whole_units_hold` |
| `Textbook` | `act_is_wilson`: the action is the textbook one |
| `checks/` | the rebuild script, and seven small scripts: series and parallel moves, box size from two kinds of published numbers, the refinement law against published masses, the line of `Rate` in two models that can be solved, passivity in the same two models and for published masses, and the two lowest levels of one cell at complex coupling (this one needs numpy) |

## The definitions a reader has to trust

* `boxDefect mu s L = 1 - Z(2L,2L,2L,2L) / Z(L,2L,2L,2L)^2`, `Z` the partition function of the periodic box.
* `loneShare mu s N z a b c d = 1 - (1/N) * sum_k Z_k / Z_0`, `Z_k` the box with k units of twist in the
  (a,b) plane ('t Hooft's twist).
* `wilson n beta g = -(beta/2) (1 - Re tr g / n)` per plaquette and direction round it, so beta = 2n/g^2.
* `pairCorr` is the mean of `tr P * conj (tr P')` for two straight lines round the box, a distance R apart.
* `boxMean` is the mean of an observable in the periodic box.
* `complexZ` is the partition function at a complex coupling. `ClearOfZeros mu s L r x` says that neither
  the box `L x 2L x 2L x 2L` nor the box `2L` wide on every side has a zero closer than `r` to the real
  coupling `x`. `CloseIn` and `PolesOutside` speak of the sizes 2, 4, 8, ... from some size on.
* `GapAtLeast n beta m L`: in every box of side `2^(k+1) L` any two readings of the space links, one on each
  of two slices a distance `t` apart, have a connected correlation of at most `4 exp(-m t)` times their
  largest values, for `t` up to half the box.
* `PassiveIn f r`: the function `f` is analytic in the disc `|s - r| < r` and its real part is never negative
  there. `PullAtLeast n beta sigma l0` is the bound of `SU_pair_everywhere` with the pull `sigma`.
* `cubic i` is one step along direction `i` of the endless three-dimensional grid; link `(i, q)` runs from
  the node before `q` to `q`.

## How it was checked

Lean 4.37.1, Mathlib 4.37.1. All 31 files compile from an empty folder, with the replay below, in just under
three minutes on four cores (`checks/build_and_check.sh`). No `sorry`, no added axioms: `#print axioms` shows only
`propext`, `Classical.choice`, `Quot.sound`. Lean's `leanchecker` replays every file through the kernel.

Another thread of this project (also Claude) rebuilt all 31 files as they stood at 20:16Z on 2026-12-30 and
passed their 54 headline theorems, with everything under them, through a second kernel (nanoda). It compared
the definitions with the usual ones, and fresh readers tried to break the theorems on zeros and on circuits and
could not. They found that the word "passive" did no work in three theorems of `Passive.lean`. Its reports are
in `independent-audit/confinement-lean-2026-12-30/`. After that check `Passive.lean` changed: those three have
honest names now, theorems of a reader were taken in, and `level_passive`, `splitting_not_passive` and
`rate_not_passive_in_stiffness` are new and read by nobody else.

Due to the readers: `grid_turn`, `pair_energy_in_growing_boxes`, `color_first_zeros`, `threshold_needed`,
`true_rate_not_passive`, `textbook_rate_not_passive` and the second line of `in_meters_tfae`. No person has
checked any of this.

The `lakefile.toml` is for convenience and has not been tried, because this machine cannot reach
Mathlib's build cache.

    lake exe cache get
    lake build
