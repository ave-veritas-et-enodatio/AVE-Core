# S3: the numbers and the opposite

**1. M13, the 1,080-member group: the conclusion HOLDS, the argument FALLS as written.**
- On a stiff grid only flat fields count, so the leak at a fixed box tends to 1 - 1/c, where c is the number of classes of commuting triples. The thirds alone give 27, so "at least 26/27" is right. I counted c = 3,258 by machine and by hand, so the limit is 0.9997.
- "At any fixed box" doesn't separate this group from color. For full SU(3) that leak also tends to 1, because the ratio falls like 1/β⁴ (my mode count).
- What separates them is one finite stiffness for all boxes. Equal free energies put the freeze at β = 4.04 for large boxes. For a 2⁴ box I get 3.92; 1906.11213 simulated 3.935(5).
- On paper, a theorem of Cao (2001.05627, finite groups, β above about 2,400) keeps long loops alive. With Kanazawa's inequality, every box up to about exp(2.76β)/37,000 steps then fails. A box of fixed size in meters needs only about exp(1.2β) steps, so the open statement is false here. I didn't check the join between Cao's endless grid and Kanazawa's closed box. Still larger boxes should fail too; that isn't proved.

Page: "A finite group of 1,080 turns inside SU(3) holds the three thirds and mixes the phases, yet above a stiffness of about 4 it freezes and is expected to let go."

**2. The third fact, "turns can be as small as you like": FALLS.** Two counter-cases inside SU(3) have such turns, and phases that mix:
- Rotations in three dimensions times the three thirds. Small turns never add up to a third, so the thirds freeze as in the bare count.
- Diagonal turns plus the swaps of the three phases. Small turns commute, so on a fine grid this is two kinds of light.

Among closed subgroups that contain the thirds, only SU(3) passes both conditions (my deduction).

Page: "The proof must use at least three facts: small turns mix among themselves, small turns add up to a whole third, and there aren't too many light carriers of color."

**3. M15: HOLDS.** My own code, with C3's inputs (glueball masses, winding lines, √σ from 420 to 485 MeV), gives 2 percent at 1.86 to 2.14 fm and 1 percent at 2.0 to 2.3 fm. The measured pressure adds about 3 percent to the width. The floor is 14.5 to 19 N against 157,000 N. β is 30.0 at 3.5e-29 m and 35.0 at 1e-31 m.

The list is too hard on the pull: `one_box_explicit` allows larger boxes. By my glueball sum, one 6.8 fm wide gives about 1,700 N from 6.8 fm on, not 70.

Page: "The floor is 15 newtons for the smallest passing box, and about 1,700 newtons if a box 7 femtometers wide leaks as little as the glueball masses say."

**4. M16: HOLDS, except "a million times beyond what's proved".** The first strong-coupling term, 960u⁸, gives 1 percent at β = 3.46, 2 percent at 3.75. Another Lean project states 3/20 for color, a factor of 25 away.

Page: "The smallest box really passes up to β of about 3.7. This proof reaches 1/250,000, another Lean file 3/20."

**5. M10, light: HOLDS.** Free photons alone give a leak of 0.857 at every size; whole flux quanta raise it to 0.996. That no box passes on a fine grid rests on Guth, Fröhlich and Spencer (from memory).

Page: "The same theorem is true for light, and on a fine grid light fails the test at every size."

**6. M14: HOLDS.** I get 1.75 fm at β = 1/250,000 and about 1 fm at 3/20.

**7. Certainty at β = 6.** The box has 24⁴ points and 10.6 million numbers (half box: 5.3 million). The logarithm of its sum, about -9 million, must be known to 0.01. Interval methods are far off: for two-phase color, unrefereed notes in run/C4/repos claim 0.64 and quote 0.81, while useful grids start near 2.3 (from memory). The credible road is M19's: bring every finer grid down to one coarse grid, then certify that one.

Page: "No simulation I know of has measured this leak number directly; the 2 femtometers are inferred from pressure and glueball masses."

**8. A vacuum of voxels.** Page: "Nothing here shows that voxels hold color."
- **Needed:** the two properties in point 2.
- **Put in by hand:** SU(3), the quantum weight, equal weight in all four directions, and β near 30. A change of 0.1 in β changes the pull by 27 percent.
- **"Finitely many settings let go": HOLDS IF** the settings form a group under Wilson's energy. By my free-energy estimate a link needs some 10 million settings (24 bits) to stay unfrozen at β = 30. Counter-case: quantum links (hep-th/9704106) keep exact SU(3) with finitely many states. The smallest version is left open there.

**9. Next to attack:** "I know of no way to bound it." First simulate the leak at β = 5.7 with 12⁴ points.

**Not checked:** Cao's proof, other projects' proofs, any Lean build, simulations of point 2's groups.
