"""Added after: which roads lead an electron and a down quark from one hand to the other if both supplies are coats of plain ends on the neutral. Usage: ga_road.py
A left half takes a plain end from the left coat, and the two labels cancel. What is left for the while is a twisted thing with two ends on strands and no label. It gives a plain end to the right coat and is a right half.
Two ends on strands can be even or odd under a swap: a table S_ab or A_ab, each with its own weight."""
import itertools, json
import numpy as np


def road(kind, strand, coat=3):
    """Strength of the way there and back over all go-betweens of one kind, for an end on the strand and a plain end on the coat's strand."""
    out = 0.
    for a, b in itertools.combinations_with_replacement(range(4), 2):
        t = np.zeros((4, 4))
        if a == b:
            if kind == "odd": continue
            t[a, a] = 1
        else:
            t[a, b], t[b, a] = np.sqrt(.5), np.sqrt(.5) * (1 if kind == "even" else -1)
        out += t[strand, coat] ** 2
    return float(out)


if __name__ == "__main__":
    out = {"roads": {name: {k: road(k, s) for k in ("even", "odd")} for name, s in (("electron", 3), ("down quark", 0))}}
    ratio = json.load(open("../fourwire/numbers.json"))["Q734"]["quark over lepton"]
    e, d = out["roads"]["electron"], out["roads"]["down quark"]
    out["odd road over even road that the measured weights at 10^12 GeV ask for"] = {k: (r * e["even"] - d["even"]) / d["odd"] for k, r in ratio.items()}
    out["measured, quark over lepton"] = ratio
    json.dump(out, open("road.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
