import subprocess, re, sys
P="/home/user/parent-archive/parent.git"; C="/home/user/ave-veritas-et-enodatio/ave-core"
def meta(repo, rev):
    return subprocess.run(["git","-C",repo,"show","-s","--format=%h|%ad|%an|%s","--date=short",rev],capture_output=True,text=True).stdout.strip()[:120]
def files_changed(repo, rev):
    out=subprocess.run(["git","-C",repo,"show","--format=","--name-only",rev],capture_output=True,text=True).stdout.split("\n")
    return [f for f in out if f.endswith((".tex",".py",".md",".txt"))]
def find(repo, rev, needle, path=None, maxhits=3, flags=0):
    paths=[path] if path else files_changed(repo, rev)
    hits=[]
    for p in paths:
        r=subprocess.run(["git","-C",repo,"show",f"{rev}:{p}"],capture_output=True,text=True,errors="replace")
        if r.returncode: continue
        for i,l in enumerate(r.stdout.split("\n"),1):
            if re.search(needle,l,flags):
                hits.append((p,i,l.strip()))
    return hits
Q=[
 # (label, repo, rev, needle, path)
 ("P1 9Feb formula",P,"542e271",r"alpha\^\{-1\} = \\frac\{Z_\{node\}\}",None),
 ("P2 Z0/2RK",P,"89d0435",r"Z_0\}\{2 R_K\}",None),
 ("P2 4pi3 first",P,"89d0435",r"4\\pi\^3 \+ \\pi\^2 \+ \\pi",None),
 ("P2 packing eff",P,"89d0435",r"sqrt\{18\}",None),
 ("P3 ansatz/numerology",P,"0d550cf",r"numerology|Geometric Ansatz|eta_\{FCC\}",None),
 ("P4 heuristic ansatz",P,"f9b7780",r"heuristic geometric ansatz",None),
 ("P4 137.036304",P,"68e48b1",r"137\.036304",None),
 ("P4 circuit topology",P,"68e48b1",r"Numerology",None),
 ("P6 kappa 0.433",P,"c1e2860",r"0\.433",None),
 ("P6 hbar_AVE",P,"c1e2860",r"hbar_\{AVE\}|E_\{sat\} \\cdot t_\{tick\}",None),
 ("P7 first 8pi alpha",P,"6fdccf8",r"8\\pi\\alpha",None),
 ("P7 tautology note",P,"d7b0c61",r"Tautology|One-Parameter",None),
 ("P8 kappa formula",P,"3840b7b",r"0\.433|equiv 8\\pi\\alpha|Over-Braced",None),
 ("P9 0.3068",P,"791d35cd",r"0\.3068",None),
 ("P10 rigidity percolation",P,"7521387",r"Rigidity Percolation|p_c / 8\\pi|natively derive","manuscript/chapters/00_derivations/01_fundamental_axioms.tex"),
 ("P11 script",P,"33f1ef4",r"sphere_vol|derived_inverse_alpha = |z >= 2\.4","scripts/derive_alpha_m4_pro.py"),
 ("P11 boinc",P,"33f1ef4",r"Project Goal|Analytically derive","docs/boinc_deployment_guide.md"),
 ("P11 0.183 lit",P,"33f1ef4",r"0\.183|p_c / 8\*pi|p_c / \(8","scripts/simulate_rigidity_percolation.py"),
 ("P12 three-parameter",P,"b10eb5b",r"Three-Parameter|p_c / 8\\pi",None),
 ("P13 eliminating",P,"4bee2b2",r"Eliminating the Fine-Structure",None),
 ("P14 EMT reframing",P,"5da1774",r"not the rigidity threshold itself|10 ?z_0 - 12|51\.25",None),
 ("P15 derives",P,"3392d13",r"explicitly derives|8\\pi/p_c|alpha \\equiv p_c",None),
 ("P16 exact by calibration",P,"9538144",r"exact by calibration",None),
 ("P17 three calibration inputs",P,"83a6f99",r"three calibration inputs",None),
 ("P18 FCC",P,"bc301f0",r"selects body-centred|sqrt\{2\}\}\{6\} \\approx 0\.7405","manuscript/backmatter/03_geometric_inevitability.tex"),
 ("P18 N_PHI_PACK",P,"bc301f0",r"N_PHI_PACK","src/ave/core/constants.py"),
 ("P22 P_C const",P,"deba5ed",r"P_C: float",None),
 ("P23 emerges",P,"d5846ff",r"emerges as the required geometric packing",None),
]
for lab,repo,rev,needle,path in Q:
    print(f"## {lab} :: {meta(repo,rev)}")
    hs=find(repo,rev,needle,path)
    if not hs: print("   !! NO HIT")
    for p,i,l in hs[:6]:
        print(f"   {p}:{i}: {l[:230]}")
