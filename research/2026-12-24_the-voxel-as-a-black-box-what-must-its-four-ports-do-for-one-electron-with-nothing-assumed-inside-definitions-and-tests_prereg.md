# The voxel as a black box: what must its four ports do to give one electron, with nothing assumed inside? Definitions and tests

**Date:** 2026-12-24, 15:16Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Eight lines, numbered on from Q139. **None is worked by script at this commit; section 4 says what is known by head, which is a good deal.** Paper only: symmetry counts, levels of fixed nets, static sums, arithmetic, comparison with published measurements. No engine, nothing
stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the response of one voxel at its ports, and the waves of the net made of such voxels. *Where:* bulk, the same at every voxel. *How fast:* near one operating frequency, then away from it by the electron's rest rate. *How strong:* small signal about a bias, except line Q147, which asks when that is enough. *Depends on our net:* the
four ports do; most reasons do not, and that is said where it matters.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Put in, not derived:** that a port passes a wave of two parts (spin one-half), the exclusion sign, a sea that is half full.
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, spoken, machine-transcribed, 2026-12-24. Of the two inside states of the last step, and a depth built on them (15:08Z): "Yeah, where did that creep in from? Because we don't know what's inside of the voxel." On the voxel as a black box (15:09Z): "Yes, essentially, one of the ways I want to reframe this is that we should treat that as a Thevenin equivalent circuit, except we don't know what the
nonlinear portions are, right? It's easy to do a Thevenin equivalent circuit with passive components that have linear responses. But once you introduce something like a transistor inside the circuit, it makes it very hard to characterize. It's essentially what we're trying to do here, right?"

On crystals (15:10Z): "Is there anything from crystallography we could be using here? Around like how defects form in a lattice?" And (15:11Z): "Yes, but I don't want to let go of the crystallography insight either. It seems like that's incredibly useful. Context. And we also need to keep our framing here that if the vacuum is a medium, a physical material, then it's a special material that
everything else is derived from."

None is a ruling. **He is right about the two inside states: they came from a known recipe, not from him and not from the medium.** Two uses of crystallography follow. *Symmetry* says what four like ports may do whatever is inside, and is used here. *Defects* are taken as the next step, in a note of their own.

**What may be borrowed.** Symmetry, counting, elasticity and circuit rules. Not anything that rests on atoms or electrons being there already.

## 2. The box

A voxel has four ports, at fixed places, alike. Its boundary is drawn through the middle of each contact, so half of every contact is in the box. At each port there is a pair of small signals, in the way of a voltage and a current: $V$, which is the same seen from both sides of the contact, and $I$, which changes sign from one side to the other. Each has two parts, for spin.

$$I=Y(E)\,V .$$

$Y$ is the whole of what can be known from outside at small signal: eight by eight numbers at each frequency. **This is his Thévenin equivalent, in Norton's form, taken about the bias and allowed to change with frequency.** It has no source of its own, since empty space gives out nothing. Skin and core cannot be told apart in it: whatever passes from port to port is in $Y$.

Asked of the box: it loses nothing; it runs the same backward in time; it looks the same after any turn or mirror that carries its four ports into each other. Without loss, every resonance rises the same way through its frequency (Foster's theorem, from memory, not looked up).

Two neighbors share $V$ at a contact and their currents add to nothing. The far neighbor's box is the same one seen through the contact's middle. So the waves of the net are the solutions of

$$\left[\,Y(E)+U_k^\dagger\,Y(E)\,U_k\right]V=0,\qquad U_k=\text{the turn of phase along each of the four contacts.}$$

## 3. Words used

- **Common mode:** all four ports alike. **Differential modes:** the other three. With spin they part into a pair, the **half mode**, where the spin and the port's direction are locked together to spin one-half in all, and a set of four, the **three-halves modes**.
- **Open** at a frequency: no current flows at any voltage, $y=0$. **Shorted:** no voltage at any current, $y=\infty$. An open sends a wave back upright, a short sends it back upside down.
- **Slopes at the operating point:** $\alpha=dy_{\rm common}/dE$ and $\beta=-d(1/y_{\rm half})/dE$, what the two modes store. **Third number:** $b$, the three-halves response there, written in the unit $\sqrt{\alpha/\beta}$.
- **Leftover** $m$: half the distance from the frequency where the common mode is open to the one where the half mode is shorted.

## 4. Known by head before this note was fixed

- **Symmetry leaves three numbers at each frequency:** $y_{\rm common}$, $y_{\rm half}$, $y_{\rm three}$. A voxel with a hand has one more, which mixes the first two.
- **One electron, alike in every direction, has to sit where all voxels swing in step.** Any other place on this net comes in sets of three or more by symmetry, and would give as many electrons.
- **There it needs a pair of levels of opposite kind,** one even about the contact and one odd: an open of one mode and a short of another. Common with half has the electron's form. A pairing with a three-halves mode has six parts and not four.
- **Then the count is one, whatever the rest is.** With the common mode open and the half mode shorted at one frequency, and $b$ neither nought nor endless, the only solutions at that frequency have all four turns of phase equal. That is one place, with four parts.
- **The speed** is $d/(6\sqrt{\alpha\beta})$, with $d$ the contact's length. It is the law of an ordinary line, $1/\sqrt{LC}$ a step, with $\alpha$ for $C$ and $\beta$ for $L$.
- **This morning's medium at a swap of 1** is $y_{\rm common}=-(E-M+4)/(E-M-4)$, $y_{\rm half}=-(E+M+4)/(E+M-4)$, $y_{\rm three}=-1$. So $\alpha=\beta=1/8$ and the speed is 4/3, as found there.
- **The magnet:** $g/2-1$ is $b\,md/v$ for the electron and $(1/b)\,md/v$ for the positron, to first order. The two multiply to $(md/v)^2$ whatever is inside.
- **A symmetry that would hold the balance:** the only port-by-port turn that carries an open common mode into a shorted half mode, and is consistent at a contact, asks that $y_{\rm common}\,y_{\rm half}=-Y_0^2$ and $y_{\rm three}^2=-Y_0^2$. No box without loss can do the second.
- **Open:** whether my algebra for speed and magnet is right; how different two insides look; how unequally the sea loads the two modes; whether any lossless box escapes.

## 5. The lines, fixed before any is worked by script

- Q140: "symmetry: four like ports passing a two-part wave, on a voxel alike under every turn and mirror of its ports, leave exactly three real numbers at each frequency, four if the voxel has a hand; and if a port passes a single number instead, the levels where all voxels swing in step come in ones and threes, never in the pairs that a spin one-half needs"
- Q141: "what is required: of all pairings of an open or a short of one of the three modes with one of another at one frequency, exactly two give four parts with one speed in every direction, common open with half shorted and common shorted with half open"
- Q142: "count: for 200 boxes drawn at random, with one to four stores in each mode and the common open and the half shorted at one frequency, there are exactly four solutions at that frequency, all where the voxels swing in step, and none anywhere else in 1000 other places each"
- Q143: "the two inside states: the last step's medium at a swap of 1 is such a box, its levels coming out of the three port curves alone to 1e-9; and a box made of four plain lengths of line meeting at a joint that stores nothing gives the same electron, with speed d/(6 sqrt(alpha beta)) for both to one part in a thousand as the leftover goes to nought"
- Q144: "what the inside can show: three different insides with the same leftover, alpha, beta and b give levels, at a momentum equal to the rest energy over the speed, that differ by a share of the rest energy which falls at least threefold each time the leftover is halved, so the inside shows only at second order in grain over electron length"
- Q145: "the least mark: g/2-1 for the electron times the same for the positron is (m d/v)^2 to 5 per cent for each of five values of b from 0.2 to 5 at a small leftover, so no lossless inside hides in both, and at a grain of 5e-28 m the mark is under the best measurement by a factor of more than 10"
- Q146: "holding the balance: of all port-by-port linear exchanges of voltage and current that are the same in every direction and consistent at a contact, only one family turns an open common mode into a shorted half mode, and no box without loss obeys it at any frequency, so nothing in the small-signal response can hold the balance"
- Q147: "the nonlinear part: for the electron itself it is invisible, moving positronium's lowest level by less than 1e-20 of what measurement allows at any strength up to a hop a unit; but the sea loads the common and the half mode unequally, by more than a tenth of a unit a voxel, in every box tried with b from 0.1 to 10 in size, so a law that answers to load moves the balance unless it is set against that"

**What each outcome would show.** Q141 and Q142 holding: the requirement on the ports is short, and it gives one electron whatever is inside. Q143 holding: the two inside states were one circuit among many. Q144 or Q145 failing on the large side: the electron would tell us something of the inside, which would be welcome. Q146 failing: a way to hold the balance by symmetry. Q147's
second half failing for some box: a nonlinear law alike for all stores could keep its own balance, and that box would be the next thing to study.

**What it cannot show.** Why a port passes a wave of two parts, why the sea is half full, what sets the bias, or what the electron weighs. How light is carried is taken from earlier steps.

## 6. Sources

From the branch and from the older work:

- `research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`:19: "It was built to do this"
- `research/2026-12-24_an-odd-port-forming-in-one-place-does-not-form-an-electron-it-makes-no-charge-and-holds-none-and-a-wide-one-holds-a-charge-only-in-a-medium-so-soft-that-atoms-would-show-it_result.md`:79: "Still open, and now the main debt: what holds the balance."
- `manuscript/ave-kb/common/translation-tables/translation-circuit.md`:194: "Network theorems (Thévenin / Norton, 2-port)"

