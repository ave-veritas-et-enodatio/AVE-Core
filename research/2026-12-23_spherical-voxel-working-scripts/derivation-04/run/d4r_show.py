"""prints the read-outs of the run files given on the command line"""
import json, sys
for f in sys.argv[1:]:
    o = json.loads(open(f).read()); k = o['kind']
    head = f"{f.split('/')[-1]}: case {k}, {'full spring' if o['full'] else 'slide-only'}, start {o['param']}, block {o['L']}^3 ({o['spheres']} spheres, {o['undamped_spheres']} undamped), step {o['dt']}, wall {'on' if o['wall'] else 'off'}; ended t = {o['t_end']} after {o['steps']} steps; absorbed by wall {o['absorbed']:.5f}; largest total-energy error {o['etot_dev_rel']:.1e}; {o['wall_seconds']} s"
    print(head)
    if k == 'T':
        print(f"   turns {o['turns']}; stopped: {o['stopped']}; largest tip angle {o['tilt_max']:.4f} rad; mean rate {o['mean_rate'] if o['mean_rate'] is None else round(o['mean_rate'], 5)}")
        for r in o['records']: print(f"      turn {r['turn']:3d}: t {r['t']:9.3f}  E in sphere and its contacts {r['E_obj']:.5f}  E within 2.5 d {r['E_near']:.5f}  absorbed {r['absorbed']:.5f}  tip so far {r['tilt_max']:.4f}{('  tip now %.2e' % r['tilt_now']) if 'tilt_now' in r else ''}  rate over last turn {r['rate_last'] if r['rate_last'] is None else round(r['rate_last'], 5)}")
        rec = {r['turn']: r for r in o['records']}
        if 100 in rec and 300 in rec: print(f"   E(turn 300)/E(turn 100) = {rec[300]['E_obj']/rec[100]['E_obj']:.5f}; within 2.5 d: {rec[300]['E_near']/rec[100]['E_near']:.5f}")
    else:
        pm = o['period_means']; print(f"   start energy {o['E_start']:.6f}; periods {o['periods']}; mean energy held, by period: " + ", ".join(f"{p}: {v:.6f}" for p, v in pm.items()))
        if k == 'S' and '100' in pm: print(f"   held after 100 periods / start = {pm['100']/o['E_start']:.4f}")
        if k == 'R':
            if '200' in pm and '50' in pm: print(f"   mean over period 200 / mean over period 50 = {pm['200']/pm['50']:.5f}; mean over period 200 / start = {pm['200']/o['E_start']:.5f}")
            if 'drift_by_period' in o: print("   largest turn so far (ring sphere off its axis, outside sphere), by period: " + ", ".join(f"{p}: ({v[0]:.1e}, {v[1]:.1e})" for p, v in o['drift_by_period'].items()))
            if 'period_means_all' in o: print("   mean energy held / start, periods 1 to 30: " + " ".join(f"{x/o['E_start']:.3f}" for x in o['period_means_all'][:30]))
            print(f"   frequency squared {o['which']}; largest turn of a ring sphere off its outward axis {o['off_axis_max']:.2e} rad; largest turn of a sphere outside the ring {o['outside_turn_max']:.2e} rad")
