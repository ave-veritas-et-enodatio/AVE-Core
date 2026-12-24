"""Tests whether the muon/electron running ratio 211.11 of one published table follows from a
one-loop pole-to-running relation evaluated with the coupling at the top scale over the whole
range: m(mu) = M [1 - (alpha(mu)/pi)(1 + (3/2) ln(mu/m(mu)))]. alpha(M_Z) = 1/127.9 and
M_Z = 91187.6 MeV are from memory. Run: PYTHONPATH=/tmp/pylib python3 check_running_note.py ;
writes check_running_note.json beside this file."""
import json, math, os
a, mz = 1/127.9, 91187.6
def run(M):
    m = M
    for _ in range(100):
        m = M*(1-a/math.pi*(1+1.5*math.log(mz/m)))
    return m
e, mu = run(0.510998918), run(105.6583692)
out = dict(m_e_MZ=e, m_mu_MZ=mu, ratio=mu/e, table=dict(m_e=0.486570161, m_mu=102.7181359, ratio=102.7181359/0.486570161))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_running_note.json'), 'w'), indent=1)
print(out)
