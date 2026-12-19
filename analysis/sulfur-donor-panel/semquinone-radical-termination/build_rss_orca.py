import hashlib, json
from pathlib import Path
from collections import Counter
R=Path("pbe");O=Path("orca_rss");tags={}
channels=[]
for s in ("H2S","H2S2","H2S3","CysSSH","MeSSH","DHLA"):
    for radical,reduced,quinone in (("DA_SQ","DA","DOQ"),("LEUCO_SQ","LEUCO","AC")):
        cases=[("HAT relocation",[s,radical],[s+"_rad",reduced]),("two radicals to quinone + sulfur hydride",[s+"_rad",radical],[s,quinone])]
        if radical=="LEUCO_SQ" and (R/"geom"/(s+"_adduct.xyz")).exists():cases.append(("C4 conjugate",[s+"_rad",radical],[s+"_adduct"]))
        for reaction,l,r in cases:
            for t in l+r:
                if t in tags:continue
                x=R/"geom"/(t+".xyz");m=json.loads(x.with_suffix(".json").read_text())
                raw=x.read_bytes(); a=raw.decode().splitlines();xyz=[line.split()[:4] for line in a[2:2+int(a[0])]]
                assert len(xyz)==int(a[0])
                methods={"model":"ORCA 6.1.1 / wB97M-V/def2-TZVPD RIJCOSX CPCM water","grid":"DEFGRID3","threads":1,"charge":m["charge"],"spin":m["spin"],"geometry_sha256":hashlib.sha256(raw).hexdigest(),"formula":dict(Counter(z[0] for z in xyz))}
                i=f"! wB97M-V def2-TZVPD def2/J RIJCOSX TightSCF DEFGRID3 CPCM(Water) SP NoAutoStart\n%maxcore 950\n%pal nprocs 1 end\n* xyz {m['charge']} {m['spin']+1}\n"+"\n".join(" ".join(z) for z in xyz)+"\n*\n"
                path=O/t/"job.inp";path.parent.mkdir(parents=True,exist_ok=True);path.write_text(i);methods["input_sha256"]=hashlib.sha256(path.read_bytes()).hexdigest();tags[t]=methods
            mass=lambda keys:sum((Counter(tags[t]["formula"]) for t in keys),Counter())
            q=lambda keys:sum(tags[t]["charge"] for t in keys)
            assert mass(l)==mass(r) and q(l)==q(r)
            channels.append(dict(sulfur=s,target=radical,channel=reaction,left=l,right=r))
(O/"manifest.json").write_text(json.dumps(dict(species=tags,channels=channels),indent=2)+"\n")
