# Challenge of the faults reported on twins, grip and the sources

Read: page.md, results/twins.md, results/grip.md, both test notes, living document 3.3, 9Z, 9DD, 9HB, 9HC, the three AUDIT.md.
Own code in own/ (naive.py, small.py, reach.py, counts.py; outputs .txt). Reruns of copies in rerun/: tw_spread 8, gr_count, gr_node, gr_ring all 4. Saved numbers come back (sea to 1e-13, lowest levels exactly).
naive.py is a second formulation: two parts a voxel, H = sum sigma sin k, hand = cos cos cos. It is two copies of the net of the note, so its counts are halved below.
naive.py was run with 2 threads, everything after it with 1.
arXiv pages were read through a page reader that returns summaries and short quotes. A second look at hep-lat/9206010 was refused (limit of the reader). 1986 paper itself not read.

## twins:F1, upheld, high
Text is there: title "they never arise", section 1 "The other way round works on a net", "No twin arises", picture title "never makes them", page "the unseen waves never arise".
Numbers (N=8, per copy): rest 0 levels within 1/4 hop, lowest .538. Turn of 1 rad that goes round nothing: 46, lowest .204. 1.5 rad: 262. Any turn: 270 and 274, within .1 100 and 104. Count then +2 or -2 by chance. Label on the voxel: nothing changes.
Own addition: with quaternions that have no mean the labelled part of H averages to nought (60 draws: 1.36 against 1.38 expected of pure chance, 10.65 at rest). So the labelled left half itself is lost for long waves, not only the absence of a twin.
Tried to save it: sections 1, 6, 7 and 11 say that nothing protects the label and that "by itself this is no way"; the header says the quaternions are fixed. But the danger named is the W's weight, never that the extra waves return. The file name of the same note ends "never makes them IF SOMETHING PROTECTS IT". The title inside and the page dropped that condition.
A near thing for the note: rough turns cost the sea .20 hop a voxel, so an unprotected label would fall in step by itself; there the twins stay away and the W is too heavy, which the note says. The wrong picture is only that setting the W right by hand would leave the rest as it is.

## twins:F2, partly upheld, medium
|G| runs from .056 to .789 on N=8, P^2-P up to .2492. 5 waves in 6 have a hand under 1/2; on average the right-handed ones feel .34 to .37 of the left-handed pull. Lightest waves: .011 on N=8, .0008 on N=16.
Sharp hand: 0 at the end; S is square with least singular value .082, left block has the same levels to 1e-14, so Sylvester applies. Steepness: +2 at .05, 0 at .03.
Narrower than stated: (a) that two long left-handed levels go down and none comes up is right as seen; (b) the sharp hand is long-ranged and leaves 34 levels within 1/4 hop, so it is no fair reference for "no flow"; (c) the note does say the medium is not indifferent to how the label is turned and what that costs; the test note says the hand is soft. Missing in the result note: that the hand is soft, and that the +2 is itself the sign that the label is not kept.

## twins:F3, partly upheld, medium
hep-lat/0011027 section 1, as read: with no dynamics for the turns their mean is nought, "the doublers come back, and the gauge theory is vector-like!"; with a mean, "the theory is still not really chiral", the same scale sets both weights.
The second horn is in the note (W too heavy). The first is not. The row of section 7 is about the published, protected road, to which the objection does not apply. So the gap is one sentence: what happens if the price is set away by hand.

## twins:F4, upheld, medium
One partner strand of share +1/2: even, sum of shares 0, Y^3 0, Y 0, a^2 b 0, even the cubes of charge 0. Three strands of -1/2 and one of 3/2: the same (cubes of the labelled ones 6), and there no two strands can join in a plain term either. So even with the further demand the family is not singled out without "partners alike".
Saving tries: grip.md section 5 names the plain term. Section 7 of twins.md, the picture and "In short" do not.

## grip:F1, partly upheld, low
"With fixed answers" is the condition "no interaction", so that part of the fault is wrong. A label is defined as a pair of channels that every contact passes on, contacts join neighbors. Still, "every voxel passes the label on exactly" stands in the test note and is dropped in the result, and that is the very way out of the next note. 1/r hop (reach.py): one crossing, at k=0, and a jump at the edge. Mended the same morning in twins.md section 6 and on the page.

## grip:F2, partly upheld, low
Family sum 1+1/3-4/3=0. Section 3 of the note itself gives that way out, so only the headline is too short. "So it leads back to a label" is a likeness of two sums. Two things really stand against it: nothing there turns an electron into a neutrino, and all wave numbers would have to agree to about 1 part in 10^53. The conclusion "out" survives.

## grip:F3, partly upheld, medium
444 sets of four in twelfths up to 5/2 (own count), one of them with alike partners. "Alike" is named in Q819, section 5 and the title of picture panel 3, and section 5 gives the whole-charge set. Not in the title, bullet 7 or "What it adds".

## grip:F4, partly upheld, medium
Z: -.269 and +.231, ratio .860, share .425. No word on the Z in grip.md, its test note or page.md (search). But what the note calls the weak push is the quaternion on the contacts, and that does act on left halves only; the Z's hold on right halves goes by charge, and the page has "the kind that turns an electron into a neutrino" and "gripped by its charge alone". An omission, not a wrong sentence, except "leave the right-handed one alone, as the weak force does".

## grip:F5, partly upheld, low
All eight waves stop, true. The note says "Eight waves run on it, four each way" and "stop all eight"; the ring stands for the set that has to close, section 12 lists what is not shown, section 13 puts the two-faced coat as next step. What misleads is "On rings it works" under "What could hide the twins", with "not shown" limited to three dimensions.

## grip:F6, upheld, low
Same formula, W .11: 5.91e-32; .13: 5.43e-32; .13 with growth 2.5: 3.44e-32, saved in check.json and not in the note. sqrt(.13/.11)=1.087. No conclusion hangs on it.

## grip:F7, partly upheld, low
N alike partners of share 1/(2N) pass for every odd N. With quarks of 2/3 and -1/3, which is what the word means, -1/2+N/6=0 gives N=3 and nothing else. "Three colors" is right, "only ... quarks" is too strong.

## grip:F8, partly upheld, low
The 1997 paper calls its vertex "a variation on the Eichten-Preskill idea" (as read). So crediting the idea is right, the quark-lepton term is 1997. The search of 1992 against the 1986 model is missing in grip.md and stands in twins.md sections 7 and 13.

## sources:S1, upheld, medium
9Z: 5e-28 is for light on the old net of three contacts; 8.6e-28 on the four-port net; showers 3.5e-29 and 2.1e-29. Ratio 14.3. The result note marks the shower figure as added after and an estimate. 5e-28 stays a true ceiling, only not the best one, and nothing else on the page uses it. Hence medium and not high.

## sources:S2, partly upheld, low
Free waves is the missing condition. But hep-lat/9306023 is not about free waves only: it carries the theorem to interacting nets under three conditions. The page says "brings", and open item 2 says three ways are published. "Accepted and well tested" needs "for waves that do not push on each other".

## sources:S3, partly upheld, low
2606.24713 has no twins; it closes all of 3-4-5-0. True. But the note's sentence itself is right by another paper, the one that 2606.24713 cites: Zeng, Zhu, Wang and You, 2022, arXiv:2202.12355: "the mirror fermions can be gapped out by the interaction beyond a critical strength", "the fermions in the light chiral fermion sector remain gapless". So the citation is wrong and not the statement in section 9.
