from math import pi,sqrt
lP=1.616255e-35; hbar=1.054571817e-34; c=2.99792458e8; G=6.6743e-11
hc=hbar*c
X=lambda k: sqrt(16*pi*k)
print('light alone, whole lines: as fell, ev10, ev60, ev200', [round(X(k),2) for k in (1.70,1.46,1.38,1.43)])
film={'as fell':(1.70,.182),'ev10':(1.46,.177),'ev60':(1.38,.174),'ev200':(1.43,.184)}
for n,(l,a) in film.items():
    row=[]
    for f in (0,.85,2,4,7):
        k=l+a*f; row.append((f,round(X(k),1),round(100*a*f/k)))
    sp=[round(X(l+s),1) for s in (-.29,-.41)]
    print(n,row,'springy',sp)
print('film alone, disordered .85..7:',round(X(.85*.174),2),round(X(7*.184),2),' with formulas/ordered:',round(X(.85*.136),2),round(X(7*.26),2))
print('factor k = 1/(2 x saving):',round(1/(2*.0223),1),round(1/(2*.0117),1))
print('metres 7.3, 12.2, 8.8, 13:',[f'{x*lP:.2e}' for x in (7.3,12.2,8.8,13)])
s=1e-31/lP
print('1e-31 m in Planck lengths',round(s),'too strong by',round((s/12.2)**2),round((s/7.3)**2))
print('stiffness at 1e-31, millionths',round(1e6*(12.2/s)**2,2),round(1e6*(7.3/s)**2,2))
sm=8.8*lP; beat=hc/sm
print('beat at 8.8 lP: %.3e J'%beat)
noise=12.9*beat; wall=11.65*(2.689/2.657)*beat; sealed=2*wall-noise
print('noise, wall, sealed in (settled: sealed+noise = 2 x wall), sum, billion J:',[round(v/1e9,2) for v in (noise,wall,sealed,noise+wall+sealed)])
print('lift 1 kg 1 m: ',round(9.81,2),'J; at 1e-31:',round(9.81*(s/12.2)**2/1e6,2),round(9.81*(s/7.3)**2/1e6,2),'million J')
print('kilogram: %.3e J'%(c**2))
print('hand estimate check: k=1 film .85..7 N ->',round(sqrt(8*pi*0.85*11.65/11.65),1))
# old estimate 16 to 45: sqrt(8 pi k F) with F in beats, k=1
for f in (.85,7): print('old: s = sqrt(8 pi F) with F=%.2f beats -> %.1f'%(f*11.65,sqrt(8*pi*f*11.65)))
print('ratio old too strong at 1e-31: ',round((s/45)**2),round((s/16)**2))
# light noise at own size vs 1e-31
print('light noise of a voxel at 1e-31 m (11.65 beats): %.3e J'%(11.65*hc/1e-31))
# all known particles 34, twelve waves 27-30
print('kappa for 34:',round(34**2/(16*pi),1),' for 27.3, 28.5:',round(27.3**2/(16*pi),1),round(28.5**2/(16*pi),1))
print('electron: row of 28 -1.58, +0.31 on 1.38..1.70:',round(1.38-1.58,2),round(X(1.70+.31),1),'with film 7N as fell',round(X(1.70+.31+7*.182),1))
