"""prints the two validations and the added half-step copy of V2"""
import json
v1 = json.loads(open('/tmp/calc/v1.json').read()); v2 = json.loads(open('/tmp/calc/v2.json').read()); v2h = json.loads(open('/tmp/calc/runs/b1_12.json').read())
print('V1: turns', v1['turns'], '; mean rate', v1['mean_rate'], '; target 1.456791; relative difference', abs(v1['mean_rate']/1.456791 - 1), '; largest total-energy error (relative)', v1['etot_dev_rel'])
for name, v in (('V2 (step 0.01)', v2), ('V2 at half step (added)', v2h)):
    print(name + ': turns', v['turns'], '; stopped', v['stopped'], '; largest total-energy error (relative)', v['etot_dev_rel'], '; orthogonality error of the rotation matrices', v.get('orth_err'), '; steps', v['steps'])
