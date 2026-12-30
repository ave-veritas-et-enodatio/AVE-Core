import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bench import *
# one tone at a time through the same step (sheet 3 with a push that helps the electron): what each beat in the burst passes
n=N('3-breakdown')
def T(w,k=-5/12):
    d=run(n,'w_%g'%w,['v(oa)','v(ob)','i(va2)','i(vb2)'],'electron',{'kick':k,'ftest':'{%g*f0}'%w}); z=[cx(d,i)[len(d)//2] for i in range(4)]
    r=np.sqrt((w-1)/(w+1)); return (z[0]*np.conj(z[2])+z[1]*np.conj(z[3])).real*h/(2*np.pi*e*e)/(2*r*np.cos(np.arcsin(np.sqrt(w*w-1)/8)))
ws=np.arange(1.05,1.46,0.025); t=np.array(par(lambda w:T(w),[(w,) for w in ws]))
S=np.exp(-((ws-1.25)*14)**2); S2=np.exp(-((ws-1.25)*28)**2)
print('one tone at 5/4:',round(float(t[np.argmin(abs(ws-1.25))]),5),' the 14-tick burst:',round(float((S*t).sum()/S.sum()),5),' a 28-tick burst:',round(float((S2*t).sum()/S2.sum()),5))
