# Challenge of the check "clock" (time.md, sections 1 to 4, 7a to 7d, Q2039 to Q2043)

Own scripts here: misc.py, shapes.py, loop.py, noise.py, energy.py, parts.py, compact.py, each with its .out. Copies of saved scripts ran in rerun/ (be_rates.py gives the saved output word for word).
Read: time.md, preregs/time.md, scripts/beats, scripts/syncing, living sections 9DI, 9KD, 9PB, 9PC, 9SA, 9UB; candidates.md as changed at 21:55Z (its clock part is the same as before).
Published pages came through a fetch tool that answers in parts: Anderson 0711.0285 (abstract, 1.4 to 1.6), Barbour/Foster/O Murchadha gr-qc/0012089, Barbour 0903.3489, Anderson/Mercati 1311.6541 (abstract), Girotti hep-th/9612059. Kelleher and Pooley were not opened.

## ANSWER: partly upheld, high
Tried: does the strong way follow from "beats compared only between neighbors"? No. The note's own net is a counterexample: only a partial order of beats, no outside clock, two speeds; equal-numbered beats of two neighbors act on different pulses (difference of the two orders 0.0). A second one: a square-root action with no clock, two waves of speed 0.577 and 0.5, run with a crooked label: equations met to 1e-16.
The core stands. Narrower in two places:
1. "Order can not be told and speeds still differ" holds for one meaning only. The checker's aether.py adds (1-c^2) times the shift by hand, so its 1.000 is c^2+(1-c^2). The result is nevertheless legitimate: pushing a surface along its own normal in two orders gives M dN - N dM from geometry alone, for any field (misc.py, 2). But where a state of rest can be found, it also marks a preferred order of far-apart events. So with "no preferred order can be found at all" the note's implication is right.
2. "Only the cubic net with equal grips" is too narrow: the net with 24 equal ties has such moves too, and so, on average, does a strewing alike in four directions (living 9PC).

## C1 upheld, high. C3 upheld, medium
The test note has a weak and a strong way; time.md never mentions the split (searched). Title and "no extra rule" are false for the weak way. Softened by section 1 bullet 3, section 3 (last paragraph), section 10 (first bullet), but the title and the bold bullet carry no such limit. C3: the ratio 0.577/0.500 is a count from inside; the note itself says "state of rest" in section 5.

## C2 upheld, medium
shapes.py, own cells and tables. Leaning boxes, 60 degrees: plain wave and light 0.761 to 1.316, electron 1.0000. At 85 degrees already 0.957 to 1.044. Strewn nearest-point cells: all 1.0000; the same cells with the middle of mass as place: plain 0.991 to 1.007, electron 1.0000; evened foam 0.9999 to 1.0001. be_foam.py builds nearest-point cells only (centers of the balls round four points), and time.md does not say so. Not high: it is a match before noise, and the note itself says that noise spoils it.
Wrong yardstick in the check: 1.7e-18 is the demand on the two TIES. On the speeds it is 2.5e-20 (sy_even.py; 2.5e-20 over 0.0147 = 1.7e-18). So the note's "16 powers of ten" is right (15.8).

## C4 partly upheld, low
True that the sentence says "what obeys, obeys". But the very next sentence says it can spoil anything less, with a number, and section 10 says no net is shown to obey. Own one-loop work in two gauges: 0 at equal grips, 1.29e-4 at 1.01, -0.0762 and +0.1487 e^2 at 0.5 and 2.

## C5 upheld, medium
noise.py: 1.2257, 1.53, 1.07; bare 2.00; staggered 0.50; on light's own parts 8.00, that is 2.00 for each of its four copies; one overlap form -0.07. Neither the line, the headline nor section 10 names the electron. The conclusion "equal grips do not come by themselves" keeps its sign for five of these and loses it for two.

## C6 partly upheld, low
The bullet gives the sign as its reason, and the sign is right in every film. Section 6 of the note says that with 8 equal grips the film can be cut at every beat. What is left: Q2042 (78.7 in 100; limit 3) is the step limit of a film that looks one beat back and one wall far.

## C7 partly upheld, low
energy.py: on a row of fixed spacings the two orders differ by 4.4e-5 of the energy at an advance of 0.3 and 4.4e-7 at 0.03, equal to the slope of the shift. Counted in lengths that go along with the shift 1e-6 and 1e-8 are left (grain). For whole beats on the net of Q2039 the difference is nought. The first-order change of 4e-3 belongs to one side beating alone, not to the two orders. True: no script stands behind the row, and it is not marked "by head".

## C8 upheld, medium
Seen: "Until we extend our approach to include fermions, we cannot claim ..."; "Hence relationalism alone does not locally imply the special relativity principle"; "more than one distinct finite fundamental propagation speed". Barbour's essay is about duration from change, and has nothing on a common top speed.

## C9 partly upheld, low
Section 1 says "for voxels at rest", and section 2 says that beats closing round every loop "holds in a vacuum that does not grow". The limit is given. Left: the definition itself is worded without it.

## C10 refuted
"Light's exact" is not in the note. Its words: "the electron half's is 5 in 100 off: the grain shows." Section 3 draws the point: "a grain is something to tell by. So a net can obey only for slow waves." Left as a remark: the script measures against the row's own difference. Against a true shift light is 1.6 and the electron half 6.5 in 100 short at 20 voxels (sin k/k = 0.9836, sin 2k/2k = 0.9355).

## CK
CK-C1 upheld (high), CK-C2 upheld (medium; the note does credit the theorem), CK-C4 upheld (medium).
CK-C3 partly: two of the five are told in section 3 ("nobody can tell one voxel from the next", "fields without a grain"); not told are the common beat, the common step, local and quadratic energies, and the outcomes nought and without limit.
CK-C5 partly: "by hand" is too strong, equal grips are an exact exchange of the sum; and section 1 bullet 6 says that it is a rule that does not come by itself.
CK-C6 as C4. CK-C7 upheld: 1 - 0.99^2 = 0.0199.
CK-C8 partly: time.md marks the rule "identity" twice and names the condition "one rule for walls and beats". Not told: the same constant for all three waves is the match itself, and walls must stand square.
CK-C9 upheld as no fault: 353.8 days, 207.4 ns.

## NEXT partly upheld, medium
First and fourth points stand (add the 24-tie net). Second stands with a remark: 8 is for the sum on the cubic net, four copies; in room such an electron is two. Not worked for 24 ties. Third stands with the right yardstick (2.5e-20 on speeds); soap-like foams were not worked by anybody.

## NEW-1 upheld, medium
Section 4 and "Next" of time.md recommend the electron on light's own parts. The living document has had it set aside since 19:59Z (section 9UB: "is always two electrons. That is out."; and the list of things ruled out). time.md does not mention the copies. Own count (parts.py): 8 parts in room, 8 levels at nought = two electrons; 16 parts in the sum = four.

## NEW-2 unclear, low
"1.5 parts in 10,000" at beats 1 in 100 longer: own value for the electron alone 1.29e-4. But if light's line is a line of phases (as in the note's own slip numbers), light's own noise moves light by 0.1467 e^2 for each unit of ln(beat/spacing), against the electron's 0.140. The parting would be about 6e-6, some 20 times less (compact.py). The working behind section 9PC's figure was not among my files. The conclusion does not change.
