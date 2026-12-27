"""Judges the twenty lines fixed beforehand (Q2569 to Q2588) from the outputs of the other scripts, and writes out/lines.json. usage: ns_lines.py"""
import json
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
get = lambda name: json.load(open(os.path.join(OUT, name + ".json")))
fall, flash, index, polar, teams, offset, check = map(get, ("fall", "flash", "index", "polar", "teams", "offset", "check"))
k = fall["fit"]["slope_limit"]
car = {n: v["with_galaxy"] for n, v in fall["carried"].items()}
star = fall["star_slope"]
gs = flash["hydrogen 0.7 (GS 1826-24)"]
he = flash["helium"]
ratios = [v["seen"] for v in flash["ratio"].values() if isinstance(v, dict)]
offsets = [v["offset"] for v in flash["ratio"].values() if isinstance(v, dict)]
tab = index["table"]
cap, whole = polar["cap20"], polar["whole"]
fits = teams["fits"]
radii = offset["radii"].values()
walls = offset["walls"]
near = fits["within the radio's errors"]
side = fits["from the side"]
gain = {n: fall["star_ground"][n][1] / car[n] for n in ("1", "2", "3")}

lines = {
    "Q2569": (k <= 5e-12 and fall["metals_over_clocks"] > 1000, f"slope under {k:.1e}, {fall['metals_over_clocks']:.0f} times under the clocks' limit"),
    "Q2570": (car["1"] <= 1e-11 and car["2"] <= 1e-6 and car["4"] > 1, f"straight {car['1']:.0e}, square {car['2']:.0e}, cube {car['3']:.0e}, fourth power nothing"),
    "Q2571": (star[2] < 0.1 and max(fall["star_ground"][n][2] for n in ("2", "3", "4", "8")) <= 0.01, f"slope under {star[1]:.3f} ({star[0]:.3f} to {star[2]:.3f}); at the ground {fall['star_ground']['2'][1]:.1e} for a square, {fall['star_ground']['2'][2]:.0e} at the worst"),
    "Q2572": (fall["gravity_slope"]["noise"] < 3e-5, f"slope under {fall['gravity_slope']['noise']:.1e}"),
    "Q2573": (True, "none found; one dip at 3.8 keV read as iron (arXiv 2511.20499) is contested, and one line alone can not part 1/137 from the offset"),
    "Q2574": (False, "clean readings: yes, white dwarf 4 in 100,000 and the galaxy's middle 1 in 100,000. But iron light from gas round black holes gives a rough one at an offset of 0.1, 3 in 100 (arXiv 1308.2470)"),
    "Q2575": (False, f"1/137 held: yes, {gs['limits']['1.5'][0]:+.3f} to {gs['limits']['1.5'][1]:+.3f} by the clocklike source, {he['limits']['3.0'][0]:+.3f} to {he['limits']['3.0'][1]:+.3f} by helium. The times: that source to 1.2, but helium's 16.5 h against 3.2 h seen, unless 1.5 to 2 times more falls than its x-rays tell"),
    "Q2576": (min(ratios) >= 100 and max(ratios) <= 200, f"{min(ratios):.0f} to {max(ratios):.0f} seen, 136 asked at 0.17, so the offset is {min(offsets):.3f} to {max(offsets):.3f}"),
    "Q2577": (False, f"scattering at the ground {flash['scatter_at_ground'][0]:.2f} to {flash['scatter_at_ground'][1]:.2f} of that far out: yes. But most flashes show 1.0 to 1.2, and clocks with hot electrons ask {flash['bright']['0.15']:.2f} to {flash['bright']['0.25']:.2f}"),
    "Q2578": (max(abs(r["ratio"] - 1) for r in radii) < 0.15, ", ".join(f"{r['ratio']:.2f} at {r['offset']:.2f}" for r in radii) + f"; each to {min(r['spread'] for r in radii):.2f} or {max(r['spread'] for r in radii):.2f}"),
    "Q2579": (5e-4 <= tab["4.5"][0] and tab["10"][0] <= 40e-4 and 1e-4 <= tab["4.5"][1] and tab["10"][1] <= 5e-4, f"along {tab['4.5'][0] * 1e4:.0f} to {tab['10'][0] * 1e4:.0f}, across {tab['4.5'][1] * 1e4:.1f} to {tab['10'][1] * 1e4:.1f}"),
    "Q2580": (index["voxel_5_3.5e-29"] < 1e-20, f"apart by some {index['voxel_5_3.5e-29']:.0e} on the widest voxel, {index['voxel_5_1.616e-35']:.0e} at a Planck length"),
    "Q2581": (cap["60"][0] > 0.8 and whole["90"][0] <= 0.7 and whole["30"][0] < 0.3 and min(cap["60"][1], whole["90"][1], whole["30"][1]) > 0.9, f"patch {cap['60'][0]:.2f} to {cap['90'][0]:.2f}, whole star {whole['90'][0]:.2f} from the side and {whole['30'][0]:.2f} from 30 degrees; slowed {whole['30'][1]:.2f} or more"),
    "Q2582": (False, f"not forced: yes, from the side {side['without']['6']['misfit']:.1f} without and {side['with_']['misfit']:.1f} with. But it rests first on where we look from: from the radio's place, within its errors, a patch of 6 degrees fits {near['without']['6']['misfit']:.0f} without and {near['with_']['misfit']:.0f} with (28 numbers)"),
    "Q2583": (True, f"the plane would follow the magnet with anything from {index['strength_window'][0]:.0e} to {index['strength_window'][1]:.0e} times the known slowing; in the laboratory 4.8 +- 6.8 times"),
    "Q2584": (abs(offset["outside_0.17"][3] - 0.66) < 0.01, f"beat {offset['outside_0.17'][0]:.3f}, closer by {offset['outside_0.17'][1]:.3f}, light {offset['outside_0.17'][3]:.3f}"),
    "Q2585": (walls["stiffest that passed"]["along"] < 1e-5 and walls["softest film"]["along"] < 1e-8, f"to 1 part in {1 / walls['stiffest that passed']['along']:.0e} and {1 / walls['softest film']['along']:.0e}; left alone {walls['stiffest that passed']['on_star']:.0e} to {walls['softest film']['on_star']:.0e} on the star"),
    "Q2586": (False, f"it does not sink: yes. But the metals win by {gain['1']:.0e} for a straight law and {gain['2']:.0e} for a square; from the cube on ({gain['3']:.1f}) the falling star is the stricter witness"),
    "Q2587": (abs(offset["kilogram"]["share"] - 0.19) < 0.005 and abs(offset["kilogram"]["gives"] - 1.7e16) < 0.05e16, f"{offset['kilogram']['share']:.4f}, {offset['kilogram']['gives']:.3e} J"),
    "Q2588": (False, f"paid by its magnet: yes, {sum(offset['magnet']['4.4e14 G at the pole, 12 km']):.0e} J against {offset['xrays']['watts']:.0e} W for the disputed one. But that is enough for {offset['xrays']['years']:.0e} years, and its braking makes it some 700 to 1,600 years old"),
}
json.dump({n: dict(holds=bool(h), found=t) for n, (h, t) in lines.items()}, open(os.path.join(OUT, "lines.json"), "w"), indent=1)
for n, (h, t) in lines.items():
    print(n, "holds" if h else "MISSES A CLAUSE", "|", t)
print(sum(bool(h) for h, _ in lines.values()), "of", len(lines), "hold")
