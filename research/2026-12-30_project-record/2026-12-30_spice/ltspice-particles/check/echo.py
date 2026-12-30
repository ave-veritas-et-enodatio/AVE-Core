"""Sheet 13: the echo of one width of line, three drawings, every particle. Adds its rows to results.tsv.
Lumps of a twentieth of a width send back up to (beat / 40)^2 by themselves, a quarter of a percent at twice the rest beat: hence the 3e-3"""
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bench import *
def s13(p):
    d=run(N('13-three-drawings-one-echo'),'s13_'+p,['v(a1)','v(b1)','v(a2)','v(b2)','v(a3)','v(b3)'],p); f=d[:,0]*SLOW[p]/F0[p]
    b=[abs(cx(d,2*i)-1)**2+abs(cx(d,2*i+1))**2 for i in range(3)]; return f,b
def want(E):
    E=E+1e-9                                       # right at the rest beat the formula is nought over nought
    k=np.sqrt(E*E-1+0j); s=np.sin(k)/k; X=abs(s)**2; Y=abs(s/(2*E))**2; return X/(1+X),Y/(1+Y),0.
if __name__=='__main__':
    P=KIT+'results.tsv'; L=[l for l in open(P).read().splitlines() if not l.startswith('13 ')]; bad=0
    for p,(f,b) in zip(P4,par(lambda p:s13(p),[(p,) for p in P4])):
        for E,t in((.01,'next to nought'),(1.,'the rest beat'),(2.,'twice the rest beat')):
            i=np.argmin(abs(f-E)); w=want(E) if MeV[p] else (0,0,0)
            for n,v,m in zip(('its own two windings','a plain coil to ground','one winding turned round'),(q[i] for q in b),w):
                ok=abs(v-m)<=.003; bad+=not ok; L.append('\t'.join(['13 echo of one width',p,'share sent back at %s, %s'%(t,n),'%.6g'%m,'%.6g'%(0 if v<1e-12 else v),'3e-03','yes' if ok else 'NO','','','closed formulas for a step in and out of the line'])); print(L[-1])
    open(P,'w').write('\n'.join(L)+'\n'); print(len(L)-1,'rows,',bad,'of the new ones off the mark')
