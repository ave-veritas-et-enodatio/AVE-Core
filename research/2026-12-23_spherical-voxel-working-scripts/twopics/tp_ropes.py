"""A rope of three strands closed into a ring, as a line of places. Used by the check of the links and by the picture."""
import numpy as np


def strand(kind, steps, which, points=1500, far=1.0, wide=0.30):
    """One strand of the rope, followed until it closes. After so many steps every strand has moved on by so many places. Twisted: round the rope's middle. Plaited: a lying figure of eight across it."""
    rounds = 1 if steps % 3 == 0 else 3
    way = np.linspace(0, 2 * np.pi * rounds, points * rounds, endpoint=False)
    phase = 2 * np.pi * which / 3 + steps * way / 3
    if kind == "twisted":
        side, high = wide * np.cos(phase), wide * np.sin(phase)
    else:
        side, high = wide * np.sin(phase), 0.55 * wide * np.sin(2 * phase)
    return np.array([(far + side) * np.cos(way), (far + side) * np.sin(way), high])
