# The strain ahead of an electron: the simple numbers, worked again

For test 6 of the plan (Grant's idea of December 26, 20:38 Pacific: "what if the projected strain/energy preconditions voxels that the virtual (or voxel) center propagates to") and framing 89 of the framings doc. The test itself is the strain ahead thread's, in section 9QA of the branch's living document. This is a second look at its simple numbers with a script of its own, read by nobody else.

- `strain_numbers.py` works on an even net of cubes, with a capacitor in each wall. It needs nothing but Python's own library: `python3 -I strain_numbers.py`.
- `strain_numbers_out.txt` is what it printed.

What it says, for the widest voxel (3.5e-29 m, where one beat is 903 J)

- One charge held on one voxel stores 10.5 J, two thirds of it in that voxel's own six walls. The next voxel stands at 0.34 of its voltage. The thread has 10.5 to 11.1 J and 0.30 to 0.34 on its nets.
- That saves 13.8 J on a step worth 452 J, 1 part in 33.
- A fast electron's lag behind light gets 15 to 22 percent smaller, and voxels may then be 1.09 to 1.13 times wider. To allow what light allows, the strain would have to help 370 to 1,800 times more.
- If the stored energy differs from voxel to voxel by 1.7 to 9.1 J, a 2.3 PeV electron comes 1.3e-11 to 3.7e-10 m far before it's thrown off its way. With voxels as small as the Planck length it's 0.03 to 0.8 mm. The rings that such electrons fly in the Crab nebula are 7e14 m in radius.

Taken over and not worked here: that spread of 1.7 to 9.1 J (0.0019 to 0.0101 beats) on uneven foam. It's the thread's own figure.

Energy ledger. In: nothing. Stored: 10.5 J around the count, and it travels along with the electron. Out: nothing. Gap: the strain would add 31 to 45 J to the electron's weight. That's taken off by hand, and nobody pays for it.
