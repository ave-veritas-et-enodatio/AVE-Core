# T1 blind (written before opening the page, the programs or quick.py; the sheet itself quotes some page numbers)

Own numbers: electron 0.51099895, muon 105.6583755, tau 1776.93 +- 0.09 (PDG 2024/25).
- The ring asks for a tau of 1776.969 MeV. It misses the reading by 22 ppm (0.43 uncertainties). The reading's own width is 51 ppm.
  In the ratio itself (the 2/3) the miss is 3.3 ppm and the width 7.6 ppm. The FAIR window is the width of the reading, not the miss.
- Solved for the muon the miss is 24 ppm, solved for the electron 251 ppm: the "ppm" depends on which weight is asked for.

## My test
A luck question needs three things: a family of formulas, a window, and a density of answers.
1. Family: power sums of three weights, sum m^p over (sum m^q)^(p/q), set to a plain fraction or its inverse. All ordered pairs of p, q.
2. Dice: electron and muon stay as they are, because they're the relation's inputs. Every formula names a tau. I count how many
   named taus lie within a factor 3 of the reading, per e-fold, times the window (+- one uncertainty). No throw needed.
   Three free weights is a different and weaker question (would any trio look like this), and it needs a prior on hierarchy.
   Formulas that hardly move when the tau moves (trivial hits) drop out by themselves, because the window is in the tau, not in the ratio.
3. Result (chance of at least one hit as good as one reading's width):
   powers {-1,1/2,1,2}, fractions to 4: 120 formulas, 4 in 10,000. To 9: 648, 17 in 10,000.
   8 powers, to 4: 7 in 10,000; to 9: 3,024 formulas, 3 in 1,000; to 12: 5 in 1,000.
   14 powers, to 9: 9,828 formulas, 1 %; to 12: 16,380 formulas, 1.7 %.
   With the actual miss (22 ppm) as the window, divide by 2.3.
   In every one of those families the ring is the best hit, and no other sits within 19 uncertainties of the tau.
   So: 0.04 % to 2 %, depending on how rich the family is. The number is a property of the family, not of the ring.
4. A family can always be made rich enough to say "luck": with formulas times fractions M, the chance is about M/45 per e-fold times 1e-4.
   At today's reading any family with some 20,000 members gives several per cent whether the relation is true or not.

## History
- In print 1981/82 (Koide, Lett. Nuovo Cimento 34, 201; Phys. Lett. B 120, 161, 1983). Reading then 1784.2 +- 3.2 MeV.
  The ring's 1777.0 sat 2.3 uncertainties low. BES moved the reading to 1776.9 in 1992, onto it.
- Odds for "the ring holds" against "the tau sits anywhere the 1982 reading allows": 430 to 1 with +- 3.2; 190 with +- 4; 120 with +- 8.
  Trouble: the low 1982 reading was itself off by 2.3, so I'd take the wide end: 100 to 400.
- Discount: rules for the tau in print then. I know of a handful (Barut 1979: 1786.1 to 1786.3 MeV, which fitted 1982 BETTER than the ring, 0.6 off,
  and is now 100 uncertainties out). With 5 to 20 rules in print: 5 to 80 to 1 left over.
- The two numbers aren't independent and mustn't be multiplied as they stand. Chain rule: today's evidence = evidence of the 1982 reading (about 110 to 1,
  before any price for picking the formula) times the evidence of what came after (about 400 to 1). Together 45,000 to 1, which is exactly the
  one-shot number with today's reading. So the count of today and the history are two cuts of ONE evidence. What the history adds is
  a limit on the family: the price of picking may only count rules that could be picked in 1982, against 1982's coarse reading.
  Price 120 to 5,000 formulas gives 370 down to 9 to 1. Not luck by odds, not proof either: a mechanism has its own prior.

## Known-right relations through the same mill
- The W from the Z, the muon's life and light's coupling at rest: 80.94 against 80.369 +- 0.013, 43 uncertainties off at first order; with light's load only
  79.97, 30 off the other way; with all loads 80.353, 1.2 off. A right relation, and it fails bare.
- The electron's magnet: g/2 = 1 misses by 0.12 %, 9 thousand million uncertainties. A count of fractions says "a hit that near comes by luck 2 to 13 %".
  A right relation, called luck by the count and wrong by the reading, until the load was worked out.
- So a count can't tell right from lucky. It only says how loud the number is without a mechanism.

## The typed half
- Free numbers: with 2/3 typed as a structure constant, physicists count 26 to 25 IF the relation is a law. A pure number fixed for good isn't a dial, the way
  the 2 in g = 2 or the 1/2 in a spring's energy isn't.
- Bits: the tau's reading is worth about log2(6.85/(5.1e-5 x 4.13)) = 15 bits; picking one of M formulas costs log2 M: 7 bits (120), 10 (1,092), 12.3 (5,040).
  Saving 3 to 8 bits. So counting the half as a FULL setting (15 bits) is too hard; counting it as nothing is too kind.
- "26 becomes 25" = the person decides whether an unexplained but exact-looking pattern counts as knowledge. It's a book entry, not a fact on nature.

## My sentence on luck
"I can't call the ring luck and I can't call it a law: among formulas as simple as this one a hit this good comes by luck less than about 1 time in 100,
it was in print before the tau's weight was read well, and nobody has a cause for it that survives light's load."
