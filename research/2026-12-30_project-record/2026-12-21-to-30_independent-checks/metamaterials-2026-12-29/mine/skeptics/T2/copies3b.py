# three copies on centred cubes with the list's own d-rule: no term of second order in q at any copy
import sys;sys.path.insert(0,"/home/user/audit61/sk/T2")
import numpy as np
from copies import *
def three_b(k,eta=.06,g=2.,x_=2.):
    d,_=two(k);h=[q/2 for q in k];x,y,z=k
    F=g*(c(x)*c(y)+c(y)*c(z)+c(z)*c(x))/3+x_*(2*c(h[0])*c(h[1])*c(h[2])-(c(x)+c(y)+c(z))/3)
    return d, .56+(g+x_)-F+eta*s(h[0])*s(h[1])*s(h[2])+.03*(1-c(h[0])*c(h[1])*c(h[2]))
z=zeros(three_b,bcc);rows={}
for u,k in z.items():
    m=three_b(k)[1];dt=np.linalg.det(jac(three_b,k));
    if abs(m)<1.02: print("COPY at",u,"share %.4f"%m,"hand",int(np.sign(dt)),"slopes",np.round(jac(three_b,k),6).tolist())
    rows.setdefault(round(float(abs(m)),1),0);rows[round(float(abs(m)),1)]+=1
print("shares at all the noughts found (rounded: how many)",dict(sorted(rows.items())))
print("smallest gap inside the stack",round(mingap(three_b,bcc),3))
P=np.pi*np.ones(3)
for nm,k in (("centre",0*P),("+P",P),("-P",-P)):
    m=three_b(k)[1];e=np.sort(abs(np.linalg.eigvalsh(stack(three_b,k,20))))[0]
    print(nm,"share %.4f weight after 20 stages %.4e (formula %.4e)"%(m,e,(1-m*m)*m**20))
    for q in (.02,.04):
        rng=np.random.default_rng(5);v=[]
        for _ in range(60):
            n=rng.normal(size=3);n/=np.linalg.norm(n)
            E=np.sort(abs(np.linalg.eigvalsh(stack(three_b,k+q*n,40))))[0];v.append(E/q)
        print("   q=%.2f pace spread over directions %.2e, mean %.8f"%(q,max(v)-min(v),np.mean(v)))
