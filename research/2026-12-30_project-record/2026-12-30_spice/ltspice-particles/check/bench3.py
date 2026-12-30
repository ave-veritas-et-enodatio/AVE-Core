"""Reads sheets 14 to 16 back from their drawings, runs them in ngspice and holds the readings against marks3.py. Adds its rows to results.tsv"""
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bench import *; import marks3
def pole(f,z,lo,hi):
    """where 1/answer passes nought between lo and hi: a rest beat"""
    k=(f>lo)&(f<hi); f=f[k]; g=(1/z[k]).imag; i=np.where(g[:-1]*g[1:]<=0)[0]; assert len(i)==1,(len(i),lo,hi); i=i[0]; return f[i]-g[i]*(f[i+1]-f[i])/(g[i+1]-g[i])
def s14(sets=None,tag=''):
    v=['v(fw)','v(fb)','i(vw)','i(vb)','v(gw)','v(gb)','i(vgw)','i(vgb)','v(ww)','v(zw)','v(zb)','v(sw)','v(sb)','v(ew)']
    d=run(N('14-light-on-two-lines'),'s14'+tag,v,'light',sets); f=d[:,0]; x={n:cx(d,i) for i,n in enumerate(v)}; W=lambda a,b:(x[a]*np.conj(x[b])).real
    on=W('v(fw)','i(vw)')+W('v(fb)','i(vb)'); ea=W('v(gw)','i(vgw)')+W('v(gb)','i(vgb)'); at=lambda y,q:np.interp(q,f,y)
    Zw,Zb=marks3.Zw,marks3.Zb; back=abs(x['v(sw)'])**2/Zw+abs(x['v(sb)']-np.sqrt(Zb))**2/Zb          # what runs into the two resistors on the left
    k=np.argmin(abs(f-45)); fw,fb=x['v(fw)'][k],x['v(fb)'][k]; i=x['i(vw)'][k]+x['i(vb)'][k]
    half=f[np.argmax(ea>.5*ea.max())]
    r=[pole(f,x['v(ww)'],60,120),pole(f,x['v(zw)']-x['v(zb)'],60,120),abs(fw/fb),abs(fw-fb)/abs(fw+fb),at(W('v(fb)','i(vb)'),45)/at(on,45),abs((fw+fb)/2/i),at(on,45),at(on,114),at(on+back,45),pole(f,x['v(ew)'],15,60),at(ea,5)]
    return r,dict(f=f,on=on,earth=ea,back=back,half=half,x=x)
def s15(p):
    v=['v(p)','v(m)','v(n)','v(one)']; n=N('15-weight-on-one-wire'); d=run(n,'s15_'+p,v,p); f=d[:,0]*SLOW[p]; P=2-(cx(d,0)+cx(d,2))/cx(d,1)
    A=np.polyfit((f/F0[p])**2,P.real,1); dx=hb*c/(REF[p]*1e6*e)/4; f02=-A[1]/A[0]; r=[np.sign(f02)*np.sqrt(abs(f02)) if abs(f02)>1e-9 else 0.,2*np.pi*dx/np.sqrt(A[0])*F0[p]/c,abs(P-np.polyval(A,(f/F0[p])**2)).max()]
    if p=='light': return r
    b=[pole(d[:,0]*SLOW[p]/F0[p],cx(d,3),.5,1.5)]
    for t,q in (('w',{'way':-1}),('0',{'volts':0})): x=run(n,'s15%s_'%t+p,v,p,q); b.append(pole(x[:,0]*SLOW[p]/F0[p],cx(x,3),.5,1.5))
    return r+b
B14='14 light on two lines'; B15='15 weight on one wire'
def rows(b,p,M,r):
    out=[]
    for (w,want,tol,meas,src),v in zip(M,r):
        ok=abs(v-want)<=tol; vs='' if meas is None else ('passes' if abs(v-meas)<=tol else '%.2g off'%(abs(v-meas)/abs(meas)) if meas else 'FAILS, as it should' if 'second coil' in w else 'passes' if abs(v)<=tol else 'FAILS')
        out.append('\t'.join([b,p,w,'%.6g'%want,'%.6g'%(0 if abs(v)<1e-12 else v),'%g'%tol,'yes' if ok else 'NO','' if meas is None else '%.8g'%meas,vs,src]))
    return out
def s16(sets=None,tag=''):
    v=['v(joules)','v(row)','v(b6)','v(t5)','v(t4)','v(t2)','v(t1)']; d=run(N('16-color-two-ends'),'s16'+tag,v,None,sets); t=d[:,0]; return dict(t=t,x=d[:,1:],E=np.interp(1.5,t,d[:,1]),left=np.interp(3.15,t,d[:,1]),row=np.interp(1.5,t,d[:,2]))
def r16():
    J=[({'ends':e},'_%d'%e) for e in(2,4,6,22)]+[({'ends':e,'alone':1},'_a%d'%e) for e in(6,22)]+[({'ends':e,'price':0},'_o%d'%e) for e in(2,6)]
    A=dict(zip([j[1] for j in J],par(s16,J))); E=lambda k:A[k]['E']; dg=2*2**.5
    return [E('_6'),np.polyfit([.4,.8,1.2],[E('_2'),E('_4'),E('_6')],1)[0],A['_6']['row'],(E('_22')/dg)/(E('_6')/6),(E('_a22')/dg)/(E('_a6')/6),A['_o6']['row'],E('_o6')/E('_o2'),(E('_6')-A['_6']['left'])/E('_6')],A
def s16b(sets=None,tag=''):
    v=['v(joules)','v(back1)','v(in1)','v(back2)','v(in2)','v(jo2)']; d=run(N('16b-color-three-ends').replace('.options method','.options klu method'),'s16b'+tag,v,None,sets); t=d[:,0]; at=lambda i,q:np.interp(q,t,d[:,i]); return dict(t=t,x=d[:,1:],E=at(1,1.5),left=at(1,3.15),shut=at(2,.9),in1=abs(d[:,3]).max(),in2=at(5,1.),jo2=at(6,1.))
def r16b(E2):
    A=dict(zip('fr',par(s16b,[({'full':1},'_f'),({'full':0},'_r')]))); a=A['f']; pull=E2/6
    return [a['E'],a['E']/9/pull,A['r']['E']/9/pull,a['in1'],a['jo2']/a['in2']],A
B16='16 color, two ends'; B16b='16b color, three ends'
def s16c(sets=None,tag=''):
    v=['v(joules)','v(steps)','v(five)','v(jwalls)','v(jslips)','v(one)','v(part)','v(round)']+['v(r%d)'%k for k in range(1,7)]
    d=run(N('16c-a-string-that-holds-itself'),'s16c'+tag,v,None,sets); t=d[:,0]; at=lambda i,q:np.interp(q,t,d[:,i]); return dict(t=t,x=d[:,1:],E=[at(1,k-.05) for k in range(1,7)],five=at(3,6.5),two=at(3,2.95),walls=at(4,6.5),slips=at(5,6.5),left=at(1,12.95),peak=at(6,1.),half=at(7,2.),whole=at(7,4.),round=at(8,2.),n=len(t))
def s16d(sets=None,tag=''):
    v=['v(three)','v(two)','v(jwalls)','v(jslips)']; d=run(N('16d-a-star-that-holds-itself').replace('.options method','.options klu method'),'s16d'+tag,v,None,sets); t=d[:,0]; at=lambda i,q:np.interp(q,t,d[:,i])
    return dict(t=t,x=d[:,1:],three=at(1,1.5),two=at(2,1.5),walls=at(3,1.5),slips=at(4,1.5),left=at(1,3.15)+at(2,3.15),n=len(t))
def r16c():
    A=dict(zip('so',par(s16c,[(None,'_s'),({'Vc':0},'_o')]))); a,o=A['s'],A['o']; E=a['E']
    return E+[5*(E[5]-E[4]),a['five'],o['five'],5*(o['E'][5]-o['E'][4]),(a['walls']+a['slips'])/E[5],(E[5]-a['left'])/E[5],a['peak'],a['half'],a['whole'],a['round'],o['round']],A
def r16d():
    R=dict(zip((2,3,4),par(s16d,[({'arm':n},'_%d'%n) for n in(2,3,4)],3))); t={n:R[n]['three'] for n in R}; u={n:R[n]['two'] for n in R}; S=t[4]+u[4]
    return [t[2],t[3],t[4],u[2],u[3],u[4]]+[(t[n]-t[n-1])/3/((u[n]-u[n-1])/2) for n in(3,4)]+[(R[4]['walls']+R[4]['slips'])/S,(S-R[4]['left'])/S],R
B16c='16c color, slip parts, two ends'; B16d='16d color, slip parts, three ends'
if __name__=='__main__':
    P=KIT+'results.tsv'; which=sys.argv[1:] or ['14','15','16']; L=[l for l in open(P).read().splitlines() if l[:2] not in which]; new=[]
    if '14' in which: new+=rows(B14,'light',marks3.M14,s14()[0])
    if '15' in which:
        for p,r in zip(P4,par(s15,[(p,) for p in P4])): new+=rows(B15,p,marks3.M15[p],r)
    if '16' in which:
        r,A=r16(); new+=rows(B16,'color',marks3.M16,r); r,Ab=r16b(A['_6']['E']); new+=rows(B16b,'color',marks3.M16b,r)
        print('left after letting go: two ends %.3f MeV, three %.3f. Lone end: %.0f V'%(A['_6']['left'],Ab['f']['left'],Ab['f']['shut']))
        r,A=r16c(); new+=rows(B16c,'color',marks3.M16c,r); r,A=r16d(); new+=rows(B16d,'color',marks3.M16d,r)
    for l in new: print(' | '.join(l.split('\t')[:9]))
    open(P,'w').write('\n'.join(L+new)+'\n'); print(len(new),'new rows,',sum(l.split('\t')[6]!='yes' for l in new),'off the mark;',len(L+new)-1,'rows in all')
