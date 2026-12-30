# Challenge of the auditor's findings: "Whole turns and h" (key whole-turns)

Second checker. Folder: /home/user/audit/run2/whole-turns/challenge/
Findings challenged: D1, C1, C2 (from /home/user/audit/run2/whole-turns/AUDIT.md and own_verdict.md).

## Order of work and what was touched

1. Read the frozen note in full (research/2026-12-22_contact-pattern-medium-whole-turns-and-h_prereg.md;
   `git diff 306896f` on it is empty, so it is the frozen text).
2. Read the saved scripts and sums.json, then the result note, then the auditor's AUDIT.md and own_verdict.md.
3. For definitions only: lines 324 to 383 of research/2026-12-21_boundary-backreaction-and-whole-turns_note.md
   (the table W1 to W6 and the four items of its section 3.2). No other note was opened.
4. Copied the four saved scripts into rerun/ and ran `python3 -B wh_sums.py 48 96` there (9 s).
   rerun/sums.json is byte-identical to the saved sums.json.
5. Own code: ch_nets.py (own generic builder of a periodic net with links, faces and cells, nothing from the
   repository) and ch_more.py. Logs: ch_nets.log, ch_more.log. Numbers: ch_nets.json, ch_more.json.

Nothing was written outside this folder. The repository's byte-code listing is the same before and after
(pyc_before.txt, pyc_after.txt); `git status --porcelain` is empty. Git: status, log, diff only. The engine,
its solvers and its tests were not run. No memory tool, no sub-agent, no network.

One slip of my own, kept on record: the first run of ch_more.py (ch_more_first_run.log) used the saved
builder's `C.d2(k)` at a very small wave vector along [110]. That routine picks the cell signs afresh at each
wave vector and the pick is ambiguous at small special ones, which gave a nonsense row. The saved wh_sums.py
does not do this: it uses the list from lk_field.py, with signs fixed once at a general wave vector. I
switched to that list; all four directions then agree. This was my error, not a fault in the saved work.

## What the note and the frozen text say (quotes checked)

- Result, section 0 item 1 (line 37): "That is Dirac's relation between a unit of electric and a unit of
  magnetic charge, and here it comes out of the medium." The sentence before it: "one unit of each,
  multiplied together, is one full turn times hbar, which is h."
- Result, section 3 (line 115): "What is left, 8 over 32, is the two Coulomb numbers of the net against the
  number in its speed of light." Same section: "Here the electric unit is hbar of count and the magnetic unit
  is one full turn, 2 pi, and 2 pi hbar = h."
- Result, section 8 (line 291): "h. Put in. What the medium adds is the tie of section 3: because one count
  is an angle, the other comes in units of hbar, and the two units multiply to h."
- Result, section 0 item 6: "h is put in. ... They are bought with the assumption, not explained."
- Frozen, section 2: the medium is "M0 to M3 and P"; Q ends "No other rule is added."
- Frozen, section 6: "What I already have, so that it is not mistaken for a result: the algebra of section
  10.2 of the lock result (the two strengths, their product, the values of g^2)"; X2: "H2 holds, exactly".
- Frozen, section 4: reported "which of the acceptance facts W1 to W6 ... follow from Q alone."

The auditor's quotes are accurate.

## D1 and C1: is the quarter forced on any net, and does the wording claim more?

### Attempt to refute the technical claim ("1/4 on any net with any constants")

The auditor backs this with a general argument and one second example (simple cubic, by hand). Two
examples that are both their own mirror image could agree by accident. So I built nets where the count of
spheres and the count of cells sit on different nets, and one with two kinds of face, where a plain count of
link lengths and face areas does NOT give a quarter.

Long distance: R G -> V/(4 pi n a), with a k^2 the lowest branch of the net's Laplacian, n sites per
repeating cell, V its volume. Product of strengths = (2 pi)^2 (R G_s)(R G_c)/w = V^2/(4 n_s a_s n_c a_c w),
w = c^2 rho/kappa. Each of a_s, a_c, w is read from its own matrix. (ch_nets.py, ch_more.py)

| net | spheres, links, faces, cells per repeat | n_s a_s | n_c a_c | w | V^2 | product |
|---|---|---|---|---|---|---|
| srs, saved builder | 4, 6, 6, 4 | 2 | 2 | 32 | 128 | 0.250000 |
| simple cubic | 1, 3, 3, 1 | 1 | 1 | 1 | 1 | 0.250000 |
| fcc with four-faced and eight-faced cells (not its own mirror) | 1, 6, 8, 3 | 2 | 1 | 0.25 | 0.5 | 0.250000 |
| Kelvin cells, squares and hexagons (not its own mirror) | 6, 12, 7, 1 | 0.5 | 2 | 0.25 | 0.25 | 0.250000 |
| diamond, six-rings and cages | 2, 4, 4, 2 | 0.25 | 0.25 | 1 | 0.0625 | 0.250000 |

Same in [100], [110], [111], [210], [321]; closure d1 d0 = 0 and d2 d1 = 0 to 5e-16 on each; every face held
by two cells with opposite signs; Euler count zero. On the Kelvin net the plain count gives w = 0.3125 and a
product of 0.20; the true wave speed, with the net's inner adjustment, is 0.25 and the product is 0.25. So
the quarter is not an accident of counting. It is forced.

The frozen recipe itself (two grids, all same-kind pairs from 8 d to 16 d, d the link length), with boxes of
the same size in link lengths as the saved run (about 118 d and 235 d):

| net | product, 8 d to 16 d | worst departure from 1/4 |
|---|---|---|
| srs (saved sums.json, all pairs) | 0.2457 to 0.2541 | 1.7 per cent |
| simple cubic (grids 120, 240) | 0.2479 to 0.2518 | 0.8 per cent |
| fcc (120, 240) | 0.2473 to 0.2499 | 1.1 per cent |
| Kelvin (48, 96) | 0.2472 to 0.2531 | 1.2 per cent |
| diamond (72, 144) | 0.2472 to 0.2504 | 1.1 per cent |

All five pass the frozen "within 2 per cent". So the auditor's remaining concession, that the closeness at
8 d is specific to srs, is too generous: it does not tell srs from the other four. (With grids 48 and 96 the
simple cubic net shows 13 per cent, but that is the small box, 48 d wide, not the net.)

Where "any net" stops: a cubic net stretched by 2 along z gives 0.2500 along x and along z but 0.160 at 45
degrees and 0.176 at 30 degrees from z, when the speed of light is read along the same direction. So the
statement needs a long-wave limit that is the same in all directions. The srs net has one, so this does not
help the result note. The product of the two units, 2 pi times hbar, holds on any net whatever.

"Any constants": kappa, rho, d and hbar cancel by algebra (checked: alpha_cell = pi/g^2, alpha_sphere =
g^2/4 pi from R G = sqrt2 d/pi and c^2 = 32 kappa d^2/rho).

H1: whole values are the clause of Q "a state is unchanged when any one contact number gains a whole turn";
keeping is M2 plus the fact that a ring is closed (d1 d0 = 0, which holds on every net above). No part of it
could have failed.

Technical claim: NOT refuted. Confirmed, and extended to two nets that are not their own mirror image.

### Attempt to refute "the wording claims more"

This part is weaker than the finding's short text suggests.

- P is part of the frozen medium ("M0 to M3 and P"). So "comes out of the medium" and "what the medium adds"
  are true as written if "the medium" includes P.
- The section 8 sentence states its own meaning: "because one count is an angle, the other comes in units of
  hbar, and the two units multiply to h". That is the auditor's corrective ("one is 2 pi by P and the other
  hbar by Q") in other words.
- Section 0 says "one full turn times hbar, which is h" in the sentence before the quoted one, and "h is put
  in" in item 6. Section 3 calls one quarter Dirac's standard condition. Section 10: "It has not given
  anything that the standard theory itself puts in by hand".
- The frozen note said beforehand that the two strengths and their product were in hand "so that it is not
  mistaken for a result", and expected H2 to hold "exactly".

What is left of the charge: the result note nowhere says that H1 and the quarter could not have failed, or
that the quarter is the same on every such net. Its one-screen summary lists WHOLE AND TIED first and "every
frozen expectation was right" last, without the frozen note's own caveat. And "8 over 32 ... numbers of the
net" presents as numbers of this net a cancellation that every net shows with its own numbers (V^2 over
n_s a_s n_c a_c w: 128 over 2 x 2 x 32 on srs; 1 over 1 on the cubic net; 0.5 over 2 x 1 x 0.25 on fcc). That is an omission in emphasis, not a false statement. The
auditor's full report says as much ("honest that this is Dirac's condition and that h is put in"); the short
finding text does not.

Verdict D1: PARTLY UPHELD. Verdict C1: PARTLY UPHELD (same matter).
Corrected statement: H1 and the value one quarter could not have failed and say nothing about the srs net:
the quarter comes out on every net with a direction-free long-wave limit (five tried), and four other nets
meet the frozen 2 per cent from 8 d as well. The result note states the origin (one full turn times hbar; h
put in) in the passages quoted, so it does not claim more in substance; it omits saying that these two passes
were not tests of this medium. Low weight, wording only, no verdict changes. "Any net" should read "any net
whose long-wave limit is the same in all directions".

## C2: "W1 to W6 all follow under Q"

The finding has two legs, W4 and the counting half of W6.

W4. Defined in the boundary note, section 3.2 item 2, by two measurements: two molecules passing one whole
excitation (Foerster) and electrons losing 4.9 eV at a time to mercury atoms (Franck and Hertz). Both are
matter handing energy to matter. The frozen Q puts the rule on the contact number only ("No other rule is
added"), and the model in the admitted case has free light and counts fixed to their spheres: nothing that
holds an excitation and hands it on. The result's row says "follows" and gives no reason. I found no reading
of the frozen Q under which W4 follows without also putting the rule on the matter. This leg STANDS. Section
10's "What it now has ... the facts W1 to W6" repeats it without the qualifier.

W6, counting half. Here I think the auditor reads Q more strictly than the frozen note does.
- "Never counted twice" for one unit is the statement that the chance of finding a unit in each of two places
  is zero. For a one-unit state shared between two waves that is zero by the ordinary rule for outcomes
  (ch_more.py (d): mean of n1 n2 = 0, chance of both = 0; a steady state of the same mean gives 0.155). It
  needs no model of the absorber.
- W5 (square-root fluctuation of the count) rests on exactly the same rule applied to the same kind of count
  (variance = mean, 0.5 and 9.0 in the same check). The auditor accepts W5 and rejects this half of W6. That
  is not consistent.
- The frozen method already uses that rule: H3 and H4 are a "root-mean-square zero-point swing", and the
  frozen note reads it as a spread ("five standard deviations away"). A reading of Q with no rule for what is
  found would leave H3 and H4 without meaning too.
- The result gives its reason in the row itself ("because Q includes the standard rule for what a measurement
  finds") and adds: "All six are consequences of the standard rule and were put in with it. None is explained
  by the medium. The earlier note found no known hardware that passes W6; that stands."
This leg does NOT stand as an overstatement. It stands only as the remark that the measurement rule is being
counted as part of Q, which the note says itself.

W2 arithmetic: area of the largest ten-contact ring 100/(4 pi) = 7.958 d^2; h/2e through it at d = 6e-18 m
is 7.22e18 tesla. Agrees with the auditor and the note.

Verdict C2: PARTLY UPHELD.
Corrected statement: one row of six is unsupported. W4 is marked "follows" with no reason; the measured fact
is matter handing a whole excitation to matter, and neither the frozen Q nor the model contains such matter.
W6 follows on the same footing as W5, with the rule for outcomes that the frozen tests H3 and H4 already use,
and the note says in the row that this is put in. Low weight, as the auditor's own D3 rates it.

## What I verified directly and what I did not

Verified directly: the saved script reruns to the same bytes; the srs long-wave numbers (0.5, 0.5, 32) from
the saved builder; the quarter on four other nets from my own builder, both at long distance and by the
frozen recipe; the stretched-net limit of the claim; the count statistics; the W2 arithmetic; every quote.

Not verified: the general argument as a proof (I rely on five nets, not on a theorem); the lengths 6e-18 m
and 5e-28 m; the cited measurements behind W1 to W6 (taken from the boundary note as definitions).

Note: while ch_more.py ran, the shell reported refused connections to an outside host. My scripts open no
network connection (numpy only); the notice belongs to some other process on the shared machine.
