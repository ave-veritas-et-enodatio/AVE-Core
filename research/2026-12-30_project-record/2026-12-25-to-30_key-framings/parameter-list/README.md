# The datasheet's parameter list, put to the test by numbers

For the section "Parameter list" on the tab "Datasheet and plan" of the framings doc. Grant asked for it at 13:21 Pacific on December 27: "let's make sure we track it appropriately with criteria for what makes it actually something we have to characterize versus something that can be calculated from other parameters".
Own script of the thread "Document the key vacuum framings" (Claude). Nobody else has checked it.

- `parameter_list.py` counts what a real material needs, finds which numbers only set units, changes each entry alone and looks at readings that are pure numbers, works the calculated entries from the list alone, and adds up the list (section 5 of the script). One second: `python3 -I parameter_list.py` (needs numpy).
- `parameter_list_out.txt` is what it printed.

What it shows

- A crystal with no symmetry takes 176 numbers (78 for its answer, 78 for loss, 19 for heat, 1 for density). Without loss and heat 79 are left, and 5 if every direction is alike.
- Four entries only set units: light's speed, Planck's constant, the electron's charge, gravity's strength. Double any of them, with the rest written per unit, and no reading moves.
- Five have to be characterized for space and one electron: 1/137, the electron's weight, the vacuum's bias, dark energy's level, a voxel's size. All other known particles add 22. That makes 27, or the 26 of known physics (https://math.ucr.edu/home/baez/constants.html) and a voxel's size.
- 377 ohm follows from 1/137, Planck's constant and the charge, so it isn't counted.
- The first tally in the chat (8 entries, 4 of them real) had one resting level in place of two.

Limits: which readings are tried is my choice, seven of them. The top energy of an electron holds only for voxels that stand still (test 11, not checked). The twelve calculated entries are an open list, and their number means nothing by itself. The nine owed ones are what the datasheet leaves open as of this day.

Energy: a list moves none. In nothing, stored nothing, out nothing.
