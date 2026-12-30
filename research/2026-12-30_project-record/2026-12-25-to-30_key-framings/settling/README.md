# Checks of the settling test (test 17) and of line 3 under strain

Made for the framings doc by the thread "Document the key vacuum framings", 2026-12-28, 00:26Z. Paper only. Nobody else has checked it.

- `simple_numbers.py`: the simple numbers of the settling test (section 9LF of the research branch, `/mnt/project-files/settling/`) and of the page "Lorentz invariance and strain: what the AVE books say", worked again from standard constants. All of them hold.
- `fading_level_fit.py <folder with DESI's two public files>`: my own fit of a level of empty space that fades with a power of the growth rate. A leftover that fades with the growth rate itself is worse than a steady level by 213 in chi squared. The thread has 237. Two sigma allow a power of 0.14 at most, and the thread has 0.09 to 0.23. Same verdict.

Not worked here: the 17 wall laws, the settled skins, the 40 crooked foams, the port of a single wall, and the lines quoted from the AVE books.

Energy: these sums move none. What a new voxel brings and nobody pays is in the output of the first script.
