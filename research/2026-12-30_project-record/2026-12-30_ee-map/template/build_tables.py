"""Writes slots.tsv, particles.tsv, lines.tsv and unit_tests.tsv. Weights and lives: PDG 2026 (python package 'particle' 1.1.2)
unless the note says otherwise. Run again after a change; it overwrites the four tables."""
import csv, os
from particle import Particle
import circuit_law as L
HERE = os.path.dirname(os.path.abspath(__file__))
def write(name, head, rows):
    with open(os.path.join(HERE, name), 'w', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(head); w.writerows(rows)
slots = [ # id, unit, kind, how
 ('name','','name','one row for each particle'),
 ('model','','label','lumped or distributed. Lumped = one coil and one capacitor seen from outside, good for signals slower than f0 and places further than width_m'),
 ('loss','','label','lossless (no leak ever seen) or lossy'),
 ('small_signal_ends_at','','label','where the plain tank stops being right'),
 ('width_m','m','worked out','c / (2 pi f0), how wide the pattern is at rest'),
 ('voxels_across','','worked out','width_m / 1e-31 m. Far above 1 = a bulk pattern, not one part\'s doing'),
 ('told_or_grown','','label','told (fundamental, put in by hand) or grown (emergent, follows from other rows)'),
 ('settings','ids','setting','which of the 26 numbers this circuit needs, by the ids in calibrate-or-calculate/thelist.py. Plain counts need none'),
 ('weight_MeV','MeV','measured','rest weight. Blank for light'),
 ('f0_Hz','Hz','worked out','rest rate = weight c^2 / h'),
 ('charge_e','whole charges','count','port on light\'s line. 0 = no port'),
 ('V0_V','V','worked out','rest voltage = weight / charge'),
 ('I0_A','A','worked out','A COUNT, charge x rest rate: one charge handed on each beat (my choice of one a beat). Not the current in L: that is I_coil_A, 2 pi times more'),
 ('V0_over_I0_ohm','ohm','worked out','h/q^2. 25,812.807 for one whole charge, whatever the weight. Algebra, no evidence'),
 ('Zc_ohm','ohm','worked out','sqrt(L/C) = hbar/q^2. 4,108.236 for one whole charge'),
 ('L_H','H','worked out','Zc / (2 pi f0)'),
 ('C_F','F','worked out','1 / (2 pi f0 Zc)'),
 ('life_s','s','measured','mean life at rest, alone. A > means no decay was ever seen, the number is the lower limit'),
 ('Q','','worked out','2 pi f0 x life'),
 ('R_series_ohm','ohm','worked out','Zc / Q: ONLY THE LIFE WRITTEN A SECOND TIME. On a bench let the leak come out instead: tank, then a series capacitor, then a coil to ground across R (leak_ladder in circuit_law.py)'),
 ('half_units','half units of turning','count','0, 1 or 2'),
 ('swap_sign','','count','-1: two alike leave a 50/50 coupler by different ports. +1: by the same port'),
 ('magnet','own magnetons','measured','magnet over (charge x hbar / 2 weight), or proton magnetons for a neutron. 1 plus a little = no parts inside seen'),
 ('color_load','','count','none, one phase, pair (a wire and its return), balanced three'),
 ('hands_on_weak_line','','count','which halves the weak line grips'),
 ('weak_pair','','count','the other wire of its pair on the weak line'),
 ('lock','','count','the count it carries that nothing lighter carries. That is why it can not ring down'),
 ('doors','','measured','what it leaks into, with shares'),
 ('size','','measured','radius, or the shortest distance looked at'),
 ('in_J','J','ledger','least energy in to make it (with its opposite where the counts ask for one)'),
 ('stored_J','J','ledger','its whole weight'),
 ('out_J','J','ledger','what comes out when it goes: the same again, or nothing while it lasts'),
 ('note','','',''),
 # new in 0.2, at the end so that nothing which reads by position moves
 ('I_coil_A','A rms','worked out','V0 / Zc = 2 pi x I0_A: what swings in the coil. L x I_coil^2 = C x V0^2 = the whole weight'),
 ('weight_part','','label','which part IS the weight on the line: a mismatch that loses nothing, spread along it; a coil to ground; a line that loads itself; or none. What sets its size is another question, and nothing here answers it'),
 ('tie_to_bias','','worked out','weight / 174.1 GeV, only where the weight hangs on the bias directly'),
 ('tie_dB','dB','worked out','20 log10 of the tie'),
 ('common_part','','label','the zero sequence: what all its halves or phases share, what feeds it and whether it travels'),
 # new in 0.3, at the end again
 ('phases','','count','1 if the particle is its own opposite, 2 if it is not. The second phase, a quarter turn on, is what gives a count (charge, or a count of threes) its sign. Weight alone fits on one')]
write('slots.tsv', ['slot','unit','kind','how'], slots)

PAIR = 'a kick of more than twice its weight: pairs form'
X = { # model, loss, where the small signal ends, told or grown
 'light': ('distributed: a line, pace 1/sqrt(L\'C\'), ohms sqrt(L\'/C\')','lossless','fields near 1.3e18 V/m, where electron pairs form','ohms told (alpha). No weight: follows if only differences of phase count'),
 'electron': ('lumped at its ports, distributed inside width_m','lossless',PAIR,'weight told, whole charge told, half unit told'),
 'neutrinos (three)': ('distributed: three coupled lines','lossless',PAIR,'weights and couplings told'),
 'proton': ('lumped from outside only (a Thevenin equivalent), three phases inside','lossless','a kick of 145 MeV: a pion comes off','weight GROWN: from color\'s strength, its quarks\' own weights add up to 9 of 938 MeV. Whole charge = a sum of thirds, told'),
 'neutron': ('lumped from outside only, three phases inside','lossy when alone','as the proton','weight grown, 1.293 MeV over the proton from the down quark\'s extra weight less charge'),
 'muon': ('lumped at its ports','lossy',PAIR,'weight told, all else as the electron'),
 'tau': ('lumped at its ports','lossy',PAIR,'weight told, all else as the electron'),
 'pion, charged': ('lumped from outside, a pair inside','lossy','a few pion weights','weight grown, with up and down told'),
 'pion, neutral': ('lumped from outside, a pair inside','lossy','a few pion weights','weight grown, with up and down told'),
 'kaon, short': ('two tuned coils, even mode','lossy','a few pion weights','weight grown, with strange told'),
 'kaon, long': ('two tuned coils, odd mode','lossy','a few pion weights','weight grown, with strange told'),
 'rho': ('lumped, two phases, strongly damped','lossy','one pion weight','grown'),
 'Delta++': ('lumped, three phases, strongly damped','lossy','one pion weight','grown'),
 'J/psi': ('lumped, a pair of wires','lossy','0.6 GeV, its next rung','grown, with charm told'),
 'W': ('lumped: the corner of a filter','lossy','near 1 TeV without the Higgs','follows from bias and weak strength'),
 'Z': ('lumped: the corner of a filter','lossy','near 1 TeV without the Higgs','follows from bias and weak strength'),
 'Higgs': ('lumped: ripple on the bias','lossy','not tested','weight told'),
 'open row': ('open','none seen','open','open'),
 'top quark': ('lumped, gone before color can close it in','lossy','not tested','weight told'),
}
P = lambda i: Particle.from_pdgid(i)
HB_MeV = L.HB/L.MEV
def row(name, settings, pid=None, weight=None, charge=0.0, life=None, life_txt=None, half=1, sign=-1, magnet='', color='none', hands='left', pair='', lock='', doors='', size='', twin=True, note='', out=True):
    if pid is not None:
        p = P(pid); weight = p.mass if weight is None else weight
        if life is None and life_txt is None and p.width: life = HB_MeV/p.width
    t = L.tank(weight, charge, life) if weight else {}
    g = lambda k: ('%.7g' % t[k]) if k in t else ''
    s = t.get('stored_J', 0)
    x = X[name]; wd = 'any' if not weight else '%.6g' % (L.HB*L.C/(weight*L.MEV)); vx = 'any' if not weight else '%.2g' % (L.HB*L.C/(weight*L.MEV)/1e-31)
    return [name, x[0], x[1], x[2], wd, vx, x[3], settings, '%.11g' % weight if weight else ('0' if weight == 0 else ''), g('f0_Hz'), '%.4g' % charge, g('V0_V'), g('I0_A'), g('V0_over_I0_ohm'), g('Zc_ohm'), g('L_H'), g('C_F'),
            life_txt if life_txt else ('%.6g' % life if life else ''), g('Q') if life else '', g('R_series_ohm'), half, '%+d' % sign, magnet, color, hands, pair, lock, doors, size,
            '%.6g' % (s*(2 if twin else 1)) if s else 'h f', '%.6g' % s if s else 'h f', ('%.6g' % s if s else 'h f') if out else '0 while it lasts', note]
R = [
 row('light','alpha (sets 376.730 ohm)',weight=0,half=2,sign=+1,hands='both, no port',lock='no weight, so nothing lighter to fall to',doors='none',size='none seen',twin=False,note='a matched line, not a tank. Two sideways waves, one pace'),
 row('electron','me, alpha',11,charge=-1,life_txt='> 2.1e36 (6.6e28 years, light seen)',magnet='1.00115965218059(13)',pair='electron neutrino',lock='charge: the lightest thing with a charge',doors='none',size='no size seen',out=False,note='C is a ball of 2.818e-15 m, L is mu0/4pi times 5.292e-11 m'),
 row('neutrinos (three)','nu1 nu2 nu3, n12 n23 n13 nd',weight=5.0e-8,charge=0,life_txt='no decay seen',magnet='none seen',hands='left only; the other hand was never seen',pair='electron, muon, tau',lock='half a unit of turning: the lightest thing with an odd half',doors='none seen; the three swap into each other',size='no size seen',out=False,note='weight shown is the least the heaviest can have, 0.05 eV: 12 THz. Limit 0.45 eV. Three coupled lines, see lines.tsv'),
 row('proton','color, up, down (alpha a little)',2212,charge=1,life_txt='> 7.6e41 (2.4e34 years, positron and pion)',magnet='2.7928473446(8)',color='balanced three',hands='left halves of its quarks',pair='neutron',lock='the count of threes (baryon count): the lightest thing with it',doors='none',size='0.8407(6) fm',out=False,note='magnet far from 1: parts inside'),
 row('neutron','color, up, down, bias, q12',2112,charge=0,magnet='-1.9130428(5) (proton magnetons)',color='balanced three',hands='left halves of its quarks',pair='proton',lock='none when alone; in a nucleus the door is shut, there is no energy left over',doors='weak: proton + electron + electron antineutrino, 100 %',size=''),
 row('muon','mu, alpha, bias',13,charge=-1,magnet='1.00116592071(15)',pair='muon neutrino',lock='none: the electron is lighter with the same charge',doors='weak: electron + electron antineutrino + muon neutrino, nearly 100 %',size='no size seen',note='same ohms as the electron at 206.768 times the rate'),
 row('tau','tau, alpha, bias, q12, color',15,charge=-1,magnet='1.00 within 0.05',pair='tau neutrino',lock='none',doors='weak: electron 17.8 %, muon 17.4 %, quark pairs 65 %',size='no size seen',note='same ohms at 3,477 times the rate'),
 row('pion, charged','color, up, down, bias, q12',211,charge=1,half=0,sign=+1,color='pair',lock='none',doors='weak: muon + muon neutrino 99.99 %',size='0.66 fm'),
 row('pion, neutral','color, up, down, alpha',111,charge=0,half=0,sign=+1,color='pair',lock='none',doors='light: two flashes 98.8 %',twin=False,size=''),
 row('kaon, short','strange, down, color, bias, q12',310,charge=0,half=0,sign=+1,color='pair',lock='none',doors='weak: two pions',note='even mode of a tuned pair of coils'),
 row('kaon, long','strange, down, color, bias, q12',130,charge=0,half=0,sign=+1,color='pair',lock='none',doors='weak: three pions, pion + lepton pair; two pions 0.3 %',note='odd mode of the same pair, 571 times the life'),
 row('rho','color, up, down',113,charge=0,half=2,sign=+1,color='pair',lock='none',doors='color: two pions',twin=False),
 row('Delta++','color, up',2224,charge=2,half=3,color='balanced three',lock='none',doors='color: proton + pion'),
 row('J/psi','charm, color, alpha',443,charge=0,half=2,sign=+1,color='pair',lock='none',doors='color, nearly shut, 88 %; light 12 %',twin=False),
 row('W','bias, weak',24,charge=1,half=2,sign=+1,lock='none',doors='weak: nine equal loads, 10.86 % each',note='the corner of the weak filter'),
 row('Z','bias, weak',23,charge=0,half=2,sign=+1,lock='none',doors='weak: every pair that fits; 20 % goes to three neutrino pairs',twin=False),
 row('Higgs','higgs, bias',25,charge=0,half=0,sign=+1,lock='none',doors='bias: heaviest pairs that fit, bottom first',twin=False,note='ripple of the bias supply'),
 row('top quark','top, bias, weak',6,charge=2/3,color='one phase',lock='none',doors='weak: bottom quark + W, nearly 100 %',note='above the corner, so it leaks at once'),
 row('open row','unknown: its weight is a new number',weight=None,half='',charge=0,hands='none seen',lock='open',doors='none seen',size='none seen',out=False,note='kept open on purpose for a tank with a port on gravity only. Dark matter would sit here'),
]
H = [s[0] for s in slots]

CR='a mismatch that loses nothing: an ideal transformer in every cell (one wire carries it), or, with a second phase, a constant reactance of opposite signs in the two arms'
CG='a coil to ground, all along its line'
SELF='a line that loads itself (color)'
Y={ # weight part, hangs on the bias directly?, common part
 'light':('none',None,'nothing: two sideways waves only. The lengthwise and the common part are its charges\' static field and carry no power away'),
 'electron':(CR,1,'a voltage: it moves both halves alike. One charge outside'),
 'neutrinos (three)':('not known: a mismatch as in the electron (two phases), or each line tied to its own mirror image (one phase)',1,'the mean of the three rates. It drops out of every swap, so only a weighing can read it'),
 'proton':(SELF,None,'color: the three phases sum to nothing, no neutral wire. Light: one charge outside'),
 'neutron':(SELF,None,'color: the three phases sum to nothing. Light: the thirds sum to nought'),
 'muon':(CR,1,'as the electron'),'tau':(CR,1,'as the electron'),
 'pion, charged':(SELF+', its weight squared follows its quarks\' weights',None,'color: a wire and its return, nothing left over'),
 'pion, neutral':(SELF+', its weight squared follows its quarks\' weights',None,'color: a wire and its return, nothing left over'),
 'kaon, short':(SELF+', its weight squared follows its quarks\' weights',None,'the even mode of the pair'),
 'kaon, long':(SELF+', its weight squared follows its quarks\' weights',None,'the odd mode of the pair: its common part is nearly nought'),
 'rho':(SELF,None,'color: a wire and its return, nothing left over'),'Delta++':(SELF,None,'color: the three phases sum to nothing'),
 'J/psi':('the two charm quarks\' own mismatches and color\'s line',None,'color: a wire and its return, nothing left over'),
 'W':(CG,1,'a lengthwise wave of its own, taken from the bias. It rules above the corner'),
 'Z':(CG,1,'a lengthwise wave of its own, taken from the bias. It rules above the corner'),
 'Higgs':('the bias supply\'s own stiffness',1,'it IS the common part: the ripple of a level with no direction'),
 'top quark':(CR,1,'one phase alone, gone before the other two can close it in'),
 'open row':('open',None,'open: a port on gravity only is a port on a common part'),
}
PH={ # own opposite or not (new in 0.3)
 'light':'1','electron':'2','neutrinos (three)':'1 or 2, nobody knows','proton':'2','neutron':'2, though no charge: it carries a count of threes','muon':'2','tau':'2','pion, charged':'2','pion, neutral':'1',
 'kaon, short':'one mode of a pair that has 2','kaon, long':'one mode of a pair that has 2','rho':'1','Delta++':'2','J/psi':'1','W':'2','Z':'1','Higgs':'1','top quark':'2','open row':'open'}
def more(r):
    n=r[0]; w=r[H.index('weight_MeV')]; part,hang,com=Y[n]
    v0,zc=r[H.index('V0_V')],r[H.index('Zc_ohm')]
    ic='%.7g'%(float(v0)/float(zc)) if v0 and zc else ''
    y=L.tie_to_bias(float(w)) if hang and w not in ('','0') else None
    return r+[ic,part,'%.4g'%y[0] if y else '','%.1f'%y[1] if y else '',com,PH[n]]
for k in ('swap_sign','in_J','stored_J','out_J','width_m','voxels_across','charge_e'): R[-1][H.index(k)] = '' if k != 'charge_e' else '0'
R = [more(r) for r in R]; assert all(len(r) == len(H) for r in R)
write('particles.tsv', H, R)
COMMON = { # the zero sequence on each line: what feeds it, does it travel (new in 0.2)
 'light':"Coulomb's static field: fed by charge, bound to it, carries no power away. Lorenz's sum (the scalar part of the old quaternion form) would be fed only by charge that appears or vanishes: nought",
 'weak, W':"a lengthwise wave that travels, taken from the bias: 0.693 +- 0.014 of the top quark's leak goes through it",
 'weak, Z':"a lengthwise wave that travels, taken from the bias",
 'color':"none: three phases without a neutral wire. A ninth wave, alike on all three, would reach as far as light and was never seen",
 'bias':"the line IS a common level: four numbers, one level (its ripple is the Higgs) and three that became the lengthwise waves of W+, W- and Z",
 'gravity':"Newton's pull: fed by energy, bound to it. What travels is stretch one way and squeeze the other, no common part (seen)",
 'neutrals':"the mean of the three rates: drops out of every swap"}
def lines(head, rows): write('lines.tsv', head+['common part'], [r+(COMMON[r[0]],) for r in rows])
lines(['line','settings','ohms or strength','corner','law','what loads it'], [
 ('light','alpha','376.730 ohm at rest, 403.5 ohm at 91 GeV; 2 alpha h/e^2','none','lossless, one pace, only differences of phase count','every charge: a loss step alpha/3 x charge^2 (x 3 for quarks) above twice its rest rate, drift of the ohms by Kramers-Kronig'),
 ('weak, W','bias, weak','strength 1/29.5 at the corner, 4.3 times light\'s','1.943e25 Hz (80.36 GeV), Q 38','second-order high-pass: amplitude (f/fc)^2 below the corner. Three waves: two sideways, and one lengthwise that grips by weight and rules above the corner','left halves only, in pairs of wires (electron with its neutrino, up with down)'),
 ('weak, Z','bias, weak','as W, over cos^2 of the mixing','2.205e25 Hz (91.19 GeV), Q 36.5','second-order high-pass','both halves, unequally; three hidden loads (neutrinos)'),
 ('color','color','0.118 at 91 GeV, some 0.33 at 1.78 GeV: grows toward low rates','none','three phases, eight waves that mix them; the waves carry phases themselves, so the signal changes the line','quarks (one phase), its own waves'),
 ('bias','bias, higgs','174.1 GeV','3.026e25 Hz (125.1 GeV)','a level, no direction. Every weight is a grip on it','weights: coupling to its ripple goes as the weight'),
 ('gravity','G (a unit)','matched sheet of 377 ohm per square at a horizon, for light','none seen','everything with energy loads it, its own waves too','energy'),
 ('neutrals','nu1 nu2 nu3 n12 n23 n13 nd','three coupled lines','beat 988 km per GeV and 33,600 km per GeV','phase rate m^2/2E on each mode; matter loads the electron line only','electrons in matter')])
KIND = { # what each test is worth (sorted by the audit thread, 2026-12-30): only the first kind could have been struck by a reading
 'T1':'identity since 2019','T2':'a reading could strike it','T3':'circle: weight and magnet of the muon come from one adjustment','T4':'a reading could strike it',
 'T5':'sets a setting','T6':'a reading could strike it','T6b':'a reading could strike it','T6c':'a reading could strike it','T7':'a reading could strike it','T8':'a reading could strike it',
 'T9':'a reading could strike it','T10':'a reading could strike it','T11':'yes or no, put in as a rule','T12':'no number of its own','T13':'a reading could strike it','T16':'yes or no, put in as a rule',
 'T17':'tests the circuit itself','T18':'tests the circuit itself','T19':'a reading could strike it','T14':'candidate','T14b':'candidate','T15':'candidate',
 'T20':'a reading could strike it','T21':'a reading could strike it','T22':'a reading could strike it','T23':'a reading could strike it, and one kind of 14 does','T24':'yes or no, put in as a rule'}
BY = {'T1':'circuit_law.py','T2':'../scripts/tools_on_known_physics.py','T3':'../scripts/tools_on_known_physics.py','T4':'../scripts/tools_on_known_physics.py','T5':'circuit_law.py','T6':'../scripts/one_leak_filter.py',
 'T6b':'circuit_law.py','T6c':'circuit_law.py','T7':'circuit_law.py','T9':'../scripts/three_coupled_lines.py','T10':'../scripts/one_leak_filter.py, by hand','T14':'../step3/ring.py','T14b':'../step3/angles.py','T15':'../step3/angles.py',
 'T17':'circuit_law.py','T18':'circuit_law.py','T19':'../step1/weight_as_a_part.py',
 'T20':'circuit_law.py, on_the_move','T21':'circuit_law.py, door_ratio','T22':'circuit_law.py, bend','T23':'../step2/clean_decays.py','T24':'../step1/side_by_side.py'}
def tests(head, rows): write('unit_tests.tsv', head+['what the test is worth','worked out by'], [t+(KIND[t[0]],BY.get(t[0],'typed in')) for t in rows])
tests(['id','test','measured','what the circuit gives','rung','source'], [
 ('T1','ohms of light\'s line','376.730313412 ohm','2 alpha h/e^2','consistency','CODATA 2022'),
 ('T2','muonium beat over hydrogen beat (1S-2S)','0.99572903','0.99572894 from weights alone. That misses by 220 MHz, 22 uncertainties; the known loads close it','consistency','2455528941.0 +- 9.8 MHz (hep-ex/9907013) and 2466061413.187 MHz'),
 ('T3','electron magnet over muon magnet','206.7669881','206.768283 from weights, 6.26 ppm of loads on top','consistency','CODATA 2022'),
 ('T4','first load on the electron\'s magnet','0.00115965','alpha/2pi = 0.00116141 (delta of three resistors turned into a star)','consistency','arXiv 2209.13084'),
 ('T5','muon life','2.1969811e-6 s','sets the bias, no second check','sets a setting','PDG 2026'),
 ('T6','twelve other slow leaks below the corner, neutron to bottom quark','lives from 878 s to 2.9e-13 s','one constant and one fifth-power slope: tau, neutron, pion and kaon within 5 %, the three hyperons 8 to 16 % low with the smaller terms left out, charm and bottom 15 to 56 % off with rough weights. They show the corner only faintly: 80 to 60 GeV would shift the tau by 0.02 % and bottom by 0.2 %. This was the first pass, T23 has the sharp sums','consistency','../scripts/one_leak_filter.py'),
 ('T6b','top quark, above the corner','width 1420 MeV; 0.693 +- 0.014 of it by the W\'s lengthwise wave, right-handed -0.008 +- 0.007','1,461 MeV at lowest order, 1,324 with color\'s correction; 0.698 lengthwise, nothing right-handed. Same filter as T6, but no longer a single tone: the leak goes through the filter\'s own peak and climbs as the cube','consistency','circuit_law.py; arXiv 2005.03799'),
 ('T6c','where the corner has to be, from the muon\'s life and the W\'s own door','80.36 GeV','80.95 +- 0.67 GeV. The slow leaks say it only faintly, through light\'s load on quark decays (0.32 % for each halving; at ten times its place three more kinds miss). T22 reads it another way','consistency','PDG 2026: width 2.14 +- 0.05 GeV, 10.86 % for one door'),
 ('T7','share of one load on the W','10.86 +- 0.09 %','10.84 %','consistency','PDG'),
 ('T8','hidden loads on the Z','2.9963 +- 0.0074','3','consistency','arXiv 1912.02067'),
 ('T9','electron neutrinos kept, from the sun: 0.27, 0.86, 1.44, 8.1 MeV','0.57(9), 0.53(5), 0.43(11), 0.37(8), and SNO\'s 0.317(18) near 10 MeV','0.55, 0.53, 0.51, 0.33, and 0.318. Angle from JUNO, so no reading from the sun goes in. The load has no setting. SNO\'s reading is the one that strikes "no load" (0.55)','consistency','arXiv 2105.13858; SNO, arXiv 1109.0763'),
 ('T10','muon to electron and light','under 1.5e-13','some 3e-55 (2.8 to 3.0, by which spacings go in). The neutrals ARE tied (they swap), but the tie needs a beat length and the kick gives it a W\'s width: (0.05 eV over 80 GeV)^4 times 3 alpha/32 pi times the mixing shares, about 0.012. Nought for any bench','consistency','arXiv 2504.15711'),
 ('T11','two alike at a 50/50 coupler','light: same port. electrons: different ports more often than by chance, overlap 0.45 +- 0.05','swap sign','consistency','arXiv 1301.7093'),
 ('T12','long over short kaon life','571','odd and even mode, only the even one sees the two-pion load','consistency','PDG'),
 ('T13','what comes back from a horizon','under 6 % of the amplitude','matched load: nought','consistency','arXiv 2610.12429'),
 ('T16','light passing the sun: L\' and C\' rise together, ohms stay 377, pace drops by 2GM/(r c^2)','one parameter, gamma = 1.000021 +- 0.000023. The pace drop follows half of its excess: 1.00001','1','consistency','Cassini, Nature 425, 374'),
 ('T17','one leak law on the bench: move the corner, watch Q','no measurement, a check of the circuit itself','below the corner Q goes as (corner / rest rate)^4 and the leak as rate^5. Above it a single tone levels off (Q constant, leak as rate^1). Nature spreads the leak over all pair weights and goes through the peak, as rate^3, see T6b','checks the circuit','circuit_law.py'),
 ('T18','a leak that comes out of the circuit','no measurement, a check of the circuit itself','tank, series capacitor, coil to ground across R: Q = (R/Zc)(corner/rate)^4 to 5 %','checks the circuit','circuit_law.py, leak_ladder'),
 ('T19','kind of part that makes the electron\'s weight: width of hydrogen\'s second shell, 2P1/2 to 2P3/2','10.969 GHz','constant reactance, opposite signs in the arms: 10.944 (10.969 with the magnet\'s load). A plain coil to ground: 29.19 (2S to 2P). With a part that turns the spin in step the coil passes too','consistency, tells a part with the half unit from one without','../step1/weight_as_a_part.py'),
 ('T14','tau weight from electron and muon, all at rest','1776.93 +- 0.09 MeV','1776.969 (three balanced phases on a common level that equals their rms). At one common rate it is 0.17 % off','compression candidate. No reason yet, so by step 3\'s frozen lines no setting is saved. Whether a fit counts without a reason is Grant\'s call','Koide 1981, 1982; hep-ph/0505220; ../step3/'),
 ('T14b','first quark angle from the down and strange weights','0.2243 +- 0.0009','0.2194 +- 0.0011: the TANGENT is sqrt(down/strange), the sine is less. (0.2188 +- 0.0018 in 0.2.1 took the tables\' 90 % ranges for one uncertainty)','compression candidate, 3.6 uncertainties off, 2.0 to 6.6 by source: a first approximation at best','Gatto, Sartori, Tonin 1968; ../step3/angles.py, after_check.py'),
 ('T15','sin^2 of the first neutrino angle from the third','0.3036 +- 0.0064','0.3180 (one mode locked to Clarke\'s alpha)','compression candidate, 2.3 uncertainties off','arXiv 2609.37895; ../step3/angles.py'),
 # new in 0.3
 ('T20','a muon on the move, apparent power 29.327 times its weight: its life','64.368 +- 0.029 us (-), 64.419 +- 0.058 us (+)','64.43 us: the life at rest times apparent over reactive','consistency','CERN storage ring, Nature 268, 301 (1977)'),
 ('T21','pion: electron door over muon door; the same for a kaon','1.2327 +- 0.0023 in 10^4; 2.488 +- 0.010 in 10^5','1.2352 and 2.477, with light\'s load of -3.7 and -3.6 % borrowed (bare 1.2834 and 2.569). The left-only grip nearly shuts the light door','consistency','PDG 2026; arXiv 0707.3439; ../step2/clean_decays.py'),
 ('T22','electrons fired at protons: where the barrier bends, by the bend alone','80.62 +- 0.79 GeV','the W\'s own weight, 80.36. At 173 GeV the bend has cut the power to 1/32','consistency','arXiv 1806.01176; ../step2/after_check.py'),
 ('T23','14 kinds of clean decays through one barrier, each corrected for its known loads','each kind to 1 % or better','13 kinds within 1 %. Kaons that go to a pion are 1.8 % off, 2.8 uncertainties: one told setting (the strange tap) reads 0.2253 on one door and 0.2233 on the other. In print before, open','consistency; FAILS by step 2\'s own frozen rule','../step2/clean_decays.py, settling_check.py; arXiv 2208.11707'),
 ('T24','linked pairs of light, Bell\'s sum of four joint readings','2.82759 +- 0.00051; two superconducting circuits 30 m apart 2.0747 +- 0.0033','2.82843 with the pair\'s joint lines TOLD (four lines for two halves of two states each; they are not places). Laid out in space with nothing on it faster than light, any circuit stops at 2','consistency, told','arXiv 1506.01865; Nature 617, 265 (2023); ../step1/side_by_side.py')])
print('written', len(R), 'particles')
