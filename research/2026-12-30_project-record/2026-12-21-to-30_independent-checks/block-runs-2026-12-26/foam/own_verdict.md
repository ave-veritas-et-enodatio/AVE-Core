# Own verdict, written from the test notes alone (before scripts, outputs, result note)
Own code: own/foam.py (periodic Voronoi by scipy), t4.py, neat.py, s0.py, tmat.py, gfac.py, berry.py, slide.py, dirac3.py, crab.py.

THE RULE. Lossless on any closed cell: identity (sum a_j n_j = 0 makes the two sums A, B orthonormal). Even wave turns by exactly mu: identity (weight sqrt(a_j), shared by both sides of a wall). First-order speed is 2V/S EXACTLY and in every direction on any periodic foam (sum over walls a*g*n*n = volume times unit tensor, checked to 1e-12): identity, not even a law of large numbers. Mine 0.3576; dial from inertia 0.3960 / 0.3860 (small foams), note 0.3966 / 0.3858. OK.

SLOWNESS B (room units), w^2=mu^2+c^2k^2(1-B k^2 d^2): foam (4 throws of 125) 0.075 for mu->0, 0.087 at mu .0875, 0.090 at mu .125 (delta -90). Neat rows, mean over directions, mu->0: simple cubic .057, bcc(14 walls) .067, fcc .064, four-port diamond .036. Same tick (B/c^2): foam .59, neat .44-.51. Same contacts to a length: foam .065, neat .049-.057. So the slowness belongs to the RULE; the foam adds 10-35 per cent; the factor two against the four-port net is mainly its longer contacts for the same room.
DIAL delta: only +-90 keep electron and antiparticle alike (delta=-95: inertias differ by 1.7 % in c, B .010 vs .167). +90 gives B .024 at mu 1/8 (a quarter) but light's speed 17 % DOWN; both give the same B .075 for mu->0. No delta with B=0 that treats both alike, none at a real voxel.

Q2235 rest: should hold (standard; Dirac in the box 3.06->3.83, 3.11->3.94 mine). Could fail only by a coding error or a strongly uneven throw.
Q2236 direction: should hold with much room to spare: first order is isotropic by identity; one throw gives differences of about 0.01-0.05 %. The tolerance 0.5 % is >10 times looser. Law of large numbers; "every direction alike" is no surprise and says nothing about real voxels. Could not have failed for a random throw that is bigger than the packet.
Q2237 pushed: levels give B .090 -> level .9897 at 1.75 mc confirmed by hand (1-.5*.754*.090*.31=.9895). Holds as paper; it is a FAIL against Einstein's 1 per cent.
Q2238 finer: ratio (.087*.49)/(.090)=.47 : in .4-.6. Holds. "second power" as mu->0.
Q2239 power factor: follows from level. holds.
Q2240 ledger: gap = tests of the stepper; mostly identity of exact unitary + leapfrog; the 'three ticks' reading of energy is a definition to check.
Q2241 fog: my law: thrown-off share per way = s0 k^4 d^3/2pi, s0 (surface content per room, long waves) = .0085+-.001 -> direct from the one-tick matrix .0075-.012 at kd .31-.94. Expect 0.2 % (A), 0.07 % (B) thrown. <1 % holds easily. Scale: k^4 d^3.
Q2242 light: as set by hand.
Q2243 slide: the miss 25 % is NOT the foam and not the place in the cell: neat rows give 24.5 % (mu .125) and 18.4 % (.0875) too. It goes with the FIRST power of the voxel (miss = 2.4 mu for small mu). Cause: spin's coupling. At rest the turning moment (g/2) is .720 at mu .125, .786 at .0875, 1-3.04 mu: first power.
Light's speed by hand: c^2 = c0^2 + 2 mu D, first power in the voxel, and proportional to the particle's weight: a heavier particle has a higher top speed (muon at d=1e-34 m: 2e-20 above light set for the electron; proton-like 1.8e-19). Two (many) top speeds.
CRAB (2.3 PeV, 110 microgauss, cooling 0.45 yr, 4.3e15 m): pace asks d < 4.0e-32 m (2500 Planck lengths); not being thrown off over the cooling way asks d < 2.1e-34 m (13 Planck lengths): fog is 190 times harsher. But thrown-off electrons keep their energy and would still shine; the shining itself needs a straight way of only mc/eB = 1.5e5 m -> d<6e-31, weaker than pace. So 'thrown off first' depends on what is required (acceleration over a gyroradius 7e14 m: d<3.9e-34 m).
