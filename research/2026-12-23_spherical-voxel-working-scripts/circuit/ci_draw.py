"""Schematics for the page and the thread: coils, capacitors, gyrators and one-way lines as plain SVG. No numbers are worked here; labels are typed from
out/*.json by the callers. A drawing is a list of strings with classes, so that the same drawing takes its colors from a page, a widget or a file."""
import re


def up(s):
    """raised figures: 10^{20} becomes a small raised 20 in any font"""
    return re.sub(r'\^\{([^}]*)\}', lambda m: f'<tspan dy="-0.38em" font-size="76%">{m[1]}</tspan><tspan dy="0.29em">&#8203;</tspan>', s)


class Sheet:
    def __init__(self, w, h):
        self.w, self.h, self.b = w, h, []

    def add(self, s):
        self.b.append(s)

    def wire(self, *p):
        self.add('<path class="wire" d="M' + ' L'.join(f'{x:g} {y:g}' for x, y in p) + '"/>')

    def dot(self, x, y):
        self.add(f'<circle class="dot" cx="{x:g}" cy="{y:g}" r="2.6"/>')

    def text(self, x, y, s, cls='ts', anchor='start'):
        self.add(f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}">{up(s)}</text>')

    def coil_h(self, x0, x1, y, cls='part', n=4):
        """coil between x0 and x1 along a wire at y"""
        s = (x1 - x0) / n
        self.add(f'<path class="{cls}" d="M{x0:g} {y:g}' + ''.join(f' a{s/2:g} {s/2*1.15:g} 0 0 1 {s:g} 0' for _ in range(n)) + '"/>')

    def coil_v(self, x, y0, y1, cls='part', n=4):
        s = (y1 - y0) / n
        self.add(f'<path class="{cls}" d="M{x:g} {y0:g}' + ''.join(f' a{s/2*1.15:g} {s/2:g} 0 0 1 0 {s:g}' for _ in range(n)) + '"/>')

    def cap_v(self, x, y, cls='part', half=13, gap=7):
        """capacitor in an upright branch, plates at y -+ gap/2"""
        for q in (-1, 1):
            self.add(f'<path class="{cls}" d="M{x-half:g} {y+q*gap/2:g} H{x+half:g}"/>')

    def cap_h(self, x, y, cls='part', half=13, gap=7):
        for q in (-1, 1):
            self.add(f'<path class="{cls}" d="M{x+q*gap/2:g} {y-half:g} V{y+half:g}"/>')

    def ground(self, x, y):
        self.add(f'<path class="wire" d="M{x-11:g} {y:g} H{x+11:g} M{x-7:g} {y+4.5:g} H{x+7:g} M{x-3:g} {y+9:g} H{x+3:g}"/>')

    def gyrator_v(self, x, y0, y1, cls='part', r=13, lead=16):
        """gyrator standing between a wire at y0 and one at y1, the textbook sign: each port is a half ring from its line to the shared ground,
        back to back, and the arrow gives the sense"""
        m = (y0 + y1) / 2
        t, b = m - r - 4, m + r + 4
        self.wire((x - r, y0), (x - r, t)); self.wire((x - r, b), (x - r, y1))
        self.wire((x + r, t), (x + r + lead, t), (x + r + lead, b), (x + r, b))
        self.dot(x + r + lead, m); self.wire((x + r + lead, m), (x + r + lead + 14, m), (x + r + lead + 14, m + 6)); self.ground(x + r + lead + 14, m + 6)
        self.add(f'<path class="{cls}" d="M{x-r:g} {t:g} a{r:g} {r:g} 0 0 0 {2*r:g} 0 M{x-r:g} {b:g} a{r:g} {r:g} 0 0 1 {2*r:g} 0"/>')

    def arrow(self, x, y, right=True, s=6, cls='head'):
        q = 1 if right else -1
        self.add(f'<path class="{cls}" d="M{x+q*s:g} {y:g} L{x-q*s*.8:g} {y-s*.85:g} L{x-q*s*.8:g} {y+s*.85:g} Z"/>')

    def arrow_v(self, x, y, down=True, s=4.6, cls='head'):
        q = 1 if down else -1
        self.add(f'<path class="{cls}" d="M{x:g} {y+q*s:g} L{x-s*.85:g} {y-q*s*.8:g} L{x+s*.85:g} {y-q*s*.8:g} Z"/>')

    def suppressor_v(self, x, y0, y1, cls='part', r=9):
        """two-way clamp across a line: two arrows onto one bent bar"""
        m = (y0 + y1) / 2
        self.wire((x, y0), (x, m - 1.7 * r)); self.wire((x, m + 1.7 * r), (x, y1))
        self.add(f'<path class="{cls}" d="M{x-r:g} {m-1.7*r:g} H{x+r:g} L{x:g} {m:g} Z M{x-r:g} {m+1.7*r:g} H{x+r:g} L{x:g} {m:g} Z M{x-r-4:g} {m+5:g} L{x-r:g} {m:g} H{x+r:g} L{x+r+4:g} {m-5:g}"/>')

    def hum_h(self, x, y, cls='part', r=13):
        """a source of hum in a wire"""
        self.add(f'<circle class="{cls}" cx="{x:g}" cy="{y:g}" r="{r}"/><path class="{cls}" d="M{x-7:g} {y:g} q3.5 -8 7 0 t7 0"/>')

    def battery_v(self, x, y0, y1, cls='part'):
        m = (y0 + y1) / 2
        self.wire((x, y0), (x, m - 8)); self.wire((x, m + 8), (x, y1))
        self.add(f'<path class="{cls}" d="M{x-13:g} {m-8:g} H{x+13:g} M{x-6:g} {m-2.7:g} H{x+6:g} M{x-13:g} {m+2.7:g} H{x+13:g} M{x-6:g} {m+8:g} H{x+6:g}"/>')

    def svg(self, style='', attrs=''):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" {attrs}>' + (f'<style>{style}</style>' if style else '') + '\n'
                + '\n'.join(self.b) + '\n</svg>')


FILE_STYLE = """
text{font-family:'Helvetica Neue',Arial,sans-serif;fill:#1c1f24}
.t{font-size:14px}.th{font-size:14.5px;font-weight:600}.ts{font-size:12.2px;fill:#525a66}.tp{font-size:12.2px;fill:#0b5fb0;font-weight:600}.tq{font-size:12.2px;fill:#a04a00;font-weight:600}
.wire{fill:none;stroke:#444b56;stroke-width:1.5;stroke-linejoin:round;stroke-linecap:round}
.part{fill:none;stroke:#1c1f24;stroke-width:2;stroke-linejoin:round;stroke-linecap:round}
.tie{fill:none;stroke:#c05a00;stroke-width:2.4;stroke-linejoin:round;stroke-linecap:round}
.hot{fill:none;stroke:#1267b8;stroke-width:2.4;stroke-linejoin:round;stroke-linecap:round}
.dot{fill:#444b56}.head{fill:#444b56}.hothead{fill:#1267b8}.tiehead{fill:#c05a00}
.rail{fill:none;stroke:#444b56;stroke-width:2.6}
.shade{fill:#fbe9d8;stroke:#c05a00;stroke-width:1;stroke-dasharray:4 3}
.bg{fill:#ffffff}
"""

WIDGET_STYLE = """
.tankdraw{display:block;width:100%;max-width:600px;height:auto}
.tankdraw .wire,.tankdraw .rail{fill:none;stroke:var(--text-secondary);stroke-width:1.5;stroke-linejoin:round;stroke-linecap:round}
.tankdraw .rail{stroke-width:2.6}
.tankdraw .part,.tankdraw .tie,.tankdraw .hot{fill:none;stroke:var(--text-primary);stroke-width:2;stroke-linejoin:round;stroke-linecap:round}
.tankdraw .tie{stroke:var(--text-warning);stroke-width:2.4}.tankdraw .hot{stroke:var(--text-accent);stroke-width:2.4}
.tankdraw .dot,.tankdraw .head{fill:var(--text-secondary)}.tankdraw .hothead{fill:var(--text-accent)}.tankdraw .tiehead{fill:var(--text-warning)}
.tankdraw .shade{fill:var(--surface-1);stroke:var(--text-warning);stroke-width:1;stroke-dasharray:4 3}
"""


def tank(widget=False):
    """the electron's tank: one line with coils to ground, and two one-way lines with gyrators between them"""
    s = Sheet(520, 612)
    if not widget:
        s.add('<rect class="bg" x="0" y="0" width="520" height="612"/>')
    # ---- one line
    s.text(16, 26, '1. One line, tied to ground by coils', 'th')
    y, g = 74, 196
    s.add(f'<rect class="shade" x="207" y="{y-14}" width="106" height="{g-y+28}" rx="8"/>')
    s.text(260, y - 21, 'the tank: 1.24 × 10^{20} Hz', 'ts', 'middle')
    nodes = (90, 260, 430)
    s.wire((12, y), (24, y)); s.coil_h(24, 56, y, n=2); s.wire((56, y), (120, y))
    s.coil_h(120, 200, y); s.wire((200, y), (320, y)); s.coil_h(320, 400, y); s.wire((400, y), (464, y)); s.coil_h(464, 496, y, n=2); s.wire((496, y), (508, y))
    s.text(160, y + 20, 'series coil', 'ts', 'middle')
    s.add(f'<path class="rail" d="M12 {g} H508"/>')
    for n in nodes:
        a, b = n - 27, n + 25
        s.dot(a, y); s.dot(b, y); s.dot(a, g); s.dot(b, g)
        m = (y + g) / 2
        s.wire((a, y), (a, m - 3.5)); s.cap_v(a, m); s.wire((a, m + 3.5), (a, g))
        s.wire((b, y), (b, m - 32)); s.coil_v(b, m - 32, m + 32, 'tie'); s.wire((b, m + 32), (b, g))
    s.ground(260, g + 12); s.wire((260, g), (260, g + 12))
    s.text(12, g + 22, 'shared ground: the vacuum’s bias', 'ts')
    m = (y + g) / 2
    s.text(351, m - 6, 'capacitor', 'ts', 'middle'); s.text(351, m + 10, '(the Y cap)', 'ts', 'middle')
    s.text(168, m - 6, 'coil to', 'ts', 'middle'); s.text(168, m + 10, 'ground', 'ts', 'middle')
    s.text(12, g + 50, 'For each 3.86 × 10^{−13} m of line, at 377 Ω, no resistance anywhere:', 'ts')
    s.text(12, g + 69, 'series coil 4.85 × 10^{−19} H, capacitor 3.42 × 10^{−24} F, coil to ground 4.85 × 10^{−19} H.', 'ts')
    s.text(12, g + 88, 'At rest the series coils carry nothing and every tank rings in step.', 'ts')
    # ---- two one-way lines
    o = 334
    s.add(f'<path class="wire" d="M12 {o-26} H508" stroke-opacity=".25"/>')
    s.text(16, o, '2. Two one-way lines, tied by gyrators', 'th')
    y1, y2 = o + 46, o + 176
    s.text(12, y1 - 14, 'half that runs right', 'ts'); s.text(508, y2 + 22, 'half that runs left', 'ts', 'end')
    s.add(f'<path class="hot" d="M12 {y1} H508"/>'); s.add(f'<path class="hot" d="M12 {y2} H508"/>')
    for x in (52, 175, 345, 480):
        s.arrow(x, y1, True, 7, 'hothead')
    for x in (40, 175, 345, 468):
        s.arrow(x, y2, False, 7, 'hothead')
    for x in (110, 260, 410):
        s.dot(x - 13, y1); s.dot(x - 13, y2)
        s.gyrator_v(x, y1, y2, 'tie')
        m = (y1 + y2) / 2
        s.add(f'<path class="tie" d="M{x-27} {m-15} V{m+8}"/>'); s.arrow_v(x - 27, m + 12, True, 5, 'tiehead')
    s.text(200, (y1 + y2) / 2 - 20, 'gyrator', 'ts', 'middle')
    s.text(12, y2 + 50, 'For each 3.86 × 10^{−13} m of line, at 377 Ω: one gyrator of 377 Ω, which is one neper.', 'ts')
    s.text(12, y2 + 69, 'The tie stores nothing and loses nothing. At rest the pair beats at 1.24 × 10^{20} Hz,', 'ts')
    s.text(12, y2 + 88, 'and each line holds half the energy on average.', 'ts')
    return s


def whole(narrow=False):
    """the circuit on a page: light's line above, the electron's two one-way lines below, both through the same voxels, and the bias they do or do not
    hang on. Three voxels wide, or one for a phone."""
    s = Sheet(372, 668) if narrow else Sheet(760, 640)
    y1, y2, y3, y4, y5 = 104, 218, 356, 478, 566                              # light's two wires, the electron's two lines, the bias
    if narrow:
        y3, y4, y5 = 378, 500, 588
    left, right = (10, 362) if narrow else (20, 740)
    hum, coils, caps, load, clamp = (40, (72,), (188,), 268, 334) if narrow else (54, (102, 286, 470), (226, 410, 594), 648, 712)
    ties = (150,) if narrow else (176, 360, 544)
    box = (62, 222) if narrow else (268, 452)
    s.add(f'<rect class="voxel{" plain" if narrow else ""}" x="{box[0]}" y="46" width="{box[1]-box[0]}" height="{y5-18}" rx="10"/>')
    # light
    s.text(left, 24 if narrow else 36, 'Light: low-pass', 'th lt')
    if narrow:
        s.text(142, 64, 'one voxel', 'ts', 'middle')
    else:
        s.text(360, 34, 'one voxel, the same four contacts for both', 'ts', 'middle')
    ends = [left, hum - 13, hum + 13] + [q for x in coils for q in (x, x + 70)] + [right]
    for x0, x1 in zip(ends[::2], ends[1::2]):
        s.wire((x0, y1), (x1, y1))
    s.hum_h(hum, y1, 'light')
    for x in coils:
        s.coil_h(x, x + 70, y1, 'light')
    s.wire((left, y2), (right, y2))
    m = (y1 + y2) / 2
    for x in caps:
        s.dot(x, y1); s.dot(x, y2)
        s.wire((x, y1), (x, m - 3.5)); s.cap_v(x, m, 'light'); s.wire((x, m + 3.5), (x, y2))
    s.text(coils[0] + 35, 84, 'ring coil', 'ts', 'middle')
    s.text(caps[0] - 20, m, 'contact', 'ts', 'end'); s.text(caps[0] - 20, m + 17, 'capacitor', 'ts', 'end')
    if narrow:
        s.text(left, y1 + 32, 'noise', 'ts'); s.text(left, y1 + 49, '½hf', 'ts')
    else:
        s.text(hum, y1 + 33, 'its own noise,', 'ts', 'middle'); s.text(hum, y1 + 50, '½hf a wave', 'ts', 'middle')
    # the loads: pairs of charges across the line; the clamp
    x = load
    s.dot(x, y1); s.dot(x, y2)
    s.wire((x, y1), (x, m - 34)); s.coil_v(x, m - 34, m + 8, 'elec', 3); s.wire((x, m + 8), (x, m + 20)); s.cap_v(x, m + 23.5, 'elec'); s.wire((x, m + 27), (x, y2))
    s.text(x, 67, 'charged', 'ts', 'middle'); s.text(x, 84, 'loads', 'ts', 'middle')
    x = clamp
    s.dot(x, y1); s.dot(x, y2); s.suppressor_v(x, y1, y2, 'light')
    s.text(x, 67, 'pair', 'ts', 'middle'); s.text(x, 84, 'clamp', 'ts', 'middle')
    s.text(left, y2 + 23, 'light’s own return:', 'ts'); s.text(left, y2 + 40, 'tied to nothing below', 'ts')
    s.add(f'<path class="link" d="M{load} {y2+8} V{y3-10}"/>'); s.arrow_v(load, y3 - 12, True, 5, 'linkhead')
    q = y2 + (74 if narrow else 58)
    s.text(load - 9, q, 'a charge grips light’s line', 'ts', 'end'); s.text(load - 9, q + 17, 'with 1 part in 137', 'ts', 'end')
    # the electron
    s.text(left, y3 - (32 if narrow else 44), 'Electron: band-pass', 'th el')
    s.text(left, y3 - (11 if narrow else 14), 'half that runs right', 'ts'); s.text(right, y4 + 24, 'half that runs left', 'ts', 'end')
    s.add(f'<path class="elec" d="M{left} {y3} H{right}"/><path class="elec" d="M{left} {y4} H{right}"/>')
    for x in (box[0], box[1], right - 30) + (() if narrow else (60,)):
        s.arrow(x, y3, True, 7, 'elechead'); s.arrow(x, y4, False, 7, 'elechead')
    mm, r = (y3 + y4) / 2, 13
    for x in ties:
        a = x - r
        s.dot(a, y3); s.dot(a, y4)
        t, b = mm - r - 4, mm + r + 4
        s.wire((a, y3), (a, t)); s.wire((a, b), (a, y4))
        s.wire((x + r, t), (x + r + 20, t), (x + r + 20, y4 - 7)); s.wire((x + r, b), (x + r + 20, b)); s.dot(x + r + 20, b)
        s.add(f'<path class="wire" d="M{x+r+20} {y4-7} a7 7 0 0 1 0 14 V{y5}"/>'); s.dot(x + r + 20, y5)
        s.add(f'<path class="tie" d="M{a} {t} a{r} {r} 0 0 0 {2*r} 0 M{a} {b} a{r} {r} 0 0 1 {2*r} 0 M{a-14} {mm-15} V{mm+8}"/>')
        s.arrow_v(a - 14, mm + 12, True, 5, 'tiehead')
    if narrow:
        s.text(ties[0] + 46, mm - 5, 'tie: a gyrator,', 'ts'); s.text(ties[0] + 46, mm + 12, '−321 dB a voxel', 'ts')
    else:
        s.text(ties[0] - 36, mm - 5, 'tie: a gyrator,', 'ts', 'end'); s.text(ties[0] - 36, mm + 12, '−321 dB a voxel', 'ts', 'end')
    # the bias
    s.add(f'<path class="rail" d="M{left} {y5} H{right}"/>')
    x = 30 if narrow else 40
    s.battery_v(x, y5, y5 + 46); s.ground(x, y5 + 46)
    s.text(x + 22, y5 + (22 if narrow else 28), 'the vacuum’s bias, 174 GeV', 'ts')
    x = 334 if narrow else 700
    s.wire((x, y5), (x, y5 + 6)); s.wire((x - 14, y5 + 6), (x + 14, y5 + 6)); s.coil_v(x - 14, y5 + 6, y5 + 40, 'part', 3); s.wire((x + 14, y5 + 6), (x + 14, y5 + 19.5)); s.cap_v(x + 14, y5 + 23, 'part', 10)
    s.wire((x + 14, y5 + 26.5), (x + 14, y5 + 40)); s.wire((x - 14, y5 + 40), (x + 14, y5 + 40)); s.wire((x, y5 + 40), (x, y5 + 46)); s.ground(x, y5 + 46)
    s.text(x - 32, y5 + (48 if narrow else 28), 'its ripple: 3.0 × 10^{25} Hz', 'ts', 'end')
    return s


def panels():
    """the electron's tank three times, small: one line with coils to ground, two one-way lines with gyrators, shop parts counted from a carrier"""
    out = []
    y, g = 50, 168
    m = (y + g) / 2
    # one line
    s = Sheet(360, 204)
    s.text(48, 24, 'series coil', 'ts', 'middle')
    for o in (0, 172):
        s.wire((4 + o, y), (14 + o, y)); s.coil_h(14 + o, 80 + o, y); s.wire((80 + o, y), (176 + o, y))
        a, b = 104 + o, 152 + o
        for q in (a, b):
            s.dot(q, y); s.dot(q, g)
        s.wire((a, y), (a, m - 3.5)); s.cap_v(a, m); s.wire((a, m + 3.5), (a, g))
        s.wire((b, y), (b, m - 32)); s.coil_v(b, m - 32, m + 32, 'tie'); s.wire((b, m + 32), (b, g))
    s.wire((348, y), (356, y))
    s.text(82, m + 5, 'Y cap', 'ts', 'end'); s.text(176, m - 4, 'coil to', 'ts'); s.text(176, m + 14, 'ground', 'ts')
    s.add(f'<path class="rail" d="M4 {g} H356"/>'); s.wire((180, g), (180, g + 12)); s.ground(180, g + 12)
    out.append(s)
    # two one-way lines
    s = Sheet(360, 204)
    s.text(4, 24, 'half that runs right', 'ts'); s.text(356, 196, 'half that runs left', 'ts', 'end')
    for q, sense in ((y, True), (g, False)):
        s.add(f'<path class="hot" d="M4 {q} H356"/>')
        for x in (30, 188, 336):
            s.arrow(x, q, sense, 7, 'hothead')
    for x in (108, 262):
        s.dot(x - 13, y); s.dot(x - 13, g); s.gyrator_v(x, y, g, 'tie')
        s.add(f'<path class="tie" d="M{x-28} {m-15} V{m+8}"/>'); s.arrow_v(x - 28, m + 12, True, 5, 'tiehead')
    s.text(72, m - 26, 'gyrator', 'ts', 'end')
    out.append(s)
    # shop parts on a carrier
    s = Sheet(360, 204)
    s.text(4, 24, 'best through at f − f₀', 'ts'); s.text(356, 24, 'least to ground at f + f₀', 'ts', 'end')
    for o in (0, 172):
        s.wire((4 + o, y), (10 + o, y)); s.coil_h(10 + o, 66 + o, y); s.wire((66 + o, y), (78.5 + o, y)); s.cap_h(82 + o, y); s.wire((85.5 + o, y), (176 + o, y))
        a, b = 114 + o, 156 + o
        for q in (a, b):
            s.dot(q, y); s.dot(q, g)
        s.wire((a, y), (a, m - 3.5)); s.cap_v(a, m); s.wire((a, m + 3.5), (a, g))
        s.wire((b, y), (b, m - 32)); s.coil_v(b, m - 32, m + 32); s.wire((b, m + 32), (b, g))
    s.wire((348, y), (356, y))
    s.add(f'<path class="rail" d="M4 {g} H356"/>'); s.wire((180, g), (180, g + 12)); s.ground(180, g + 12)
    out.append(s)
    return out


if __name__ == '__main__':
    import sys, pathlib
    here = pathlib.Path(__file__).parent / 'out'
    (here / 'electron-tank.svg').write_text(tank().svg(FILE_STYLE, 'width="1040" height="1224"'))
    if len(sys.argv) > 1:                                                # the thread's inline drawing, colors from the reader's theme
        pathlib.Path(sys.argv[1]).write_text(f'<style>{WIDGET_STYLE}</style>\n' + tank(True).svg('', 'class="tankdraw" role="img" aria-label="Two ideal circuits for an electron"'))
