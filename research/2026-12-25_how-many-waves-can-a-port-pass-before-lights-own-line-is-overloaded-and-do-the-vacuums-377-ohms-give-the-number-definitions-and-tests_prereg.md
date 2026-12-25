# How many waves can a port pass before light's own line is overloaded, and do the vacuum's 377 ohms give the number? Definitions and tests

**Date:** 2026-12-25, 10:51Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Seven lines, Q915 to Q921. **None is worked on the net at this commit;** section 6 says what is known by head and by one rough sum. Paper only: levels of fixed nets, sums over them, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the electron's wave with several places at each port, and light. *Where:* bulk, alike at every port. *How fast:* light far slower than a hop, so the load is a steady one. *How strong:* small signal, first order. *Depends on our net:* worked on four ports. That each wave adds a load, and that whole families load all three lines alike, holds on any net (*by head*).
**Inputs, named as Grant's ruling asks.** **Planck's constant, which ties a wave's level to its beat.** Also: that light, the weak force and the strong force have the strengths that are measured at 91 GeV, and that nothing unknown with a charge lies between there and the voxel's level; that known matter comes in three whole families, the neutrino's right half with them; and that the electron's and light's top speeds are equal, an input that *Grant* has allowed by name.
**Put in by hand:** the trial below, with its six.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

**The trial.** Since 10:27Z the electron's wall goes on with some six waves side by side at each port, on each side of the boundary (section 9DL, question 49). The project's coordinator picked that, and not *Grant*. *Grant* has not ruled on it and can reverse it. The six is a number put in, unless a reason for it is found. This note looks for one.

**The idea** (*mine*). Every charged wave that a port passes loads light's own line, also a wave too heavy ever to be made: an electric field shifts it a little and a magnetic field turns it a little. In circuit words it adds a capacitance across the line and lowers the line's inductance, and loads add. The more waves a port passes, the lower the line's impedance. That impedance is measured: 377 ohms. **So the 377 ohms have to say how many waves there can be at most.** And if the waves' load is all there is to the line, they say how many there are.

**It is not a new thought** that light's stiffness comes from the filled vacuum alone (*standard, from memory*: Zel'dovich, and Sakharov for gravity, 1967). On this branch it was found to be far too little, 21 to 46 of the 137, with one wave for each known particle (section 9FB). A port that passes many waves for each particle changes that sum.

## 2. Definitions

- **Light's line.** Each port has an angle, by which a charged wave is shifted on its way through, and the charge that passes. The line has a store and a stiffness. Its impedance $Z$ gives light's strength: $1/\alpha=2h/(e^2Z)$, 137.04 for 376.73 ohms.
- **The line at the voxel's level.** Known particles have loaded the line between there and here. Taken off by the *standard* rule, one loop, $1/\alpha$ is 111.0 at a spacing of $5.5\times10^{-31}$ m, or 465 ohms, and 115.0 at $5\times10^{-28}$ m. The spacing goes from one voxel's middle to the next.
- **The load of a wave** is what it adds to $1/\alpha$ if its charge is one; else times the charge squared. It has two sides: **electric** ($a_E$, what an electric field shifts, as a capacitance) and **magnetic** ($a_B$, what a magnetic field turns, as one over an inductance). Both are counted in the electron's own top speed. If a line consists of loads only, light runs at $\sqrt{a_B/a_E}$ of the electron's top speed.
- **The row** is the one of section 9DL's check (commit `dbfdf1d6`): $N$ waves a port on the voxel's side and $N$ on the gap's; from place to place a step of 0.4 hop that goes through the ports and 0.5 that is wound, so 0.9 for the one hand and 0.1 for the other; the store at the balance; a plain crossing of one hop.
- **Kinds.** Electron, neutrino, and up and down quark in three colors each are 8 kinds, 24 with three families. Each kind has a row of its own. The charges squared add to 8, so $N$ waves a port on each side load the line with $16N$ times the load of one.
- **The ceiling** is the number of waves at which the load alone is all that the line has. A contact without a supply cannot take load away. So its own part cannot be less than nought, on either side.

## 3. By head

- **The three lines are loaded alike.** For the strong force, the weak force and the rest of the charge, counted as is usual when they are compared, a whole family with a row on each side adds the same: $6N$ times the load of one for three families. The weak force takes hold only on the voxel's side, but of twice as many kinds in proportion. So one number of waves would make all three equally strong at the voxel's level. Measured strengths carried there leave 40.1, 44.2 and 40.8 at $5.5\times10^{-31}$ m.
- **A rough sum in plain space,** done before this note, gives an electric load of 0.22 for each wave of the row. Then the ceiling lies near 32 waves on each side.
- **The magnetic side** I cannot tell by head. On the voxels' surfaces of section 9FB it was two to two and a half times the electric one.

## 4. What would count as what

Fixed beforehand.

- **The trial is out** if the ceiling is under six on either side of the load. Six waves would then already make light's line stiffer than it is.
- **There is a reason for a number** if the waves' load alone lets light run as fast as the electron, to one per cent, with the trial's numbers or with one of them changed by no more than a factor of two. Then nothing else is needed for the line, 1/137 fixes the number of waves, and that number takes the place of the six.
- **There is a ceiling and no reason** if light would run at another speed at every setting tried. Then part of the line is something else, how much is free, and the six stays a number put in.

## 5. The lines, fixed before any is worked on the net

- Q915: "the tool: a single light wave on the four-port net, at the balance, loads the line by 0.147 more for every halving of light's wave number, on the electric and on the magnetic side alike, to 3 per cent"
- Q916: "loads add: from the third to the eighth wave on each side every further pair of waves adds the same, to 2 per cent, and the electric load of one wave is between 0.15 and 0.30 of 1/alpha"
- Q917: "the magnetic load of one wave is between 1.02 and 3 times its electric load, so light on a line made of such loads alone would run between 1.01 and 1.73 times as fast as the electron"
- Q918: "the ceiling, for three families at a spacing of 5.5e-31 m, lies between 8 and 45 waves on each side for each kind of particle, by the side of the load that is reached first; so six waves are allowed and take up between 13 and 75 per cent of light's line"
- Q919: "no one number of the row makes light on such a line as fast as the electron to one per cent: neither the part of the step that goes through the ports, nor the wound part, nor the crossing, each halved or doubled, nor the store moved by 0.3 hop either way"
- Q920: "the other two lines say the same: the ceilings from the strong force, the weak force and the rest of the charge agree with each other to 12 per cent at that spacing"
- Q921: "the load hardly hangs on how well the hands are told apart: with the wrong hand's share of a step raised from a ninth to two thirds, by lowering the part that goes through the ports to 0.1 hop or the wound part to 0.08, the electric load of a wave rises by no more than a factor of 1.6"

## 6. Known or expected by head before this note was fixed

- **Q915** tests my script, and **Q920** is arithmetic with the counting of section 3.
- **Q916, first half,** is expected: a wave in the middle of a row does not know how long the row is.
- **Q916's range** comes from the rough sum of 0.22, and **Q921's** from the same sum with other steps, 0.18 to 0.30.
- **Q917 and Q919** I do not know. The range is a guess from section 9FB. If the ratio is one, there is a reason for a number.
- **Q918** hangs on Q917.

**So the risk lies in Q917, Q918 and Q919.**

## 7. Not asked here

What the waves of a row are, and what hides the two in the middle; how light's strength would change with more than first order; the load of the vacuum's coat; and whether a contact has room for so many waves. With three families the trial's six are 288 waves at each port in all. That cost was not said when the trial began, and it is *Grant's* to weigh.
