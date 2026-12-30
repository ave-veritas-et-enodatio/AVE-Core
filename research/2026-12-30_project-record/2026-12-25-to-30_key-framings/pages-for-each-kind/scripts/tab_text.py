# builds the markdown of the tab "A page for each kind", section by section
M={'in':'put in','hand':'by hand','itself':'comes out','open':'open','fails':'fails'}
L=['1. Lossless','2. Light, 377 Ω','3. No preferred frame','4. Whole charge','5. Two turns, never two alike','6. Reads only differences','7. Weight and motion','8. Hydrogen and the magnet','9. Gravity','10. Links','11. The weak force','12. Color','13. Three families']
A='https://arxiv.org/'
def table(rows):
    o='| Line | Mark | Why |\n| --- | --- | --- |\n'
    assert len(rows)==13
    for l,(m,w) in zip(L,rows): o+='| **%s** | %s | %s |\n'%(l,M[m],w)
    return o
S={}
S['0']="""# A page for each kind of hardware

At 20:00 on December 27 Grant said yes to a plan in which our voxels keep their score and their scorecard, and each other kind gets its own. Here they are. They’re Claude’s, put together at 3:40 on December 28 from what’s in print. **Nobody has checked them yet.** Joules are for parts 1 × 10⁻³¹ m wide.

## In short

- **No kind has turned one of the 26 numbers into a calculated one.** Three claims came near. Each has something set by hand, or it misses.
- **By the count nobody beats smooth space’s 26.** Ours isn’t as far off as it looks, because nobody has written such a list for the others. Cut as short as theirs, ours would come to about 30 and not 36.
- **Only links first has closed energy books, and only in a universe unlike ours.** On parts that are only readings, somebody at least names a payer for dark energy: matter.
- **We found nothing within reach to engineer beyond what known physics allows already, on any kind.** Parts that last ask for 316,000 J in one quantum. That’s 6,200 times the hardest cosmic ray.
- **Strings are the only kind on which the 26 numbers themselves are settings,** 1/137 among them. But nobody knows what holds them.
"""
S['1']="""## All seven side by side

What each one runs, and what it takes:

| Kind | Lines it runs, of 13 | Numbers from outside | Comes out by itself | Hardest trouble |
| --- | --- | --- | --- | --- |
| **Smooth, without parts** | 12 | 26 | Hydrogen and the electron’s magnet | It explains little |
| **Strings in smooth space** | 9 | at least 27 | Gravity’s wave | Which shape its extra directions have |
| **Links first** | 8 | can’t be counted | Gravity for small ripples, whole charge, links | Its universe isn’t ours |
| **Neat rows** | 7 | at least 29 | The electron’s magnet | Gravity isn’t there |
| **Our voxels** | 4 | 36 | No whole line | The weak force conflicts |
| **Only readings** | 3 | at least 28 | No whole line | Whether waves get from cell to cell |
| **Flashes** | 1 | at least 29 | No preferred frame | An electron has nothing to sit on |

What each one costs, and what one could do to it:

| Kind | Open energy bill | Where it would show | Left to engineer |
| --- | --- | --- | --- |
| **Smooth, without parts** | Light’s noise, a sum without end | Nowhere | Nothing |
| **Strings in smooth space** | The noise, unless each particle has a partner | Gravity at short distance, by one conjecture | On paper, the numbers themselves |
| **Links first** | None in its best case | Noise in space, in one version | On paper, tearing space or bridging it |
| **Neat rows** | The noise, and new rows as space grows | The hardest cosmic rays and light | Flaws in the rows, from 316,000 J a quantum |
| **Our voxels** | The noise, and new voxels as space grows | The hardest cosmic rays and light | Swaps and new voxels, from 316,000 J a quantum |
| **Only readings** | The noise. For dark energy matter pays, in one version | The oldest light, in one version | Nothing that we found |
| **Flashes** | Jolts from nowhere, and the noise | Loose electrons with nothing to blame | Nothing that we found |

**How the numbers are counted.** By the same questions as in [our parameter list](https://claude.ai/artifact/ETwmhtFEDzUKDuuJcZnPZR#28bb08ba-e502): what only a reading can tell, and what nobody can tell yet. 26 of them are known physics’ own. For the others it says “at least”, because Claude put those lists together from papers that never tried all 13 lines. Ours has ten more than smooth space: a voxel’s size, which net they make, how stiff the walls are, how strongly an electron steps, and six that only came up because we kept walking.

**What every kind allows already.** Known physics can change the state that the vacuum is in, whatever it’s made of. Two plates a thousandth of a millimeter apart quiet light’s noise between them, and get pulled together with 1.3 mPa (by hand). Color’s vacuum melts at [1.8 trillion degrees](https://arxiv.org/abs/1812.08235), and colliders do that for an instant. The 174 GeV would fade out near [1.9 × 10¹⁵ degrees](https://ar5iv.labs.arxiv.org/html/1508.07161), and nobody has done that. All this is software. Engineering the hardware would mean changing the parts themselves.
"""
S['2']="""## Three claims that came near a calculated number

| Number | Kind | What was said | What came of it |
| --- | --- | --- | --- |
| **The Higgs’ weight** | Smooth | [126 GeV, give or take 2.2](https://arxiv.org/html/0912.0208), in December 2009, if gravity stays tame at every distance | It was found at 125 in 2012. But with the top quark’s weight as measured since, the same sum [gives about 130](https://arxiv.org/html/1907.12521), three times its own error too high. It also takes one sign by hand, and no new particle in between |
| **Dark energy’s level** | Only readings | [Matter loses a little energy to the grain of space](https://ar5iv.arxiv.org/html/1711.05183), and that adds up to it (2017) | The right size, but as an order of magnitude and with one number by hand |
| **Dark energy’s level** | Flashes | [It wobbles](https://ar5iv.labs.arxiv.org/html/0710.1675), about as large as whatever weighs most at the time. This was said before anybody had measured it | About the right size. But its middle is put at zero by hand, and a wobble fits the oldest light [far worse](https://arxiv.org/abs/2307.13743v1) than a steady level |

By the rule for our own tries (one number and not a range, with nothing fitted) none of these would count as a win.
"""
S['smooth']="""## Smooth, without parts

Space is one seamless thing at every size, and all particles are waves in it. In EE words: a perfect line. Its L and C are spread out evenly, with no sections and no cutoff.

- **Runs 12 of the 13 lines, with 26 numbers.** It takes the 17 rules that any vacuum needs.
- **Comes out by itself:** hydrogen’s 13.6 eV and the electron’s magnet, from numbers that were put in.
- **Trouble:** nothing fails, but it explains little. And nobody has finished its quantum law of gravity at the shortest lengths. [The best-worked candidate](https://arxiv.org/pdf/2606.21522) has strong evidence for gravity alone in imaginary time. In real time there are first results only. It would very likely take one number more.
- **Would show:** nowhere. Any sign of parts would end it. If dark energy’s level drifts, it needs one or two more numbers.
- **Energy:** nothing goes in or out. Stored is light’s noise, and without a cutoff that sum has no end. Only differences are read, and the leftover of 5.25 × 10⁻¹⁰ J/m³ is trimmed by hand. Nobody pays.
- **Left to engineer:** nothing beyond known physics. There’s no hardware behind the software that one could reach.
- **Start reading:** [a review of June 2026](https://arxiv.org/pdf/2606.21522) on gravity that stays tame at every distance.

"""+table([
('in','No loss is written into the law'),
('in','One number, 1/137'),
('in','Exact, because the law is built that way'),
('in','A full turn of the phase is no turn'),
('in','The half unit goes in, and never two alike follows'),
('hand','For charge yes. For gravity one number is trimmed by hand'),
('in','One number, the electron’s weight'),
('itself','Calculated from lines 2, 4 and 7. The magnet agrees to about 1 part in a trillion'),
('in','Einstein’s law'),
('in','The whole has one state'),
('in','Three numbers'),
('in','One number'),
('in','19 numbers'),
])
S['strings']="""## Strings in smooth space

There’s one kind of thing, a tiny string, and each particle is one of its notes. Space is smooth and has six extra directions, rolled up small. In EE words: one kind of cable, and which particle you have is the mode it runs in.

- **Runs 9 of the 13 lines, with at least 27 numbers:** the 26, and which shape the extra directions have. On paper the string brings no number of its own, because [all of them are settings of its fields](https://arxiv.org/html/2401.01939v2). If somebody found the shape with its settings, the 26 would follow.
- **Comes out by itself:** gravity’s wave.
- **Trouble:** finding that shape. By [one estimate](https://arxiv.org/abs/1511.03209v1) a single shape alone can be set in so many ways that the number has some 272,000 digits. All 26 numbers as measured have fewer than 100 digits together (by hand). So up to now more would go in than comes out.
- **The newest try,** [a model of December 2026](https://arxiv.org/pdf/2612.12480), turns 29 settings to meet 13 readings and misses by some 20 percent. Its electron is 1.5 times too heavy.
- **Would show:** in gravity between things much closer than a hair’s width, by one conjecture. Or in a dark energy that can’t stay level, by another.
- **Energy:** nothing goes in or out. The noise cancels only if each particle has a partner just as heavy. [None has been seen](https://pdgweb.lbl.gov/2026/reviews/rpp2026-rev-susy-2-experiment.pdf), up to some 2.3 TeV in the simplest cases. Partners of 1 TeV leave 2 × 10⁴⁹ J/m³, [some 59 powers of ten](https://arxiv.org/pdf/0708.4231) above what’s measured. Nobody pays.
- **Left to engineer:** the boldest, on paper. 1/137 and the weights are settings, so one could turn them. But nobody knows what holds them, and 1/137 stands still to [2 parts in 10¹⁹ a year](https://arxiv.org/pdf/2301.03433).
- **Start reading:** [what have we learned](https://arxiv.org/html/2401.01939v2), a review.

"""+table([
('in','Built in'),
('in','Light is one of a string’s notes'),
('in','Built in'),
('in','By picking a version without loose parts of a charge'),
('in','Comes with the kind of string that’s used'),
('open','Whether empty space can push apart at all is [disputed](https://arxiv.org/abs/1808.09440)'),
('open','Nobody has got the measured weights out'),
('hand','For long waves a string is an ordinary particle, so this follows once lines 2 and 7 are right. No version has both'),
('itself','A wave just like gravity’s is among its notes'),
('in','Built in'),
('in','[At least a quadrillion versions](https://www.scientificamerican.com/article/found-a-quadrillion-ways-for-string-theory-to-make-our-universe/) have the right one-sided particles. The 174 GeV hasn’t been shown'),
('in','In the same versions'),
('hand','Three families by picking a shape. The weights are open'),
])
S['links']="""## Links first

First come linked parts, without any place. Space is what their links look like from far off. In EE words: the netlist comes first, and distance is how weakly two nodes couple.

- **Runs 8 of the 13 lines. Its numbers can’t be counted,** because it has no version of our universe. The best-worked case has two numbers of its own, and none of the 26 comes out of it.
- **Comes out by itself:** [gravity for small ripples](https://arxiv.org/abs/1312.7856), [whole charge](https://arxiv.org/abs/1810.05337), and links between things far apart.
- **Trouble:** its empty space pulls together, and ours pushes apart. The version with left halves is another one, and nobody has joined the two.
- **Would show:** as noise in space, in one version. [An instrument for it](https://physics.aps.org/articles/v19/18) is being built.
- **Energy:** the books are exact. All energy inside can be read at the edge, so nothing goes missing. In the best-worked case each particle has a partner, and the noise cancels. In our universe nobody has seen such a partner.
- **Left to engineer:** the most, on paper. Take links away, and [space pulls apart until it tears](https://arxiv.org/pdf/1005.3035). Couple two edges, and [a bridge opens](https://arxiv.org/abs/1608.05687) that things can pass. What holds it open is negative energy that the coupling makes. All that is worked out for a universe unlike ours. A claim of 2022 to have run such a bridge on a quantum processor is [disputed](https://arxiv.org/abs/2302.07897).
- **Start reading:** [a short essay](https://arxiv.org/pdf/1005.3035).

"""+table([
('in','The best-worked case is an ordinary quantum system at its edge, and that loses nothing'),
('in','Forces like light live inside the best-worked case'),
('in','Somebody picks an edge that has this symmetry, and space takes it over'),
('itself','In the best-worked case charge has to come whole, and every whole charge exists'),
('in','Put in. In one version electron-like waves are what the links are made of'),
('fails','Its empty space pulls together. For ours there are first steps only'),
('in','Put in'),
('open','[An atom inside](https://arxiv.org/pdf/2207.00606) fits the books at the edge, for a whole class of edges. But no edge that we found holds our electron'),
('itself','For small ripples Einstein’s law follows from how linked the parts are'),
('itself','It starts from there'),
('open','[One group](https://arxiv.org/pdf/1409.2568) has a force on left halves only, for plain fields. That’s the other version, and its smallest size picks a state of rest'),
('open','In that other version, with the families put in'),
('open','Three families go in as a number, and nobody has the weights'),
])
S['rows']="""## Neat rows

Space is a crystal: parts that last, each one like the next and in line with its neighbors. In EE words: a ladder of coils and capacitors in three directions, all sections alike. It has a cutoff, and short waves fall behind before they reach it.

- **Runs 7 of the 13 lines, with at least 29 numbers:** the 26, the spacing, which rows they are, and how strongly an electron steps next to the making of a pair.
- **Comes out by itself:** [the electron’s magnet on a computer’s grid](https://arxiv.org/abs/2103.10106), to some 12 percent at the third step. With color, light and the quarks’ weights put in, so does [the neutron’s lead over the proton](https://arxiv.org/abs/1406.4088). A smooth line gives both as well.
- **Trouble:** gravity isn’t there. For the weak force there’s [a recipe of December 2026](https://arxiv.org/abs/2612.33953), but without the 174 GeV. And the rows have a state of rest and directions, and both have to hide.
- **Would show:** in the hardest cosmic rays and the hardest light. Cubes already have to be finer than some 3.7 × 10⁻³¹ m.
- **Energy:** at rest nothing goes in or out. Stored: 755,000 J of light’s noise in each cube (by hand). As space grows each new cube needs as much, and nobody pays.
- **Left to engineer:** flaws, like a missing row or a wedge left out. In [one picture in print](https://ar5iv.arxiv.org/html/gr-qc/0307033) bent space is nothing but such flaws, with some pieces put in by hand. To reach one part takes 316,000 J in one quantum. Even at 3.7 × 10⁻³¹ m it’s 85,000 J, and that’s 1,700 times the hardest ray.
- **Start reading:** [light and electrons on a grid](https://arxiv.org/abs/2011.10658).

"""+table([
('hand','Rows that stay lose nothing. But as space grows new ones have to come in, and nobody pays for them'),
('in','Two waves at one pace, as long as they’re long. Short ones fall behind, by up to 36 percent along a row'),
('hand','The rows have a state of rest and point somewhere. Both have to be hidden by size, and equal top speeds are set by hand'),
('in','The same rule as on a smooth line'),
('in','Put on the net, or made [out of plain switches](https://arxiv.org/abs/cond-mat/0407140) that follow one rule'),
('open','For charge yes. Gravity isn’t there yet'),
('hand','Long waves have it, with one number for each kind of particle. A lone electron’s has to be trimmed'),
('itself','The magnet, to some 12 percent at the third step. We haven’t looked up hydrogen'),
('open','[One model](https://arxiv.org/html/0907.1203v3) may have waves of the right kind. All of Einstein’s law can’t come out exactly, [by a proof](https://arxiv.org/abs/1409.2509)'),
('in','The same as on a smooth line'),
('open','On a plain net each left half brings a right one. The recipe keeps the right ones heavy for color, the weak force and light’s sort of force, but without the 174 GeV'),
('in','Computers run it'),
('in','Copies are put in'),
])
S['readings']="""## Parts that are only readings

Sizes come in whole steps, but only when you measure, like an electron’s up and down. In EE words: an encoder. Between readings no count is there, and each reading gives a whole number.

- **Runs 3 of the 13 lines, with at least 28 numbers:** the 26, [the size of the smallest step](https://arxiv.org/pdf/2206.00458), and which version of the rule.
- **Comes out by itself:** no whole line. What it promises is that [its sums stay finite](https://arxiv.org/abs/gr-qc/9705019) with nothing trimmed.
- **Trouble:** that waves get from cell to cell at all is shown [only in a simplified version](https://arxiv.org/pdf/2112.03992). Einstein’s law comes back for long waves [in one model](https://arxiv.org/abs/1812.02110), for weak fields. And whether it has a state of rest is disputed.
- **Would show:** at the widest angles of the oldest light, [in one version](https://arxiv.org/html/2612.10143).
- **Energy: here somebody names a payer for dark energy.** In [one proposal](https://ar5iv.arxiv.org/html/1711.05183) matter loses a little to the grain of space, most of it when the weights switched on in the early universe. What’s lost adds up to dark energy’s 5.25 × 10⁻¹⁰ J/m³, as an order of magnitude and with one number by hand, near 1/4. So it goes in from matter and stays stored as that level, and nothing goes out. Light’s own noise isn’t read there, by rule.
- **Left to engineer:** nothing that we found. In that proposal matter hands energy to space, and nobody names a way back.
- **Start reading:** [an introduction](https://arxiv.org/pdf/1607.05129).

"""+table([
('open','Whether waves get from cell to cell at all is shown only in a simplified version. In another one matter loses energy to space'),
('open','In some versions light’s pace hangs on its color. Measurements leave little room for some of them'),
('open','On paper [everybody reads the same steps](https://arxiv.org/abs/gr-qc/0205108) at any speed. That’s [disputed](https://ar5iv.labs.arxiv.org/html/gr-qc/0604040)'),
('in','Light’s field comes [in loops, so charge comes in whole steps](https://arxiv.org/abs/hep-th/9703177). How big a step is stays free'),
('in','An electron is the loose end of a line in the net, and it takes a simple rule'),
('hand','One number, set so that it fits what’s seen'),
('open','A weight can be written in. That an electron then moves as it should isn’t shown'),
('open','It hangs on lines 2 and 7. We found nobody who has it'),
('hand','Built from gravity’s law. It comes back for long waves in weak fields, in one model'),
('in','Built in'),
('open','One sum finds the unwanted twin again, another sees it fade. With light on, nobody has shown it gone'),
('open','On paper such forces can follow from the electrons on the net'),
('hand','Three copies can be written in. That they run with their weights isn’t shown'),
])
S['flashes']="""## Flashes

Space and time are a random throw of single events, and nothing in it lasts. In EE words: no circuit that sits there, only clicks, like a Geiger counter’s, strewn over space and time alike. Samples at random leave noise and no alias tone.

- **Runs 1 of the 13 lines, with at least 29 numbers:** the 26, how dense the flashes lie, [how far back a wave listens](https://arxiv.org/pdf/gr-qc/0703099), and which rule throws them. Nobody has that rule yet. The strength of dark energy’s wobble takes the place of its level.
- **Comes out by itself:** no preferred frame, line 3. No other kind gets that with nothing to set.
- **Trouble:** ten lines are open. The hardest is the electron, which has nothing to sit on at a single flash.
- **Would show:** electrons that come loose deep underground, with nothing to blame.
- **Energy:** jolts come in from nowhere, at most 6.4 × 10⁻²⁸ J a second for [an electron alone in a trap](https://arxiv.org/pdf/2208.06519). They’re stored as motion, and go out as light, heat and loose electrons. Nobody pays. Whether more flashes cost anything as space grows, we haven’t worked out.
- **Left to engineer:** nothing that we found. A flash has no yesterday, so there’s nothing to grab. One could only listen for the jolts.
- **Start reading:** [a review](https://arxiv.org/pdf/1903.11544v2).

"""+table([
('hand','Flashes that are really there jolt whatever crosses them. How hard isn’t fixed, and two readings cap it'),
('open','A wave from far off keeps its beat on paper. Light itself has only been written down'),
('itself','A random throw [shows no state of rest](https://ar5iv.labs.arxiv.org/html/gr-qc/0605006)'),
('open','Nobody has shown it'),
('open','Not at a single flash (by hand). On the steps between them we found nobody who has shown it'),
('hand','The leftover has about the right size by itself, but it wobbles, and its middle is put at zero'),
('open','A wave without spin has weight there, on the average. An electron doesn’t yet'),
('open','There’s no force on an electron there yet'),
('open','Einstein’s law is there as an average, if the flashes look like space already. That they do so by themselves is [shown in part](https://arxiv.org/html/2405.14059v3)'),
('open','The rule for chances with links isn’t found yet'),
('open','Nobody has shown it'),
('open','Only written down'),
('open','Nobody has shown it'),
])
S['end']="""## Our voxels

Our own page has been there for a while: [the scorecard](https://claude.ai/artifact/ETwmhtFEDzUKDuuJcZnPZR#f0d8f268-097e) on the first tab, and the 36 numbers in [the parameter list](https://claude.ai/artifact/ETwmhtFEDzUKDuuJcZnPZR#28bb08ba-e502). They run 4 of the 13 lines, 7 more by hand. The best in print for a liquid of the same kind, helium-3, runs 2, and 6 by hand.

## How sure is this?

- **What counts as a number of its own is Claude’s pick,** kept as close as possible to how ours are counted.
- **Claude read the papers through a summarizer,** and the long ones only in part. “Nothing that we found” means some 35 pages and no more.
- **The leak that pays for dark energy is one proposal.** Claude retraced its formula only to a factor of ten.
- **Six boxes on the map used to say “not yet”.** They’re filled now, and no count of lines changed. One mark goes against both blind readers of the first check: three families on readings is “by hand” here, and they had “put in”, each as a coin toss.
"""
if __name__=='__main__':
    import re,json
    for k,v in S.items():
        open('/home/user/work/d55/sec_%s.md'%k,'w').write(v)
        bad=[c for c in ("'",'"','—','–') if c in v]
        # straight quotes are allowed only inside urls; report
        print(k,len(v),'bad:',bad, [m for m in re.findall(r"\[[^\]]*\]\((?!https)[^)]*\)",v)])
