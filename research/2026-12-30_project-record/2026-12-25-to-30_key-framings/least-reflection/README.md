# Least reflection, simple numbers worked again (December 26, 2026)

For framing 80 of "Key vacuum framings from the walk". My own set-up on Kelvin's foam and on a plain chain, on paper only, beside section 9LA of the branch's living document (commit `7326b634`). A Claude's sums, not a person's check. ħ, light's speed and 377 Ω are put in. Joules are for the widest voxel, 3.5 × 10⁻²⁹ m, where a beat (ħc over the width) is 903 J.

Grant's working assumption, that no voxel has a state of its own, is set aside here, as in the result: every wall and every seam has a value of its own, or nothing could trim itself.

| What | Here | Section 9LA | Script | When |
| --- | --- | --- | --- | --- |
| One sharp step in a line costs, in quanta times the share sent back | 0.2500, 0.2519 | a quarter | `chain.py` | before reading |
| A ripple of the ohms on a chain | their closed form, to 5 digits | the closed form | `ripple.py` | before |
| A slow ripple on the foam, ħc over the width squared | 0.23 | 0.218 to 0.235 | `foam_kappa.py` | before |
| Seams follow walls at 0, 30, 45, 60 degrees | 1, 0.8, 0, −0.8 | the same | by hand | before |
| A patch evened out in the age of the universe | some 7 cm | 8 cm | by hand | before |
| Ohms that would hold light as an electron | 1.9 × 10¹⁹ J | 2 × 10¹⁹ J | by hand | before |
| Edge for the hold on a wall | a push as 1/gap: lowest curvature exactly 0, all ohms together; the next is 0.11 | 1/gap, from 200 uneven foams | `edge.py 2 alike` | after |
| One gap sets wall and coil: hold needed for each ln(gap)² | 365 J (walls alike), 490 J (by area) | 365 J (alike) | `one_gap2.py 2 alike`, `… 2 area`, `… 3 alike` | after |
| so 10 percent thicker costs more than | 1.8 J, 2.5 J | 1.8 J | the same | after |
| Light's noise in a voxel at rest | 11.3 beats (alike), 11.8 (by area) | 11.3 | `bands.py alike`, `… area` | after |
| of that in the two waves that we see as light | 2.5 beats | not given | `bands.py` | after |
| An electron's weight as a reflection at each voxel | 9 × 10⁻¹⁷ | the same | by hand | after |

**The edge, by hand.** A shift of all capacitors up and all coils down by the same factor leaves L times C alone, so light's noise doesn't change, and a push that is steady on a log scale (a force as 1/gap) gives nothing back either. So the curvature is exactly zero there, and any faster push makes it positive. Every other pattern on 16 voxels already costs energy at the edge.

**22 beats or 11?** Section 9UE has 22 beats for a voxel in a liquid with light alone. That is light's noise (17 to 20 beats) and the voxels' own sway (2 to 6) in foams without order. An even foam that stands still has 11.3. Both hold.

**Not worked here:** the hump in a deep foam (walls and seams alike to 0.2 percent), light that is sent in (16 to 22 times more comes back), the whole charge under trimming, and the trapped light.

## Energy ledger, a voxel

| | In | Stored | Out | Who pays |
| --- | --- | --- | --- | --- |
| The even foam at rest | nothing | light's noise 10,200 J, held by the prestrain | nothing | nobody; who put the prestrain there isn't known |
| L and C up by 10 percent in the middle of a hump, on average | 38 J | 528 J more in the prestrain, 490 J less in light's noise | nothing | whatever eases the prestrain, a mass; no gap |

The second row by hand: with a mean shift of 0.05 and a mean square of 0.00375 the noise falls by 10,165 × (0.05 − 0.0019) = 489 J, a prestrain that goes as 1/gap² takes 10,165 × (0.05 + 0.0019) = 527 J, and the difference is 38 J.

Runs take 5 to 45 seconds each with python3 and numpy. `foam_kappa.py`, `one_gap2.py`, `edge.py` and `bands.py` need the folder's other files beside them.
