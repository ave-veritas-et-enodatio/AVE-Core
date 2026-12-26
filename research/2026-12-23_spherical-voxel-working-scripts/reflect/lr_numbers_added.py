"""Added after the lines were run: sizes that the result note quotes and no line had asked for."""
from lr_lib import *

if __name__ == "__main__":
    get = lambda n: json.load(open(os.path.join(OUT, n + ".json"))); num, foam, eased, cross = get("numbers"), get("foam"), get("foam_added"), get("cross"); beat = HBAR * CL / WIDE; unit = beat / foam["hbar c over a voxel's width, in the unit of the hum"]; res = {"unit of the hum, J, at 3.5e-29 m": unit}
    e = eased["pull eased on walls and seams by the same share"]; res["even push, mean per voxel, J: hum less, store of the counter-pull more, paid by what eases it"] = [e[k] * unit for k in ("hum per voxel less that of the even foam", "store of the even counter-pull per voxel", "paid by what eases the pull, per voxel")]
    res["surplus of a foam 20 per cent uneven, J a voxel"] = foam["Q2508"]["uneven"]["search downhill from 20 per cent"]["energy above the even state per voxel, start and end"][0] * unit
    s = cross["foam, 24 voxel layers"]["shift of the ohms (ln) for each unit of the delay's shift"]; res["foam under an even push: ohms' shift for each unit of delay, walls and seams for each unit, over the clocks' limit"] = [s, 1 - s, 1 + s, abs(s) / num["limit from clocks on d ln Z/d(sag), two errors"]]
    stiff = num["in newton at 3.5e-29 m"]; res["a tie of L to C inside each voxel that ends a body's reach over the ohms after 1 micrometer, J a voxel, and over the voxel's beat"] = [stiff * WIDE ** 3 / 1e-6 ** 2, stiff * WIDE ** 3 / 1e-6 ** 2 / beat]
    res["the same for 1 millimeter"] = stiff * WIDE ** 3 / 1e-3 ** 2
    res["ripples of the ohms that green light (500 nm) would iron out, share of all kinds, voxels 3.5e-29 m wide"] = 4 * WIDE / 500e-9
    res["one zigzag of the ohms by 10 per cent on a chain: hum pays, J a voxel"] = .5 * (4 / math.pi) * beat * np.interp(.1, *np.array(get("balance")["zigzag of the ohms: s, change of a long wave's energy, change of the hum (shares of their own)"]).T[[0, 2]])
    save("numbers_added", res)
