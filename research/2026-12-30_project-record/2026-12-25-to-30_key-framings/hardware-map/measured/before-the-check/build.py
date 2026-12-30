"""Writes lines-as-measured.tsv: the spec's lines as readings. In force since 15:40Z on December 30, 2026 (Grant's card tap). By a Claude.
between: read = the meter shows it (a count, a time, a beat, an angle, or a ratio of those)
         formula = one textbook formula turns the reading into the number
         fit = a whole model of known physics is fitted to many readings
compare: within = value and error; below / above = a limit; target = what the form or known physics asks for"""
import csv, sys, os
P='https://pdg.lbl.gov/2026/tables/rpp2026-sum-%s.pdf'
GAU,LEP,BAR=P%'gauge-higgs-bosons',P%'leptons',P%'baryons'
CON='https://pdg.lbl.gov/2026/tables/rpp2026-conservation-laws.pdf'
AST='https://pdg.lbl.gov/2026/reviews/rpp2026-rev-astrophysical-constants.pdf'
NIST='https://www.physics.nist.gov/cuu/pdf/wall_2022.pdf'
R=[]
def add(line,id,reading,value,em,ep,unit,compare,target,between,kind,sets,where,source,note=''):
    R.append(dict(line=line,id=id,reading=reading,value=value,err_minus=em,err_plus=ep,unit=unit,compare=compare,target=target,
                  between=between,form_or_value=kind,sets_or_follows=sets,where_it_was_read=where,source=source,note=note))
# 1 lossless
add(1,'old_light_lost','share of the oldest light that is gone, whole quanta, any color alike, and none given back',3e-4,'','','1','below',0,'formula','form','none lost',
    '13.8e9 years, 1.3e26 m; waves of 1e-6 m at the start and 1e-3 m now','https://export.arxiv.org/abs/1301.1312','the oldest light is black and not gray. The paper asks if light thins out as geometry says and has 1e-4 with the temperature held; 3e-4 by hand if the temperature may shift along (by_hand.py). A loss that picks colors shows as well. A slow drain of each quantum would look like growth and is not covered')
add(1,'old_light_curve','how far the oldest light strays from a black body, rms of the peak',5e-5,'','','1','below',0,'formula','form','none added','same light','https://www.arxiv.org/abs/astro-ph/9605054')
add(1,'lone_electron','jumps of one electron in a trap in 7.4 days, as a rate',4.33e-6,'','','1/s','below',0,'read','form','none handed out','a step of 148 GHz, 6e-4 eV','https://arxiv.org/pdf/2208.06519','90 percent limit, no jump seen. It sat in its lowest state, so it tests handing out and not loss')
# 2 light
add(2,'ohms','ohms of empty space',376.730313412,5.9e-8,5.9e-8,'ohm','within','','formula','value','sets 1/137','charges far from each other, soft light',NIST,'by hand, mu0 times c')
add(2,'two_waves','how many waves a warm black body sends its heat out in',1.9998,3e-4,3e-4,'1','within',2,'formula','form','a count','water that freezes, 273 K','https://scilit.com/publications/d778de7f26308faabd2ec887203abe1d','by hand from sigma = 5.66967(76)e-8 W/m2K4')
add(2,'one_pace_colors','light of 1e12 eV against soft light, pace',8.2e-18,'','','1','below',0,'formula','form','one pace','one burst, 2e9 light years or so','https://arxiv.org/abs/2402.06009v3','by hand from 10 Planck energies, if the miss grows in step with the energy; 95 percent')
add(2,'light_weight','weight of light',1e-18,'','','eV','below',0,'formula','form','a nought','the Sun\'s wind',GAU,'also line 6: with a weight, a voltage would count by itself')
add(2,'ohms_near_mass','how the ohms move with gravity\'s offset, for one full unit',4e-12,'','','1','below',0,'formula','form','a nought','in orbit round the Earth','https://arxiv.org/abs/2209.15487v1','test 12, from two metals that fall alike')
# 3 no preferred frame
add(3,'turn_light_clock','change of a light clock\'s beat when it is turned',9.2e-19,10.7e-19,10.7e-19,'1','within',0,'read','form','a nought','microwaves in sapphire, a year on the turning Earth','https://arxiv.org/abs/1412.6954','95 percent')
add(3,'turn_electrons','a favored direction for electrons',1e-21,'','','1','below',0,'formula','form','a nought','two ion clocks for half a year; beats alike to 1e-18','https://arxiv.org/abs/1809.10742','in the range of 1e-21, by the parameter. Light and electrons side by side: top_speeds')
add(3,'top_speeds','light\'s pace against the top speed of electrons',1.1e-19,'','','1','below',0,'formula','form','a nought','the Crab\'s cloud, light of 1.1e15 eV','https://arxiv.org/abs/2204.02956','by hand: the electrons have at least the 1.1e15 eV of the light they push up, and their weight squared over twice that energy squared is 1.1e-19. Added 16:31Z on December 30, asked for by the check')
add(3,'fast_ions','how far a fast ion\'s slower beat misses the right factor 1.0625',1.5e-9,2.3e-9,2.3e-9,'1','within',0,'read','form','a nought','0.338 of light\'s speed','https://ar5iv.labs.arxiv.org/html/1409.7951')
add(3,'fast_muons','how far a fast muon\'s longer life misses the right factor 29.327',1e-3,'','','1','below',0,'formula','form','a nought','0.9994 of light\'s speed, 64.4 us in a ring','https://arxiv.org/pdf/1508.02339')
add(3,'gravity_rest_2','a state of rest in gravity, by the axes of two lone neutron stars that hold still',1.6e-9,'','','1','below',0,'fit','form','a nought','two lone neutron stars, offset 0.2','https://arxiv.org/pdf/1307.2552','the second of the two usual measures (alpha 2). Called the first by mistake until 16:12Z on December 30. The first one is known to some 4e-5 (arXiv 1209.5171)')
# 4 whole charge
add(4,'atoms_neutral','charge of a proton and an electron together',1e-21,'','','e','below',0,'read','form','a nought','everyday matter',CON)
add(4,'neutron_neutral','charge of a neutron',-0.2e-21,0.8e-21,0.8e-21,'e','within',0,'read','form','a nought','slow neutrons',CON)
add(4,'loose_thirds','loose parts of a charge for each proton or neutron',1.17e-22,'','','1','below',0,'read','form','a nought','70.1 mg of oil in drops','https://pdg.lbl.gov/encoder_listings/s027.pdf')
add(4,'electron_life','how long an electron lasts',6.6e28,'','','yr','above','','read','form','never ends','a tank of liquid deep underground',LEP,'90 percent')
# 5 two turns, never two alike
add(5,'two_turns','degrees until a neutron\'s wave is home again',704,38,38,'degrees','within',720,'formula','form','two turns','slow neutrons in a magnet','https://arxiv.org/pdf/1407.2526','a neutron. For an electron it is textbook')
add(5,'never_alike','chance that a new electron crowds in where two sit',2e-43,'','','1','below',0,'formula','form','a nought','copper','https://www.eurekalert.org/news-releases/1115304')
# 6 only differences
add(6,'sun_depth','how 1/137 moves with the depth in the Sun\'s pull, for one full unit',-2.4e-9,3.0e-9,3.0e-9,'1','within',0,'read','form','a nought','clocks of one ion on the Earth\'s way round the Sun','https://arxiv.org/pdf/2301.03433','four times sharper than the one before, 1.4(1.1)e-8 (2010.06620). Swapped 16:31Z on December 30, asked for by the check')
add(6,'dark_level','the level that space\'s growth shows',5.24e-10,0.14e-10,0.14e-10,'J/m3','within','','fit','value','sets dark energy','the last 10 billion years or so',AST,'5.83(16)e-30 g/cm3. Leans on Einstein\'s law of growth and on a level that stays')
# 7 weight and motion
add(7,'electron_weight','weight of an electron at rest',9.1093837139e-31,2.8e-40,2.8e-40,'kg','within','','formula','value','sets the electron\'s weight','one ion in a trap',NIST,'8.1871e-14 J')
add(7,'flash_for_weight','energy of a flash against the weight that went',4e-7,'','','1','below',0,'read','form','a one','silicon and sulfur nuclei','https://www.nist.gov/node/399321')
# 8 hydrogen and the magnet
add(8,'hydrogen_line','hydrogen\'s sharpest line',2466061413187035,10,10,'Hz','within','','read','value','follows from 1/137 and the electron\'s weight','a cold beam','https://arxiv.org/pdf/1107.3101','10.2 eV')
add(8,'magnet','an electron\'s magnet over double the plain one',1.00115965218059,1.3e-13,1.3e-13,'1','within','','read','value','follows from 1/137','one electron in a trap','https://arxiv.org/abs/2209.13084')
# 9 gravity
add(9,'fall_alike','titanium against platinum, how they fall',-1.5e-15,2.7e-15,2.7e-15,'1','within',0,'read','form','a nought','a satellite round the Earth','https://arxiv.org/abs/2209.15487v1','errors 2.3 and 1.5 put together')
add(9,'clocks_up','clocks up and down in the Earth\'s pull, miss of the right share',4.5e-5,3.1e-5,3.1e-5,'1','within',0,'read','form','a one','two satellites on stretched orbits','https://arxiv.org/pdf/1812.09161')
add(9,'light_late','radio past the Sun, miss of twice the offset',2.1e-5,2.3e-5,2.3e-5,'1','within',0,'formula','form','a two','a spacecraft behind the Sun','https://ui.adsabs.harvard.edu/abs/2003Natur.425..374B/abstract')
add(9,'dragged_gyro','how the turning Earth drags a gyroscope along',-37.2,7.2,7.2,'mas/yr','within',-39.2,'formula','form','follows from the law','642 km up','https://arxiv.org/abs/1105.3456')
add(9,'pulsar_loss','two pulsars\' loss to gravity\'s waves, miss of the right rate',1.3e-4,'','','1','below',0,'fit','form','follows from the law','2.45 hours round each other, 16 years','https://arxiv.org/abs/2112.06795','95 percent')
add(9,'gravity_pace','gravity\'s waves against light, pace',0,3e-15,7e-16,'1','within',0,'formula','form','a nought','130 million light years, 1.74 s apart','https://arxiv.org/abs/1710.05834','if both set out within some 10 s')
add(9,'gravity_two_waves','sideways waves of gravity against push-pull ones, powers of ten in their favor',20.8,0.1,0.1,'log10','above',0,'fit','form','two waves','the same signal','https://arxiv.org/pdf/1811.00364','20.81 against one other kind, 23.09 against the second. It compares pure kinds, so a mix isn\'t excluded')
# 10 links
add(10,'bell_electrons','matching score of two electrons, a plan ends at 2',2.42,0.20,0.20,'1','above',2,'read','form','2.828 at the most','1.3 km apart','https://arxiv.org/abs/1508.05949')
add(10,'bell_chips','the same of two chips',2.0747,0.0033,0.0033,'1','above',2,'read','form','2.828 at the most','33 m apart','https://pmc.ncbi.nlm.nih.gov/articles/PMC10172133/','a kind that scores above 2.828 misses, too')
add(10,'bell_light','the same of light',2.37,0.09,0.09,'1','above',2,'read','form','2.828 at the most','1203 km apart','https://arxiv.org/abs/1707.01339','most pairs never arrive, so it also needs a fair sample. Electrons and chips carry the line')
# 11 weak force
add(11,'muon_life','how long a muon lasts',2.1969811e-6,2.2e-12,2.2e-12,'s','within','','read','value','sets the 174 GeV','at rest',LEP)
add(11,'one_sided','how one-sided a muon\'s end is: its turning times its pull to one side',1.00084,0.00069,0.00168,'1','within',1,'fit','form','a one','muons from pions at rest','https://arxiv.org/abs/1104.3632','1.00084 +-0.00029 (chance) +0.00165 -0.00063 (rest). Swapped 16:31Z on December 30, asked for by the check: the number before, 1.0018 (+0.0016, -0.0007), lies 2.6 errors above the most there can be, so nothing could have passed it')
add(11,'no_second_w','weight of a second W for the other half',4700,'','','GeV','above','','fit','form','none seen','protons on protons, 13 TeV','https://arxiv.org/pdf/2112.03949','4.7 to 5.4 TeV, if it grips as hard as the first')
add(11,'no_twin','weight of a heavy twin of the electron',320,'','','GeV','above','','fit','form','none seen','protons on protons, 13 TeV','https://arxiv.org/abs/2411.07143v2','320 or 1220 GeV by its kind; twins that get their weight from the 174 GeV are out for another reason')
add(11,'w_weight','weight of the W',80.3625,0.0077,0.0077,'GeV','within','','fit','value','follows from 1/137, the bias and the weak share','',GAU)
add(11,'z_weight','weight of the Z',91.1879,0.0020,0.0020,'GeV','within','','fit','value','sets the weak share','',GAU)
add(11,'ripple_weight','weight of the bias\'s own ripple',125.13,0.11,0.11,'GeV','within','','fit','value','sets the ripple\'s weight','protons on protons',GAU,'one of the 26 numbers, and it had no reading. Added 16:31Z on December 30, asked for by the check')
add(11,'ripple_rate','how often that ripple is made and seen, against known physics',1.023,0.053,0.056,'1','within',1,'fit','form','a one','protons on protons, 13 TeV','https://pdgweb.lbl.gov/2026/reviews/rpp2026-rev-higgs-boson.pdf','the other experiment has 1.014 (+0.055, -0.053). Counts everything heavy that gets its weight from the bias: a fourth set of quarks and electrons is out by 5.3 errors (arXiv 1209.1101). Added 16:31Z on December 30, asked for by the check')
# 12 color
add(12,'proton_weight','weight of a proton',1.67262192595e-27,5.2e-37,5.2e-37,'kg','within','','read','value','sets color\'s strength','',NIST,'by others\' sums, with the light quarks put in')
add(12,'proton_reach','how far a proton\'s charge reaches',0.8407e-15,0.0006e-15,0.0006e-15,'m','within','','formula','value','follows','a muon round a proton',BAR)
add(12,'bursts_low','bursts of such particles for each muon pair, lower energy',2.14,0.071,0.071,'1','within',2.17,'formula','form','thirds times three colors: 2, and a little more for the push','3.65 GeV','https://arxiv.org/pdf/0903.0900v1')
add(12,'bursts_high','the same, higher energy',3.591,0.083,0.083,'1','within',3.53,'formula','form','thirds times three colors: 10/3, and a little more','10.538 GeV','https://www.arxiv.org/pdf/0706.2813')
add(12,'pion_flashes','life of a neutral pion, which ends in two flashes',8.337e-17,0.125e-17,0.125e-17,'s','within',8.39e-17,'formula','form','three colors, squared','','https://par.nsf.gov/servlets/purl/10169162','width 7.802 against 7.750 eV. Not a count of the colors by itself: if the thirds go along with the number of colors, that number drops out (hep-ph/0105258)')
add(12,'color_waves_push','how strongly color\'s waves push on each other',2.89,0.21,0.21,'1','within',3,'fit','form','3 goes with eight waves','electron and positron up to 209 GeV','https://web3.arxiv.org/pdf/hep-ex/0603011')
# 13 families and neutrinos
add(13,'muon_electron','a muon\'s weight in electrons',206.7682827,4.6e-6,4.6e-6,'1','within','','formula','value','sets the muon\'s weight','',NIST)
add(13,'tau_electron','a tau\'s weight in electrons',3477.4,0.2,0.2,'1','within','','formula','value','sets the tau\'s weight','',LEP,'by hand from 1776.93(9) MeV')
add(13,'light_neutrinos','kinds of light neutrino that a Z can end in',2.996,0.007,0.007,'1','within',3,'fit','form','three families','',LEP,'counted straight 2.92(5)')
add(13,'swap_short','way in which the first swap goes over and back, for each GeV',1014e3,10e3,10e3,'m','within','','formula','value','sets a neutrino\'s weight','the sky, reactors, beams',LEP,'by hand from 2.445(23)e-3 eV2')
add(13,'swap_long','the same for the second swap',32.6e6,0.7e6,0.7e6,'m','within','','formula','value','sets a neutrino\'s weight','the Sun, reactors',LEP,'by hand from 7.60(17)e-5 eV2')
# 14 to 16 in force since 15:40Z on December 30 (Grant's card tap)
add(14,'directions_far','directions of space and time in which gravity\'s wave thins out',3.98,0.09,0.07,'1','within',4,'formula','form','three and time','130 million light years','https://pdf.arxiv.org/pdf/1801.08160')
add(14,'directions_near','shortest way on which gravity still falls with the square',52e-6,'','','m','below','','read','form','three','a turning disk in the lab','https://arxiv.org/abs/2002.11761','a pull as strong as gravity itself is out down to 38.6 um')
add(15,'galaxies_pull','pull below which galaxies pull harder than their matter',1.20e-10,0.24e-10,0.24e-10,'m/s2','within','','formula','value','none of the 26','153 galaxies','https://arxiv.org/pdf/1609.05917','the pull at each place follows from the matter seen there')
add(16,'matter_left','protons and neutrons for each grain of light',6.04e-10,0.12e-10,0.12e-10,'1','within','','fit','value','none of the 26','the first minutes',AST)
here=os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here,'lines-as-measured.tsv'),'w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(R[0]),delimiter='\t'); w.writeheader(); w.writerows(R)
from collections import Counter
print(len(R),'readings on',len({r['line'] for r in R}),'lines;',dict(Counter(r['between'] for r in R)),dict(Counter(r['form_or_value'] for r in R)))
bad=[]
for r in R:
    assert r['source'].startswith('https://'); assert r['between'] in('read','formula','fit')
    if r['compare']=='within' and r['target']!='':
        t,v=float(r['target']),float(r['value']); er=float(r['err_plus'] if t>v else r['err_minus'])
        n=abs(t-v)/er if er else 0
        if n>2: bad.append((r['id'],round(n,1)))
print('further than two errors from their target:',bad)
print({l:sorted({r['between'] for r in R if r['line']==l}) for l in dict.fromkeys(r['line'] for r in R)})
