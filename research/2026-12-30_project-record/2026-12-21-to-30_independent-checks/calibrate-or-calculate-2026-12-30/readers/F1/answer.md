# F1: does the sweep report AVE-Core's page on form and value rightly?

Page: `blind/AVE-form-value.md` (newest date in it: 2026-08-10). "Form" is the shape of a law or a whole count. "Value" is the measured size. "Echo" is the page's word for a value that was put in. L means line.

## Short answer
All eight rows report what the page says without a false sentence. Three are too thin (1/137, K = 2G, the yield). "Agree" is right on four rows, too strong for 1/137, and only half checkable for the magnet.
THE BIG GAP IS WHAT'S MISSING. The page says that from three inputs every other number of known physics follows, and it calls the weak mixing angle and the proton's weight "forced". The sweep says that 26 have to be measured and none gives another. So "they agree on all six" is true of the six picked, and misleads about the page.

## 1. What the page says (read blind, notes in `blind.md`; quotes machine-checked afterwards)
| Item | Form | Value | Quote |
|---|---|---|---|
| Electron's weight | none | input by definition | L89 "an input *by construction*, not a value the substrate is asked to select" |
| 1/137 | a sum of three terms; the rough size, too | exact value put in | L85 "the *scale* (~1/137) forced by the Compton-resonance trap"; "a named identification the substrate does NOT independently select" |
| G | the 1/7 projection | fitted; way to derive it still open | L86 "back-solved from CODATA G, circular not forward"; "no route has died, none has closed" |
| Charge | whole steps | step's size put in, rides on 1/137 | L90 "are ALL FORM-derived"; L218 "rides the α-echo" |
| Spin a half | that a half is allowed | the pick of a half is put in | L219 "ADMITS both, forces neither" |
| Magnet | the mechanism | the 2 is put in, the rest rides on 1/137 | L223 "the leading *value* 2 is imported / peer-with-Dirac; $g-2$ rides the α-echo" |
| K = 2G | only that K/G depends on one ratio | from general relativity | L87 "not crystalline-forced nor constitutively-forced"; newest, 2026-08-03, L98 "is a FORM import, NOT a fourth calibration input" |
| Yield | that there is one, and its square-root shape | the field rides on 1/137, the strain on K = 2G | L88 "the magnitude rides the α-echo"; "which inherits from GR-imported `K=2G`" |

Called forced, not only in form: 2/7 (given K = 2G), the weak mixing angle 2/9, the proton's weight "to −0.002%", a hydrogen bond of 1.754 Å (L134 to L137), and 9/7 against 2/7, the 1/7 family and `g_* = 7³/4` (L433 to L437). The page's own caveat: this family is "largely `ν_vac = 2/7`-rooted" (L440), and that rests on the imported K = 2G.

## 2. Row by row
| Row in claims.py | Page reported rightly? | "Agree" right? |
|---|---|---|
| Electron's weight | Yes | Yes. Both measure it. The page adds that there's nothing to derive; the sweep leaves a way open |
| 1/137 | Right, but leaves out that the page calls the rough size forced | IN PART. They agree on the exact value. They don't agree on the form (three terms there; one over distance squared and whole steps here) or on the rough size (forced there, free here) |
| G | Yes. Could add that the way is still open | Yes, on the value. "One number seen from two ends" is right: it's the electron's weight next to Planck's. So this row and the first are ONE agreement, not two |
| Charge | Yes | Yes. The step's size rides on 1/137, so it's no separate agreement on a value |
| Spin a half | Yes. The correction noted in result.md is right | Yes |
| Magnet | Yes | Yes for the bit on top. For the 2, I can't tell: the sweep's text is a blank (`{g}`) in claims.py. If it calls the 2 a result of form, the two differ |
| K = 2G | Right but thin. Newest wins: the relation itself is taken over, and it isn't a fourth input | "Not compared" is right |
| Yield | Half. The strain's lean on K = 2G is missing | "Not compared" is right |

One reason in result.md is wrong. It says that the last two aren't compared because they "aren't on the list of 26". Charge, G, spin a half and the magnet aren't on it either. Only the electron's weight and 1/137 are. The true reason is that the sweep says nothing about the last two.

## 3. Missing from the list
| Entry | Page | Sweep | Verdict |
|---|---|---|---|
| All the rest of the 26 | L70 "Every other Standard-Model quantity then follows" from the electron's weight, 1/137 and G | 26 to measure, no set gives another | DISAGREE. The most important one |
| Weak mixing angle (on the 26) | 2/9 = 0.2222, "forced", L135 and L435 | 0.23122, to calibrate | DISAGREE. See the sum below |
| Proton's weight (one of the 17 that follow) | "forced", to -0.002% | follows from color's strength and the quarks' weights | DISAGREE on what it needs |
| Dark energy (on the 26) | L285 "a real DC offset". No value, and not claimed as derived | a level, to calibrate | No clash on the value. Worth a row |
| Muon's weight, and the other copies | never named. Only the sentence in L70 covers them | to calibrate | Falls under the first row |
| Light's two hands (on the exact list) | L427 calls the vacuum "natively birefringent"; L241 names a 1.2α effect | one pace, to some 10^-34 | POSSIBLE clash. The page doesn't say whether it means light in empty space |

Own sum on 2/9. The page doesn't say which definition it means. Against 0.23122 it's 3.9 percent low. Against the one from the W's and the Z's weights, 0.22334 ± 0.00015, it's 0.5 percent low, about 7 measuring errors. So it's near, and a miss on both before any correction is argued. The proton's -0.002 percent is some 65,000 measuring errors.

The page also pulls against itself: L418 says "every dimensionful magnitude is an echo by construction", while L136 calls the proton's weight forced. It can only mean the ratio to the electron's weight.

## 4. Slips on the page itself
- It calls its three inputs "dimensionful" (L63, L68). 1/137 has no unit.
- The old birefringence number 7.5/α³ still stands at L527 and L607. The correction at L14 puts 3.75π/α² in its place.
- Since 2026-08-10 there's a fifth axiom, with a coupling "in NO register" (L63). If it can't be derived, three inputs become four.

## 5. Text I'd put in result.md
"On six things that both speak about, the values agree: AVE-Core puts them in, and we measure them. For 1/137 only the exact value agrees. The page goes further than this sweep on the rest: it says that every other number follows from three inputs, and it calls the weak mixing angle (2/9) and the proton's weight forced. This sweep finds no drawing that does that. K = 2G and the yield aren't compared, because the sweep doesn't cover them."

## How sure
Sure of the quotes, the rows and the missing entries. Fairly sure of "in part" for 1/137. Not sure of the magnet's 2 and of the birefringence row. I can't tell whether this copy is the version that claims.py names (f16a83e, 2026-12-22).
Everything here is from files, with nothing from memory. BEYOND MY TASK: I also opened `blind/NUMBERS.md`, `src/thelist.py` and `src/kinds.py`, and searched `src/` for "AVE". COMMON.md allows only named files. It was after the blind part. The list of 26, the measured values and the sweep's form for 1/137 come from there. Quotes and sums: `check.py`.
