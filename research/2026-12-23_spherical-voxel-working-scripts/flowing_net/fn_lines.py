"""Q646, Q651, and what the sky allows for Q647 to Q649: closed formulas, SI units.

Reads light.json and swaps.json for the cloudiness worked on the nets. Writes lines.json.
"""
import json

import numpy as np

import fn_common as fn

SPACE = 8 / (3 * np.sqrt(3))            # a voxel's space on the ordered net, contact length cubed


def main():
    k, L, hb, out = fn.SKY_K, fn.SKY_M, fn.HBAR, {}
    age = 13.8e9 * fn.YEAR
    # Q646: lines dropped at a rate p for each contact are a leak: power falls as exp(-p t)
    out["Q646"] = dict(age_s=age, drops_per_contact_per_s=1 / age)
    # Q651: a stuff whose stretch light feels, set trembling by Planck's rule
    solid = hb * k ** 5 * L / (9 * np.pi)                    # least density x speed of slow waves
    load = 9e6
    out["Q651"] = dict(density_times_speed=solid, slowest=load / solid, solid=solid ** 2 / load,
                       liquid=hb * age * k ** 6 * L / (3 * np.pi), planck_density=fn.C ** 5 / (hb * fn.G ** 2))
    # the sky: 1/l_s = k^4 v g / 6 pi has to stay below 1/L
    gv = 6 * np.pi / (k ** 4 * L)
    light = json.loads((fn.HERE / "light.json").read_text())
    like = light["like"]["table"][-1]
    side = (gv / like["g"]) ** (1 / 3)
    out["Q647"] = dict(g_times_space=gv, g=like["g"], cube=side, cube_over_planck=side / fn.PLANCK)
    # contacts true to their place: g = w (k v^(1/3))^4 at the box's own k
    w = []
    for a in light["true"]["table"]:
        kk = 2 * np.pi / a["corners"] ** (1 / 3)
        w.append(a["g"] / (kk * (a["corners"] / a["voxels"]) ** (1 / 3)) ** 4)
    v = (6 * np.pi / (w[-1] * k ** 8 * L)) ** (3 / 7)
    out["Q648"] = dict(w=w, cube=v ** (1 / 3), contact=(v / SPACE) ** (1 / 3))
    # swaps in an ordered net of like contacts
    per = json.loads((fn.HERE / "swaps.json").read_text())["table"][0]["per_swap"]
    out["Q649"] = [dict(contact=d, g_allowed=gv / (SPACE * d ** 3), one_in=per * SPACE * d ** 3 / gv,
                        one_in_by_the_line=[q * SPACE * d ** 3 / gv for q in (0.01, 3)])
                   for d in (8.6e-28, 3.5e-29, fn.PLANCK)]
    # how alike the contacts have to be, if g = 1.5 x (spread of their stores)^2 (by head)
    out["alike"] = [dict(cube=c, spread=float(np.sqrt(gv / c ** 3 / 1.5))) for c in (7.8e-29, 4.0e-29, fn.PLANCK)]
    # a stiffness against every change of shape would give gravity's waves a rest rate
    ev = 1.92e-23                                            # published ceiling, eV (arXiv 2603.19020)
    rest = ev * fn.EV / hb
    out["stiffness"] = dict(rest_rate=rest, pascal=rest ** 2 * fn.C ** 2 / (16 * np.pi * fn.G))
    # the second rule for the Earth
    out["earth_m"] = 16 * np.pi * 3.986004418e14 / fn.C ** 2
    fn.save("lines.json", out)
    for name, q in out.items():
        print(name, json.dumps(q, default=lambda z: float(z)))


if __name__ == "__main__":
    main()
