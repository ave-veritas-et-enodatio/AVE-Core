# Audit of 9PH, "nothing that two alike wires share" (independent reader, 2026-12-26, 05:40Z to 06:45Z)

Own code from scratch: foam.py, t4.py, gate.py, ed*.py, ring2.py, kram.py, hart*.py, shape*.py, combo.py, charged.py. own_verdict.md was written at 06:16Z, before any saved script, output, result or living document was opened (its addendum is later and marked). Saved scripts were read, not rerun (another helper does that).
My net agrees with pg.md without fitting: walking 4.56, change of wires 3.39, cut 2.81, cut shares 0.717/0.870. The cut's phase rule had to be worked out again; it is x<-z<-(-z')<-(-y) and x<-z'<-(-z)<-(-y) with a minus, half and half.

## Main answer
A shared part that PULLS, alike in both wires, with no sense of its own and carrying no end across, can tie the wires, but the tie is always the own-image one and leaves no light electron. That is a theorem and I confirm it, in a wider form than the note gives.
It is not a theorem about "anything both wires share". Four kinds fall outside: a push; a part whose own state turns round with the film (rotor, reversible gyrator, wall that opens for one wire as it shuts for the other); a part that itself carries charge of both wires; common light, because partner ends feel it too. In two of these the first tie is NOT turned round by the film. In one (charged part, vertex chosen) the light electron with the right sign comes out, with the sign put in by the vertex. I found no neutral shared part that gives a light electron with the right sign without choosing something by hand. So "not found" is right, "proven impossible" is not.

## Theorem, assumptions, proof: see own_verdict.md. What breaks each assumption
| Assumption | Part that breaks it | Worked | Result |
|---|---|---|---|
| same coupling as the image, for each state of X | wall that opens for one wire and shuts for the other | Kelvin 6.5: first tie film-EVEN, single, 2.88 against 3.71. Two places, with a pull on numbers added: film-even wins in 3 of 3 vacua | wrong parity (plain foursome), gap stays >= 1.22; and a one-sided vacuum comes earlier (0.18 to 0.35) |
| X has no sense of its own | rotor on three seats with flux | 2 places, one flux and its mirror image | own-image kind still first; no theorem |
| X carries no end across | quantum of a change of wires (charged under both) | Kelvin 6.5, tie table of pg.md dialled up | fourfold level at rest 3.09 -> 0.36 at 0.9, crosses near 1.0: light electron, right form. The other vertex sign gains more (2.86 against 1.58 per dial^2) |
| wires touch only through a pull | limited room | ladder, Kelvin | 0.324 (saved 0.321), arrow first, right sign second at 0.284 |
| only one part | room + soft core or soft shape (pull and push at once) | bare sums: RIGHT sign first among ties (0.0297 against 0.0274 at b=-0.6). With knocks: 0.217/0.210 at 6.5, 0.519/0.504 at 5, 0.925/0.899 at 4 (push 40(1-0.9cos)) | but the soft core then displaces or deforms by itself about as early or earlier; not decided |
| instantaneous, on one voxel, acts on numbers | - | retarded oscillator; pull through cuts, walking | NOT needed, theorem holds |

## (b) Quadrature
- No light electron: proof. If Y has a positive own-image part, H v = 0 gives u^+Yu + w^+Yw = 0, so u = w = 0. Holds also for uneven ties, where sqrt(E^2+F^2) is not exact.
- Up from down: 8 voxels without order, own code: 3.068, 3.096, 3.122, 3.141 (pairs parted by 0.028 at largest strength 3). Film-even tie: exact pairs. With exactly equal strength everywhere: exact pairs too. On Kelvin's foam also no parting. So the parting needs an uneven tie; the note says "on uneven foams", which is right for ties that come by themselves.
- "Turned into its opposite" is a phase that nothing can see as long as the wires' numbers are kept apart; the measurable loss is that the surviving film symmetry squares to plus one. The note says this in section 6; the headline does not.
- Like ends pull: q1+q2 lost, q1-q2 kept and odd under the film. Confirmed by hand.
## (c) Nothing shared: exact. Common light: an end (1,1) of wire 1 and its image (-1,1) of wire 2 have the SAME partner charge. Net: -a1 + a2 with a2 = 1/(4a1): at 1/137 a push of 34.25 against a pull of 0.0073. Pull only if a1 > 1/2. Then like ends (2,0) are pulled: a vacuum that conducts without resistance and has no free light. Besides, each end sees the other's partner charge (Dirac product 2), so the histories of common light have complex weights and the proof does not run. The note lists "light common to both" as covered. Wrong as listed.
## (d) Numbers
- Least pull, one voxel: 4.135, 8.807 (saved 4.133, 8.807); best film-even 5.284, 9.657 (saved 5.286, 9.657). Turning: 12.05 (12.045). Room bare 32.3 (32.2).
- Ladder: 6.5: 0.324 (0.321). 4.0: 1.095 with levels of both signs in the ladder (saved 1.099), 1.424 with only levels above nought. So near the threshold the ladder's own choice moves the answer by 30 parts in 100, and the threshold from 4.3 to about 4.6. At 6.5 by 1 in 100.
- NOT LOOKED AT in the note: without any tie, one wire can take the room for itself. With the push only BETWEEN the wires, as the scripts have it, that direct answer at 6.5 is 7.0 with knocks (least push 1.7 without). It is over one. If the room counts the ends of one wire too, it is 0.005. The note does not say which it means.
- Same for the turning voxel: if the part has a state of its own it also acts inside each wire, and its own turn then lines up at 10.2 steps, before the first tie at 12.0. It points one way, so the note's conclusion gets stronger, but "it starts at 12" is about ties only.
## (e) Swap AND shared part
- A plain swap keeps the whirl. Then the two WHIRLS take the place of the two wires: H = H(+) + image of H(+), and the theorem holds word for word. Three places, two wires, one whirl: ring closes after two rounds (levels each twice), own-image tie best at pull 0, 3, 10. So this combination is covered as well; the note does not say so.
- A step that turns the whirl: no theorem. Three places round one seam: a film-even tie is there from the start (0.187 at step 0.4). A pull on numbers weakens it (0.056 at 3, 0.012 at 10), room does not kill it (0.070 at 10; with the other minus-end sign 0.002 -> 0.067). No film-odd tie appears (< 1e-8). So a shared push can strengthen a small built-in tie. Not treated in 9PH or 9PI.
## (f) Title and first line are wider than the proof. Section 2 of the note itself lists what is not covered, and section 5 shows a shared part (turning voxel, "has a state of its own") that DOES make the filling lopsided, with a right-sign filling that gains 0.508.
## Scripts, read critically
- lp_exact.py: a "shared part" is coded as -pull O x image(O). The sign that makes the proof work is put in; a part that turns round with the film would give +. So 2,320 vacua check the proof inside its assumptions, not the title. The room branch shows the test can tell.
- lp_common.first starts from the own-image tie, which is exactly film-odd; the step keeps that. "Turned into its opposite, to 1e-12, in 84 cases" could therefore not fail. The comparison with the separately worked film-even tie could, and carries the line. My random start agrees for one voxel at 2.5 and 6.5.
- lp_room.py leaves out foursomes (said in its text), includes levels of both signs, push only between wires.
- lp_turning.py, lp_far.py: only the part between the wires.
## Six lines: could they have failed? Q2073 no (identity). Q2074 first half no (theorem), second half yes. Q2075 numbers yes (one did), "film-odd first" no for a pull without negative weights. Q2076 yes. Q2077 yes (one did). Q2078 yes, numbers; order given by the theorem.
## Verified directly / inferred / not checked: see the structured report. Not checked: far_*, rest_* tables beyond reading; uneven foams except one of 8 voxels for the parting; Weaire-Phelan; joules; price match; sources on the web.
