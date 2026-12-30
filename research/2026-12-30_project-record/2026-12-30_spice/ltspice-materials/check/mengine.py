"""Runs the material netlists in ngspice, with the same few translations as for the particles"""
import sys,re,os,numpy as np; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); import engine as E
E.KIT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),*(['..']*1),''); E.TMP=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'tmp','')
_t=E.translate
def translate(net,particle=None,sets=None):
    if particle: net=re.sub(r'(?im)^(\s*\.include\s+)material-\S+',lambda m:m.group(1)+'material-%s.txt'%particle,net)
    net=re.sub(r'(?im)^\.options meascplxfmt=\S+\s*$','',net)          # only says how LTspice prints a number
    return _t(net,None,sets)
E.translate=translate
run=E.run; par=E.par
def zero(fr,v):
    """beats where 1/V crosses nought: the cell rings there. The ohms are pure reactance, so the imaginary part is all.
    Where V itself crosses nought 1/V jumps from one end to the other: that is no ringing and is left out"""
    y=(1/v).imag; k=np.where(np.sign(y[1:])!=np.sign(y[:-1]))[0]; o=[]; a=np.abs(y)
    for i in k:
        if 0<i<len(y)-2 and a[i]>=a[i-1] and a[i+1]>=a[i+2]: continue
        o.append(fr[i]-y[i]*(fr[i+1]-fr[i])/(y[i+1]-y[i]))
    return o
