import re
S=open('/home/user/audit55/src/tab-live.txt').read()
def n(t):
    t=re.sub(r'\[https?://[^\]]*\] ?','',t); t=t.replace('’',"'").replace('“','"').replace('”','"'); return re.sub(r'\s+',' ',t).strip()
S=n(S)
T=[
('A1','yes','K4','In short, 1','No kind has turned one of the 26 numbers into a calculated one. Three claims came near.',
 'We found no kind that has turned one of the 26 numbers into a calculated one. Seven claims are listed below.'),
('A2','yes','K2','In short, 2','By the count nobody beats smooth space\'s 26. Ours isn\'t as far off as it looks, because nobody has written such a list for the others. Cut as short as theirs, ours would come to about 30 and not 36.',
 'The counts don\'t rank the kinds. Each count is the 26 and a little more, and that little mostly shows how hard somebody has looked. Counted only as deeply as neat rows, ours comes to about 30 and not 36, and rows to about the same.'),
('A3','yes','K1, K5','In short, 3','Only links first has closed energy books, and only in a universe unlike ours. On parts that are only readings, somebody at least names a payer for dark energy: matter.',
 'Closed energy books turn up only in universes unlike ours: on links first, and on strings if each particle has a partner just as heavy. On readings, in one proposal, matter pays for dark energy\'s level, but only once, early on, and not for what came as space grew.'),
('A5','yes','K6','In short, 5','Strings are the only kind on which the 26 numbers themselves are settings, 1/137 among them. But nobody knows what holds them.',
 'Strings are the only kind on which all 26 numbers are settings, 1/137 among them. But nobody knows what holds them, and 1/137 stands still.'),
('B1','yes','K2','How the numbers are counted, at the end','six that only came up because we kept walking.',
 'six that only came up because we kept walking. Two of the six are sums that nobody has done, and the other lists have none. Every list also takes one top speed for all particles as a rule. With a state of rest nobody has shown why it would hold, and without it there\'d be [46 more numbers](https://ar5iv.labs.arxiv.org/html/hep-ph/9812418).'),
('B2','yes','K2','Table, smooth, numbers from outside','NOTYET','"26, and very likely one more for gravity" in place of "26"'),
('C1','yes','K3','Claims, the Higgs, what came of it','It was found at 125 in 2012. But with the top quark\'s weight as measured since, the same sum gives about 130, three times its own error too high. It also takes one sign by hand, and no new particle in between',
 'It was found at 125 in 2012. But with the top quark\'s weight as measured since, the same sum gives about 129 (by hand), or 130 in a paper of 2019. That\'s about two of its errors too high. It also assumes how gravity acts on the top quark, and no new particle in between'),
('C2','yes','K1','Claims, readings, what came of it','The right size, but as an order of magnitude and with one number by hand',
 'About the right size if the weights switched on at 1.2 × 10¹⁵ degrees, the paper\'s example. At the better value, 1.9 × 10¹⁵, it\'s some 150 times too much (by hand), unless one picks 1/150. The level also has to start at zero'),
('C3','yes','K4','Claims, four new rows, and the heading: "Seven claims of a calculated number"','NOTYET',
 '**The weights of the Higgs and the top quark** · Smooth · [135 and 173 GeV, give or take 9 and 5](https://arxiv.org/abs/hep-ph/9511371), if the vacuum has two levels equally deep (1995) · The top quark fits, but it had just been found. The Higgs is ten too high, just outside its error. **1/137** · Neat rows · [137, give or take 9](https://arxiv.org/abs/hep-ph/9607278), if nature sits where the most states of a grid meet (1996) · Said after it was measured, with three copies of each force put in. **Dark energy\'s level** · Our voxels · [Cells give up heat as the universe cools](https://arxiv.org/abs/2007.01111) (2020) · The right size only if it began at a temperature picked for that. Five times hotter, it\'s some 100,000 times too much (by hand). **The weak force\'s strength** · Smooth or strings · It follows from 1/137 and color\'s strength, if all three forces are one at short distance and each particle has a partner · Fits to about a percent (from memory), with the partners\' weight picked to help. Nobody has found one'),
('D1','yes','K1','Readings, Energy','What\'s lost adds up to dark energy\'s 5.25 × 10⁻¹⁰ J/m³, as an order of magnitude and with one number by hand, near 1/4. So it goes in from matter and stays stored as that level, and nothing goes out.',
 'What\'s lost adds up to dark energy\'s 5.25 × 10⁻¹⁰ J/m³ if one number is picked by hand: near 1/4 at the paper\'s 1.2 × 10¹⁵ degrees, near 1/150 at the better value, 1.9 × 10¹⁵ (by hand). The level also has to start at zero. So matter paid once, one part in 10⁵⁷ of what it held. That stays stored as the level, and nothing goes out. What came later, as space grew, isn\'t on matter\'s bill.'),
('D2','yes','K1','Table, readings, open energy bill','The noise. For dark energy matter pays, in one version',
 'The noise, though gravity doesn\'t read it. Matter set dark energy\'s level, in one version'),
('E1','yes','K6','Strings, Trouble','All 26 numbers as measured have fewer than 100 digits together (by hand). So up to now more would go in than comes out.',
 'Nobody has checked how many of these are worlds like ours. And a match wouldn\'t show that it\'s ours. If the settings spread evenly, a great many others would match as well (by hand). So nothing is gained so far.'),
('E2','yes','K6','Strings, left to engineer','1/137 and the weights are settings, so one could turn them. But nobody knows what holds them,',
 '1/137 and the weights are settings, so one could turn them if their fields were loose. Ours look stuck. Nobody knows what holds them,'),
('E3','if you like','K5','Strings, Energy','Partners of 1 TeV leave 2 × 10⁴⁹ J/m³, some 59 powers of ten above what\'s measured.',
 'Partners of 1 TeV leave at least some 2 × 10⁴⁹ J/m³, some 59 powers of ten above what\'s measured.'),
('E4','if you like','K9','Strings, Energy','None has been seen, up to some 2.3 TeV in the simplest cases.',
 'None has been seen, up to some 2.3 TeV for the partner of color\'s waves and 0.7 for the electron\'s, in the simplest cases.'),
('F1','yes','K5','Rows, Energy','As space grows each new cube needs as much, and nobody pays.',
 'Matter\'s waves take from it, and what\'s left is open, even its sign (by hand). As space grows each new cube brings its share, and nobody settles that bill.'),
('F2','yes','K7','Rows, line 11','The recipe keeps the right ones heavy for color, the weak force and light\'s sort of force, but without the 174 GeV',
 'The recipe keeps the right ones heavy for color, the weak force and light\'s sort of force. At the strengths we measure that\'s an estimate so far, and without the 174 GeV'),
('F3','if you like','K8','Table, rows, left to engineer','Flaws in the rows, from 316,000 J a quantum',
 'Flaws in the rows. Reaching one part takes 316,000 J or more'),
('F6','if you like','K8','Table, ours, left to engineer','Swaps and new voxels, from 316,000 J a quantum',
 'Swaps and new voxels. Reaching one part takes 316,000 J or more'),
('F4','if you like','K9','Rows, Comes out by itself','the electron\'s magnet on a computer\'s grid, to some 12 percent at the third step.',
 'the electron\'s magnet on a computer\'s grid, to within some 15 percent at each of the first three steps.'),
('F7','if you like','K9','Rows, line 8','The magnet, to some 12 percent at the third step. We haven\'t looked up hydrogen',
 'The magnet, within some 15 percent at three steps. We haven\'t looked up hydrogen'),
('F5','if you like','K9','Rows, left to engineer','bent space is nothing but such flaws, with some pieces put in by hand.',
 'bent space is such flaws, in a crystal that has lost its rows, with some pieces put in by hand.'),
('G1','yes','K9','Flashes, Energy','at most 6.4 × 10⁻²⁸ J a second for an electron alone in a trap.',
 'at most 6.4 × 10⁻²⁸ J a second for an electron alone in a trap (by hand, from how rarely one jumped).'),
('H2','if you like','K5','Links, Energy','In the best-worked case each particle has a partner, and the noise cancels.',
 'In the best-worked case each particle has a partner, and the noise cancels on the average.'),
('J1','yes','K10','How sure is this, second point','Claude read the papers through a summarizer, and the long ones only in part.',
 'Claude read the papers through a summarizer, 16 of 37 as abstracts only, and the long ones in part. The lines that neat rows run don\'t all come from one version. So far only smooth space has a version like our universe.'),
('J2','yes','K1','How sure is this, third point','Claude retraced its formula only to a factor of ten.',
 'The check retraced its formula: a start 1.6 times hotter makes the level 46 times higher. It also hangs on when the top quark stops counting.'),
('J3','yes','all','Opening, once the rest is in','Nobody has checked them yet.',
 'A second Claude has checked them, but no person has.'),
('J4','yes','K7','How sure is this, last point','and they had "put in", each as a coin toss.',
 'and they had "put in", each as a coin toss. A third one, with a rule fixed first, has "by hand" (60 percent sure).'),
]
out=['# Ready wording for the tab "A page for each kind"','','Next to `CHECK.md`. "Now" is the page at revision 7, without its links. Links stay where they are. "yes" means the sentence says something that doesn\'t hold or leaves out what changes it.','','| | needed | point | where | now | new |','|---|---|---|---|---|---|']
wo=wn=0
for i,need,pt,wh,now,new in T:
    if now!='NOTYET':
        k=S.count(n(now))
        if k!=1: print('!!',i,k,now[:70])
        wo+=len(now.split())
        if need=='yes': wn+=len(new.split())
        nw='"'+now+'"'
    else: nw='(new)'
    out.append(f'| **{i}** | {need} | {pt} | {wh} | {nw} | {new} |')
out+=['','**Links:** "Noise in space" on the page of links first gets [2404.07524](https://arxiv.org/abs/2404.07524) beside the article. C1 keeps the link to the paper of 2019 behind "130".','','**Also:** `hardware-map/cells.tsv`: "not checked" goes out of the six new boxes. One mark for lines 7 and 13 of readings. Line 1, ours: put "light\'s" before "noise". Line 8, rows: the 12 percent as in F4. Line 1, flashes: 2.6e-9 eV is two thirds of the page\'s number. `result.md`: headlines 1, 2, 3 and 5, the table of claims, the magnet under rows, "more goes in than comes out" under strings, soft spot 4 ("some 46 times smaller"), "misses by some 20 percent each", and "by hand from their formula" for the water.']
open('/home/user/audit55/out/PAGE-TEXTS.md','w').write('\n'.join(out)+'\n'); print('words now',wo,'new',wn,len(T))
