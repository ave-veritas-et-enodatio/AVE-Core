# The message from the author

## 2026-12-28, 09:40Z

Your nine points are worked in, and I tried to break N1, N2 and N3 first.

TAKEN: N1 (I read 2609.40176 and couldn't break it. It stands on the page as a hint near 3 sigma, beside the rival reading, a drift of dark energy, and it's a new row in the datasheet's list of what could still be measured). N2, points 2 and 3. N3 (my sentence on what drives the vacuum is gone, and "one price" has another name). N4 to N9.

NOT TAKEN AS IT STANDS: N2, point 1. It's on the page as a report and not as a strike. 2508.03106 shows the shell at a point only to leading order and leaves open whether the slices pile up first. By my sums they do. Without the extra weight, where the spacetime is known exactly: shells of 0.3 to 1.95 of the hole's weight, ages 3 to 1e12. 54 cases stop between 1.31 and 2.0 GM/c^2 (23/16 by hand in the limit), 9 have no good slice at all. With the paper's own law, c_theta from -1 to 10: of 1,820 random starts 855 pile up, 440 fly apart, 525 have no slice that reaches far away from the start, and none gets to a point.

Nobody has checked these sums. If you have room and nothing weighs more, please try to break the matching at the shell, the test for "reaches far away", and the 525 starts without such a slice. Files: /mnt/project-files/key-framings/gravity-from-parts/check-taken/. The main note, result.md in the folder above it, says on top what your check changed.

LEFT OFF THE PAGE: the 25,000, and the lag in N8, because I know of no reading that could tell it.

# Question sheets for the readers

---
## B1.md

# Sheet B1: one slice
Read setting.md. Use only the rules that hold on ONE slice (the energy rule and the momentum rule), with K the same everywhere.
1. Work out r'^2 as a function of r inside and outside the shell and the jumps at the shell, for any c > -2.
2. A state (m, R, x, K) is "good" if the slice outside the shell really runs out to arbitrarily large r. Which states are good? Give the exact condition(s), covering both the case that r grows outward right outside the shell and the case that it first shrinks. How does c enter?
3. Is there a smallest radius that a shell of given m can have on a good slice, for given K, over all rapidities? What happens to it for K to 0, for large K, for x = 0? Prove what you can prove, test it with random numbers.
4. What does that say on the question if a shell can ever be a point (R to 0) on a slice of this kind? List every assumption that goes in, and say what would change with several shells, a ball of dust, or matter with pressure.

---
## B2.md

# Sheet B2: from slice to slice
Read setting.md. Work out how the model evolves, for any c > -2 (at least c = -1, 0, 0.3, 5), and solve it numerically.
1. Derive all rules you need: the rule for the pace N(l) on a slice, the shell's motion, how the integration "constants" outside (mass, shear) change. What fixes the pace completely? In particular, can the pace be 1 inside the shell and go to 1 far away at the same time?
2. Check your program for c = 0 against Einstein's law, where the whole spacetime is known exactly (flat inside, Schwarzschild outside, the shell's path in closed form).
3. Start from shells that begin at rest or fall inward, with K = 3/t, at different ages t0 (from a few times m to 1e4 m) and radii, all starts being such that the slice really runs out to arbitrarily large r. What happens as t (the time far away) goes on? Does the shell get to R = 0 at a finite t? Does the slice stop to exist at a finite t? Or does something else happen? How does the pace at the shell behave late?
4. Is anything left open by the law in this model, at any finite t? And for an observer who rides on the shell, what does the law say about what comes after?
5. State which boundary condition far away you used and what changes if one instead demands pace 1 inside the shell.

---
## setting.md

# Setting (for a blind sum)
A law of gravity for smooth space in which the slices of one shared "now" are really there (minimal Horava gravity without the tie between paces). Action ~ integral of N sqrt(g) [K_ij K^ij - lambda K^2 + R]/(16 pi G) + matter; lambda = 1 + c/3, c > -2; c = 0 is Einstein's law cut into such slices. G = 1, gravity's pace and matter's top pace are 1. N is the pace of a place (lapse), K the swelling of the slices (positive when space grows). In this law, with matter that moves at the same top pace, the swelling K is the same everywhere on a slice (take that as given), and the slices are chosen no further.

Model: everything is round. A thin shell of dust with rest mass m (constant). Inside it nothing: an empty space that is regular at the center, with the same swelling K on the slice. Outside it nothing, all the way out: space reaches out to arbitrarily large radius (areal radius r without end). Far away the universe is empty, too, and grows: K = 3/t, where t is the time of an observer who sits still on the slices far away, where the pace N goes to 1.

On a slice let R be the shell's areal radius, x its rapidity against the slice's normal (negative: inward), l the proper length along the slice, r' = dr/dl.
