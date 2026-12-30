import json
o=json.load(open('/home/user/audit63/src3/out/sweep.json'))
for k in o['kinds']:
    if k['group']=='real':
        print(k['name'],'|',k['energy'])
        for n in k['numbers']: print('   ',n['name'],n['verdict'],n['from_'],'%.6g'%n['value'],n['unit'],'off',n['off'],'hit',n['hit'])
v=[k for k in o['kinds'] if k['group']!='real']
import collections
print('proton follows on',[k['id'] for k in v if k['boxes']['f_proton']['f']=='f'])
print('W/Z follow on',[k['id'] for k in v if k['boxes']['f_w']['f']=='f'])
print('any of 26 follows',[ (k['id'],i) for k in v for i in [n['id'] for n in o['numbers']] if k['boxes'][i]['f'] in 'fk'])
print({k['id']:k['energy'] for k in v if k['group']=='kept'})
