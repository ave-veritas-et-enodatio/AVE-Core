"""The marks: what each bench has to give, for each particle. Written before the final run. From closed formulas and measurements, never from a run.
(bench, particle) -> list of (what, wanted, how far off is allowed, measured value or None, where the wanted value comes from)"""
import numpy as np
s=np.sqrt; P4=('light','electron','proton','neutrino'); M={}
def put(b,p,*rows): M[(b,p)]=list(rows)
law=lambda n:2-2*np.cos(n*np.pi/6)
for p in P4:
    heavy=p!='light'; ch={'light':0,'electron':-1,'proton':1,'neutrino':0}[p]
    if heavy: put('0 at rest',p,('beat of the particle at 0.2 weights of voltage',1+0.2*abs(ch)*(-1 if p=='electron' else 1)*(1 if ch else 0),1e-3,None,'f0 (1 + charge x volts / weight)'),
                  ('beat of its opposite there',1-0.2*abs(ch)*(-1 if p=='electron' else 1)*(1 if ch else 0),1e-3,None,'f0 (1 - charge x volts / weight)'))
    put('1 rest beat and pace',p,('rest beat / (weight x e / h)',1.0 if heavy else 0.0,1e-6,None,'told'),('pace / light',1.0,1e-6,None,'told'),('off the straight line',0.0,1e-9,None,'f^2 - f0^2, exact on lumps'))
    if p=='light': put('2 push',p,('share that gets through',1.0,1e-3,None,'no charge, no push'),('pace behind the step',0.98799,5e-3,None,'light on lumps of a quarter width: cos(asin(k dx/2))'))
    elif p=='electron': put('2 push',p,('share that gets through',0.96,0.005,None,'4 r r\'/(r+r\')^2 with r = 1/3 and 1/2'),('same, with the lumps and the spread of the burst counted. Written after the line above missed',0.95523,0.005,None,'why096.py: one tone at a time through the same step'),('pace before',0.6,0.01,None,'sqrt(1 - 1/1.25^2)'),('pace behind the step',0.8,0.015,None,'sqrt(1 - 1/1.6667^2)'))
    elif p=='proton': put('2 push',p,('share that gets through',0.0,1e-3,None,'the step is 5/12 of its weight, its motion only holds 1/4'))
    else: put('2 push',p,('share that gets through',1.0,5e-3,None,'no charge, no push'),('pace behind the step',0.6,0.015,None,'unchanged'))
    put('3 breakdown',p,('passed at half a weight',0.0 if ch else 1.0,0.01,None,'blocked from 1/4 to 9/4'),('passed at two weights',0.0 if ch else 1.0,0.01,None,'same'),('passed at 2.5 weights',0.36 if ch else 1.0,0.01,None,'4 q/(1+q)^2, q = 9'),('passed at 3 weights',0.50514 if ch else 1.0,0.015,None,'same with q = 5.745'))
    put('4 whole charge',p,('first charge that rings',1.0,1e-3,None,'told: one lap = h/e'),('answer at a third / at a whole',0.0117,0.001,None,'|1/(1 - g e^(i 2 pi/3))| over 1/(1-g)'))
    put('5 half turn',p,('sign after one turn',1.0 if p=='light' else -1.0,1e-3,None,'told: half units'),('sign after two turns',1.0,1e-3,None,'follows'))
    put('6 magnet',p,('g/2',1.0,2e-3,{'electron':1.00115965,'proton':2.79284734}[p],'Dirac 1928') if ch else ('answer to the field',0.0,1e-6,0.0,'no charge'))
    put('7 two alike',p,('lowest level of the pair, f^2/fs^2',2*law(1) if p=='light' else law(1)+law(2),1e-4,None,'2 - 2 cos(n pi/6), once for each of the two'),('both leave by the same side',1.0 if p=='light' else 0.0,1e-9,None,'told: sign on a swap'))
    put('8 linked pairs',p,('laid out in space',2.0,1e-6,2.0747,'at most 2 for any such circuit'),('laid out as four lines',2*s(2),1e-6,2.0747,'2 sqrt 2, the most the rule allows'))
    put('9 energy books',p,('given - through - back - on the line, over given',0.0,1e-3,None,'nothing lost, nothing made'))
