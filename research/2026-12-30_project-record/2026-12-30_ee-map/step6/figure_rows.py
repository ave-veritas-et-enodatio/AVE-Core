"""Rows for the picture on step 6's page. Unit on the axis: today's uncertainty, nought = today's middle. 2026-12-30."""
import json
from math import hypot, erf, sqrt
Phi = lambda z: .5*(1+erf(z/sqrt(2)))
def row(id, name, who, bet, dbet, now, dnow, plan):
    s = hypot(plan, dbet)/dnow; t = hypot(dnow, plan)/dnow; z = (bet-now)/dnow
    return dict(id=id, name=name, who=who, bet=round(z, 3), half=round(2*s, 3), spread=round(t, 4), share=round(100*(Phi((z+2*s)/t)-Phi((z-2*s)/t))), sunk=round(100*(1-Phi((z+3*s)/t)+Phi((z-3*s)/t))))
K = 4.0317e-24
rows = [row('alpha', 'Clarke’s alpha mode', 'JUNO, six years of data', .3180, .0004, .3036, .0064, .0016),
        row('split', 'A magnet splits light', 'a first reading, good to a third', K*6.25, 0, 12e-23, 17e-23, K*6.25/3),
        row('ring', 'The ring, for the tau’s weight', 'a planned collider in China', 1776.9690, .00004, 1776.93, .09, .012),
        row('root', 'The root of 2', 'JUNO, six years of data', .171573, 0, .17160, .00127, .00031)]
print(json.dumps(rows, ensure_ascii=False, indent=1))
