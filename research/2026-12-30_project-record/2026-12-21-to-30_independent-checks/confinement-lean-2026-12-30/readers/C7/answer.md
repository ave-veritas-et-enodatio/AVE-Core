# C7: Can the Lean files be trusted?

**Verdict.** I found no trick. I compiled nothing: READY was not there when I stopped at 17:19 UTC. So "it compiles" and "only three standard axioms" remain the author's word, and every STANDS below needs that word to be true. The weak spots are page sentences that say more than their theorems.

## 1. The hunt: STANDS

- None of the listed words occurs in the 23 files: no sorry, axiom, opaque, native_decide, unsafe, macro, notation or the rest. No look-alike letters. Bare files, commented files and zip hold the same code.
- The one option set only silences a warning.
- Every added instance is a proposition, so none can swap the topology, order or measure on SU(n). Those come from Mathlib; Haar measure has total mass 1.
- `Confine.Inv` hides Mathlib's class `Inv`, but the sign ⁻¹ still means the group inverse.
- `BoxFamily` lists the hard facts as fields. `boxes` in OneBox.lean proves every field, so nothing is assumed there.
- One trap: by Lean's default, a misspelled name in a statement silently becomes "for all". My scan of every statement found none. Compile with `-DautoImplicit=false` to be sure.

## 2. Can the hypotheses be met?

- **SU_one_box, SU_pair_confines, SU_one_box_gap, SU_strong_coupling: STAND, and are not empty.** No type class stays open. The box L = 2 passes for β from 0 to 1/250,000. There the share in a 512 × 512 × 8192 × 8192 box is at most 1/12, against a ceiling of 2/3. The same conclusion is false for the count of three at β = 5, so it says something. For n = 1 it is empty (the share is 0); the pair theorem asks for n of at least 2.
- **SU3_explicit: STANDS.** It asks for 1%. The proved leak is at most 4096β, which is 1.64% at 1/250,000, so it reaches only β = 1/409,600.
- **color_held_if_good_box: STANDS ONLY IF its hypothesis holds, and nobody has met it.** It needs a passing box at every large β, and passing boxes are proved only near zero. I tried two ways round. With step = 1/L(β) it shrinks to "every stiff grid has some passing box", still unknown. With step = |β| + 1 it is false. `step` is any positive function, so the meter is put in by hand. The theorem also gives no bound in meters on where the pull starts.
- **SU_first_failure: STANDS, but decides nothing.** It follows from continuity alone.
- **count_of_three_lets_go: STANDS**, for boxes l × l × w × w with w at least 16l.
- **act_is_wilson: STANDS.** I copied the definitions literally and tried random SU(3) links: agreement to 12 decimals. The twisted energy is gauge invariant and the twist can be moved. The files prove neither; my test 4 should.

## 3. Sentences to change

1. "color is held at every larger distance": FALLS as a report of Lean. Write: "color is held at a length set by that box and at every doubling of it, in closed boxes of a set shape."
2. "The same with numbers" (SU3_explicit): FALLS. That theorem bounds the twist share, not the pair. Write: "The lone-phase share, with numbers". My test 5 has the missing pair version.
3. "A passing box exists": cite `box_passes`. SU_strong_coupling states only the consequence.
4. "Every signal dies off exponentially along the grid", and "every connected correlation" in the README: FALL. Write: "Any two readings of the space links, half a box apart in time, lose touch exponentially, in boxes of one shape."
5. "One least tension serves every fine grid": write: "If the open statement holds for the grid step you put in, one least tension serves every fine grid. Lean does not yet say from which distance in meters." Test 5 adds that line.
6. "(linear_circuit_spreads)": BY LABEL. The theorem is the sum R · a · (1/a)² = R/a, with no network in it. It is also the only theorem on the page that Main.lean does not list. Write: "(my estimate; Lean checks only the sum)".
7. lone_phase_needs_wire STANDS, but holds for ordinary currents too. Add: "This is not special to color." balanced_three_free says only that 1 + 1 + 1 = 0 modulo 3.
8. "the only turn of that kind is a whole third": BY LABEL in part. Lean shows that the turn commutes with everything. Add: "That only whole thirds do so in SU(3) is textbook, not in the files."

## 4. Tests handed over, none compiled

In /home/user/audit72/tests/, each `.lean`:
- `C7_1_axioms`: at most three axioms per theorem, and `bad: #[]`.
- `C7_2_numbers`: the cases above, down to numbers.
- `C7_3_absurd`: no False; shows which hypothesis stops each silly case.
- `C7_4_definitions`: leak 0 at β = 0, share between 0 and 1 - 1/N, gauge invariance, moving the twist.
- `C7_5_repairs`: the two missing theorems.

Errors there may be my typing. Then run `leanchecker` on the compiled files.

## 5. Borrowed and not checked

Borrowed: Lean's kernel, Mathlib, its three axioms. Not checked: any compile, the 68 seconds, the lakefile, the proof steps, the physics numbers.

All variables and instances: /home/user/audit72/run/C7/variables.txt.
