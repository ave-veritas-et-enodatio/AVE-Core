# Hunt for baked-in assumptions, reader G

The verdict on AVE-Core's rule as written stands. The best version of Grant's idea was not tried. In my sum it passes the review's three lines, though not cleanly.

## Three findings that change most

**1. "a back EMF would sit on the gas, because the gas is what got braked."** Letter B.
- That is one coil's self-inductance. In a transformer the primary changes and the answering current flows in the other coil. If that coil is lossless it holds its flux, so when the gas leaves, its current makes up the loss.
- Named parts: the gas is the primary. Lossless vacuum loops that ride with the galaxies are the secondary. AVE's rule sets the strength, from all visible matter before the collision.
- The sum: each cluster keeps one round halo from before the collision, moved along with its galaxies. The gas now has only its weight. The big cluster's gas is as measured inside 1 Mpc. The small one gets its measured bullet gas plus an envelope of 0.7 to 3 × 10¹³ suns, which is my pick.
- Result: P, S and L of `bullet_check.py` all hold in 15 of 18 settings. Three miss S by a hair (0.238, line 0.24). The middle setting gives strengths of 0.255 and 0.189 (measured 0.36 ± 0.06 and 0.20 ± 0.05), and the small cluster's peak is 4 kpc from its galaxies.
- D631-7 keeps its halo from gas and stars, because nothing was torn apart there.
- Against it: galaxies to gas is 1.16 after the 60 kpc blur, below the review's 1.3 for a clear place, and a small cluster less compact beforehand gives 0.97 to 1.03, with the peak on the gas in 6 of 12 settings. The big cluster is about a fifth short inside 250 kpc, 1.27 against 1.59 to 1.67 × 10¹⁴ suns. The small one fits, 0.90 against 0.87. I tried it after all the others.
- What would strike it: the gas must not get a fresh halo. With 30% of one the place holds, with 50% it is lost. So a new answer must take longer than about 0.2 to 0.4 billion years. Then a dwarf galaxy made recently from torn-out gas should turn as its visible matter alone says.
- Not explained: what ties the loops to the galaxies. Pinning where the pull exceeds a₀, as in a superconductor, is only a lead.
- Verdict: STANDS ONLY IF the answer is the gas's own, or follows the matter present now. "Visible matter present now" is the premise under all five readings, and "What this rests on" doesn't list it.

**2. "As a store that coasts with the galaxies ... Right place."** Letter P. The only store calculated is the control, with halos fitted to the lens. Coasting alone gives no clear place. Even with the rule's ceiling held at every radius I get 1.15, where the fitted lens has 1.64. Verdict: STANDS ONLY IF the store is also compact enough. The row should say "shape fitted".

**3. A loose strain is "gone by now, unless it runs exactly as fast as the galaxies", and "one speed would have to fit every collision."** Letter B.
- Both assume a line without a cutoff. Give each node of an LC ladder a coil to ground beside its capacitor. Then a pulse can travel at any speed between zero and light's, set at launch.
- The sum: a pulse 100 kpc wide stays together for 0.15 billion years if the cutoff period is shorter than about 4,500 years.
- Its closest relative in print is wave dark matter. If it bends light by its weight, the bill of 1.6 × 10⁶¹ J remains.
- Verdict: STANDS ONLY IF the vacuum has no cutoff.

## Smaller findings

**4. "Taken literally it shorts everything ... within 16 to 114 km."** Letter B. That depth is for fields that push on electric charge, and nobody said the halo does. For a field that couples to weight the same formula gives about 100 million parsecs, so no short. A lossless plasma also keeps a field it already holds and carries it along, which would put the answer on the gas. Verdict: BY LABEL. Drop the sentence and keep the 24 softened settings.

**5. A literal mutual inductance between moving weights** isn't priced. In known gravity it is about 4v²/c² of the weight, 0.0003 to 0.001 here. The lens needs about 5 times the visible weight, so this is 5,000 to 16,000 times too weak. Grant's coupling must be new.

**6. "That a halo bends light as weight does."** Letter R for single galaxies, B here. If the extra pull bent light about 2.2 times as hard, the "all visible matter" strengths would fit both clusters. The place STANDS, on the gas. The strength STANDS ONLY IF this factor is 1.

**7. "The strength of the lens, by Einstein's light bending."** Letter R, not quite the right law. κ comes from stretched images and geometry, plus a zero level at the map's edge. Einstein's law and the distances (not listed) enter when a pull is turned into κ or a lens into suns.

**8. "About 3 × 10⁵⁵ J."** Letter B. That is only inside 250 kpc. The review's own program prints 1.9 × 10⁵⁶ J inside 800 kpc. The collision can still pay, with 5 to 16 times to spare.

## What stands, with the counter-case tried

**9. The rule as a recipe at each place.** Letter T. Its curl is real, up to 0.25 a₀, but the program takes only the divergence, which is exactly Milgrom's later field equation. I also solved Bekenstein and Milgrom's equation on a 16 kpc grid. Strengths move by at most 0.002. STANDS.

**10. Depth.** Letter P, not listed. With the small cluster up to 2,000 kpc further back its strength goes from 0.117 to 0.125, and the gas stays higher. STANDS.

**11. The gas weight.** Letter R: X-ray light goes with density squared, for smooth hot gas. Clumps lower the true weight, but a third of it needs a clumping factor of 9. STANDS.

**12. Energy as weight times c².** Letter B, and the page says "if". STANDS as worded.

## Sentence for the page
"A halo set by all visible matter before the collision and carried along by the galaxies meets our three pass lines, but its place is not clear-cut, the big cluster stays a fifth too light within 250 kpc, and nothing yet explains what ties it to the galaxies."

Scripts, in /home/user/audit65/run/G/: `formal.py`, `frozen.py`, `more.py`, `aqual.py`.
