import sys; sys.path.insert(0,'/home/user/audit43/run/hand/prog')
from lone import *
for t,xs in ((.75,(3.,3.2,4.,6.)),(1.,(4.,4.2,5.)),(1.25,(5.,5.2,6.)),(2.,(8.,8.2,9.)),(3.,(12.,12.2,13.))):
    print('step',t,flush=True); run(diamond,2,t,xs,("D","B-"))
