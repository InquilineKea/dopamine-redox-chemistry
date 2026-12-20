from pathlib import Path
import csv, hashlib,json
D=Path("thiol-controls");R=D/"orca-inputs";R.mkdir(exist_ok=True)
ref=json.loads((D/"ref/results.json").read_text())
opt={}
for a in csv.DictReader((D/"samples/conformers.csv").open()):
 if a["status"]=="distinct_minimum":
  if a["species"] not in opt or float(a["energy_Eh"])<float(opt[a["species"]]["energy_Eh"]):opt[a["species"]]=a
out={}
for c in csv.DictReader((D/"thiol_control_comparison.csv").open()):
 if c["status"]!="accepted":continue
 for s in (c["left"]+" + "+c["right"]).split(" + "):
  if s in out:continue
  if s in ref and ref[s]["status"]=="accepted":f=D/"ref"/(s+".xyz");r=ref[s]
  else:r=opt[s];f=D/"samples"/r["path"]
  a=f.read_bytes();assert hashlib.sha256(a).hexdigest()==r["geometry_sha256"]
  lines=a.decode().splitlines(); n=int(lines[0]);coords=[" ".join(b.split()[:4]) for b in lines[2:2+n]]
  q=int(r["charge"]);spin=int(r["spin"]);assert spin==0
  prefix="! wB97M-V def2-SVP def2/J RIJCOSX TightSCF DEFGRID2 CPCM(Water) SP NoAutoStart\n%maxcore 750\n%pal nprocs 1 end\n"
  dest=R/s;dest.mkdir(exist_ok=True);p=dest/"job.inp"
  p.write_text(prefix+f"* xyz {q} 1\n"+"\n".join(coords)+"\n*\n")
  out[s]=dict(net_charge=q,spin_multiplicity=1,source_geometry_sha256=r["geometry_sha256"],deck_sha256=hashlib.sha256(p.read_bytes()).hexdigest())
(R/"manifest.json").write_text(json.dumps(out,indent=2)+"\n")
print(len(out),"distinct closed-shell DFT endpoint decks staged; none submitted")
