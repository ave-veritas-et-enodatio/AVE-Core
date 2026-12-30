import subprocess, re, sys
P="/home/user/parent-archive/parent.git"; C="/home/user/ave-veritas-et-enodatio/ave-core"
def meta(repo, rev):
    return subprocess.run(["git","-C",repo,"log","-1","--no-textconv","--format=%h|%ad|%an|%s","--date=short",rev],capture_output=True,text=True).stdout.strip()[:120]
def files_changed(repo, rev):
    out=subprocess.run(["git","-C",repo,"diff-tree","--no-commit-id","--name-only","-r","--root",rev],capture_output=True,text=True).stdout.split("\n")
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
 ("P2 Z0/2RK",P,"89d0435",r"Z_0\}\{2 R_K\}",None),
 ("P2 4pi3 first",P,"89d0435",r"4\\pi\^3 \+ \\pi\^2 \+ \\pi",None),
 ("P2 packing eff",P,"89d0435",r"sqrt\{18\}",None),
 ("P4 137.036304",P,"68e48b1",r"137\.036304",None),
 ("P4 circuit topology",P,"68e48b1",r"Numerology",None),
 ("P8 kappa formula",P,"3840b7b",r"0\.433|equiv 8\\pi\\alpha|Over-Braced",None),
 ("P15 derives",P,"3392d13",r"explicitly derives|8\\pi/p_c|alpha \\equiv p_c",None),
 ("P17 three calibration inputs",P,"83a6f99",r"three calibration inputs",None),
 ("P22 P_C const",P,"deba5ed",r"P_C: float",None),
 ("P4b 137.036304",P,"f208800",r"137\.036304",None),
 ("P4c 137.036304",P,"db3487c",r"137\.036304|Fermionic|halves",None),
 ("P4d numerology->circuit",P,"2505d87",r"Numerology",None),
 ("P15b table",P,"3392d13",r"0\.00",  "manuscript/backmatter/02_full_derivation_chain.tex"),
 ("P15c f00cb33",P,"f00cb33",r"EM coupling",None),
]
for lab,repo,rev,needle,path in Q:
    print(f"## {lab} :: {meta(repo,rev)}")
    hs=find(repo,rev,needle,path)
    if not hs: print("   !! NO HIT")
    for p,i,l in hs[:6]:
        print(f"   {p}:{i}: {l[:230]}")
