from pathlib import Path
import csv,hashlib,json
R=Path("orca_rss"); A=Path("allyl_capture"); S=Path("s4jobs/decks")
def mirror(source,dest):
    dest.mkdir(exist_ok=True)
    data=json.loads((source/"manifest.json").read_text())
    for k,v in data["species"].items():
        b=(source/k/"job.inp").read_bytes()
        assert v["input_sha256"]==hashlib.sha256(b).hexdigest()
        s=b.decode().replace("def2-TZVPD","def2-SVP").replace("DEFGRID3","DEFGRID2")
        s=s.replace("%maxcore 950","%maxcore 750")
        v["model"]="ORCA 6.1.1 / wB97M-V/def2-SVP RIJCOSX CPCM water";v["grid"]="DEFGRID2"
        p=dest/k/"job.inp";p.parent.mkdir(exist_ok=True)
        p.write_text(s);v["input_sha256"]=hashlib.sha256(p.read_bytes()).hexdigest()
    (dest/"manifest.json").write_text(json.dumps(data,indent=2)+"\n")
    return list(data["species"])
rss=Path("orca_rss_svp");r=mirror(R,rss)
D=Path("s4jobs/decks_svp"); D.mkdir(exist_ok=True)
s=[]
for item in csv.DictReader((S/"manifest.csv").open()):
    if item["profile"]!="tz_grid3":continue
    p=S/item["input"];b=p.read_bytes()
    assert item["input_sha256"]==hashlib.sha256(b).hexdigest()
    q=D/"svp_grid2"/item["tag"]/"job.inp"
    q.parent.mkdir(exist_ok=True,parents=True)
    q.write_text(b.decode().replace("def2-TZVPD","def2-SVP").replace("DEFGRID3","DEFGRID2").replace("%maxcore 1500","%maxcore 750"))
    item.update(profile="svp_grid2",grid="DEFGRID2",basis="def2-SVP",input=str(q.relative_to(D)),input_sha256=hashlib.sha256(q.read_bytes()).hexdigest())
    s.append(item)
with (D/"manifest.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(s[0]));w.writeheader();w.writerows(s)
(D/"reactions.json").write_bytes((S/"reactions.json").read_bytes())
pilot=["AC","AA_tail2","AA_AC2_O5","AC_vertical_semianion","AA_tail2_vertical_radical"]
allyl=json.loads((A/"manifest.json").read_text())["species"]
rfirst="DA_SQ LEUCO_SQ DA LEUCO AC DOQ CysSSH CysSSH_rad CysSSH_adduct H2S3 H2S3_rad H2S3_adduct H2S2 H2S2_rad H2S2_adduct H2S H2S_rad H2S_adduct".split()
prior="AA_tail3 AA_tail3_vertical_radical AA_AC3_O5 AA_tail1 AA_tail1_vertical_radical AA_AC1_O5 PP_tail2 PP_tail2_vertical_radical PP_AC2_O5".split()
js=[]
def add(root,ks):
    for k in ks:
        p=str(root/k)
        if p not in js:js.append(p)
add(A,prior[:3]);add(rss,rfirst[:9])
add(A,prior[3:]);add(rss,rfirst[9:])
add(A,[k for k in allyl if k not in pilot])
add(rss,r)
add(D/"svp_grid2",["AA_tail3","AA_tail4","AA_Cys1","AA_Cys2"]+[x["tag"] for x in s])
assert all((Path(k)/"job.inp").is_file() for k in js)
Path("lowdisk_runlist.txt").write_text("\n".join(js)+"\n")
print(f"Queued {len(js)} serial jobs after the five existing allyl pilot entries.")
