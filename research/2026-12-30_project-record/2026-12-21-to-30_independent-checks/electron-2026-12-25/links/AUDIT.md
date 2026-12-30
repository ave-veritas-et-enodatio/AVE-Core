# Independent check of the step "links" (Q834 to Q842)

Order kept: test note, own work and `own_verdict.md` (08:28 by the file date), then the saved scripts, then the result note, then the page. While listing the script folder the INDEX line showed me the result note's title; that was after the own verdict was written.

## 1. What I ran

Own code, from the test note alone (`own/`):
- `poly.cpp`: all closed lines on the diamond net to 18 contacts; three counts and the writhe by Gauss' formula; phases (Q836); notches (Q837).
- `q834.py`, `linkpairs.py`: slips on closed blocks; 6,427 pairs of lines, 11 of them linked.
- `ov.py`, `path.py`, `alt.py`, `order.py`, `zero.py`, `fast.py`: the three-dimensional overlap net with light's phases, own tubes. The whole number at the end is taken as the winding of arg det X along the way, in fine steps, which needs no following of single levels.
- `q840.py`, `q840b.py`, `q840c.py`, `su2.py`: coats, links of their lines, and a round of the weak push.
- `arith.py`.

After the own verdict: `order2.py`, `mdep.py` (the saved script's own squares with my winding), `t12sub.py`, `thread.py` (which lines can be threaded, own method).

Saved scripts, copied to `rerun/links`: ln_count, ln_coat, ln_arith, ln_lane, ln_check, ln_trade 8 4 linked / mirror / beside / even: all numbers equal to the saved ones. The only differences are signs of levels that lie at plus and minus the same value. ln_trade on 12 voxels: only single widths recomputed (`own/t12sub.txt`), equal to the saved ones; the whole run is over the time limit.

## 2. Line by line

| line | own verdict before the result | could it have failed? |
|---|---|---|
| Q834 | holds; 1,000 patterns, 0 failures; 6,427 pairs, 0 failures | hardly: a product of whole numbers, and lines never touch while they are moved |
| Q835 | holds; mean of three counts equals writhe to 3e-15 up to 18 contacts; first hand at 10; first (1,1,1) at 16 | first half no (theorem); sizes yes |
| Q836 | holds to 8e-15 | no (Fuller, Berry) |
| Q837 | holds to 6e-15 | no (group theory) |
| Q838 | holds: 12^3 .8275 by helicity, .8098 found; 10^3 .7127 and .6934; 8^3 .3776 and .3617 | the size of the error, yes |
| Q839 | holds for the way named, count 1.0000 on 6, 8, 10; not in general | yes |
| Q840 | holds if the coat is smooth enough; own round of the weak push: 1.0000 a doublet | the theorem no, the counting on a net yes |
| Q841 | holds: -1/2, +1/6, sum 0 | no |
| Q842 | holds: 3.93e9 GeV, 5.02e-26 m, 1.295e-15 | no |

## 3. The questions asked in particular

**Is the count of Q838 the index of a net with an exact hand?** Two things are mixed under "count". On a net held still the sea's hand, -sum sign(cos) sin, is the exactly conserved hand of the Creutz-Horvath-Neuberger net, but it is not whole and not an index. The whole number is the winding of det X round a closed loop of nets, equal to the net number of levels that pass the middle. That one is an index. The script's "slow way" is the sum of the two, and I get the same from the winding.

**Does the path start and end at the same net?** Yes. All phases are 1 at the start and whole turns at the end, with the same minus round the block.

**What does it mean at half a turn in a ring?** There the index is not protected. X has points where it cannot be inverted (found one: 6 voxels, strength .745, width .110, .487 of a fluxoid in the fullest ring; the winding round it is 1). A way that goes past such a point on the other side ends one lower. This is no fine point:

| net, the saved squares | both tubes drawn together | first one tube thin, then the other |
|---|---|---|
| 8, side 4, start width 6 | 1 | **0** (either order; biggest step .006 of a turn, so no doubt in the following) |
| 12, side 6, start width 3 | 1 | **0** |
| 12, side 6, start width .8 | 1 | 1 |

Same start, same end, each tube keeps its whole fluxoid, the lines end linked once. In my own tubes the switch lies where half of the link is in the flux at the moment the first tube has half a fluxoid in a ring: on 8 voxels 1 at .516 and 0 at .467; on 10 voxels 1 at .553 and 0 at .453. So what stays is the nearest whole number to the linked flux at that moment. A tube that is already thin is not seen, and what is led through it afterwards does nothing.

The net's own constant matters too for small squares: side 3 gives 0 for m = .4, .6, .8 and 1 from .9 up (6 and 8 voxels); side 4 gives 0 at .4 and 1 from .6 up. Only m = 1 was run by the author.

**Does one link, one electron carry the right factor?** Yes. Right-handed waves change by (e^2/4 pi^2 hbar^2) times the integral of E.B, left-handed by the opposite. Helicity of one link is 2 (h/e)^2. So one each, two for right minus left.

**Is the electron's sign right?** Yes. The charge is negative, so the lowest level has spin against the flux; the right half runs along its spin, so against the flux; the left half along it. The net has phase exp(+iA) for a hop forward, which is the electron's sign. But this is true of the lowest level only. The saved lane.json has right-handed waves both ways from .20 hop up.

**Sums over closed lines:** own enumeration to 18 contacts agrees in every entry.

## 4. Faults

- **F1 (medium).** Section 4: "So it is the link that decides and not the flux that the tubes share on the way." Not so. With the same link at the end the count is 0 or 1, by the order in which the tubes are drawn. Their own even way has the link and ends at 0.
- **F2 (medium).** Title and section 1: "the change outlasts the lines" is said as a property of one link. It is a property of the way: both tubes threaded by more than half of each other's flux when their rings pass half a fluxoid. The result note mentions the even way, but not that the outcome hangs on the order or on the net's constant. "So it is no accident of a coarse net" is right for large squares drawn together; on the net of 6 (squares of 3) it is close to one.
- **F3 (medium).** Title and section 1: "The left half can run only along the flux, the right half only against it. So a hand is nothing that sits in a voxel. It is the way a half runs." True for the lowest level in a tube only; higher waves of either hand run both ways, and without a tube both hands run every way. The hand is spin against motion, not a direction. The page has it right ("With the same spin they run opposite ways"). The "so" does not follow from a level in a tube.
- **F4 (low).** Section 7: "each half counts how its way winds". A phase knows the hand of a line only up to whole turns: at a hand of 1 (16 contacts) the halves come back alike again, though the table says 360 degrees apart.
- **F5 (low).** Q840: 77 of 177 drawn coats were thrown out as too steep (a step over 75 degrees). The result note does not say so. Without that cut my coats fail in 52 of 300; with it, in none of 86.
- **F6 (low).** Q841: h/e is not a whole fluxoid for quarks. The sixths hold for wide tubes; a thin line of h/e does not vanish for a quark, so "outlasts the lines" cannot be said of the family. Not mentioned.
- **F7 (low).** Q842 takes the store's level as hbar c over the voxel. That is an assumption and is not named. The test note says 5.1e-26 m, the result note 5.0e-26; the second is right.

Honest in the result note: the failed clause of Q838 (0.20 side by side), the runs added after, the run that tests nothing, and that the rule fixed beforehand is not met by the letter. I found the same.

## 5. The page

The page is older than this step (05:20Z against 06:39Z) and names sections up to 9HC. No sentence on it rests on this step alone. Those that touch it agree with what I find: with the same spin the halves run opposite ways; alone each runs at light's speed (lane 1.015 on a coarse net); the left half needs a neutrino and quarks in three colors (-1/2 + 3 x 1/6 = 0 only for three); 7.8e20 radians a second. If the page takes this step up, it should take "one link changes one electron", and not "the change outlasts the lines" without the condition.

## 6. Directly verified, inferred, not checked

- **Directly:** all in sections 2 and 3; which lines can be threaded (none to 12 contacts, 7 of 56 kinds with 14) by an own method; 440 MeV for the two tubes and 14 micro-eV by hand.
- **Inferred:** that slow change follows the levels (standard); that a level goes to sqrt(E^2+m^2) with a weight and nothing is then left (standard, algebra by hand, no run of mine); the half-link rule beyond the sizes tried.
- **Only the saved script:** the full electron on 6 voxels (rerun, equal); the shortest pair 14 and 14 (partner length); the lane's table; the traced lines of the coat.
- **Not checked:** quotations and measured figures (helium-3, pion, 10^160, the 2026 papers); novelty claims; the three-port net; the picture; whether waves on the four-port net do the same (the note says it cannot show that).
