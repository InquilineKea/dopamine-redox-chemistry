/* Offline DOM-contract regression for evidence-map.html, with no browser dependency. */
const {readFileSync}=require("node:fs"), assert=require("node:assert/strict"), vm=require("node:vm");
const html=readFileSync(require("node:path").resolve(__dirname,"../../docs/evidence-map.html"),"utf8");
class El {
  constructor(tag){this.tag=tag;this.children=[];this.attrs={};this.dataset={};this.className="";this.textContent="";this.style={};this.hidden=false;this.classList={toggle:(name,on)=>{const s=new Set(this.className.split(/\s+/).filter(Boolean));if(on)s.add(name);else s.delete(name);this.className=[...s].join(" ")},add:name=>this.classList.toggle(name,true)}}
  append(e){this.children.push(e)}
  replaceChildren(){this.children=[]}
  setAttribute(k,v){this.attrs[k]=v}
  focus(){focused=this}
  get lastChild(){return this.children.at(-1)}
  all(){return [this,...this.children.flatMap(c=>c.all())]}
  get words(){return this.all().map(e=>e.textContent).filter(Boolean).join(" ")}
  querySelector(c){return this.all().find(e=>e.className.split(" ").includes(c.slice(1)))}
}
let focused;
const data=JSON.parse(html.match(/<script type="application\/json" id="data">([\s\S]*?)<\/script>/)[1]);
const src=html.match(/<script>\n([\s\S]*?)<\/script>/)[1];
function make(data, width){
 const els=Object.fromEntries(["data","detail","map","filters","count"].map(k=>[k,new El(k)]));
 els.data.textContent=JSON.stringify(data);
 const edges=[...html.matchAll(/<g data-edge="([^"]+)"/g)].map(m=>{const e=new El("g");e.dataset.edge=m[1];return e});
 const loc={pathname:"/docs/evidence-map.html",search:"?embed=1",hash:""};
 const win={addEventListener(){}};
 const doc={documentElement:new El("html"),createElement:k=>new El(k),getElementById:k=>els[k],querySelectorAll:s=>s==="[data-edge]"?edges:[]};
 const env={document:doc,location:loc,history:{replaceState(a,b,u){loc.hash=u.includes("#")?u.slice(u.indexOf("#")):""}},window:win,matchMedia:()=>({matches:width<=680}),URLSearchParams};
 vm.createContext(env);vm.runInContext(src,env);
 return {els,edges,loc,doc,control:text=>els.filters.children.find(c=>c.textContent===text),card:id=>els.map.all().find(c=>c.id==="card-"+id)};
}
const t=make(data,390);
assert(t.doc.documentElement.className.includes("emb"));
assert.match(html,/@media\(max-width:680px\)\{\.overview\{display:none\}/);
assert.equal(t.control("MD Ensembles"),undefined);
const cards=data.branches.map(x=>t.card(x.id));assert(cards.every(Boolean));
for(const b of data.branches){
 t.card(b.id).onclick();
 for(const label of ["What disappears","What forms","What is left behind","What was actually tested","What this does not establish"]) assert(t.els.detail.words.includes(label),b.id);
 assert.equal(t.loc.hash,"#"+b.id);
}
t.control("Experimental Evidence").onclick();t.control("Computed Endpoints").onclick();
for(const b of data.branches) assert.equal(t.card(b.id).className.includes("dim"),!b.layers.includes("verified_path"));
const hidden=data.branches.filter(b=>b.is_negative_or_retracted);
assert(hidden.every(b=>t.card(b.id).hidden));
t.control("Research checks and revisions").onclick();
assert(hidden.every(b=>!t.card(b.id).hidden));
t.control("Research checks and revisions").onclick();
assert(hidden.every(b=>t.card(b.id).hidden));
t.control("Research checks and revisions").onclick();
t.card("gstm2_c4_conjugate").onclick();
assert.equal(focused,t.els.detail);
const context=t.els.detail.all().find(x=>x.tag==="details"&&x.words.includes("[xtb_screen]"));
assert(context&&context.attrs.open===undefined);
t.els.detail.querySelector(".next").onclick();assert.notEqual(t.loc.hash,"#gstm2_c4_conjugate");
t.els.detail.querySelector(".previous").onclick();assert.equal(t.loc.hash,"#gstm2_c4_conjugate");
t.els.detail.querySelector(".close").onclick();assert.equal(t.loc.hash,"");assert.equal(focused,t.card("gstm2_c4_conjugate"));
const edge=t.edges.find(e=>e.dataset.edge==="nqo1_bypass");for(const key of ["Enter"," "]){let called=false;edge.onkeydown({key,preventDefault:()=>{called=true}});assert(called);assert.equal(t.loc.hash,"#nqo1_bypass")}
const future=structuredClone(data);future.branches[0].layers.push("md_ensemble");
const desktop=make(future,1280);assert.equal(desktop.control("MD Ensembles").attrs["aria-pressed"],"false");
desktop.control("MD Ensembles").onclick();assert.equal(desktop.control("MD Ensembles").attrs["aria-pressed"],"true");
console.log(`PASS: ${data.branches.length} inspectors; verified-only, negative toggle, next/previous/close, keyboard SVG activation, mobile contract, context and future MD`);
