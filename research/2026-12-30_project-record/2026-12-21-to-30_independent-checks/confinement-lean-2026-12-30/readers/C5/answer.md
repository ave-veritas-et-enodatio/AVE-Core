# C5: What was known before, and the five routes

**1. "One box is enough, on paper: Tomboulis and Yaffe for two phases, Kanazawa for any number" FALLS.**
Kanazawa's Theorem 2 bounds a loop by the twist of the same periodic box: SU(N), any one-plaquette action, any dimension, sides a power of two times the loop. It never passes to a larger box. Their companion paper (0805.2742) calls the volume dependence "worthwhile to study". A 2001 paper co-written by Tomboulis (hep-lat/0108017) quotes the 1985 inequality the same way and assumes the decay "for sufficiently large" boxes.

The step from one box to all larger ones is from this autumn: OpenAI's O(4) and spin-chain preprints, then Grover (2611.07400) for higher dimensions. For the pull it is Theorem 20.307 of the yang-mills-vortex notes. Both Lean projects say the idea isn't theirs.

Replace with: "A loop bounded by the twist of its own box: Tomboulis and Yaffe (1985) for two phases, Kanazawa (2008) for any number. One box deciding all larger ones: OpenAI and Grover (autumn 2026) for the gap, the yang-mills-vortex notes for the pull. My proof follows those notes."

**2. "So the proof must use both facts: the phases mix, and nothing else in the vacuum carries color" FALLS.**
- Mixing isn't enough. Counter-case: the 1080-element subgroup of SU(3). It holds the three thirds, its phases mix, and nothing else carries color. With Wilson's action it freezes near β = 3.6 in simulations (1906.11213). A frozen closed box has several equal lowest states, so large boxes should fail. That last step is my deduction. The Lean count theorem covers only commuting groups.
- "Nothing else" is too strong. The conformal case has massless carriers. Very heavy ones drop out, and color should hold again.

Replace with: "So the proof must use at least three facts: the phases mix, a turn can be as small as you like, and there aren't too many light carriers of color."

For a vacuum of parts this matters: under Wilson's energy, links with finitely many settings should let go on fine grids.

In the table, replace "so the phases have to mix", which doesn't follow, with "so the proof needs more than the count."

**3. "Turns that follow the field ... lose their grip once its stiffness is of order one, before a box passes" is BY LABEL.**
The page calls it an estimate. The cousin speaks against the mechanism: its bound holds at every finite stiffness, and the twist cost falls as 1/log N. A box also passes only where the stiffness is itself of order one, so such an estimate can't say which comes first.

The page misses the closest precedent. OpenAI's "Sharp mass bounds for the two-dimensional O(4) model" proves the analog of GoodBoxOfFixedSize in two dimensions. It blocks every fine grid down to one large fixed stiffness and compares it with a reference grid whose box passes.

Replace with: "For the O(4) cousin, one box of fixed physical size is proved to pass on every fine grid. That proof first needs decay at every fixed stiffness, which color lacks. I don't know whether turns that follow the field can supply it."

Ding, Huang and Yang (2611.04908) prove the cousin's decay independently.

**4. "With five or more phases ... I expect every box to fail" STANDS ONLY IF the simulated jump is real.**
Then it follows. With two coexisting states Z is about 2·exp(-fV), so the leak tends to 1 - 2/4 = 1/2. One passing box would force it to 0. 2311.10243 finds the jump at β = 16.66, 24.39, 33.60 and 44.24 for five to eight phases, and a smooth crossover for four or fewer.

One size for every fine grid survives, because the jump sits at one coarse coupling. "Every coupling has a passing box" doesn't, for five or more. Add to the SU_first_failure row: "A failed box doesn't mean the pull is gone: both states at the jump are believed to hold color."

**5. "New here ... the proof that counting thirds alone fails the test" STANDS ONLY IF limited to Lean.**
Letting go in four dimensions is old: Wegner (1971), Creutz, Jacobs and Rebbi (1979, simulation), Marra and Miracle-Solé (1979, two phases), Borgs (1984, finite commuting groups). I know these only through later papers. The vortex notes already state that a perimeter law excludes a passing box.

Replace with: "New here, as far as I could find: both statements checked in Lean, with numbers."

**6. The rest**
- Conformal claim: STANDS as simulation, for massless carriers. 2408.00171 (April 2026) still calls it "a likely conclusion".
- Series and parallel: STANDS. My rerun agrees. Add that Tomboulis (0707.2179) built a proof on it, which Ito and Seiler (0711.4930) and Kanazawa found incomplete.
- Strong coupling: 1/250,000 is where this proof stops, not the route. The notes claim 0.428 for two phases.
- Direct computation: BY LABEL, and the page says so.

**Not checked:** the 1985 paper (I couldn't open it), the proofs in the 2026 preprints and notes, any Lean build. Uncompiled test: /home/user/audit72/tests/C5_jump.lean should show that if a doubled box fails, so does the smaller one.
