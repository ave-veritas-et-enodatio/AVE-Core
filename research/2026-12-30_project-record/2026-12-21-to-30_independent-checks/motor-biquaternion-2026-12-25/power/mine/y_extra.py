import numpy as np, sys
sys.argv=['x']
exec(open('/home/user/audit13/run/power/mine/f_line.py').read().split('print(" M ')[0])
print("inertia on the line: curvature of the lowest level against F*d etc (c=1)")
for M in(.5,1.,2.):
    F=M/np.sinh(M);d=.02;h=.004
    E0=level(M,d,1e-9);E1=level(M,d,h);curv=2*(E1-E0)/h**2
    print(" M",M,"rest rate/d %.4f"%(E0/d),"inertia (1/curvature)/d %.4f"%(1/curv/d),"1/F %.4f"%(1/F))
# one axis: at speed v the swing S/2 is there for light too
for v in(0,.6,1.):
    th=np.linspace(0,2*np.pi,721);j=.5*(v+np.cos(2*th));print("one axis v/c",v,"mean",round(j[:-1].mean(),3),"swing",(j.max()-j.min())/2,"most negative flow",round(j.min(),3))
# LZ from rest with converged K and with smooth switch-on; finite run length
exec(open('/home/user/audit13/run/power/mine/g_lz.py').read().split('print("full')[0])
for E in(1.,2.):
    print("from rest E",E,[round(go(E,0,K)[0],5) for K in(30,60,120)],"exp",round(np.exp(-np.pi/E),5))
# coming in with 0.6c against the push and leaving with 0.6c
for E in(1.,2.):
    print("in at 0.6c, turned, out at 0.6c: E",E,round(go(E,-.75,.75)[0],5), " in at .99c:",round(go(E,-7.02,7.02)[0],5))
