Antiferromagnet step (Q1668 to Q1677), 2026-12-25.  Lengths in s, levels in beats hbar v / s.  Needs ../sponge, ../loop and their outputs.
  drive.py          200 patterns against one sign everywhere                         (8 s)
  coupling.py       what the neighbors' preference has to win, electric attraction, exchange of hops   (2 s; reads ../loop/out)
  wall_width.py     the same need for walls of several thicknesses, full levels      (K1 7: 5 s, K2 7: 5 s, G 9: 66 s)
  second_order.py   the same need by the second-order formula, any thickness and cut-off   (6 s; thin walls under three steps are not resolved)
  exchange.py       which offsets each move forbids; laws drawn at random; the leaning force   (50 s)
  hops.py           the hopping electron and how fine a coupling has to sit          (3 s)
  gap_lines.py      waves on lines: a tiny swing without fine setting                (1 s)
  zoom.py           one voxel, a patch, an electron; picture out/zoom.png            (3 s)
