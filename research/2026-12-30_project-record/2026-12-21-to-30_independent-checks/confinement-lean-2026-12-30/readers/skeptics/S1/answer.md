# S1. The author's side

**The list is too hard on the headline.** I proved the missing step in Lean, from the files' own lemmas. `/home/user/audit72/run/skeptics/S1/S1_every.lean` compiles in 32 seconds with only the three standard axioms, and leanchecker replays it. If one box leaks under 2%, then at that coupling:

- `SU_pair_confines_every_distance`: there is one pull σ. In a box 4K steps long, K as large as you like, two lone phases at every whole distance R from 1 to K read at most 8n² exp(-σRτ). The time is τ = 2^j ℓ₀, the other sides are 16·2^j τ.
- `SU_energy_every_distance`: their energy is at least σR - ε once τ is long enough.
- `SU3_pair_every_distance_explicit`: for color at a leak of 1%, σ = log 12/(64L)² and ℓ₀ = 64L.
- `SU_gap_every_time`: two readings of space links, one slice each, any whole time t up to a quarter of the box apart, are linked by at most 4·MF·MH·exp(-mt), with MF and MH their largest sizes.
- `pair_held_every_distance_if_good_box`: one pull in meters for every fine grid, if the open statement holds.

On paper only: for β from 0 up, in a box endless along the separation, each further step costs at least σ, because every lone state there shrinks by at least exp(-στ) per step. So "the pull never fades" is right. Not shown: loops in a grid that is endless from the start.

## Point by point

**M1 HOLDS.** At R = 1 the bound says something only for times beyond about 0.84·(64L)². No change.

**M2 FALLS in part.** "Half a box apart", "a first length" and "every doubling" are out of date. "One coupling", "no quarks" and "closed box" hold. The page already says pure vacuum and no quarks; only the README says periodic. Write: "Lean has checked this much, for the standard grid model of color without quarks, one coupling at a time: if one finite box passes a heat test, two lone phases cost at least one fixed pull times their distance, at every distance, in closed boxes as large as you like."

**M3 HOLDS IF** cut down to one slice each; the times are now all covered. Write: "Any two readings, each taken at one moment, lose touch exponentially with the time between them."

**M4 HOLDS** for the citation, but the page's claim is true, and now at every distance. Write: "The same with numbers: σ is at least log 12 / (32 widths)² (`SU3_pair_every_distance_explicit`)."

**M5 HOLDS.** The author's comment in Explicit.lean does say that `step` is meters per grid step. Better: put in the textbook two-loop step (`twoLoopStep` in S1_step.lean); a constant factor doesn't matter (`good_box_scale`). Write: "In Lean the grid step is a free function; the question is exact once the true step is put in."

**M6 HOLDS.** 4096/250,000 is 1.64%. Write: "A passing box exists: `box_passes`."

**M7 HOLDS, but the page makes the same point** with "Kirchhoff's law alone does not hold color". Only the comment in Network.lean is wrong. Write: "This is true of ordinary current too."

**M8 HOLDS.** I redid the paper step for fixed turns on both sides of every link: the corners force a central turn. Write: "For fixed turns over the whole grid the only one of that kind is a whole third (on paper; Lean has the one-sided case)."

**M9 HOLDS** for the name. The page's next sentences already describe a heat test. Write: "The test is a heat test on one sample."

**M10 HOLDS IF worded fairly.** That it covers light is a strength. Light is known to run free on fine grids (Guth 1980, Fröhlich and Spencer 1982, from memory), so by this very theorem no box should pass there. The count of three shows the same in Lean. Write: "A pass can't happen where a lone phase runs free, but the theorem doesn't say why a box passes."

**M11 HOLDS** for the simile only. "Has to refuse to share" is right. Write: "like a superconductor, which squeezes magnetic flux into threads."

**M12 HOLDS IF** the filter is the relay kind, which picks out the zero sequence. The kind that blocks it fits the page. Write: "The average removes every reading with a net phase, like a wye load without a neutral wire."

**M13 FALLS as worded.** The finite group shows that the two facts aren't enough, not that they aren't needed. "At least 26/27" is right for a fixed box as β grows. Write: "So the proof must use at least three facts: the phases mix, nothing else carries color, and turns can be as small as you like."

**M14 HOLDS.** I get 1.76 femtometers. The page never claims otherwise. Write: "Nothing here shows that a vacuum of voxels holds color."

## What it is worth

For pure color on a grid of any stiffness, it turns an endless question into one finite box, and a machine has checked every step. It doesn't show that any box passes near nature's grid, nor why one would, so confinement stays unproved.

## Not checked

The literature, the simulations, the author's proofs line by line. I read the page before doing my own work.
