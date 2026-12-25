#!/usr/bin/env python3
"""Build the moving picture: put the tables of mp_moving.py into mp_moving_page.src.html.

Run mp_moving.py first, it writes out/moving_tables.npz.
Usage: mp_moving_page.py [--out FILE] [--map URL]
--map is the address of a page with the map between the two sides. Without it the page names the result note.
"""
import argparse
import base64
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def packed(a):
    return base64.b64encode(a.tobytes()).decode()


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=os.path.join(HERE, "moving_picture.html"))
    ap.add_argument("--map")
    a = ap.parse_args()
    z = np.load(os.path.join(HERE, "out", "moving_tables.npz"))
    peak = float(np.abs(z["tab"]).max())
    where = "the map between voxel and wave coordinates"
    parts = {
        "@@F0@@": packed(np.rint(z["tab"] / peak * 32767).astype("<i2")),   # the running electron's field
        "@@F0S@@": repr(peak),
        "@@G0@@": packed(z["T"].astype("<f4")),                            # one whole charge on one voxel
        "@@MAP@@": f'<a href="{a.map}">{where}</a>' if a.map else f"{where} (the result note of 2026-12-25)",
    }
    with open(os.path.join(HERE, "mp_moving_page.src.html"), encoding="utf-8") as f:
        s = f.read()
    for k, v in parts.items():
        assert s.count(k) == 1, k
        s = s.replace(k, v)
    assert "@@" not in s
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(s)
    print(a.out, len(s.encode()) // 1024, "KB")


if __name__ == "__main__":
    main()
