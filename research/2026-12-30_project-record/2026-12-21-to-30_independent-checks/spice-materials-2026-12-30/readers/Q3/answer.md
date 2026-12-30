# Q3. Held charge, electron, still foam

**1. A trimmed foam loses light. "Light still runs alike in every direction" STANDS ONLY IF waves are long.** trim.py reran: six of six trimmed, medians 9 to 13 %, single walls times 0.30 to 2.44. One trimmed foam still had two waves, 0.9965 to 0.9974 of smooth pace at 20 voxels. But a trimmed wall no longer goes by its shape. By shape, unevenness cancels over long waves (area times distance adds up to volume). Trims break that. My matrices (seven foams, first order) give light of 1 PeV some 3 x 10^7 to 2 x 10^8 m, against the page's 4 x 10^19 m. Replace the sentence with: "Long waves still run alike in every direction, but the trims would scatter light over 1 PeV within some 10^8 m."

**2. 4,604 J and 5,126 J FALL as values for an endless net.** Mine, and the author's own oncharge.py: 4,581 and 5,154 J. The page's come from boxes of 64 and 54 voxels (3,581 and 4,043 J), plus one capacitor for everything outside (1,023 J in rows). Only the material files say so. Boxes 64 on a side: 4,517 and 5,103 J. Write: "4,581 J in rows, 5,154 J in ours, in an endless net. Sheet M6 uses a small box with an even counter-charge and one capacitor for the rest, half a percent off."

**3. "Up to 1,066 J more" STANDS ONLY IF you mean the eight voxels tried.** All 64 of that foam span 1,539 J. Three foams of 1,000 span 3,600 J (scatter 10 %); relaxed foams scatter 1 to 4 %. "Every place costs the same" STANDS, by symmetry.

**4. "Still foam, out" STANDS ONLY IF its unevenness is pure chance from voxel to voxel.**
- Rework: path = 2 pi (reduced wavelength)^2 / (push^2 x width). Their push of 2 x 10^-6 gives 0.33 mm at 3.5e-29 m and 12 cm at 1e-31 m. With the page's own 471 ohms (1/109.6), 1 to 8 cm.
- My plain tie, without their stages, pushes 10 to 20 times harder: 0.2 to 1 mm.
- Opposite tried: a tie of two colors, where no voxel lifts a half. The chance push came back through uneven hops (walls off 10 %).
- Untried counter-case: a still foam evened out over long waves. The electron's wave spans billions of voxels. If the push faded as voxel width over wavelength, 2 x 10^-6 would drop to 2 x 10^-15. Up to 2.6 x 10^-14 is allowed, so that foam would pass.
- 7 x 10^14 m is the radius of the circle in 112 microgauss, [from one photon of 1.1 PeV](https://arxiv.org/pdf/2111.06545) and a one-zone model.

Add: "This holds for foams whose voxels differ by pure chance. A still foam evened out over long distances isn't ruled out."

**5. "Nobody has tried to trim that away."** I did, with capacitors only and my tie. On every voxel: none of six got there (54 to 99 % removed, walls running to nought or a thousandfold). For the 27 longest wave patterns only: six of six, but walls change by 50 to 90 %. By point 1 light would then suffer. "There may be room" is BY LABEL: its count of walls is for the held charge.

**6. "An electron is not held" STANDS ONLY IF** three things hold, not two: exclusion, halves apart, and no voxel with a state of its own (the third is missing). All is first order, borrowed (Weisskopf 1939), and needs some 37 stages nobody can build. Add these.

**7. "Some 15 %" STANDS.** 15.4 % at 1e-31 m with 1/137, about 17 % with the charge growing as 471 ohms demands. 13.4 % is for 3.5e-29 m.

**8. "Walls off by 10 %": STANDS.** 2.9 x 10^9 m for cubes; half if seams stray too.

**9. The third question has an answer. "No SPICE part does this" is BY LABEL.** A single-electron box or Cooper-pair box held at half a step costs the same with n or n+1 charges. It has a known [quantum capacitance](https://arxiv.org/pdf/cond-mat/0503531). A behavioral source can copy one node's average; [such SPICE models exist](https://www.doi.org/10.1143/JJAP.39.2321) (I read only the title). Missing: exclusion between nodes, mirrored halves, an exact half step everywhere. Also, "one more charge stores nothing extra" FALLS for a whole charge on one voxel: two filled waves still cost half the voxel's own bill. Write: "so that a small shift of its odds stores nothing extra". "Without it no net can weigh an electron" becomes "no circuit".

**Assumed:** area over distance, 1e-31 m, first order, small boxes. **Borrowed:** Maxwell on a net, 1/109.6, exclusion, golden rule, Crab model.

**Not checked:** the row of stages, foams that move, LTspice, second order.
