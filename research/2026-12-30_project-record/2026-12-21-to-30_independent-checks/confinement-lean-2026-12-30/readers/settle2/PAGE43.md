
# Color confinement: one box decides

2026-12-30 · 

The full problem is not solved, and nothing here shows that a vacuum of voxels holds color. Lean has checked this much, for the standard grid model of color without quarks, one stiffness at a time: if one finite box passes a heat test, holding two color charges apart costs at least a fixed pull times their distance, at every distance up to half the box, once the box is long enough in time. The boxes can be as large as you like.

Still open is whether any box passes on grids as fine as nature’s. Simulations of other quantities point to one about 2.0 to 2.4 femtometers wide, which is evidence and not proof. Lean also says what would be enough for one mass gap in meters on every fine grid: poles of the box’s response have to stay outside one exact line. Where they sit for color is not known.

## What is proved

[FIGURE: what one passing box proves, and the open step]
The solid lines hold for color, SU(3), with the usual (Wilson) energy per cell of the grid. The stiffness β says how hard it is to twist a cell: a coarse grid has a small β, and a finer grid needs a larger one. Every box closes on itself, and lengths are in grid steps.

| In plain words

 | Holds when

 | Name in Lean

 | 
| As time and box grow together, a lone phase and its return cost at least σR at every distance R up to half the box, with one fixed pull σ

 | one box leaks under 2%

 | `SU_pair_everywhere`, `pair_energy_in_growing_boxes`

 | 
| The same with numbers: σ is at least log 12 / (32 widths)²

 | one box leaks 1% or less

 | `SU3_pair_explicit`

 | 
| Any two readings, each on one slice of the grid, lose touch exponentially with the distance between the slices, up to half the box

 | one box leaks under 2%

 | `SU_gap_everywhere`

 | 
| A passing box exists

 | β up to 1/250,000

 | `box_passes`

 | 
| Either color is held at every β, or there is a β above zero on which poles of the two test boxes close in as the boxes grow, and color is held at every β below it. Both can be true at once

 | always

 | `color_held_or_zeros_close_in`

 | 
| Any two such readings lose touch at least at the rate (2/π) · exp(−πβ/2R) per grid step

 | poles of ever larger boxes keep a distance R from every real β

 | `gap_everywhere_of_margin`

 | 
| Either one rate of dying off, in meters, serves every fine grid; or such poles close in on some β; or on ever finer grids they come inside one exact line

 | always

 | `gap_in_meters_or_poles_inside`

 | 
| Counting thirds only, a lone phase keeps a share of at least 3/8 in boxes as long as you like, and no box passes

 | β of 5 or more

 | `count_of_three_lets_go`

 | 
| Counting thirds only, such poles do close in on one β between 0 and 5

 | always

 | `count_of_three_zeros_close_in`

 | 
| One least pull and one rate of dying off, both in meters, serve every fine grid

 | the open statement below

 | `all_if_good_box_two_loop`

 | 
The floor on the pull is loose: 13 to 19 newtons for the smallest passing boxes, while the measured pull is about 157,000. A larger box gives a better floor, about 1,700 newtons at 6.8 femtometers, if it leaks as little as the glueball masses say. In the third row, links that run from slice to slice aren’t covered.

## The test, in circuit terms

The test is a heat test on one sample. Take a box of the color field, 2L wide, and warm it to the temperature that belongs to the length L (about 2 trillion kelvin for 1 femtometer). If it takes up almost no heat, it passes. The leak number is the chance to find two copies of the warm box in different states, and it has to stay below 2%. A failed test doesn’t show that color is free.

What the theorem adds: at that stiffness, one passing sample is enough. Each time the box doubles, the leak number is at most 50 times its own square, so it shrinks doubly exponentially.

What it doesn’t say is why color is held at the first size. The same theorem is true for light, and by older results on paper light fails the test at every size on a fine grid.

Color in three-phase words:

- **What a color source reads** is the sum of the three phases round a loop, which is three times their common mode. Lean: in one loop at one moment, the reading is zero exactly when the phases are a balanced set, a third of a turn apart (`reads_zero_iff_balanced`).
- **A lone phase** is what averaging over the three whole-third turns removes. The average keeps only states with no net phase, like a wye load without a neutral wire.
- **Kirchhoff’s law alone does not hold color.** A lone phase needs a live wire all the way to its return (`lone_phase_needs_wire`), and so does ordinary current. On an endless cubic grid of one-ohm resistors, one ampere can go from any node to any other for at most 4 watts, however far apart they are (`resistor_grid_lets_go`). The real value is 0.33 watt between neighbors and 0.51 far apart. So the cost per step fades.
- **What holds is a threshold.** Suppose every part of the same grid costs at least a fixed voltage times its current, however weak the current. Then pushing one ampere takes at least that voltage for every step (`threshold_grid_holds`). Nothing weaker gives a fixed pull here, because weak current would spread over many rows (`threshold_needed`). Even resistors hold if a link can carry only whole units and the counts stand still (`whole_units_hold`). A type II superconductor does both to magnetic flux: it keeps weak flux out, and it lets strong flux through in threads of whole units.
- **A cell of the color grid has no threshold of its own.** A weak twist costs its square, as in a coil. Flux through a link comes in whole units on every grid, because a link is a turn that closes on itself and the quantum weight is put in by hand. On a coarse grid a unit is costly and the resting links are almost all empty, so one unit more meets a threshold. On a fine grid units are cheap and every count jumps, so one unit more can spread as if it came in fractions. Light lets go that way with its units still whole. Whether color keeps a threshold is the open step.

## The step that is left

The open question is exact: is there one size in meters such that, on every fine enough grid, a box no larger than that leaks at most 1%? In Lean it is the definition `GoodBoxOfFixedSize`, with the textbook grid step (`twoLoopStep`) put in. Everything after it is proved.

For someone who builds circuits: take any box that leaks at most 1%, halve the grid step, double the count along each side, and show that it still leaks at most 1%, however many cells it has. Nobody has proved this. From a grid of 0.18 femtometers down to the project’s voxel of 3.5 × 10⁻²⁹ m it takes about 42 halvings.

Lean holds four conditions that would be enough. None is known to be easier than the open step. Only the first answers it. The last gives a rate of dying off in meters, but no least pull in meters. The other two give nothing in meters.

| If this is shown for color

 | then color is held

 | Evidence so far

 | 
| A passing box still passes when its step is halved and its count doubled, once the textbook step is corrected enough

 | on every finer grid, with one least pull in meters (`good_box_of_refinement`)

 | It holds in all 15 refinements I could work out from published glueball masses [https://arxiv.org/abs/2007.06422], between β = 5.69 and 6.50

 | 
| The same for one small fixed rise of β, starting from zero

 | at every β, with nothing in meters (`color_at_every_coupling`)

 | None directly. Lean proves it false for the count of three (`count_of_three_breaks_the_law`)

 | 
| Poles of the box’s response keep a distance from the real β that doesn’t shrink as the box grows. It may be smaller at larger β

 | at every β, with nothing in meters (`color_held_of_margin`)

 | It speaks neither way. For three phases I found only boxes 4 cells wide, with poles about 0.10 to 0.12 away [https://arxiv.org/abs/0710.5771] near β = 5.55, so no trend. For two phases it’s 0.15 at 4 cells and 0.12 at 6 [https://arxiv.org/abs/1112.2734], and the authors expect it to settle above zero. For light it falls to 0.0001 at 20 cells [https://arxiv.org/abs/1202.2109]. These boxes have equal sides. The test also needs the short box, L by 2L by 2L by 2L.

 | 
| Poles of ever larger boxes close in on no β, and on fine grids they stay outside the exact line below

 | at every β, with one rate of dying off in meters (`gap_in_meters_of_poles`)

 | None for color on fine grids that I could find. In a model that can be solved the poles sit exactly on such a line

 | 
The response is the box’s mean energy per cell as β is turned. Read at complex β it has poles. β is a setting and not a frequency, so this is no gain or phase margin, and no pole of a finite box reaches the real β. The pole theorem says: turn β up from zero. At the first β where all the boxes 2, 4, 8 and so on fail, poles come as close as you like, in boxes as large as you like. Poles can also close in while color stays held, as expected for five or more phases.

How far the poles keep away also sets how fast signals die off. If ever larger boxes keep them a distance R away, the rate is at least (2/π) · exp(−πβ/2R) per grid step. The textbook’s grid step shrinks like exp(−4π²β/33). The two match at R = 33/(8π) = 1.313, and Lean says what that means on both sides:

- **Outside the line, one rate in meters.** If poles close in on no β, and on fine grids stay outside the line 1.313 · (1 + 0.352/β − κ/β²) for some fixed κ, however large, then one rate of dying off in meters serves every fine grid (`gap_in_meters_of_poles`).
- **Much further out, too much.** If they kept a fixed distance greater than 1.313, the rate would outgrow every fixed value in meters. So if the textbook is right, poles come at least that near on ever finer grids (`poles_come_this_near`).
In circuit words, a signal that dies off is a wave on a line below its cutoff. As β turns into the complex plane, the textbook’s rate of dying off turns too. On this line it has turned by 90 degrees, so the wave no longer dies off but runs. If the textbook is right I expect the poles there and no nearer. That is an argument, not a theorem. In a model that can be solved (two dimensions, very many components) I worked out the sum, and on fine grids its poles sit on its own such line to five digits. All of this is known physics in other words. The published poles near β = 5.55 sit far inside color’s line, which the theorem allows, because it asks only about fine grids.

So the mass gap in meters can be asked this way: do color’s poles close in on no β, and stay outside the line on fine grids? The pull in meters needs more.

With five or more phases the usual grid jumps between two states [https://arxiv.org/abs/2311.10243] at one β, and there I expect every box to fail and the last three rows to be false. A failed box doesn’t mean that the pull is gone. At the jump two resting states share the box, and both are believed to hold color.

Simulations point to a passing box on fine grids. The leak number follows from the pressure of hot color field and from lines of flux that wind round so small a box. With the pressure table of Borsányi and others (2012) [https://arxiv.org/abs/1204.6184], or with glueball masses, the leak falls to 2% in a box 1.9 to 2.2 femtometers wide and to 1% at 2.0 to 2.4. That is some 6 × 10¹³ of the project’s voxels across. Neither I nor the checker found anyone who has simulated the leak number itself.

What I tried for the last step, and where each idea stops:

| Idea

 | Where it stops

 | 
| Expand around strong coupling

 | It needs every cell scrambled on its own. My proof reaches β = 1/250,000, and another Lean project [https://github.com/latticedefect/unified-field-lean] reaches 3/20. Nature needs β near 6 on a 0.1 femtometer grid, and near 30 on the project’s voxel by the textbook formula, far beyond the last simulated grid (0.026 femtometers).

 | 
| Use only the count of three

 | Proved not to be enough. The count alone obeys the same mirror inequalities and still lets go, so the proof needs more than the count.

 | 
| Reduce the grid by series and parallel moves

 | I ran it for two-phase color at five values of β. It holds color at all five, but it also holds light at β = 2.5, where light runs free. So it can’t tell the two apart.

 | 
| Carry over the September 2026 proof [https://github.com/openai/math/blob/main/preprints/Exponential-decay-in-two-dimensional-classical-On-models-September-23-2026/paper.pdf] of dying off for the two-dimensional cousin

 | That proof turns every spin slowly, the same way for every field. For color, if fixed turns on the links only multiply what each cell reads by a fixed number, that number is a whole third of a turn (`grid_turn`). I don’t know whether turns that follow the field can do the job.

 | 
| Bring every fine grid down to one coarse grid

 | For the two-dimensional cousin this gives the open step on paper [https://github.com/openai/math/blob/main/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf], not refereed. It first needs the dying off at every fixed β, which nobody has proved for color. By the pole theorem, if it fails at some β, poles close in on that β or on a lower one.

 | 
| Compute one box directly

 | On the coarsest useful grid the box is an integral over about 2 million numbers at 2%, or 5 million at 1%. Simulations sample it. I know of no way to bound it with certainty.

 | 
If the simulations and the checker’s estimates are right, the last step needs at least three facts. For each there is a vacuum that lacks only that one and is expected to let go:

- **Small turns mix among themselves.** Take turns along the diagonal plus swaps of the three phases. The phases mix, but small turns don’t. On a fine grid that is two kinds of light.
- **Small turns add up to a whole third.** Take rotations in three dimensions times the three thirds. Small turns mix, but they never add up to a third, so the thirds freeze as in the bare count.
- **There aren’t too many low-mass carriers of color.** Two-phase color with two extra kinds of color-carrying particle has the first two, and simulations find it conformal, not confining [https://arxiv.org/abs/1102.2843].

## Energy ledger

- **In:** the work of making the pair and pulling it apart, together at least σ times the distance.
- **Stored:** at least that much, in the field between the two. The model has no losses, so none leaks away. That the field is a thin line comes from simulations, not from Lean.
- **Out:** all of it, when the two come back together. In simulations with quarks [https://arxiv.org/abs/1902.04006] the line snaps near 1.2 femtometers and makes a new pair. This model has no quarks, so it can’t.
- **Unpaid:** what keeps the vacuum shut to a weak color field. On a coarse grid the field’s own random jumping does it, and that is put in. The jumping draws no power. In known physics it’s the resting state’s own motion. On a fine grid nobody has shown that it is enough.
- **For the rate of dying off:** read along time, it is the least energy that a disturbance of the resting field costs, divided by ħc. That reading is textbook physics and isn’t in Lean. The energy goes in with the disturbance, is stored in it, and comes out when it’s absorbed. What keeps it above zero is the same unpaid item.

## What it rests on

- **Rung:** consistency. No measured number comes out by itself, and nothing about nature is predicted. Simulations could test the line for the poles, but that tests the grid model, not nature.
- **Borrowed from known physics:** SU(3) as the group, Wilson’s energy per cell, the quantum weight given to every field history, every setting of a link counted alike, and time cut into steps like a fourth direction of space. So the “three” of color is told, not found. For everything in meters, the textbook’s grid step is borrowed too.
- **Assumed about the material:** a cubic grid with mirror symmetry, every cell alike, the same weight in all four directions, and nothing else in the vacuum that carries color. For color, a voxel’s link would need small turns that mix and small turns that add up to a whole third.
- **Not covered:** parts that run step by step in real time, because the proof turns the box and swaps time with a direction of space. A foam without order, because the proof folds the box onto its mirror image. That says nothing against foam.
- **Kind of claim:** bulk and emergent, on a lumped, lossless grid driven hard (large signal). Lengths are in grid steps until a step is given a size in meters.
- **Not used in the proofs:** weak coupling, smooth fields, or a box of infinite size. The textbook grid step comes from weak coupling.

## Files, checks and sources

The Lean files are in the project’s Library, in the folder `confinement-lean`. Start with `Main.lean`: it imports everything and prints the axioms behind each headline theorem.

- 30 files, Lean 4.37.1 with Mathlib 4.37.1. A rebuild from an empty folder, with Lean’s own replay of every file, took just under 3 minutes and gave no errors.
- There is no `sorry`, and only Lean’s three standard axioms appear. Lean’s own replay tool passes every file.
- An independent check by another Claude thread rebuilt the first 29 files, passed the headline theorems and everything under them through a second proof checker written by other people, and found the definitions to be the usual grid model of color. Three fresh readers then tried to break the pole theorems and the circuit theorems, and couldn’t. The reports are in `independent-audit/confinement-lean-2026-12-30` in the Library. This page follows their corrections.
- Four theorems here are its readers’ work (`grid_turn`, `pair_energy_in_growing_boxes`, `color_first_zeros` and `threshold_needed`). The theorems on how far the poles keep away (`Rate``.lean`) came after the check, so for them there is only Lean’s word so far.
- No person has checked any of this.
Who did what before:

- **The fine-grid theory** was built in Lean this autumn by OpenAI’s models, for every simple compact group. The limit isn’t shown to be unique, and the working group’s assessment [https://github.com/yang-mills-group/YM] finds no evidence in it for or against a mass gap. It says nothing about the pull.
- **On paper,** Tomboulis and Yaffe (two phases) and Kanazawa (2008) [https://arxiv.org/abs/0808.3442] (any number) bound a loop by the twist of the same box. That one box rules all larger ones comes from drafts of this autumn, none refereed. My proof follows one of them, the yang-mills-vortex notes [https://github.com/zetareticula/yang-mills-vortex].
- **The mass gap from one box, in Lean:** da Silva Junior [https://github.com/JoseClaudioSJr/yang-mills-mass-gap-lean], arhancanli [https://github.com/arhancanli/yang-mills-mass-gap] and latticedefect [https://github.com/latticedefect/unified-field-lean] had it first, all with the leak number used here. latticedefect also shows a passing box for color up to β = 3/20, and had a pull three days earlier for boxes with two sides held fixed. None of them shows a passing box on fine grids.
- **New here, as far as I could find, in Lean:** one passing box gives color a pull in boxes that grow in all four directions, and counting thirds alone fails the test. In the pole theorems, new are the leak number as the quantity that stays small, the pull, and the line at 1.313. I only searched briefly.

- **The circuit theorems** are known math. That a resistor grid lets go is Pólya’s theorem on random walks, said for resistors. The current pattern I use goes back to Doyle and Snell (1984), as Levin and Peres [https://pages.uoregon.edu/dlevin/polya.pdf] explain.
- **The pole theorems** carry an old idea to color. Penrose and Lebowitz (1974) [https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_115.pdf] proved for lattice gases that a gap stays open as the box grows, throughout a region without poles that holds the empty state. My proof uses the same kind of step. Dobrushin and Shlosman (1987) tied the two together for spins. Meurice (December 2026) [https://arxiv.org/abs/2612.06189] proposes this road for color, without a theorem. A preprint of December 23 [https://www.preprints.org/manuscript/202611.1282], not refereed, claims the step from poles to a gap for every simple compact group. I could read only its abstract.
