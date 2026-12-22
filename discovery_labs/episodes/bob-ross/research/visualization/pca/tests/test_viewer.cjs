// Minimal DOM harness; does not certify actual layout.
const fs=require("fs"),vm=require("vm"),assert=require("node:assert/strict"),path=require("path");
const src=fs.readFileSync(path.join(__dirname,"../viewer.js"),"utf8");
class E{constructor(tag){this.tag=tag;this.children=[];this.attrs={};this.dataset={};this.listeners={};this.value="";this.hidden=false;this._text=""}append(...xs){for(const x of xs){this.children.push(x);if(this.tag==="select"&&this.children.length===1)this.value=x.attrs.value}}replaceChildren(...xs){this.children=[];this._text="";this.value="";this.append(...xs)}set textContent(t){this._text=String(t);this.children=[]}get textContent(){return this._text+this.children.map(c=>typeof c==="string"?c:c.textContent).join("")}setAttribute(k,v){this.attrs[k]=String(v);if(k.startsWith("data-"))this.dataset[k.slice(5)]=String(v)}addEventListener(k,f){this.listeners[k]=f}fire(k){this.listeners[k]?.({key:"Enter",preventDefault(){}})}click(){this.onclick?.()}byTag(t){return this.children.flatMap(c=>c instanceof E?[...(c.tag===t?[c]:[]),...c.byTag(t)]:[])}}
function run(d){const ids={},get=id=>ids[id]??=new E(["pc","variant"].includes(id)?"select":"div"),pending=["scree","weights","scores","extremes","sensitivity","adversary"].map(k=>{const n=get(k);n.dataset.pending="Pendiente";return n});get("pca-data").textContent=JSON.stringify(d);get("selectors").hidden=true;get("export").hidden=true;get("angle").value=0;const document={getElementById:get,createElement:t=>new E(t),createElementNS:(_,t)=>new E(t),createTextNode:t=>t,querySelectorAll:()=>pending};vm.runInNewContext(src,{document,Node:E,console,Blob,URL,setTimeout});return get}
const empty=run(null);assert.equal(empty("selectors").hidden,true);assert.match(empty("scree").textContent,/SIN EVIDENCIA/);assert.equal(empty("scree").byTag("svg").length,0);
const g=run(JSON.parse(fs.readFileSync(process.argv[2],"utf8")));assert.match(g("status").textContent,/FIXTURE SINTÉTICO/);assert.equal(g("scores").byTag("circle").length,12);assert.equal(g("adversary").byTag("circle").length,12);assert.equal(g("extremes").byTag("button").length,9);assert.equal(new Set(g("extremes").byTag("button").map(b=>b.dataset.episode)).size,9);g("scores").byTag("circle")[0].fire("focus");assert.match(g("inspector").textContent,/FIX-01/);g("extremes").byTag("button")[8].click();assert.ok(g("inspector").textContent.includes(g("extremes").byTag("button")[8].dataset.episode));g("pc").value="PC2";g("pc").fire("change");assert.match(g("weights").textContent,/-0/);g("variant").value="standardized";g("variant").fire("change");assert.match(g("variant-meta").textContent,/standardized/);g("reset").click();assert.equal(g("variant").value,"centered");console.log("PASS: six pending views, fixture marks, inspector, extremes, components, variant and reset");
if(process.argv[3]){
 const payload=JSON.parse(fs.readFileSync(process.argv[3],"utf8")),r=run(payload);
 r("angle").value=0;r("angle").fire("input");assert.match(r("status").textContent,/SIN APROBACIÓN CIENTÍFICA/);
 assert.equal(r("variant").children.length,16);
 assert.equal(r("journey").byTag("circle").length,381);
 assert.match(r("direction-meta").textContent,/20[.,]913/);
 r("angle").value=90;r("angle").fire("input");assert.match(r("direction-meta").textContent,/PC2 × 1/);
 r("journey").byTag("circle")[0].fire("focus");assert.match(r("journey-inspector").textContent,/score proyectado/);
 r("variant").value="reduced_without_frame_centrado_378";r("variant").fire("change");assert.equal(r("journey").byTag("circle").length,378);
 r("reset").click();assert.equal(r("variant").value,payload.preview_default_id);assert.equal(r("angle").value,0);
 assert.equal(r("journey").byTag("circle").length,381);
 console.log("PASS: measured preview only, 16 variants, projection, inspector, sensitivity, reset");
}
