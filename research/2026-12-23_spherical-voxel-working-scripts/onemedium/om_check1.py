"""Only the plain medium of two waves, with no boundary in it: weight, inertia and g are known by hand. No test line rests on this."""
from om_slip import *
s = Slipped(10, .1); w = Worked(s, np.ones(s.N)); print({k: v for k, v in w.electron().items() if k != "levels"})
