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


if __name__ == '__main__':
    import sys, pathlib
    here = pathlib.Path(__file__).parent / 'out'
    (here / 'electron-tank.svg').write_text(tank().svg(FILE_STYLE, 'width="1040" height="1224"'))
    if len(sys.argv) > 1:                                                # the thread's inline drawing, colors from the reader's theme
        pathlib.Path(sys.argv[1]).write_text(f'<style>{WIDGET_STYLE}</style>\n' + tank(True).svg('', 'class="tankdraw" role="img" aria-label="Two ideal circuits for an electron"'))
