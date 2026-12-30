# S2: P1 to P7 and C1 to C7

The draft is mostly right, but too hard in P1, P2, P4 and C6, and C3 names the wrong rescue.

**C1 HOLDS.** My matrices, up to 1,200 voxels: with walls by shape the scattering dies out for long waves, with trimmed walls it levels off. Page: "Long waves still run alike in every direction, but the trims would scatter light over 1 PeV within some 10⁸ m, so light rules that foam out too."

**C3 HOLDS IF** a mechanism is given. Even spacing is not enough. I shook neat rows voxel by voxel: the spacing evens out, a stand-in push does not. The pushes themselves must cancel between neighbors. In a golden-ratio row (trick 13) a function of five neighbors does: its running sum stays under 3 over 4 million voxels, where chance gives 1,400. Page: "This strikes foams whose voxels lie by chance. A pattern whose pushes cancel between neighbors, as golden-ratio rows may, is not struck. Nobody has worked an electron on one."

**P2 HOLDS IF** "cold" goes. My refit of the oldest light gives a lost share of (-0.7 ± 4.6) × 10⁻⁵, so 10⁻⁴ is right. Resistors that always stood at 2.7 K loosen the limit only 1.6 times, because the light was hotter before. Only resistors that cooled exactly with the light hide, and even then far suns would look dimmer. Page: "over 6 × 10⁶³ Ω, or some 10⁶⁰ Ω if the resistors were always exactly as warm as the oldest light."

**P4: the row HOLDS, "no passive 3D net" FALLS.** Gyrators between the walls of light's two sideways swings give an equal turn at every long wave, without loss or growth. But it changes sign for light coming the other way. The reading has one sign over the sky, and my net for that makes long waves grow. Page: "No net without a supply turns light alike at every beat and in every direction."

**P5 HOLDS IF** a wall's bend hangs on its own voltage only. If it mixes walls and seams, as in known physics, the magnet tests walls too, but 10¹⁷ times more weakly than the LHC. Page: "Trick 5 is the exception: its part bends less than measurements allow, but its light is far too strong."

**P1 HOLDS, but 4.7 megohms FALLS.** That is a whole layer of walls across light's way. One voxel alone could be a dead short and no light would show it. Leaks cannot cancel, so the limit is on the average. Page: "Limits for all 10⁵⁷ voxels in light's way, shared out evenly. They say nothing about one voxel."

**P6 HOLDS, but softer.** 2.3 × 10⁻⁸ rests on one photon and one scattering length. With both photons and three lengths I get 6 × 10⁻⁸.

**P3 HOLDS IF** the charge rests in the net. If the net rests with the oldest light, we cross it at 370 km/s, and a charge here keeps its nearby field and trails a swinging wake. Page: "light gets a lowest beat, as in a plasma."

**P7 HOLDS.** The worst gap is walls that are stronger one way. An even lean shared by everything needs no row.

**C6: first half HOLDS, second FALLS.** On a node with two rails, a step from rail to rail stores nothing extra, as the page says. The reader's bill comes from four waves on one voxel. Page: "No standard SPICE part does this. A single-electron box at half a step does it for one node, and [SPICE models of it exist](https://www.osti.gov/biblio/21513225). Missing are exclusion between nodes and two mirrored halves."

**C5 HOLDS.** The author's own note has the third condition. Page, added: "and no voxel has a state of its own."

**C4 HOLDS** as one trial with a simpler electron. Page: "One trial with capacitors alone failed. The count of walls was for a held charge."

**C2 HOLDS, petty:** "4,581 and 5,154 J without a box." **C7 is petty:** "some centimeters" is right.

## Best form of the table (cubes 10⁻³¹ m wide)

| Flaw | Counts | Limit | Reading | Borrowed law |
|---|---|---|---|---|
| Leak across walls | average | over 6 × 10⁶³ Ω | oldest light's spectrum | equal loss, Planck |
| Resistance in seams | average, same budget | under 3.6 × 10⁻⁵⁹ Ω | same | same |
| Coil across walls | in step | over 6 × 10⁴⁷ H (bursts alone: 8 × 10⁴⁰) | 10⁻¹⁸ eV | plasma |
| Walls stronger one way | in step | some 10⁻³⁷ | [polarized bursts](https://arxiv.org/abs/1301.5367) | two paces |
| Walls and seams stronger one way | in step | some 10⁻¹⁸ | [light there and back](https://arxiv.org/abs/1412.6954) | one pace |
| Hand | in step | 2 × 10⁻¹⁹ of a full hand | [bursts](https://arxiv.org/abs/2503.18277) | beat squared |
| Equal turn | in step | 3.7 × 10⁻⁶⁰ rad, a reading | [0.277°](https://arxiv.org/abs/2608.06480) | sum along the way |
| Bend of walls | all alike | 2 × 10⁵ per V² beyond pairs | [LHC](https://arxiv.org/abs/1703.08450) | Born-Infeld |
| Swing of ohms | in step | 8.5 × 10⁻²⁶ | dark sky | light's noise |
| Balanced supply | average | 8 × 10⁻¹⁸ of an e-fold | dark sky | gain's noise |
| Differences | chance | 6 × 10⁻⁸ | [Cygnus X-3](https://arxiv.org/abs/2512.16638) | Rayleigh |

**Not checked:** the spectrum's table (typed from memory, same as the reader's), the dark-sky rows, C4's program, C7's range beyond one sum, the electron's real push. I know the SPICE model by title only.
