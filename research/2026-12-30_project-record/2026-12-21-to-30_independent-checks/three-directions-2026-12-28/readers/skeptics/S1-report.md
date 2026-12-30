# S1: the wish, the odds, the lifetimes, the settings (D1 to D4, page texts A1, A2, A6 to A8, B1, B2, B4, B5, C1 to C3)

2026-12-28, 12:18 to 12:46 UTC. My programs and outputs are in `run3/S1_work/` (`n2.c` is the author's `nets.c` with a loader and more print, `ring.py`, `modes.py`, `pairs2.py`). No web used. No person has checked this.

**In short.** The main result stands: with the wish alone the foam lasts a while, branching threads outweigh it, and nobody has shown that a price on crooked walls saves it. But the draft's first argument, the ring, goes against its own headline once it's thrown. Four sentences have a wrong or lost number or condition, one accusation isn't so, and several page texts say "only slows the fall" where the draft says "open". Each replacement was checked by program against the draft's text. Where one is longer than the original it's because a condition was missing.

## What must change, in the draft

**1. The lead example goes the other way when it's thrown.** The ring holds up as a net: I built it. Closed, every voxel's surface a ball, one ring round every wall, no doubles, 14 neighbors, 6 corners, four six-sided and three four-sided walls a voxel, sum of (sides - 5.1043)^2 6.8675 like Kelvin's. It works from 15 voxels up. So the price ties. But the draft goes on to say that the state only lasts because it started so, and the dice say no. I put rings into the author's program (his moves and prices, only a loader added). On 128 voxels all eight went from a mean way of 5.04 to 2.3 to 2.5, which is where the laid-out foam sits (2.31 to 2.43 in my control): g = 1, b = 0 with kc = 0 (three seeds) and kc = 1.9 (two), g = 1, b = 0.2 (one), g = 0.1, b = 0.3 (two), within 25,000 to 550,000 rounds. At most 16 to 23 neighbors, so it isn't the ball. The slowest modes of one end net are 0.28 to 0.44, the foam's 0.33 to 0.39, the ring's 0.024, so it has three directions. At 250 voxels one ring came to 3.1 (foam 2.85) in 200,000 rounds. At 432 three went from 15.9 to between 4.5 and 6.9 and were still long after 200,000 to 620,000 rounds (foam 3.3 to 3.4). Reader B's 32x4x4 test ran 60,000 rounds on 1,024 voxels, too short to see this. So the laid-out foam is a resting place of its own that other wrapped nets go to, and not only a memory of the start. A likely reason: few of the ways to wrap a net are long and thin. "In general any foam that repeats can be wrapped short ..." is true (if short isn't thinner than a proper net allows), but every local law has that property, and a thin wrapped foam is three-dimensional nearby. It's no point against the author's wish in particular. With swaps alone nobody has shown that every wrapped net can be reached. It doesn't matter any more, since the ring got there. *Sure: 97 percent.*
- Now: "**It stays because it started so. The wish doesn't prefer three directions.** *Threads meet the wish as well as the foam does.* A ring of voxels in which each touches the seven before and the seven after it has 14 neighbors at every voxel and Kelvin's mix of walls. So your whole price is the same to the last digit, and it's one long thread (exact). In general any foam that repeats can be wrapped short in two directions and long in the third at the same price per voxel. A price on neighbors and sides can't tell the two apart."
- New: "**It lasts for a while, and it isn't the winner.** *The price alone doesn't pick a layout.* A ring of voxels in which each touches the seven before and the seven after it has 14 neighbors at every voxel and Kelvin's mix of walls, so your price is the same to the last digit (exact). Any local law has that. The dice do pick: thrown with your program, all eight rings of 128 voxels grew into your laid-out foam, five with the wish alone. *What beats the foam is threads that branch,* as yours do."

**2. "Nothing comes back" and "no net ever came back" are too strong.** They hold for branching threads with the wish on. They don't hold for the rings above, nor for the author's start after 100 free rounds, which came back to the same state at g = 1 (4.486 against 4.491, and 5.554 against 5.561). With the price on walls alone his threads do fold back (`result.md` and F5, F6). He also says himself that with the wish alone they never folded back, and the draft presents it as ours. Numbers right, but reader A has 1,024 voxels and a soft well, reader B 128 and a hard one, and "the foam" is the foam after it has begun to swap. Kelvin's own has 0, and nothing beats that. *Sure: 92 percent.*
- Now: "*On thrown nets* threads meet the wish a bit better than the foam does, at the same firmness (0.55 to 0.58 against 0.76 to 0.96 a voxel at g = 1, two programs). *Nothing comes back.* With the wish on, nets that didn't start laid out never became a foam, in either program. They went to threads or got stuck."
- New: "They meet the wish a bit better than the foam once it swaps (0.55 to 0.58 against 0.76 to 0.96 a voxel at g = 1, b = 0, two programs). *From them nothing came back* with the wish on, as you saw, too. Grown and crumpled starts went to such threads or got stuck, in both programs."

**3. A wrong count.** At g = 0.1, b = 0.3 the author has two nets up to 600,000 rounds (F4), and four only up to 200,000 (F3). "None of four" in `result.md` is b = 0.3 and 0.4 taken together. Also, one of the "four larger ones" is his own run (432 voxels, 295,600 rounds, seed 1), and so is one of the four at g = 0.3, b = 0.2 (127,800). And his two nets of 432 at b = 0.4 still held at 300,000, which the draft doesn't mention. *Sure: 99 percent.*
- Now: "where none of your four small nets let go in 600,000 rounds, all four larger ones did, after 243,000 to 314,000."
- New: "where neither of your two small nets let go in 600,000 rounds, all four larger ones did (one is yours), after 243,000 to 314,000."

**4. A lost condition, and flow.** 19.8 and 7.1 are reader A's numbers at b = 0. With the price on, the gap shrinks: about 4.2 against 2.8 to 3.0 at b = 1 (reader B). The upper end of "0.3 to 2" is an energy estimate, and it's against branching threads only. "Near b = 0.5 neighbors still swap" is true (one try in 550 to 580) and misleads: in my run of 432 voxels at g = 1, b = 0.5 the share of first walls left was 0.87, 0.85, 0.83, 0.80, 0.77, 0.74 at 50,000 to 300,000 rounds. b = 1: 0.9997 after 30,000, so that sentence holds. *Sure: 90 percent.*
- Now: "By that measure threads of the branching sort stand at about 19 to 20 a voxel, the foam at about 7. From somewhere between b = 0.3 and 2 on (at g = 1, 128 voxels) the foam should be the winner, and near b = 0.5 neighbors still swap. That's your best lead. Nobody has shown it, and at g = 1, b = 1 a net of 432 voxels hardly moved in 27,000 rounds"
- New: "By that measure branching threads stand at 19 to 20 a voxel, the foam at 7 (at b = 0; 4.2 against 3 at b = 1). By an estimate the foam beats them from somewhere between b = 0.3 and 2 on (g = 1, 128 voxels). That's your best lead, not shown. The catch is the flow: at b = 0.5, 74 of 100 first walls were left after 300,000 rounds, and at b = 1 nothing moved (432 voxels)"

**5. The last step doesn't follow.** 531, 50 and 270 are right. But "less than one try in 10^17" is no reason for "no", because there are 3 x 10^39 beats a second. At g = 50 a corner would still swap some 4 x 10^21 times a second if swaps get rarer as in the runs (once a day if they get rarer as fast as they can). Whether that's flow enough for gravity nobody has worked. At 210 or 270 it wouldn't swap once in the whole history. The larger nets point to 210, and the 50 comes from the 128 voxels that the draft itself calls flattering. So "leans to no" is fair, "most likely no" isn't shown. *Sure: 90 percent.*
- Now: "With the wish alone that asks for g between some 50 and 270 (stretched far beyond our runs), and there less than one try in 10¹⁷ is a swap. So with the wish alone the answer to your soft spot 2 is most likely no. With crooked walls it's open."
- New: "With the wish alone that asks for g between some 50 and 270 (a wild stretch). At 50 a corner might still swap 10²¹ times a second, at 210 never, and the larger nets point to 210. So with the wish alone your soft spot 2 leans to no. With crooked walls it's open."

**6. "Beyond some 430 size makes no difference" goes too far.** The largest is 1,024, and the draft's own numbers don't say "the same": with the author's program 1,024 voxels last longer than 432 (middle values 39,000 against 29,000 at g = 0.7, 79,000 against 37,000 at g = 1; 29 of 32 pairs). I looked for the reason, and it's the well. At a fixed 0.005 it's stiffer for a larger net. With 0.0021 at 1,024 voxels two nets let go after 26,200 and 22,100, just like 432. So "about the same" stands, up to 1,024. Add if there's room: "In your program 1,024 last a bit longer, because the well is stiffer for them." *Sure: 95 percent.*
- Now: "**128 voxels flatter the result, and beyond some 430 size makes no difference.**"
- New: "**128 voxels flatter the result. From some 430 to 1,024 it stays about the same.**"

**7. The settings differ from the author's.** `mine/life.sh` has kc = 0. His own runs with the wish alone have 1.9, and there three of six nets of 128 were still there at 300,000. He'll compare "55,000 to 256,000" with his "124,100 to over 300,000" and wonder. I ran his setting: 432 voxels 35,600 to 49,700 (four seeds), 1,024 voxels 64,200 and 66,700, and seeds 1 and 2 at 128 repeat his numbers (157,500 and over 300,000). So the point holds at his setting, too, and even more strongly. *Sure: 97 percent.*
- Now: "*Wish alone, g = 0.7, with your program:*"
- New: "*Wish alone, g = 0.7, your program, kc = 0 (D3):*"

**8. The wrong evidence for the flow.** Reader A's nets had let go after 28,000 to 52,000 rounds, so at 80,000 to 100,000 they were threads. The same report has the right number. *Sure: 95 percent.*
- Now: "at g = 1 the walls of the start are forgotten after 80,000 to 100,000 rounds"
- New: "at g = 1 only 5 of 100 first walls were left after 32,000 rounds, still laid out"

**9. "Written nowhere" isn't so.** The head of `nets.c` has kc*N3 in its formula, and kc in the list of arguments. What's missing in `result.md` and `nets_out.txt` is that it was on, and its value. The rest of D3 is carried by run/G word for word (36 lines, 24 lifetimes, 6.2 to 6.8 corners, two of four nets at g = 0.1, b = 0.3). *Sure: 98 percent.*
- Now: "The well is 0.005 everywhere. A price on each corner that's written nowhere (kc) is 1.9 in the runs with the wish alone and 0 in those with both."
- New: "The well is 0.005 wherever we could test. A price on each corner (kc, only in the program's head) is 1.9 with the wish alone and 0 with both."

**10. "Not at g = 1" leaves out his runs that do agree** (after 100 free rounds, at 1,024 and 2,000 voxels). Reader G says so. The other three of D4 hold. *Sure: 90 percent.*
- Now: "for free swaps and for the longest runs at b = 0.4. Not at g = 1."
- New: "for free swaps and the longest runs at b = 0.4. At g = 1 only after 100 free rounds, not after 400."

**11. Two programs, not three.** Only the author's and reader A's ran free swaps. Reader B never did. *Sure: 92 percent.*
- Now: "The ball for free swaps, by three programs."
- New: "The ball for free swaps, by two programs."

Same line: the end is threads with the wish alone and with a weak price on walls. At the author's firmer prices nobody has seen the end. *Sure: 85 percent.*
- Now: "That the end is threads."
- New: "That with the wish alone the end is threads."

**12. Two sizes are mixed.** The odds are for 128 voxels, the 100,000 rounds for 432. Reader B has the right pair: three nets of 128 at g = 1, b = 0, none let go in 300,000. The bound itself is sound in its logic (both legs err to the safe side), but it leans on a tempering run with four changes of state and on a well of 0.04, eight times the author's. Under "What we did not do" write: "The odds in D1 are lower bounds from one program, for one size, one firmness and a well eight times as stiff as yours." *Sure: 80 percent.*
- Now: "And yet the foam stood there for 100,000 rounds."
- New: "And yet three such foams stood for 300,000 rounds."

**13. Fairness.** The draft never says that the author wrote "THAT IT HOLDS FOR GOOD ISN'T SHOWN" and "SO WHICH STATE WINS IN THE VERY LONG RUN ISN'T SETTLED", nor that he saw the threads and that they never folded back with the wish alone. The quotation in D1 stops just before. Put the first of the two into the column "what you have". "No net ever came back" goes for the reason under 2. *Sure: 95 percent.*
- Now: "The wish for 14 neighbors doesn't hold three directions. It slows the fall away from a start that was laid out by hand. Threads can meet the same wish, no net ever came back, and more voxels don't help (D1, D2). So "one or two more numbers by hand" is hoped for and not shown."
- New: "You say yourself that it isn't shown to hold for good. We can say why: with the wish alone branching threads meet the same wish and far outweigh the foam, none came back, and larger nets let go sooner (D1, D2). So "one or two more numbers by hand" is hoped for and not shown."

In the line of eight questions, to match.
- Now: "The program is right, and the wish only slows the fall (D1, D3)."
- New: "The program is right, and the wish alone holds only for a while (D1, D3)."

In the line of eight questions, to match.
- Now: "From 128 to 430 voxels it gets shorter, and from there to 1,024 it stays the same (D2)."
- New: "From 128 to 430 voxels it gets shorter, and from there to 1,024 about the same (D2)."

Worth adding to D1 (it helps the point and closes reader B's gap): "One reader threw a thread of 60 voxels with a ball-shaped cross-section, like yours, in which every voxel has exactly 14." That's run/C. Reader B had found none.

## Page texts
**"Only slows the fall" is wrong in two ways.** After "crumple into a ball" a reader takes "the fall" for the fall into the ball. With the wish they don't go there, they run out into threads. And B1, B4, A8 and C2 say it of all the numbers that were tried, crooked walls included, while A2, A6, B2, B5 and D1 say that this one is open. A4 and A9 have it right ("don't stop it for sure"). "Because it started so" (A1) and "so the wish doesn't choose" (B2) go for the reason under 1. *Sure: 90 percent.*

- **A1.** Now: "It stays laid out in three directions for a while (3.1 to 3.2 by count), because it started so, and neighbors keep swapping. Then it runs out into threads and doesn't come back. The wish only slows that: in threads each voxel can have 14 neighbors, too"
  New: "It stays laid out in three directions for a while (3.1 to 3.2 by count), and neighbors keep swapping. Then it runs out into threads, later if the wish is firmer, and none came back. In threads each voxel can have some 14 neighbors, too"
- **A2.** Now: "At one of them all four larger nets did, after 240,000 to 310,000."
  New: "At the weakest all four larger nets did, after 240,000 to 310,000."
- **A6.** Now: "With the wish alone no setting is likely to do both for the age of the universe (a rough sum)."
  New: "With the wish alone that looks unlikely for the age of the universe (a very rough sum)."
- **A7.** Now: "If each one wants some 14 neighbors, that slows the fall. What would keep them laid out for good, nobody has shown (step 8)."
  New: "If each one wants some 14 neighbors, they stay laid out for a while and then run out into threads. What would keep them laid out for good, nobody has shown (step 8)."
- **A8.** Now: "and the setting that we tried on our voxels only slows the fall."
  New: "and no setting that we tried on our voxels surely keeps them."
- **B1.** Now: "Voxels with nothing behind them lose three directions if neighbors swap, and the setting that we tried only slows that (framing 94)."
  New: "Voxels with nothing behind them lose three directions if neighbors swap for free, and no setting that we tried surely stops that (framing 94)."
- **B2.** Now: "A wish for 14 neighbors only slows it. If each voxel wants some 14 neighbors, a foam that starts laid out stays so for a while, and its neighbors keep swapping. Then it runs out into threads and doesn't come back, later if the wish is firmer. In threads each voxel can have 14 neighbors, too, so the wish doesn't choose. If crooked walls cost something as well, it holds longer, and from some price on the foam may be what the voxels prefer. Nobody has shown that. At one firm setting no net of 128 voxels let go in 600,000 rounds (one try at a swap for every corner in each), but all four of 432 and 1,024 did after 240,000 to 310,000."
  New: "A wish for 14 neighbors holds it only for a while. If each voxel wants some 14 neighbors, the foam stays laid out for a while, and its neighbors keep swapping. Then it runs out into threads, later if the wish is firmer, and none came back. In threads each voxel can have some 14 neighbors, too. If crooked walls cost something as well, it holds longer, and from some price on the foam may be what the voxels prefer. Nobody has shown that. At the weakest of four firm settings two nets of 128 voxels held for 600,000 rounds (one try at a swap for every corner in each), but all four of 432 and 1,024 let go after 240,000 to 310,000."
- **B4.** Now: "the numbers that we tried only slow the fall, and the rule in time works for a whole history."
  New: "the numbers that we tried don't surely stop the fall, and the rule in time works for a whole history."
- **B5.** Now: "and by itself it most likely can't do both (a rough sum)."
  New: "and by itself it probably can't do both (a very rough sum)."
- **C1.** Now: "If each one wants some 14 neighbors, that only slows the fall."
  New: "If each one wants some 14 neighbors, they stay laid out for a while and then run out into threads."
- **C2.** Now: "The numbers by hand that we tried only slow the fall (framing 94)."
  New: "The numbers by hand that we tried don't surely do it (framing 94)."
- **C3.** Now: "If each one wants some 14 neighbors, that only slows the fall."
  New: "If each one wants some 14 neighbors, they stay laid out for a while and then run out into threads."

A2 and B2: "at one firm setting" is the weakest of the four, and the two nets of 432 at b = 0.4 still held at 300,000. "No net of 128" at that setting is two nets.
All "now" quotations stand word for word on the page (checked by program, links taken out). The rest of the texts is plain and holds.

## The eight questions of the sheet, in one line each
1. The ring is a proper net at the same price. "Any foam that repeats" is true and says little. Its use as an argument turns round (point 1).
2. Not the same well and size. "Nothing comes back" only from branching threads with the wish on (point 2).
3. e^230 and e^45 are fair lower bounds with the limits named in point 12. "Should be the winner" is an estimate against branching threads (point 4).
4. All lifetimes match `life1.txt` and `life2.txt`. One count is wrong (3), one setting unnamed (7), one stretch too far (6), one step doesn't follow (5).
5. Yes, but for "written nowhere" (9).
6. Three of four hold as written, one lacks a condition (10).
7. No credit for the two sentences in capitals (13).
8. See above.

## What I tried to break and couldn't
- The ring as a net: 15, 16, 17, 128, 250, 432 and 1,024 voxels pass, 13 and 14 don't.
- Threads that branch: once out, no run of mine or of the readers came back with the wish on.
- The quotations in D1 to D4: word for word in the author's files or on the page.
- D2's lifetimes: every range is right. The fall from 128 to 432 voxels holds at the author's own kc, too.
- 10^173 voxels, 10^57 rounds, e^-531, and g from 50 to 270: right as sums.
- D3's numbers against run/G, and D4's "none in ten" (ten runs of 128 with both, 29 of 30 looks).
- "Most likely no" as a leaning: at g = 2 two nets of 432 voxels hadn't let go when my time ran out (some 180,000 rounds, by the program's speed), so a firmer wish does last longer. That settles nothing for a universe.

## Not done, and limits
Rings: eight runs at 128 voxels, two at 250 (one was cut off by time and gave nothing), three at 432. At 128 voxels thread and foam aren't far apart (5.0 against 2.3). Whether a long thin ring of thousands of voxels gets there I don't know. The softer well at 1,024 has two seeds. I read reader B's sums on the odds and didn't repeat them. Papers weren't opened.
