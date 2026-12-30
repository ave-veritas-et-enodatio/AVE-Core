# Audit: cited papers and measured bounds (key lit-bounds), 2026-12-23

Scope: 61 notes (63 minus the published-results prereg and result). Extraction: citations.md (grep hits plus source table).
Count: 145 distinct items listed (69 source rows, 76 recalled/standard names). 65 source rows checked against content
(or recomputed), 4 rows existence only, 76 not checked. No invented paper and no fabricated number was found among those checked.

## Findings
F1 (medium) centre-of-energy-and-virtual-neutral note line 142: "Dirac ... jitters ... with an amplitude equal to the reduced Compton
  wavelength, which is l_node". The quoted words are on the encyclopaedia page, but the standard Dirac amplitude is hbar/2mc, half that.
  flywheel note line 135 gives hbar/2mc. The two notes disagree. The note's "spread over about l_node" rests on the Darwin RMS
  0.87 l_node, so it survives.
F2 (low) vacuum-voxel-hardware note line 266: mu->e gamma "below about 4e-13" (from memory). MEG II 2025 (arXiv:2504.15711): <1.5e-13. Still true, stale.
F3 (low) spin-one-half prereg line 185 / result 308: VIP-2 4.2e-29 is the 2017 first run (99.7% CL); VIP-2 2022 preliminary 4.3e-30 (90% CL). Not wrong as a bound; superseded.
F4 (low) kill-tests note line 316: "LEP speed limits dv/c below 6e-12". Hohensee: -5.8e-12 <= k_tr-(4/3)c_e <= 1.2e-11; the LEP (no Cherenkov) side is 1.2e-11,
  the 5.8e-12 side comes from Tevatron photon stability. Line 141 ("10^-11") is consistent. Order-of-magnitude grain bound unchanged.
F5 (low) back-reaction note line 50: "Boyer's review disputes how far that result reaches, since the plunging orbits are relativistic."
  As returned by the fetch tool, the relativity remark is aimed at the 1982 Claverie-Soto nonrelativistic analysis; on Nieuwenhuizen-Liska he says more work is needed.
  Summariser-mediated, weak.
F6 (low) CHARTER line 224-225: tau mass 1776.86(12) MeV (from memory, flagged); PDG now 1776.93(9). The what-law prereg uses the new value.

## Sources (status, claim, URL)
# status	source / claim	how (URL)
OK	LHAASO 2024 E_QG2>6e-8 E_Pl, 95%, PRL 133 071501	arxiv.org/abs/2402.06009
OK	Altschul 2009 LEP synchrotron <5e-15	arxiv.org/abs/0905.4346
SLIP(F4)	Hohensee 2009 -5.8e-12..1.2e-11	arxiv.org/pdf/0904.2031
OK	HESS 2024 0.3-40 TeV PRL 133 221001	arxiv.org/abs/2411.08189
OK	PVLAS (12+-17)e-23 at 2.5 T; QED 2.5e-23	arxiv.org/abs/2005.12913
OK	A_e=1.32e-24, n_par 7, n_perp 4	arxiv.org/pdf/2005.12913
OK	ATLAS 59 events, 12+-3, 8.2 sigma	arxiv.org/abs/1904.03536
OK	Ellis-Mavromatos-You Born-Infeld >~100 GeV	arxiv.org/abs/1703.08450
OK	Borexino tau>6.6e28 yr 90%	arxiv.org/abs/1509.01223
OK	Wei 2019 xi<5.2e-17, <1.0e-16	arxiv.org/pdf/1905.03413
OK	Stecker 2011 2.4e-15	arxiv.org/abs/1102.2784
OK	PDG photon mass <1e-18 eV Ryutov 2007	pdglive.lbl.gov/view/S000M
OK	VIP-2 4.2e-29 (2017); superseded(F3)	arxiv.org/pdf/1705.02165 ; arts.units.it ncc12394.pdf
OK	Jersak-Neuhaus-Pfeiffer Villain beta_c 0.6424(9),0.6438(1)	arxiv.org/pdf/hep-lat/9909084
OK	beta_c=1.0111331(21), weak first order, beta=1/e^2	arxiv.org/pdf/hep-lat/0503024
OK	Nagel 2015 9.2+-10.7e-19	arxiv.org/abs/1412.6954
OK	GW170817 -3e-15..+7e-16	arxiv.org/abs/1710.05834
OK	MICROSCOPE -1.5+-2.3+-1.5e-15	arxiv.org/pdf/2209.15487
OK	Cassini gamma-1=(2.1+-2.3)e-5	ui.adsabs.harvard.edu/abs/2003Natur.425..374B
OK	Pace et al alpha_QSI >10x, PRL 127 117205	arxiv.org/abs/2009.04499
OK	Castelnovo-Moessner-Sondhi	arxiv.org/abs/0710.5515
OK	Mikhaliuk-Shnir 2602.12210 Derrick paraphrase	arxiv.org/pdf/2602.12210
OK	Fan et al g/2	arxiv.org/abs/2209.13084
OK	Roussy 2023 |de|<4.1e-30 90%	arxiv.org/pdf/2212.11841
OK	Planck 2018 four values	arxiv.org/abs/1807.06209
OK	DESI DR2 3.1, 2.8-4.2 sigma	arxiv.org/abs/2503.14738
OK	CODATA 2022 alpha,G,m_e,mu ratio,m_mu,lambda_C,mu0,Z0,r_p	scipy.constants 1.18.1 (library copy); pdglive S016CR
OK	tau 1776.93+-0.09	pdglive.lbl.gov/view/S035M
OUTDATED(F6)	tau 1776.86(12) in charter, from memory	pdglive.lbl.gov/view/S035M
OK	L3 heavy lepton >100.8 GeV 95%	pdglive.lbl.gov/view/S025MS
OK	Barut formula: tau 1786.08 MeV (formula recomputed; paper not read)	arithmetic
OK	Koide relation 206.754 (recomputed)	arithmetic
OK	hep-ph/0608150 3^{n/4}(4pi)^{1+n}	arxiv.org/pdf/hep-ph/0608150
OK	Bezginov 1057.8298(32) MHz	indico.global 1007.full.pdf
OK	alpha^-1(MZ)=127.955+-0.010 (PDG 2019 as stated)	pdg.lbl.gov/2019 rev-standard-model
OK	Biskupek Gdot/G (-5.0+-9.6)e-15	arxiv.org/abs/2012.12032
OK	Levin-Wen hep-th/0507118 quotes	arxiv.org/pdf/hep-th/0507118
OK	Levin-Wen cond-mat/0302460 (biblio; quote not compared)	arxiv.org/abs/cond-mat/0302460
OK	Hermanns-Trebst quote	arxiv.org/abs/1401.7678
OK	Chang et al 1611.07925 (title/abstract)	arxiv.org/abs/1611.07925
OK	Bradlyn quote	arxiv.org/pdf/1603.03093
OK	Tsuchiizu levels, PRB 94 195426	arxiv.org/abs/1609.09762
OK	Nieuwenhuizen-Liska quote	arxiv.org/abs/1502.06856
PARTIAL(F5)	Boyer review statements	arxiv.org/pdf/1903.00996
OK	Costa et al 1109.1019 quote	arxiv.org/pdf/1109.1019
OK	Costa-Natario disk, Moller radius	arxiv.org/pdf/1410.6443
OK	Goldhaber 1976 abstract	doi.org/10.1103/PHYSREVLETT.36.1122
OK	Milton eqs 2.3, 2.4	arxiv.org/pdf/hep-ex/0602040
OK	Flach-Kladko-MacKay quote	arxiv.org/abs/patt-sol/9701003
OK	Shin-Bowick-Xing tetrahedron / great circle	arxiv.org/pdf/0712.4012
OK	Koning 132/132/96, never lowest	arxiv.org/pdf/1502.03742
OK	Lopez-Leon Nat Phys 2011	nature.com/articles/nphys1920
OK	Arkus et al n<=9, 262, 3 packings	arxiv.org/pdf/1011.5412
OK	Sloane et al 31.8279 tetrakis square antiprism	scispace.com pdf
OK	Delgado-Friedrichs five regular nets, srs only 3-coordinated	yaghi.cchem.berkeley.edu actacrystA03
OK	Fradkin-Shenker "generally present"	link.aps.org/doi/10.1103/PhysRevD.19.3682
OK	Fazio-van der Zant	arxiv.org/abs/cond-mat/0011152
OK	Xiao-Chang-Niu (title)	arxiv.org/abs/0907.2021
OK	Vool-Devoret (title)	arxiv.org/abs/1610.03438
OK	Unzicker screw dislocation contraction, Frank 1949	arxiv.org/pdf/gr-qc/0011064
WRONG(F1)	Zitterbewegung amplitude = reduced Compton wavelength	en.wikipedia Zitterbewegung; arxiv.org/pdf/2506.20857
OK	Fine-structure page Darwin quotes	en.wikipedia.org/wiki/Fine_structure
OK	Wikipedia tests of relativity: Rogers, Meyer, Bertozzi, SLAC	en.wikipedia.org
OUTDATED(F2)	mu->e gamma <4e-13	arxiv.org/pdf/2504.15711
OK	Dirac 1962 membrane ~quarter of muon mass	arxiv.org/pdf/hep-th/9610239
WEAK	Laub 1995 exists (search title only)	WebSearch
WEAK	Grangier-Roger-Aspect 1986 exists (search title only)	WebSearch
WEAK	Guth 1980, DeGrand-Toussaint 1980 exist (search titles)	WebSearch
WEAK	Weisskopf 1939, Derrick 1964 exist (search titles)	WebSearch

## Method and limits
WebFetch returns a small model's answer about a (often stored) copy of the page, not raw text; quotes compared that way are weaker than a direct read.
The fetch budget ran out at the end (Ingold-Nazarov not fetched). CODATA values compared with scipy 1.18.1's table, not the NIST chart.
Theorem conditions looked at: Derrick (holds as stated), Nielsen-Ninomiya (as stated), no deeper review.
