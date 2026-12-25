"""Pieces for the page's two sections on the nearest real part (section 9YF) and on what could hold a wall open (section 9YG): where the coil sits, how far light is
from stopping on six nets, and what pushes when voxels hold full shells of charge. Plain SVG and rows with classes; colors come from the page. The numbers of
the rows are read from version2/out/junctions.json. The same drawings stand in version2/junctions.png and exclusion.png with their own colors."""
import math
import sys
from pathlib import Path
from ci_draw import Sheet
sys.path.insert(0, str(Path(__file__).parent.parent / 'version2'))
from v2_draw import arrow                                                               # noqa: E402
from v2_junctions_draw import R, ROWS, trio                                             # noqa: E402

LO, HI = .1, 3000.                                                                      # ends of the scale of the rows


def trio_svg(plain):
    s = Sheet(248, 236)
    trio(s, 124, 134, plain)
    return s.svg('', 'role="img" aria-label="' + ('Three voxels at a seam. Across each wall a capacitor and a coil side by side' if plain else
                                                  'Three voxels at a seam. Across each wall a capacitor, and one coil on a ring round the seam') + '"')


def share(v):
    return 100 * math.log10(v / LO) / math.log10(HI / LO)


def far_rows():
    """six nets: where light stops (diamond), where the vacuum's measured 68 to 1 sits (dot), and how many times that is"""
    ticks = ''.join(f'<b style="left:{share(v):.2f}%">{t}</b>' for v, t in ((.1, '0.1'), (1, '1'), (10, '10'), (100, '100'), (1000, '1,000')))
    out = [f'<div class="far head"><span></span><span class="ln">{ticks}</span></div>']
    say = {'foam by its walls': 'Foam, across its walls', 'foam by its seams': 'Foam, along its seams'}
    for name, k in ROWS:
        name, r = say.get(k, name), R['nets'][k]
        a, b = share(r['melt']), share(r['ours'])
        out.append(f'<div class="far"><span>{name}</span><span class="ln"><i class="dead" style="width:{a:.2f}%"></i><i class="span" style="left:{a:.2f}%;width:{b-a:.2f}%"></i>'
                   f'<i class="stop" style="left:{a:.2f}%"></i><i class="us" style="left:{b:.2f}%"></i><b class="l" style="right:{100-a:.2f}%">{r["melt"]:.1f}</b>'
                   f'<b class="m" style="left:{(a+b)/2:.2f}%">{r["times"]:.0f} times</b><b class="r" style="left:{b:.2f}%">{r["ours"]:.0f}</b></span></div>')
    return ''.join(out)


def push_svg():
    """two voxels with full shells, their tails in the wall between them, and the two forces"""
    s = Sheet(400, 236)
    x, y, w, h, gap = 26, 8, 138, 164, 72
    xm = x + w + gap / 2
    for side in (-1, 1):
        x0 = xm + side * gap / 2 - (w if side < 0 else 0)
        s.add(f'<rect class="vox" x="{x0:g}" y="{y}" width="{w}" height="{h}" rx="6"/>')
        for n in range(3):
            yy = y + h - 32 - n * 46
            s.add(f'<path class="lev" d="M{x0+16:g} {yy} H{x0+w-16:g}"/>')
            for q in range(2):
                xx = x0 + w / 2 - 18 + 36 * q
                arrow(s, xx, yy + (13 if q == 0 else -13), xx, yy + (-13 if q == 0 else 13), 'tail', 'up', 9)
    base = y + h
    for side in (-1, 1):                                                                # tails into the wall, from each voxel's face
        e = xm + side * gap / 2
        pts = [(e - side * gap * f, base - 128 * math.exp(-3.1 * f)) for f in [i / 40 for i in range(41)]]
        d = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts)
        s.add(f'<path class="tailf" d="{d} L{pts[-1][0]:.1f} {base} L{e:.1f} {base} Z"/><path class="tail" d="{d}"/>')
    ya = y + h + 28
    for side in (-1, 1):
        c = xm + side * (gap / 2 + w / 2)
        arrow(s, c - side * 28, ya, c + side * 28, ya, 'rule', 'rulehead', 11)
        arrow(s, c + side * 28, ya + 20, c - side * 28, ya + 20, 'noise', 'noisehead', 11)
    return s.svg('', 'role="img" aria-label="Two voxels side by side, each with three full levels of two spins. The tails of their charges overlap in the wall between them. '
                     'Exclusion pushes the voxels apart, and light’s noise pulls them together"')


if __name__ == '__main__':
    print(len(trio_svg(True)), len(trio_svg(False)), len(push_svg()), len(far_rows()))
