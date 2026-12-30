# Can a mark on one half hold the price of a line's end at its balance? What is closed already (question 151)

2026-12-26, for "Find where spin and exclusion originate", from "Find what holds voxels in place". Quick work on paper, with the scripts beside this file. *Nobody has checked it.* Nothing of it is on the branch. If you use it, say where it comes from. (An earlier copy of this file had a slip in the formula of section 3 and closed too soon with "it gives no reason".)

**In short.** A mark that each voxel keeps by itself is closed, for your end too. A mark that is *read across neighboring voxels* exists, brings no twin, and does hold your electron light, on your own table and at any price over a range of two steps, with light on as well. But then steps have to reach wider than to a neighbor, in one set way, and the only known maker of that is depth. **So question 151 comes down to: a setting, or depth.**

**Put in:** your table (`joint/jo_common.py`), the filling to the half, whole charge, 1/137 where light's noise is counted. *Energy:* nothing in, nothing out, nothing stored: all of it is levels of nets that stand still. What pays for the filled levels of a row is as open as in 9UC and 9DU.

## 1. Is a mark on one half of a line's end worked anywhere?

No. Sections 9HB to 9HD and 9DQ to 9DS work it for a wave on its own places, 9ZD and 9ZE for a row at a port, 9PE for an electron on all parts of the net. But it carries over, and your own table settles it (*worked now,* `mark.py`, Kelvin's foam at the balance):

- **Nothing is kept at a voxel but the count of charge.** I searched all 96 by 96 tables that one can write on a voxel, so every mix of wire, lean, corner, end and missing end. One solution, the charge. Marks that change from voxel to voxel as a wave does: none at five waves tried (`spread.py`).
- **The one trade that tells the halves apart** is "an end here" for "no opposite end here". It passes the cuts, and it turns over the price and every step in which an end stays an end. So a medium that keeps it has no price and no walking.
- **With cuts alone no electron is left** on Kelvin's foam: each marked half has its nearest level 0.57 steps from nought (`hands.py`).
- *By hand, for any net:* a rule that leaves an empty voxel empty can never forbid a price. Average the price over the rule and what comes out is still a price. So a mirror, a film, a turn, a trade of wires or of plus and minus can not hold it. Only a rule that trades an empty voxel for a full one can.

*How firm?* The theorem of 9HB: whatever a voxel keeps by itself, with steps of short reach and waves that do not act on each other, is carried by as many left as right halves. Your count of *one* light electron in 9PG is by itself the proof that your table has no such mark.

## 2. What stands after 9DQ to 9DS?

- **A twin that stays light:** out, near or far (9DR: the Z 2.1 times too wide, six kinds of neutrino). Fed by the coat it is excluded as well (9ZD).
- **A push that hides twins:** not closed, and nothing free. It takes a whole family of sixteen, and then either a strip of strength 1 per cent wide or less (9DQ, *by head*), or large rotors with two rules put in by hand (9DS).
- **Depth, the row at a port:** stands as a trial, and it is the only thing here that keeps the weight small without a balance (9UC: the zero may be off by 0.8 beats). *For lightness alone it needs no partners.* They come only where the row is cut so that the weak force grips one half (9ZD). *Its price either way:* the places (28 in the trial), a pull right to 2 per cent (9ZE), and filled levels that shrink a voxel (9DU, not checked yet).
- **A label that is spread, with an angle on every voxel that keeps it:** the third way of 9HC, in print (arXiv 2601.04304), not worked by me.
- **A rule of place and no mark:** plus and minus voxels that a turn inside out trades (9XB, 9XC). It holds the weight at nought at any strength. But there the halves ran through smooth space, the weak force grips both alike, and for your end it fails, since the steps would have to change sign too (*by hand*).

## 3. Do two alike wires open something new?

**The lean against the wire, no.** It is one of the tables searched in 1. *By hand:* a film run backwards trades the wires and leaves a hand as it is. So nothing built on the wire alone is a hand. What the alike wires do give by a rule is that the *other* weight stays nought, the one from unlike wires.

**A mark read across neighbors, yes. That is the case I had not worked.**

- *With steps to neighbors only it is the balance in other words* (`light_on.py`). The simplest electron on a cubic net, steps 1 and cuts 1, has such a mark at its balance, exact to $10^{-16}$, with one electron. With $c_i=(1+\cos k_i)/2$ and $s_i=\tfrac12\sin k_i$:
  $$S(k)=c_1c_2c_3\,\gamma_5-(s_1c_2c_3\,\alpha_1+c_1s_2c_3\,\alpha_2+c_1c_2s_3\,\alpha_3)\,\beta\gamma_5 .$$
  Its values run from $-1$ to 1 and are no whole numbers. Off the balance there is none, and **light's own noise moves the balance by 0.034 of a step** (1/137, first order; the published figure with time in steps too is 0.030). So here it is no reason.
- *With steps that reach wider it holds, and any price will do* (`wide.py`, **your table**). Take your table $H$ at a price *below* the balance, $s=+1$ for an end and $-1$ for a missing opposite end, and keep only the phase part $V$ of $sH$, that is $V=sH\,(H^2)^{-1/2}$. Then
  $$h=s\,(1+V)\quad\text{keeps the mark}\quad q=G\,\frac{1-V}{2},$$
  with $G$ the trade of section 1. On Kelvin's foam there is one light electron, alike in all directions, **at every price tried between 4.34 and 6.47 steps** (4.40 to 6.45), none above, more below (2,500 waves, no second one: `count.py`). On two foams without order, 12 voxels each, the mark is kept to $10^{-15}$ as well, **with any still phases of light on the walls.** What is left at rest there, 0.014 and 0.0003 of a step, is the hand of so small a sample and no weight: the level goes through nought a little off rest (`hand_or_weight.py`).
- *Why it works, in circuit words.* $V$ is lossless: it sends back all that comes in and only turns its phase. $1+V$ is a wave plus its reflection, what one reads at a port. At rest a mirror leaves $V$ only $+1$ or $-1$. At $-1$ the two cancel to the last digit. **A dial that had to be right to $3\times10^{-17}$ has become a sign,** as long as the wave and its reflection count alike.
- *What it costs.* The steps have to follow light's field over several voxels. On the cubic net they fall about threefold with each voxel. The "1" has to be exactly as strong as the reflection. The one known maker of both is a deep row: this table is what is left at its two ends when all else in it is far from nought (*standard:* Kaplan 1992; Neuberger, hep-lat/9710089; with time running, Creutz, Horváth and Neuberger, hep-lat/0110009). A row of finite depth leaks a little, and that leak is the weight.
- *With light moving* the mark is no longer kept to the letter, by the known anomaly. That gives a light electron no weight by itself, in all orders of a weak field (*standard*).
- *It is not what the weak force grips.* The W needs a label that a contact can turn (9HB), and this one is no label at a voxel. A mark with *whole* values is closed even if it is spread: Fidkowski and Xu, arXiv 2306.10105.

## What I would ask next in your place

Not whether a mark exists, but **whether your line's end is a wave plus its own reflection.** The end of a line sits at a port. If its amplitude there is what goes in plus what comes back from something lossless, the "1" is not put in. What is behind the port then has to send waves back with $-1$ at rest and turn the phase all the way round over the other waves. *By hand:* no net of finite depth does that exactly, unless a light twin sits behind the port. (What it sends back goes over to a constant at high rates, without a jump on the way, so it can not carry a whole count.) So there has to be depth behind the port. A quick test: which part of your table plays the "1", and does it come out as strong as the reflection, or is it one more dial? That is a guess of mine and not a result.
