# If the vacuum's bias is small for nothing, how fast does every grip on it fade on the way from a voxel? Does that fit the electron and the top quark, and what does a push that feeds itself ask of a voxel with four ports? Definitions and tests

**Date:** 2026-12-25, 17:02Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Twelve lines, Q1114 to Q1125. **None is worked by script at this commit.** Section 7 says what is known by head, which is most of the figures. Paper only: a published limit and my own code for it, sums over the waves of the four-port net, published growth laws, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the grip of a particle on the vacuum's bias, which is what gives it weight, followed from the voxel's level down to where the bias is made. *Where:* bulk, alike at every voxel; a grip starts at one contact. *How fast:* every beat between the voxel's and some 1,000 GeV, one after the other. *How strong:* the grips are small signal. The push that makes the bias may be as strong as it likes. *Depends on our net:* only Q1115 and Q1122 do.
**Inputs, named as Grant's ruling asks.** **Planck's constant.** Light's speed; the level of 174.1 GeV; the weights of nine particles, carried to other levels by a published table; the strengths of light, the weak push and the strong push; the least level $f=1{,}067$ GeV that a push may have whose slide is the bias (*published answers of the W and the Z*).
**Put in, not derived.** *Working assumption (Grant, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one.* The limit of section 3 holds for a vacuum of that kind. Then: one top speed for all; four ports; that a new push exists at all; the number of its strands, two; its loads.
**This step rests on section 9KA,** the last step of this lane. A check of it by another thread is under way, and until it is done whatever leans on that section counts as unchecked. *Its first findings reached me at 16:58Z, when the lines below were written but not yet committed. No line was changed for them.* Three of them bear on this step. Section 9KA did not look at every way to a small bias: a likeness that forbids the square term, a level that runs down by itself, and two balance points that merge were left out. The last of these is Q1121 here, the first two are not worked. The side that noise takes on four ports hangs on the ratio of the net's two hops. And the trim from the push's level to the bias, 1 in 19, has to be named beside the trim of the push itself, 1 in 27.
**How far apart the voxels are.** I lead with $3.5\times10^{-29}$ m, the most that four ports allow (section 9Z, an estimate), and give $5\times10^{-28}$ m and Planck's length beside it.
**Nothing is said of what is inside a voxel.**
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly fail.

---

## 1. Why this step, and by whose choice

Of the ways that section 9KA looked at, one was left in which the vacuum's bias at 174 GeV comes out small without a very fine setting by hand: a push that feeds itself, with the bias as its slide. I put a card to *Grant* on what to do next and recommended to follow that push. **The project's coordinator picked it at 16:50Z. *Grant* has not chosen it and can redirect it.** Paper only, and it is to be said plainly what is new in the medium and what is set by hand.

**What bothers me about my own result.** The bias does two jobs. Noise pushes on it, and particles hold on to it to get their weight. Section 9KA looked at the first job only. But whatever keeps the voxels' noise off the bias may keep the voxels' particles off it as well. The electron grips the bias weakly, by 111 dB, so it might not mind. The top quark grips it with full strength.

**The lane on the electron's weight** (section 9DN) has worked the case that the electron's own halves share an unknown push. That stays with it. Here the electron feels nothing new. It only holds on to a bias that is made of something.

## 2. Words, defined

- **Bias:** the steady level of 174 GeV, or 246.2 as the height of one wave. The branch's *coat*, the books' Higgs field.
- **Grip:** a particle's weight over 174.1 GeV. The electron's is $2.8\times10^{-6}$, or 111 dB under one. The top quark's is 0.87 at 1,000 GeV.
- **Push:** a second set of turns at each contact, handed on as the strong force's are, with **loads** of its own. It **latches** at a level $f$ of 1,067 GeV or more. Below that level the bias is a slide of it. The end of the way is somewhere between $f$ and $4\pi f$. I call these the *near* and the *far* end.
- **Fade:** how many dB a grip loses on each decade of scale between its start and the end of the way, because the bias is made of pairs of loads and is no plain wave. A plain bias: 0 dB. A pair of loads that hardly feel each other: 40 dB. In standard words, 20 dB times (the scaling dimension $d$ of the bias, less one).
- **Start:** the level at which a particle's contact with the bias sits, and the strength it has there. Strength one is the plain case. $4\pi$ is as strong as it can be.
- **Steady push:** one that stays equally strong from the voxel down to the end. **Slack push:** one that is weak at the voxel and grows slowly, as the strong force does.
- **Trim:** by what share of itself a number may be off before the bias changes by a factor of 2.7. As before, the bias counts as **small for nothing** if nothing has to be set closer than 1 part in 1,000.
- **The noise's push on the bias** goes as the bias squared. It fades as well, and faster than the bias itself. In standard words the squared bias has a dimension $\Delta$, and the trim is (end over voxel's level) to the power $4-\Delta$.

## 3. The picture, by head

1. **Noise takes hold of the bias twice, a particle once.** So what shields the bias from the voxels' noise shields it from the voxels' particles as well, only less.
2. **How much less has a limit** (*published*). Read the bias at four places. The answer may not depend on the order in which one pairs the readings, and each pairing is a sum of shares that are never negative. *In circuit words* that is reciprocity and passivity, and nothing is said of what is in the box. It is a limit of the kind of Bode's and Fano's on matching. From it follows, for any steady push in a vacuum with one top speed: $\Delta\le2+3.119\,\epsilon+0.398\,(1-e^{-12\epsilon})$ with $\epsilon=d-1$.
3. **So "small for nothing" has a price:** a least fade for every grip that starts at a voxel.
4. **The electron may be able to pay it,** since its grip is weak anyway. That would be a reason for its lightness: not something about the electron, but the way from the voxel to the bias. **The top quark can not.**
5. **What a slack push is made of matters.** Its loads have left and right halves too. If their halves meet on the voxel, noise gives them weight, and they have the electron's problem all over again.

## 4. When something counts

Fixed beforehand:

- **A grip fits a start at the voxel** if a start there leaves what is measured, for a bias that is small for nothing. *Plain case:* strength one, near end. *Most generous case:* strength $4\pi$, far end. The known forces are counted in by a published table of weights.
- **Trims are counted one by one,** as in section 9KA. The step from the push's level to the bias, 1 in 19, comes on top. If the two are multiplied, only 1 in 53 is left for the noise, and every fade gets steeper. I give that case beside the first.
- **A push carries a weight** if that particle's grip fits, or if its start lies where no published limit speaks against it and nothing more is put in.
- **The push that feeds itself stands as the whole story** only if all nine grips fit. If not, it stands for the bias only, and I say what else it asks for.
- *What I expect:* the electron, the up and the down quark fit, for a kind of push that nobody knows. The top quark does not, whatever the push. So the push stands for the bias only.
- *A way that stands is a candidate and no finding.* If a smooth vacuum does the same, it is no support for voxels.

## 5. The lines, fixed before any is worked by script

*The limit.*

- (Q1114): "my own code for the limit, a linear program with derivatives up to the 7th or 9th order, gives a limit that crosses 4 between d = 1.52 and d = 1.75, that never lies below the published curve by more than 0.03, and that lies above it by less than 0.6 for d between 1.1 and 1.5"
- (Q1115): "on the four-port net with one electron wave, two loads that do not feel each other fade as in a smooth vacuum: the answer of a pair at one voxel to a pair at another falls with a power of the distance between 5.7 and 6.3 from 8 to 16 contacts, so d = 3 and 40 dB a decade"

*What "small for nothing" costs every grip.*

- (Q1116): "at 3.5e-29 m every grip that starts at the voxel loses at least 8.0 to 8.6 dB a decade and 77 to 84 dB in all on the way to 1,067 GeV; at the Planck length at least 8.8 to 9.4 dB a decade and 140 to 152 dB in all; with nothing set at all it is 10.1 to 10.5 dB a decade"
- (Q1117): "in the plain case at 3.5e-29 m the electron, the up and the down quark fit a start at the voxel and nobody else; in the most generous case the strange quark, the muon and the charm quark do too, and the tau, the bottom and the top quark still do not; at the Planck length nobody fits in the plain case, and in the most generous one the electron and the up quark miss by less than 5 dB"
- (Q1118): "the top quark's grip has to start at least 1e5 times below the voxel's level, under 20,000 TeV in the most generous case and under 3 TeV in the plain one"

*Pushes of known kinds.*

- (Q1119): "with a steady push of any known kind, which fades by 20 dB a decade or more, not even the electron's grip can start at the voxel: at 3.5e-29 m it has to start between 80 and 20,000 times below the voxel's level"
- (Q1120): "with the slack push that section 9KA left, a grip that starts at the voxel loses between 325 and 385 dB; the electron's has to start below 1e8 GeV and the strange quark's below 1e7 GeV, while contacts that join it with the down quark by no rule are excluded up to 1e7 GeV, or 3e8 GeV if they carry a phase"
- (Q1121): "a push that is steady only because it stands just short of a tipping point has to stand there to 1 part in 350 to 650 at 3.5e-29 m, and to 1 part in 1,900 to 2,800 at the Planck length, where the rule of 1 in 1,000 fails"

*What it asks of a voxel with four ports.*

- (Q1122): "if the loads' own halves meet on the voxel, the noise of the push itself moves the store at which they are weightless by 0.05 to 0.8 of a hop, so that it has to be set again to between 1 part in 1e8 and 1 part in 1e10; the small number comes back there, unless a label keeps the halves apart, as it does for the electron"
- (Q1123): "with two strands and two kinds of load of charge one half and minus one half, the loads take 4 to 5 of the 113 that light's line has at the voxel's level, and 2 to 3 of the weak push's 42"
- (Q1124): "if a port's lanes hold whole lines, each lane stores by itself, all are alike and a contact can mix them any way, then light's measured strength fixes the lanes' own push at 2N/113; two lanes then latch between 50 and 1,000 GeV, three between 1e7 and 1e9 GeV, and seven or more within a factor of ten below the voxel's level; an electron in one lane would be locked in there, and it is seen alone; so lanes that hold whole lines cannot be mixed any way"

*Taken together.*

- (Q1125): "so a push that feeds itself carries the bias and not the weights: no push at all lets the top quark's, the tau's and the bottom quark's grip start at the voxel as long as the bias is small for nothing, and no known one lets any; besides the push at least one more new thing is needed far below the voxel's level, while a plain bias keeps all nine grips and has to be balanced to 20 digits"

## 6. If a line fails

- **Q1114 fails:** then I lean on the published curve alone, and say so. If mine lies below it by more than 0.03, one of the two is wrong, and I look for it before going on.
- **Q1117 fails for the top quark:** then a push can be the whole story, and that is the better news.
- **Q1117 fails for the electron:** then its lightness is not the fade of the bias, whatever the push.
- **Q1122 fails:** then loads whose halves meet on the voxel are good enough, and the push is easier to build than an electron.
- **Q1124 fails:** then the lanes that *Grant* chose for a port could be the push.

## 7. What I know beforehand

- *Known by head, from the published curve:* Q1116 to Q1119 and Q1121. They could hardly fail but in their ranges. Q1123 is arithmetic. Q1125 follows from the others.
- *Could go otherwise:* Q1114, since I have not written such a code before and few derivatives may leave the limit loose. Q1115 in its range. The generous edges of Q1117, some of them by 2 to 5 dB. Q1120 in its edges. Q1122, where I have only a rough figure for how much a contact trembles. Q1124 for two lanes, where a factor of ten is a small change in the exponent.
- *Published, and known to me:* that a bias made of a steady push wants a fade of about 10 dB a decade, and what that means for the top quark (Luty and Okui 2004; the limit of 2008 to 2011). What is mine is to put the voxel in the place of their level, and to ask about the electron and not only about the top quark.

## 8. What it cannot show

- **That there is such a push,** or that there are voxels.
- **What a vacuum does whose push is neither steady nor slack,** but changes quickly on the way. The limit holds stretch by stretch as long as the push changes slowly.
- **Grips that do not go through the bias's pairs.** A half of a particle can also go over into a state of three loads, and then no limit of this kind is known. I will say what is published on it, and work nothing.
- **Why there are three families,** and why their grips differ.

## 9. Sources

On this branch: section 9KA and its result note,
`research/2026-12-25_noise-at-a-voxels-edges-can-hold-the-vacuums-bias-on-or-off-but-not-make-it-small-only-a-push-that-feeds-itself-can-for-electric-charge-the-vacuum-is-locked-for-the-weak-label-linked-and-the-electron-gets-no-small-mismatch_result.md`;
section 9DN on grips and known forces; section 9GC on strands; section 9Z on the spacing.

Published, looked up on 2026-12-25:

- The limit, its formula and its crossing of 4 at $d=1.52$; levels up to which contacts between the strange and the down quark are excluded: Poland, Simmons-Duffin and Vichi, <https://arxiv.org/abs/1109.5176>. The first such limit: Rattazzi, Rychkov, Tonni and Vichi, <https://arxiv.org/abs/0807.0004>.
- A bias with a fade of "1/few": Luty and Okui, <https://arxiv.org/abs/hep-ph/0409274>.
- Weights at 1,000 GeV and at $10^{12}$ GeV: Xing, Zhang and Zhou, <https://arxiv.org/abs/0712.1419>.
- Steady pushes with two strands, how fast they fade: <https://arxiv.org/abs/2408.00171>, and an earlier larger value on a coarse grid, <https://arxiv.org/abs/1412.5994>.
- The smallest version of a bias as a slide, two strands and two kinds of load: <https://arxiv.org/abs/1602.06559>. Three-load states and the top quark: <https://arxiv.org/abs/1812.02727>.
