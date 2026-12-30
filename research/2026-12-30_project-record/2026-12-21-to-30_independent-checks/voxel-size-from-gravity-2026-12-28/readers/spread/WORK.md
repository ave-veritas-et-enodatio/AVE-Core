# Spread of voxel sizes in one foam: blind reading
Started 2026-12-28 02:39 UTC. Blind: no repository, no project files, no chats read.
Units: length s (mean room = 1), energy hbar c/s ("beat").
Plan
- foam.py: periodic Voronoi and power cells, rooms, walls, seams, exact slopes; noise from the A/l, seam/triangle circuit.
- q1abc.py: chance points, hard-core points, points moved to the middle of the room.
- settle.py: downhill slide of film + vapor (+ noise), and the favorite size.
- 02:5x foam.py checked: rooms sum to box, slopes agree with finite steps, long waves on Kelvin run at speed 1 (0.99 at finite wave length). My noise on Kelvin (flat walls, 250 cells): 11.82 beats a voxel, not 11.65 (1.4% more). Kept 11.65 as the unit for f, as asked.
- (a) double integral: E[V^2] = 1.179032 (8 pi^2/3 * int t^2 sin / u^2), spread of rooms 0.42312 exactly. In a box of N cells: var = 1.179032*N/(N+1) - 1; this fits the 48-box run (0.1550 vs 0.1548).
- fixed a missing term in the slope on the power-cell weights (rooms' push on the wall shift); found because the slide would not go down.
- Units of the law: film = F * (area round a voxel)/5.306, F = f*11.65; vapor = -nT ln(room), nT = (2F - Z)/3 so the whole foam sits at balance at mean room 1 (without noise nT = 2F/3, and then F drops out). Favorite size = k/2 (room-1)^2, no vapor.
- With noise: a wall that shrinks to nothing costs noise ~ (its side)^-1/2, without limit. So a strict slide cannot drop a wall: the pattern of neighbors is nearly locked, and the end depends on the start.
- (b),(c) done, see q1_ab.log, q1_c.log. (d) film+vapor in runA.log; noise runs in runB.log (started 02:51).
- barrier.py: pushing the smallest wall of a settled 48-voxel foam shut raises the noise of the box from 573.4 to over 589 beats before it goes; the fastest pace grows like side^-1/2.
- a15.py: ordered foams with two kinds of voxel (A15, C15) are perfectly settled and still have a spread of widths of 0.005 to 0.08, depending on the law. Their energy is below Kelvin's here. So a settled, ordered foam need not have equal rooms.
- hsrun.py: hard points shuffled evenly (every allowed arrangement as likely) give rooms 0.159, widths 0.0525, a little wider than throwing one by one (0.144, 0.0476).
- runC2 stopped by me after 5 boxes: shaking the boxes that end on the edge of a pattern moves the spread by 0.01 or less in widths.

# Results (03:19 UTC). Spread = standard deviation over mean, widths = cube root of the room, widths in units of s
| foam | rooms | widths | nine in ten widths |
| chance (exact 0.42312 for rooms) | 0.4225+-0.0007 | 0.1450+-0.0002 | 0.744-1.211 |
| no two nearer than 0.8 s, thrown one by one | 0.1438+-0.0004 | 0.0476+-0.0001 | 0.922-1.079 |
| same, moved 10 / 60 / 200 times (N=1000) | see log / 0.0483 / 0.0433 | 0.0218 / 0.0161 / 0.0144 | - / 0.973-1.026 / 0.977-1.024 |
| film+vapor, chance start (N=1000) | 0.100 | 0.033 | 0.944-1.055 |
| film+vapor, hard start | 0.090 | 0.030 | 0.951-1.050 |
| film+vapor, moved60 start (N=48) | 0.072 | 0.024 | 0.960-1.038 |
| film+vapor, near-Kelvin start | 0 | 0 | |
| + noise f=1, straight from chance | 0.34 | 0.116 | 0.787-1.176 (pattern stuck) |
| + noise f=1, after film+vapor slide | 0.132 | 0.044 | 0.927-1.067 |
| + noise f=7, straight from chance | 0.31 | 0.102 | 0.830-1.155 |
| + noise f=7, after film+vapor slide | 0.114 | 0.038 | 0.940-1.061 |
| favorite size k=1,10,100 F, no noise | 0.069, 0.013, 0.0015 | 0.023, 0.0042, 0.0005 | |
Stopped by me: runB.py during the 128-voxel chance start with noise (too slow). The 128-voxel check after the film+vapor slide is in runE.log and agrees with 48.
Left out: curved walls, time and heat shake, tunneling between patterns, waves beyond the A/l and seam circuit.
