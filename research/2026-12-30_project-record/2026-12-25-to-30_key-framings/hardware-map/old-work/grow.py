# Growing levels of the leaning row, without following it in time.
# H = sum p^2/2 + sum over links (d^2/2 + v d (p_l+p_r)/2), d = f_r - f_l
# f' = p + (v- d- + v+ d+)/2 ; p' = d+ + v+(p_i+p_{i+1})/2 - d- - v-(p_{i-1}+p_i)/2
# Looked for: solutions that go as exp(s t) with s > 0 real, dying away on an ideal line outside.
import numpy as np, math, sys
def lean_gentle(x, edge=200., vmax=1.5, core=60., out=1000., end=2000.):
    v = min(math.sqrt(edge/x) if x>0 else 9e9, vmax)
    if x < core: v = vmax*x/core
    if x > out:
        v *= 0.5*(1+math.cos(math.pi*min(1,(x-out)/(end-out))))
    return v
def lean_steep(x, out=1000., end=2000.):
    v = math.sqrt(210./(x+10.))
    if x > out:
        v *= 0.5*(1+math.cos(math.pi*min(1,(x-out)/(end-out))))
    return v
def signdet(s, v):
    # block recursion, unknowns (f_i, p_i); rows: s f - [..]=0 , s p - [..]=0
    n = len(v)+1
    k = math.acosh(1+s*s/2)         # ideal line outside, dies away as exp(-k x)
    sg = 1; Dinv = None; Bprev=None; logd=0
    for i in range(n):
        vm = v[i-1] if i>0 else 0.; dm = 1. if i>0 else 0.
        vp = v[i] if i<n-1 else 0.
        # diagonal block
        A = np.zeros((2,2))
        # f row: s f_i - p_i - (vm (f_i - f_{i-1}) + vp (f_{i+1}-f_i))/2
        A[0,0] = s - vm/2 + vp/2; A[0,1] = -1.
        # p row: s p_i - (f_{i+1}-f_i) - vp (p_i+p_{i+1})/2 + dm (f_i-f_{i-1}) + vm (p_{i-1}+p_i)/2
        if i<n-1: A[1,0] = 1.+dm
        else:     A[1,0] = dm + (1-math.exp(-k))
        A[1,1] = s - vp/2 + vm/2
        B = np.array([[-vp/2,0.],[-1.,-vp/2]]) if i<n-1 else None     # to i+1
        C = np.array([[vm/2,0.],[-1.,vm/2]]) if i>0 else None         # to i-1
        D = A if i==0 else A - C@Dinv@Bprev
        d = D[0,0]*D[1,1]-D[0,1]*D[1,0]
        sg *= 1 if d>0 else -1; logd += math.log(abs(d))
        Dinv = np.array([[D[1,1],-D[0,1]],[-D[1,0],D[0,0]]])/d
        Bprev = B
    return sg, logd
def roots(f, name, lo=2e-5, hi=0.05, m=160):
    v = [f(i+0.5) for i in range(2000)]
    ss = np.exp(np.linspace(math.log(lo), math.log(hi), m))
    g = [signdet(s, v)[0] for s in ss]
    out=[]
    for a,b,ga,gb in zip(ss[:-1],ss[1:],g[:-1],g[1:]):
        if ga!=gb:
            for _ in range(40):
                c=0.5*(a+b); gc=signdet(c,v)[0]
                if gc==ga: a=c
                else: b=c
            out.append(0.5*(a+b))
    print(name, 'purely growing, rate per step:', ['%.6f'%r for r in out], flush=True)
    return out
if __name__=='__main__':
    r = roots(lean_gentle,'gentle, 1.5 at most')
    G=6.6743e-11; c=2.99792458e8; Ms=1.98847e30
    for M in (62.,67.9):
        step = 2*G*M*Ms/c**3/200
        for x in r: print('  hole of',M,'suns: one step',step,'s, 2.7 times more every',1e3*step/x,'ms')
    roots(lambda x: lean_gentle(x,vmax=1.0),'stops where light stands still, falling to nought in the middle')
    roots(lambda x: min(1.0,lean_steep(x)) ,'stops where light stands still, all the way in')
