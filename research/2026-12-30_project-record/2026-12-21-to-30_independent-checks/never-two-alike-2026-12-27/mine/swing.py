import os,sys; os.environ['CO_OUT']='/home/user/audit38/tree2/research/2026-12-23_spherical-voxel-working-scripts/corners/out'
sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.environ['CO_OUT']))
import numpy as np; from co_pair import endless
import co_pair; co_pair.PIECES=dict(kelvin=co_pair.pieces(4), ports=co_pair.pieces_of_ports(4))
for O in (12.,24.):
    for way,m in (('++',-1),('++',1),('--',1)):
        for most in (1,8):
            r=endless('ports',most,way,m,(3.,0.,O),4); print('O',O,way,m,'at most',most,'open:',np.round(r,5) if r is not None else None)
print('kelvin')
for O in (12.,24.):
    for way,m in (('++',-1),('++',1),('--',1)):
        r=endless('kelvin',1,way,m,(3.,0.,O),4); print('O',O,way,m,'at most 1 open:',np.round(r,5) if r is not None else None)
for net in ('ports','kelvin'):
    for way,m in (('++',-1),('++',1),('--',1)):
        print(net,'barred',way,m,np.round(endless(net,1,way,m,(3.,0.,np.inf),4),5))
