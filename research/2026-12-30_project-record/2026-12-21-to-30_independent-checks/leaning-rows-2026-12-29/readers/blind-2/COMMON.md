# Rules for every reader (read first)
You work out sums on your own, from first principles, for an independent check. You do NOT see the answers that are being checked. Say so if you happen to know them.

DON'T: open or list `/mnt/project-files`, any `/home/user/audit*` folder other than your own working folder and the sheet you were given, any memory tool, any project thread, page or Claude Doc. Don't message anybody. Don't edit anything outside your own working folder. No commits.
DON'T work out any of these, they're kept for a person: gravity's strength (G), light's strength (1/137), a particle's weight, dark energy, or the size of a part, from something else; how many cells of a foam a horizon has; an electron with its own field. Use G, c, hbar and the sizes given as inputs.
NOTHING STEPPED IN TIME. Closed formulas, levels (eigenvalues), linear solves at one frequency and dice on small matrices are fine. Keep each program under 1.5 GB and 10 minutes, one at a time, use `python3 -I`, `OMP_NUM_THREADS=1`. numpy and scipy are there. Save programs and what they print in your working folder.
Don't start other agents.

SAY for each answer: what you're sure of, what you guess, and what would change it. If a question is badly put or has a false premise, say so: that is as useful as an answer. Give formulas and numbers. Write your full answer to `answer.md` in your working folder (at most 900 words, plain English, no em-dashes), and give the same in short in your reply.

# Words
ROWS: parts laid out in a regular grid that keep their places, width s. STRAIGHT rows: the same cubic grid everywhere. SHELLS: parts laid in shells round one center, as fine as one likes along the shell.
LINK: ties two neighbors and hands waves on. A link LEANS by v if it hands long waves on at c(1+v) one way and c(1-v) the other. No part moves. Energy of the lean: v times the wave's momentum on that link.
MODEL WAVE (the simplest, one number phi at each part, no weight): energy = sum over parts of pi^2/2 + sum over links of [ d^2/2 + v d (pi_i + pi_j)/2 ], d = phi_j - phi_i, in units s = c = 1. On straight rows with an even lean v (carrying inward), the beat is w = 2 sqrt(sum_i sin^2(k_i/2)) - sum_i v_i sin(k_i) for the outward count k (and the mirror branch with minus the root).
HOLE of radius R = W parts: every link leans inward, v(r) = sqrt(R/r) outside and down to the place where it reaches 1.5, 1.5 from there to 0.3 R, then a straight line down to nothing at the center. So v is past one between R and 0.2 R. Far outside the lean fades to nothing.
Real hole: 68 suns, R = 2.0e5 m, R/c = 6.7e-4 s; parts 1e-31 m wide, so W = 2e36.
TURN PER PART: how far a wave's swing gets from one part to the next (k s). A whole turn from part to part is no turn.
KEPT EXACTLY, PART BY PART: there is a quantity whose amount at each part can be read from that part and a few near it, and at every part what comes in minus what goes out is what stays, with no remainder, for every state and every meeting of waves. KEPT IN ALL: only the sum over everything stays.
MEETING: two waves change each other.
