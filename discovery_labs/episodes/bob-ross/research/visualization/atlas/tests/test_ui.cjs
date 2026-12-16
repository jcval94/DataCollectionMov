/* Executes the exact shipped JS with a tiny, deliberately non-rendering DOM fixture.
 * This is a functional fallback, NOT browser, accessibility, visual or touch QA. */
const test=require("node:test"),assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm"),path=require("node:path");
const base=path.join(__dirname,"..");
const D=JSON.parse(fs.readFileSync(path.join(base,"data/atlas.json")));
class Element extends EventTarget {
  constructor(tag,text=""){super();this.tag=tag;this.children=[];this.attrs={};this._text=text;this.value="";this.hidden=false;
    this.style={setProperty:(k,v)=>{this.style[k]=v}};const set=new Set();
    this.classList={toggle:(name,flag)=>flag?set.add(name):set.delete(name),contains:n=>set.has(n)};}
  get textContent(){return this._text+this.children.map(c=>c.textContent).join("");}
  set textContent(v){this._text=String(v);this.children=[];}
  get childNodes(){return this.children;} get lastChild(){return this.children.at(-1);}
  append(...c){this.children.push(...c);}
  setAttribute(k,v){this.attrs[k]=String(v);if(k==="value")this.value=String(v);}
  replaceChildren(...c){this._text="";this.children=c;}
  scrollIntoView(){} focus(){} select(){} remove(){} click(){this.dispatchEvent(new Event("click"));}
}
const setup=(data=D)=>{
  const ids=[...fs.readFileSync(path.join(base,"template.html"),"utf8").matchAll(/<(\w+)[^>]*\bid="([^"]+)"[^>]*>/g)];
  const elements=Object.fromEntries(ids.map(([,tag,id])=>[id,new Element(tag)]));
  elements["atlas-data"].textContent=JSON.stringify(data);
  elements.metric.value="jaccard";elements.mode.value="author";elements.pair.value="0";
  const storage=new Map(),location={hash:"#observation=S14E08",href:"file:///atlas.html"};
  const doc={getElementById:id=>elements[id],createElement:tag=>new Element(tag),createTextNode:text=>new Element("#text",text),body:new Element("body")};
  const window=new EventTarget();
  const sandbox={window,document:doc,location,history:{replaceState:(a,b,v)=>location.hash=v},localStorage:{getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v)},
    URLSearchParams,CustomEvent,Event,Set,Map,console};
  vm.createContext(sandbox);
  for(const f of ["../../../../../shared/visualization/observation-selection.js","../../../../../shared/visualization/adl-visual.js","atlas.js"])vm.runInContext(fs.readFileSync(path.join(base,f),"utf8"),sandbox,{filename:f});
  const set=(id,value,type="change")=>{elements[id].value=value;elements[id].dispatchEvent(new Event(type));};
  return {elements,window,location,set};
};
test("actual application JS: grid, data filters, fixed pair reference, empty, persistent selection and heatmap",()=>{
  const {elements:e,window:w,location:l,set}=setup();
  assert.equal(e.grid.children.filter(c=>c.attrs["data-id"]).length,403);
  assert.equal(e.count.textContent,"403 / 403");
  assert.equal(w.atlasSelection.getId(),"S14E08");
  set("author","guest");assert.equal(e.count.textContent,"22 / 403");
  assert.equal(w.atlasSelection.getId(),"S14E08");assert.match(e.inspect.textContent,/Fuera del conjunto filtrado/);
  set("author","unknown");assert.equal(e.count.textContent,"10 / 403");
  e.reset.click();set("quality","zero");assert.equal(e.count.textContent,"3 / 403");
  set("season","1");assert.equal(e.count.textContent,"0 / 403");assert.equal(e.empty.hidden,false);
  e.reset.click();set("season","14");assert.equal(e.count.textContent,"13 / 403");
  let body=e.heatmap.children[1];assert.equal(body.children.length,93);
  let row=body.children.find(r=>r.attrs["data-season"]==="14"&&r.attrs["data-population"]==="Total");
  assert.equal(row.children[1].textContent,"13");
  assert.equal(body.children[0].children[2].textContent,"—");
  e.reset.click();set("clusterFilter","none");assert.equal(e.count.textContent,"22 / 403");
  e.reset.click();let pair=D.pairs.findIndex(p=>p.observed>0&&p.observed<5);set("pair",String(pair));e.applyPair.click();
  assert.equal(e.count.textContent,D.pairs[pair].observed+" / 403");
  const target=e.grid.children.find(c=>c.attrs["data-id"]==="S09E10");target.click();assert.equal(w.atlasSelection.getId(),"S09E10");
  assert.match(e.inspect.textContent,/67 indicadores/);assert.equal(l.hash,"#observation=S09E10");
  w.dispatchEvent(new CustomEvent("adl:select-observation",{detail:{version:1,datasetId:"bob-ross",observationId:"S01E02",source:"association"}}));
  assert.equal(w.atlasSelection.getId(),"S01E02");
  e.reset.click();e.sameProfile.click();assert.equal(e.count.textContent,D.episodes.find(r=>r.id==="S01E02").profileSupport+" / 403");
});
test("PCA layer only renders real provided numeric data; synthetic fixture is not published",()=>{
  const fixture={...D,pca:{model:"SYNTHETIC_TEST",n:1,population:"fixture",source_ref:"fixture",review_ref:"fixture",components:["PC1"],scores:{S01E01:{PC1:1.25}}}};
  const {elements:e,window:w,set}=setup(fixture);
  set("component","PC1");set("mode","pca");
  assert.equal(e.pcaControl.hidden,false);
  w.atlasSelection.select("S01E01");
  assert.match(e.inspect.textContent,/PC1 1.2500/);
  w.atlasSelection.select("S01E02");
  assert.match(e.inspect.textContent,/No medido en esta observación/);
});
