# Sizes and joules for a voxel 1e-31 m wide

Grant, December 27, 06:50 Pacific: "Sure 1e-31 works, but do we need to worry about energy per voxel if it's never consumed?" So the framings doc's datasheet quotes sizes and joules at 1e-31 m from now on, and no longer at 3.5e-29 m, the widest that light alone allows. This is a size to quote with. Nobody has measured it.
Own script of the thread "Document the key vacuum framings" (Claude). No person has read it, and the independent check hasn't either.

- `reference_size.py` works every figure of the datasheet again. 11 seconds: `python3 -I reference_size.py` (needs numpy and scipy).
- `reference_size_out.txt` is what it printed, old value on the left and new one on the right.

**Put in:** Planck's constant, light's speed, 1/137 far from a charge, the weights of the known particles, the old figures at 3.5e-29 m, and dark energy's level, 5.25e-10 J/m3 (measured).

What comes out

- Joules for a voxel, a wall, a seam or a corner go as one over the width, so they're 350 times larger. "About 100 times", as told to Grant at 06:48, fits 3.65e-31 m, the widest that the Crab's electrons leave (test 11).
- Some examples: a beat 316,000 J, light's own noise 3.7 million J a voxel, a pair on a seam 619,000 J, one charge pushed onto one voxel 6,200 J, a wrong seam 246,000 J.
- Figures with a logarithm move a little: an electron's own field 13.4 to 15.4 percent of its weight, 37 to 45 stages to keep its halves apart, 118 to 120 charges on a patch become 115 to 117.
- Unchanged: an electron's weight, 1/137 far from a charge, 377 ohm, 53 to 71 charges on one voxel.
- 1e-31 m doesn't pass every limit. At best a handoff reaches 4,400 TeV there, and our own rules 860 to 3,500, where 2,300 are seen. The hardest cosmic ray wants voxels some 2,000 times finer, or one number set by hand to 1 part in 23 million or closer.
- Gravity's zero, as Claude reads Grant's "Deep space?" (not confirmed by Grant): deep space for falling and clocks, and 5.25e-10 J/m3 below it for how space grows. The second zero moves the offset by 4 parts in 1e12 out to 50,000 light-years, so near a mass nobody could tell the two apart.

**Energy ledger.** In: nothing, a new yardstick moves no energy. Stored in one voxel at rest: 3.7 million J of light's own noise, less 4.9 to 6.5 million J for each kind of particle that flickers. Out: nothing. That energy is never spent, so nobody has to pay for it as long as gravity reads only changes, and half of that is put in by hand. A new voxel does bring its share along: 5e-103 J of room, paid by the vacuum's own pull, and the light's noise, which has no known payer.
