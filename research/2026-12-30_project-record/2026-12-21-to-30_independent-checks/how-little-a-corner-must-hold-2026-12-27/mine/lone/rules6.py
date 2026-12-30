"""157w, (B): six ways to count with one seat, vacuum level per corner on an endless net, mended pieces, at any step. rules: sign a (+-1), positron sign z, quarter. usage: STEP=.. net most prices"""
import lone5 as M; from lone5 import *
def amps(sn,s,z,q): return np.ascontiguousarray(seam_amps(sn['seams'],s,zeta=z,t=TT,quarter=q),complex)
def lev(way,z,q):
    def f(sn,s,xs):
        N=sn['N']; si=[a[0] for a in sn['seams']];sj=[a[1] for a in sn['seams']]; am=amps(sn,s,z,q); b=E_.Box(way,N,si,sj); D=b.D; ar=b.args
        rg=np.random.default_rng(0); v=rg.standard_normal(D)+1j*rg.standard_normal(D); its=ct.c_int(); E0=L4.ground(*ar,A(am),A(xs),A(v),300,ct.c_double(1e-6),ct.byref(its)); b.free(); return E0
    return f
def level_sums(nl,f,x,lo,fl):
    We=[];te=np.zeros(nl.nmax)
    for i,c in enumerate(nl.rep):
        sn=nl.small(c); we=f(sn,signs(sn,fl),prices(sn,x,lo))-sum(m*We[k] for k,m in nl.sub[i].items()); We.append(we); te[len(c)-1]+=we*nl.mult[i]
    return np.cumsum(te)/nl.N
if __name__=='__main__':
    name=sys.argv[1]; n=int(sys.argv[2]); net=dict(kelvin=kelvin_prim,diamond=diamond_prim,wp=lambda:wpnet('tangent'))[name](); nl=NL(net,n,verbose=True); r=lambda a:' '.join('%.4f'%v for v in a); W={a:Way(a,cap=1,capall=1) for a in (-1,1)}
    fls=dict(kelvin=[{4:1,6:1},{4:-1,6:1}],diamond=[{6:1},{6:-1}],wp=[{5:-1,6:1},{5:1,6:1}])[name]
    for z_ in sys.argv[3].split(','):
        x,lo=map(float,z_.split('=')); best={}
        for a in (-1,1):
            for z in (1,-1):
                for q in ((False,) if a<0 else (False,True)):
                    for fl in fls: 
                        S=level_sums(nl,lev(W[a],z,q),x,lo,fl); k=('keep apart' if a<0 else 'share')+(' +' if z>0 else ' -')+(' quarter' if q else ''); 
                        if k not in best or S[-1]<best[k][-1]: best[k]=S
        lo_=sorted(best.items(),key=lambda t:t[1][-1]); print(name,'step',TT,'price',x,'loose',lo,flush=True)
        for k,S in lo_: print('   %-18s'%k,r(S),'lead of the lowest %.4f'%(S[-1]-lo_[0][1][-1]),flush=True)
