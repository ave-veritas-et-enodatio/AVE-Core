"""Step 1, the four stable particles side by side: every bench reading that has a number, circuit against measurement, in uncertainties. 2026-12-30.
Values and links as on the four pages. The proton's shares (102 +- 9 %) are off the list since the audit thread's check of 2026-12-30: that paper scales them to add up, so they test nothing. 'load' = something listed beforehand that the plain circuit leaves out. Energy at the end."""
from math import *
rows=[ # particle, bench, circuit, its own error, measured, error, note
('electron','magnet, light\'s load in',1.00115965218023,9e-14,1.00115965218059,13e-14,'load borrowed (published sum)'),
('electron','half turn, degrees to come back',720,0,704,38,'seen on neutrons'),
('electron','uranium: light\'s load on the innermost electron, eV',463.26,.5,460.2,4.6,'load borrowed'),
('light','two waves in a 2.5 T magnet, 1e-23',2.5,0,12,17,''),
('light','two alike at a coupler',1,0,.989,.004,'lamp and coupler not perfect'),
('light','linked pairs, joint lines (told)',sqrt(8),0,2.8276,.0005,'source not perfect'),
('light','ways to sway',2,0,1.99975,.00027,''),
('light','light off light, nb',79,1,120,22,''),
('neutrinos','sun pp',.546,0,.57,.09,''),('neutrinos','sun Be-7',.526,0,.53,.05,''),('neutrinos','sun pep',.511,0,.43,.11,''),('neutrinos','sun B-8',.318,0,.317,.018,''),
('neutrinos','how many lines',3,0,2.9963,.0074,''),
('proton','weight from color\'s law, MeV',936,33,938.272,0,'published sum'),('proton','a push at 4 TeV, GeV',4000,4,3990,15,''),('proton','a push at 6.5 TeV, GeV',6500,6.5,6551,45,''),
('proton','magnet from color\'s law',2.739,.066,2.79285,0,'published sum'),('proton','its neutral twin\'s magnet',-1.893,.070,-1.91304,0,'published sum'),
('proton','ratio of the two magnets',2.739/-1.893,sqrt((.066/1.893)**2+(2.739*.070/1.893**2)**2),2.7928473/-1.9130428,0,'the wiring alone gives -1.5, 2.7 % off'),
('proton','linked pairs, joint lines (told)',sqrt(8),0,2.83,.25,'')]
# the same bench for a circuit laid out in space: no pair of lines apart passes 2 (Bell; the SPICE thread's build gives 2.000). Added after its note of 17:28Z.
space=[('electron','two spins 1.3 km apart (arXiv 1508.05949)',2,2.42,.20),('electron','two superconducting circuits 30 m apart (Nature 617, 265, 2023)',2,2.0747,.0033),('light','one source, two ends',2,2.8276,.0005),('proton','two protons, low energy',2,2.83,.25)]
worst={}
for p,b,c,ec,m,em,n in rows:
    s=abs(c-m)/hypot(ec,em); print('  %-10s %-52s %-14.10g %-14.10g %4.1f uncertainties  %s'%(p,b,c,m,s,n)); worst[p]=max(worst.get(p,(0,'')),(s,b))
print('WORST: '+' ; '.join('%s %.1f (%s)'%(p,*w) for p,w in worst.items()))
print('TOLD, of the 26 numbers: light 3 (two strengths, the bias), neutrinos 7 (three weights, three angles, a twist), electron 1, proton 4 (color\'s strength, up, down, strange): %d'%(3+7+1+4))
e=1.602176634e-19; print('STORED AT REST, J: neutrino of 0.05 eV %.2e, electron %.3e, proton %.4e ; a count of green light (500 nm) %.2e'%(.05*e,510998.95*e,938.27208943e6*e,6.62607015e-34*299792458/500e-9))
print('%d readings, none over 5 uncertainties: %s'%(len(rows),all(abs(c-m)/hypot(ec,em)<5 for p,b,c,ec,m,em,n in rows)))
print('LAID OUT IN SPACE, linked pairs stop at 2:')
for p,b,c,m,em in space: print('  %-10s %-66s %-8g %-8g over by %.1f uncertainties'%(p,b,c,m,(m-c)/em))
print('So the line above holds with joint lines for the pair, which are not places. Laid out in space every circuit fails this bench.')
