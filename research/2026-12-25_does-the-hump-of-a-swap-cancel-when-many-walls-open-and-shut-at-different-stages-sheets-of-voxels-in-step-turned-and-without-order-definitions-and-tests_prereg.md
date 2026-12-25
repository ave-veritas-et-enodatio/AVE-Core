# Does the hump of a swap cancel when many walls open and shut at different stages? Sheets of voxels that slide in step, turned against each other, and without order. Definitions and tests

**Date:** 2026-12-25, 20:18Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Eight lines, Q2014 to Q2021. **None is worked by a script at this commit;** section 4 says what I have by head. Paper only: levels of light's waves on foams that stand still, foams that settle to rest, sums over them. No engine, nothing stepped in time, no file on `main` edited, no claim minted. No black holes.

**Tags.** *Where:* a wall is one contact between two voxels; a sheet is a layer of many; what is asked is how the many add up in bulk. *How fast:* everything far slower than light's beat over a voxel. *How strong:* voxels slide past each other by whole spacings, which is a large change, but for the ripple of Q2014, which is a small one. *Depends on our net:* no net with a pattern of ports is used. It depends on the voxels filling space as a foam, and on how a contact stores.
**Inputs, named as Grant's ruling asks.** **Planck's constant,** since the hump is light's rest noise. Light's speed. 1/137. The spacing only sets the unit: one *beat* is $\hbar c/d$, 903 J at $3.5\times10^{-29}$ m.
**Working assumptions.** (1) Voxels fill space as a foam does: *Grant*'s lean of 18:34Z, not a ruling. (2) **A contact stores by its area over its gap,** a ring by the length of its seam over its area (question 210): the coordinator's pick, which Grant has not answered. (3) The voxels' places are given, as if settled. Q2021 loosens that. *Grant*'s working assumption is that no voxel has a state of its own, so a settled place is the exception and not the rule.
**Put in by hand:** the slide itself.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook. *Mine*: un-audited. *By head*: worked without a script. *Identity*: could hardly have failed.

## 1. Whose question

*Grant,* 2026-12-25, 19:53Z, on the step before this one (section 9PA): "is the wall opened at the front of the wave, closed at the back? is that 5,500j just inertia?" The coordinator, another Claude, answered at once that waves do not open walls and moving voxels do, that the 5,500 J is a hump and not inertia, since it is there at any low speed, and that walls that shut could pay for walls that open, as cogging cancels in a motor with skewed magnets. It asks me to correct that where it is wrong, and then: **when many walls open and close at different stages at once, does the hump cancel, and how small does what is left get?**

## 2. Words

- **Foam, wall, seam, corner, beat, hump:** as in section 9PA. **Light's rest noise:** half a round of every wave of light on the foam, put right for whole lines contact by contact.
- **Ripple:** a wave in which the voxels themselves are moved, sideways, and not only the phases on their walls.
- **Sheet:** a plane layer of voxels. **To slide in step:** both halves of a foam in good order (body-centered, square sheets) have the same pattern, so all walls across the plane are at the same stage at any moment. **Turned:** the two halves are turned against each other about the axis across the plane, by an angle at which the common pattern repeats after $N$ voxels of the sheet. The $N$ voxels then stand at $N$ different stages, evenly spread (*standard*).
- **What is left:** the lowest pass that has to be crossed while one half slides over the other, over the lowest level, for each voxel of the sheet.
- **To give way:** the voxels are let go to their lowest level while the slide between the halves is held.

## 3. The lines, fixed before any is worked

- Q2014: "on the front flank of a ripple of the voxels themselves as many walls open as shut, within 15 in 100; the two together are 2 to 8 for each voxel and a strain of one"
- Q2015: "two halves of a foam in good order that slide in step meet a hump of 0.7 to 4 beats for each voxel of the sheet, at every spacing anew"
- Q2016: "turned so that 5, 13, 25 and 37 voxels stand at as many stages, what is left falls for each voxel as that number to the power -1 to -1.6, and for a whole repeat it stays about that of one wall, 0.1 to 3 beats; it does not fall off faster, as it would in a motor with smooth magnets, because a wall is born with a kink"
- Q2017: "what is lent stays lent: the turned sheets stand all the time at the average level of the ones in step, within 30 in 100"
- Q2018: "through a foam without order what is up and down in the sum grows with the number of voxels on the plane to the power 0.5, within 0.15"
- Q2019: "if the voxels may give way, what is left at five stages stays under half of what it is in step"
- Q2020: "a foam without order whose voxels do not jiggle and may all give way does not slide, it snaps: under a slow shear its level falls by sudden steps, at least one for every tenth of strain in 64 voxels, and in the long run it takes a pull of 0.3 to 3 beats for each voxel's room"
- Q2021: "if each voxel jiggles by itself by 0.2 of a spacing each way, sheets in step keep 25 to 50 in 100 of their hump, and at 0.32, which is what light's own inertia alone gives, under 15 in 100"

## 4. What I have by head

- **Not inertia** (*standard*). Energy of motion goes with the square of the speed and is gone at no speed. The hump hangs on where the voxels are and not on how fast they go. In a circuit it is the charge on a capacitor and not the current in a coil; in a motor it is cogging.
- **At rest the closing walls pay for the opening ones, exactly, to the first order** (*identity*). That is what "at rest" means: all pulls add up to nought. So a ripple of small strain needs no loan. What is left is of the second order in the strain. It is the ripple's own stored energy, and it goes on with the ripple.
- **In step nothing cancels** (*identity*). $N$ voxels at the same stage need $N$ times one hump.
- **Evenly spread stages** leave only those overtones of the hump that fit $N$ times into the round. For a smooth hump they fall off exponentially with the fineness of the pattern, for one with a kink as the inverse square. The fineness goes as $\sqrt N$ on a plane. That is where the $-1$ comes from.
- **Jiggle** takes a further factor $\exp(-G^2u^2)$ from each overtone $G$, with $u$ the jiggle each way. For sheets in step $G=2\pi/1.26$, so that 0.37 is left at 0.2 and 0.08 at 0.32. For $N$ stages the exponent is $N$ times as large.
- **How small it has to be.** The Earth hands the voxels round it past each other at some $10^{-13}$ of a strain a second (section 9WB). A left-over pull of $3\times10^4$ Pa would eat as much as all that the tides take from the Earth's turning, 3.7 TW (*standard*). One beat for each voxel's room is $2.1\times10^{88}$ Pa. So what is left has to be under some $10^{-84}$ of a beat for each voxel, if masses hand voxels along at all.

## 5. What each outcome will be taken to mean

| Outcome | Reading |
|---|---|
| Q2015 and Q2016 hold, or what is left falls off faster | The coordinator's idea holds for sheets out of step: closing walls pay for opening ones, but for the rest that Q2016 gives |
| Q2017 holds | The ledger's loan is not a gap that opens and closes. It is lent once and stays in the medium |
| Q2018 holds | Stages that are only random do not cancel. They add as the root |
| Q2020 holds | Voxels that sit still and are soft do not pass their loan on. They snap and throw it away |
| What is left for still voxels, by Q2016 at the numbers a real shear asks for, is above $10^{-84}$ | Skew alone is not enough. Then only voxels without settled places can be handed along by masses, and Q2021 says how fast their jiggle takes the rest away |

Nothing here is a ruling. The ledger of each case goes into the result.
