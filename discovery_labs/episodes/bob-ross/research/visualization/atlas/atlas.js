"use strict";
(() => {
const D = JSON.parse(document.getElementById("atlas-data").textContent);
const episodes = D.episodes, byId = new Map(episodes.map(r => [r.id,r]));
const familyKeys = Object.keys(D.familyDefinitions);
const $ = id => document.getElementById(id);
const authorLabel = {host:"Anfitrión (GUEST=0)",steve:"Steve Ross (flag)",diane:"Diane Andre (flag)",unknown:"Invitado sin nombre registrado"};
const metricLabel = {jaccard:"Jaccard · 12 familias",euclidean:"Euclídea · 12 familias",without_tree:"Jaccard · sin árboles"};
const clusterColors = ["#cde0d0","#eddbc0","#cbddec","#e1d3e9"];
const colors = {host:"#cde0d0",guest:"#f2d8ae",zero:"#f2c7b7",alert:"#f2e4ae",none:"#eaede7",present:"#b9d8ce",absent:"#f1f3ef",rare:"#f1c7b4",uncommon:"#eeddbb",common:"#d7e3d3"};
const el = (tag, text, attrs={}) => {
  const e = document.createElement(tag);
  if (text !== null && text !== undefined) e.textContent = String(text);
  for (const [k,v] of Object.entries(attrs)) e.setAttribute(k,v);
  return e;
};
const name = key => D.familyDefinitions[key]?.label ?? key;
const option = (id, value, label) => $(id).append(el("option",label,{value}));
const group = (r, metric = $("metric").value) => r.clusters?.[metric] ?? null;
const isGuest = r => r.author !== "host";
const has = (r,motif) => !motif || (motif.startsWith("f:") ? r.families.includes(motif.slice(2)) : r.tags.includes(motif.slice(2)));
const profile = r => r.families.join("|");
const alert = r => r.zero || r.hierarchy.length || r.duplicateTitle.length;
const f = id => $(id).value;
const fieldIds = ["search","season","author","motif1","motif2","quality","rare","clusterFilter","metric","mode","component"];
let activeProfile = null, visible = episodes, visibleIds = new Set(episodes.map(r=>r.id));
let storage = null;
try { storage = localStorage; } catch (_) {}
function readUrl() { return new URLSearchParams(location.hash.slice(1)).get("observation"); }
function writeUrl(id) {
  const h = new URLSearchParams(location.hash.slice(1));
  h.set("observation",id);
  // replaceState is not allowed in some file:// contexts.
  try { history.replaceState(null,"","#"+h.toString()); } catch (_) { if(location.hash.slice(1)!==h.toString()) location.hash=h.toString(); }
}
const selection = ADLObservationSelection.createSelection({datasetId:D.datasetId,observations:episodes,storage,eventTarget:window,readUrl,writeUrl});
window.addEventListener("hashchange",()=>{const id=readUrl();if(id)selection.select(id);});
window.atlasSelection = selection;
// Same-window linked modules use the documented selection events; no implicit network or cross-origin messages.
for(let i=1;i<=31;i++)option("season",String(i),"Temporada "+i);
for(const id of ["motif1","motif2"]){
  const familyGroup=el("optgroup",null,{label:"12 familias"});
  const rawGroup=el("optgroup",null,{label:"64 etiquetas originales"});
  familyKeys.forEach(k=>familyGroup.append(el("option",name(k),{value:"f:"+k})));
  D.tags.forEach(k=>rawGroup.append(el("option",k,{value:"t:"+k})));
  $(id).append(familyGroup,rawGroup);
}
D.pairs.forEach((p,i)=>option("pair",String(i),name(p.a)+" · "+name(p.b)+" ("+p.observed+")"));
if(D.pca){
  option("mode","pca","Score de PCA");
  D.pca.components.forEach(c=>option("component",c,c));
}
const stat = (n,label) => {const d=el("div",null,{class:"stat"});d.append(el("strong",n),el("span",label));return d;};
$("summary").append(stat(episodes.length,"episodios del archivo"),stat(episodes.filter(r=>!isGuest(r)).length,"anfitrión según GUEST=0"),
 stat(episodes.filter(isGuest).length,"invitados según GUEST=1"),stat(episodes.filter(r=>r.zero).length,"filas con todos los indicadores en cero"));
familyKeys.forEach(k=>$("dictionary").append(el("div",name(k)+": "+D.familyDefinitions[k].columns.join(" OR "))));
const cells=new Map();
$("grid").append(el("div","T / E",{class:"axis col corner"}));
for(let i=1;i<=13;i++)$("grid").append(el("div",String(i).padStart(2,"0"),{class:"col"}));
for(let s=1;s<=31;s++){
  $("grid").append(el("div","T"+String(s).padStart(2,"0"),{class:"axis"}));
  for(let i=1;i<=13;i++){
    const r=byId.get("S"+String(s).padStart(2,"0")+"E"+String(i).padStart(2,"0"));
    const b=el("button",null,{type:"button",class:"cell","data-id":r.id,"aria-pressed":"false"});
    b.addEventListener("click",()=>selection.select(r.id));
    b.addEventListener("keydown",e=>{
      const move={ArrowLeft:-1,ArrowRight:1,ArrowUp:-13,ArrowDown:13}[e.key];
      if(move===undefined)return;
      e.preventDefault();const n=episodes[episodes.indexOf(r)+move];if(n){selection.select(n.id);cells.get(n.id).focus();}
    });
    cells.set(r.id,b);$("grid").append(b);
  }
}
function matching(r) {
  const search=f("search").trim().toLocaleLowerCase();
  if(search && !(r.id+" "+r.title).toLocaleLowerCase().includes(search))return false;
  if(f("season") && r.season!==Number(f("season")))return false;
  const a=f("author");
  if(a && (a==="guest"?!isGuest(r):r.author!==a))return false;
  if(!has(r,f("motif1")) || !has(r,f("motif2")))return false;
  const q=f("quality");
  if(q && !( {zero:r.zero,hierarchy:r.hierarchy.length>0,duplicate:r.duplicateTitle.length>0,any:!!alert(r),nonzero:!r.zero}[q] ))return false;
  if(f("rare") && r.profileSupport>Number(f("rare")))return false;
  if(activeProfile!==null && profile(r)!==activeProfile)return false;
  const g=f("clusterFilter");
  if(g && (g==="none"?group(r)!==null:group(r)!==Number(g)))return false;
  return true;
}
function pcaScore(r){return D.pca?.scores[r.id]?.[f("component")] ?? null;}
function pcaMax(){return D.pca?Math.max(0,...Object.values(D.pca.scores).map(x=>Math.abs(x[f("component")]))):0;}
function code(r,maxScore=0) {
  switch(f("mode")){
    case "author":return isGuest(r)?["I",colors.guest,"Invitado"]:["A",colors.host,"Anfitrión"];
    case "motif":return !f("motif1")?["—",colors.none,"Sin motivo seleccionado"]:has(r,f("motif1"))?["1",colors.present,"Presente"]:["0",colors.absent,"Cero registrado"];
    case "rarity":return r.profileSupport===1?["1",colors.rare,"Perfil único"]:r.profileSupport<=3?[String(r.profileSupport),colors.uncommon,"Soporte 2–3"]:[String(r.profileSupport),colors.common,"Soporte ≥4"];
    case "quality":return r.zero?["0",colors.zero,"Todos los indicadores cero"]:alert(r)?["!",colors.alert,"Alerta auditada"]:["·",colors.none,"Sin alerta auditada"];
    case "cluster":{const g=group(r);return g===null?["—",colors.none,"Sin asignación"]:[String(g+1),clusterColors[g],"Grupo "+(g+1)];}
    case "pca":{const v=pcaScore(r);if(v===null)return ["—",colors.none,"Sin score"];const t=maxScore?Math.abs(v)/maxScore:0;const target=v<0?[74,131,183]:[209,119,77];const rgb=target.map(c=>Math.round(247+(c-247)*t));return [(v>0?"+":v<0?"−":"0"),"rgb("+rgb.join(",")+")","Score "+v.toPrecision(6)];}
  }
  return ["—",colors.none,"Sin datos"];
}
function legend(){
  const m=f("mode");let items=[];
  if(m==="author")items=[["A · anfitrión",colors.host],["I · invitado",colors.guest]];
  if(m==="motif")items=f("motif1")?[["1 · presente",colors.present],["0 · cero registrado",colors.absent]]:[["— · elige un motivo",colors.none]];
  if(m==="rarity")items=[["1 · único",colors.rare],["2–3",colors.uncommon],["≥4 · frecuencia exacta (n/403)",colors.common]];
  if(m==="quality")items=[["0 · fila de ceros",colors.zero],["! · alerta auditada",colors.alert],["· sin alerta registrada",colors.none]];
  if(m==="cluster")items=[...clusterColors.map((c,i)=>["Grupo "+(i+1),c]),["— · sin asignación",colors.none]];
  if(m==="pca")items=[["− · negativo","#80a4ca"],["0 · centro","#f7f7f7"],["+ · positivo","#d79b7b"],["— · sin score",colors.none]];
  items.push(["Atenuado · fuera de filtros","#f0f1ed"]);
  $("legend").replaceChildren(...items.map(([label,color])=>{const s=el("span");const i=el("i",null,{class:"swatch","aria-hidden":"true"});i.style.background=color;s.append(i,document.createTextNode(label));return s;}));
}
function renderGrid(){
  const max=pcaMax();
  for(const r of episodes){
    const b=cells.get(r.id),[mark,color,description]=code(r,max);
    b.style.setProperty("--cell",color);
    b.classList.toggle("dim",!visibleIds.has(r.id));
    b.setAttribute("aria-pressed",String(selection.getId()===r.id));
    const label=r.id+" · "+r.title+" · "+description+(visibleIds.has(r.id)?" · coincide":" · fuera de filtros");
    b.setAttribute("aria-label",label);b.title=label;
    if(b.childNodes.length!==2){b.replaceChildren(el("span",String(r.number).padStart(2,"0")),el("span",mark,{class:"mark","aria-hidden":"true"}));}
    else b.lastChild.textContent=mark;
  }
}
function addLine(parent,title,content){const p=el("p");p.append(el("strong",title+" "),document.createTextNode(content));parent.append(p);}
function renderInspector(){
  const r=selection.get();if(!r)return;
  const d=$("inspect");d.replaceChildren(el("div",r.id,{class:"episode-id"}),el("div",r.title,{class:"episode-title"}),
    el("span",authorLabel[r.author],{class:"status-badge"}));
  addLine(d,"Temporada / episodio:",r.season+" / "+r.number);
  if(!visibleIds.has(r.id))d.append(el("p","Fuera del conjunto filtrado. La ficha permanece seleccionada.",{class:"alert"}));
  if(r.zero)d.append(el("p","Alerta: los 67 indicadores están registrados como 0. No significa que la pintura esté vacía.",{class:"alert"}));
  if(r.hierarchy.length)d.append(el("p","Excepción de diccionario: "+r.hierarchy.join("; ")+". Sin recodificación.",{class:"alert"}));
  if(r.duplicateTitle.length)d.append(el("p","Título compartido con "+r.duplicateTitle.filter(i=>i!==r.id).join(", ")+". ID único, no coincidencia de obras.",{class:"alert"}));
  d.append(el("p","Diagrama de atributos · no es una pintura",{class:"micro"}));
  const attrs=el("div",null,{class:"attribute-grid"});
  familyKeys.forEach(k=>{const yes=r.families.includes(k);attrs.append(el("span",name(k)+" "+(yes?"1":"0"),{class:"attribute"+(yes?" present":""),title:D.familyDefinitions[k].columns.join(" OR ")}));});
  d.append(attrs);
  addLine(d,"Perfil exacto:",r.profileSupport+"/403 episodios con las mismas 12 familias.");
  const tags=el("details");tags.open=true;tags.append(el("summary",r.tags.length+"/64 etiquetas no autorales positivas"));const chips=el("div",null,{class:"chips"});
  r.tags.forEach(k=>chips.append(el("span",k,{class:"chip"})));if(!r.tags.length)chips.append(el("span","Ninguna positiva registrada"));
  tags.append(chips,el("p","Las restantes etiquetas valen 0; no hay nulos de esquema.",{class:"micro"}));d.append(tags);
  const model=el("div",null,{class:"rule"});
  if(r.clusters){
    addLine(model,"Grupo:",(group(r)+1)+" · "+metricLabel[f("metric")]+".");
    if(f("metric")==="jaccard"){
      const representative=D.cluster.medoids[group(r)];
      const link=el("button",representative,{type:"button",class:"secondary"});
      link.addEventListener("click",()=>selection.select(representative));
      const p=el("p","Representante (medoid): ");p.append(link);model.append(p);
      const other=byId.get(representative), union=new Set([...r.families,...other.families]), inter=r.families.filter(k=>other.families.includes(k)).length;
      addLine(model,"Distancia Jaccard:",(union.size?1-inter/union.size:0).toFixed(3)+" (0 = mismo perfil).");
    }
    model.append(el("p","O1 exploratoria: los grupos no son estilos validados; su número no identifica el mismo grupo entre métricas.",{class:"micro"}));
  }else addLine(model,"Agrupamiento:","No medido en invitados (fuera de la población O1).");
  if(D.pca){
    const scores=D.pca.scores[r.id];
    addLine(model,"PCA:",scores?D.pca.model+" · "+Object.entries(scores).map(([k,v])=>k+" "+v.toPrecision(5)).join(" · "):"No medido en esta observación.");
  }else addLine(model,"PCA:","Sin scores integrados en esta versión; PR #20 en revisión.");
  d.append(model);
  const i=episodes.indexOf(r);
  $("prev").disabled=i===0;$("next").disabled=i===episodes.length-1;
  $("sameProfile").textContent=activeProfile===null?"Buscar perfil igual":"Quitar filtro de perfil";
}
function renderPair(){
  const p=D.pairs[Number(f("pair"))];
  const both=r=>r.families.includes(p.a)&&r.families.includes(p.b);
  const matches=visible.filter(r=>!isGuest(r)&&both(r)).length;
  const wrap=el("div",null,{class:"support-row"});
  wrap.append(stat(p.observed,"Coincidencias / "+p.n),stat(p.expected.toFixed(2),"Esperadas por independencia"),stat(p.lift===null?"—":p.lift.toFixed(3),"Lift · referencia 1"),stat(p.q.toPrecision(3),"q ajustado · 66 pares"));
  $("pairResult").replaceChildren(wrap,el("p",matches+" coincidencias de anfitrión en el conjunto filtrado actual ("+visible.length+" episodios, "+visible.filter(r=>!isGuest(r)).length+" GUEST=0)."));
  if(p.shared)$("pairResult").append(el("p","Dependencia de definición: "+p.shared,{class:"alert"}));
}
function renderHeat(){
  const header=el("thead"),hr=el("tr");
  ["Temporada / población","n",...familyKeys.map(name)].forEach(t=>hr.append(el("th",t,{scope:"col"})));
  header.append(hr);const body=el("tbody");
  for(let s=1;s<=31;s++){
    const current=visible.filter(r=>r.season===s);
    for(const [label,rows] of [["Total",current],["Anfitrión",current.filter(r=>!isGuest(r))],["Invitados",current.filter(isGuest)]]){
      const tr=el("tr",null,{"data-season":s,"data-population":label});
      tr.append(el("th","T"+String(s).padStart(2,"0")+" · "+label,{scope:"row"}),el("td",rows.length));
      familyKeys.forEach(k=>{const n=rows.filter(r=>r.families.includes(k)).length,rate=rows.length?n/rows.length:null;
        const cell=el("td",rate===null?"—":n+"/"+rows.length,{class:"heat","data-family":k,"aria-label":name(k)+": "+(rate===null?"sin observaciones":n+" de "+rows.length+", "+(rate*100).toFixed(1)+"%")});
        if(rate!==null){const c=[241,244,239].map((v,i)=>Math.round(v+([44,97,86][i]-v)*rate));cell.style.background="rgb("+c.join(",")+")";const luminance=c.map(v=>v/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((sum,v,i)=>sum+v*[.2126,.7152,.0722][i],0);cell.style.color=luminance<.179?"#fff":"#172c25";}tr.append(cell);
      });body.append(tr);
    }
  }$("heatmap").replaceChildren(header,body);
}
function renderModels(){
  const models=$("models");
  const n=visible.filter(r=>r.clusters!==null).length;
  const sizes=[0,1,2,3].map(k=>visible.filter(r=>group(r)===k).length);
  models.replaceChildren(el("p",D.cluster.method+" · población original 381 anfitriones, incluyendo las tres filas de ceros. "+D.cluster.status+"."));
  addLine(models,"Asignaciones visibles:",n+"/"+visible.length+"; "+sizes.map((v,i)=>"Grupo "+(i+1)+": "+v).join(" · ")+".");
  models.append(el("p","Cambiar métrica cambia los números de grupo, no implica equivalencia de identidad. El cálculo de segundo orden está retenido hasta el checkpoint de revisión humana HF-02."));
  if(D.pca)models.append(el("p","PCA: "+D.pca.model+" · "+D.pca.n+" scores en "+D.pca.population+" · fuente "+D.pca.source_ref+" · revisión "+D.pca.review_ref+". Un score es una coordenada, no calidad ni emoción."));
  else models.append(el("p","PCA (análisis de componentes principales): no hay scores integrados en main. Existe trabajo exploratorio en PR #20, aún borrador; no se muestran resultados de esa rama. Otros algoritmos y detectores de anomalías requieren resultados revisados. La anomalía de este atlas se limita a alertas auditadas y rareza descriptiva.",{class:"alert"}));
}
function renderRecords(){
  const header=el("thead"),hr=el("tr");["ID","Título","Temporada","Autoría","Perfil n/403","Etiquetas positivas","Asignación","Alerta"].forEach(k=>hr.append(el("th",k,{scope:"col"})));header.append(hr);
  const body=el("tbody");for(const r of visible){
    const tr=el("tr"),button=el("button",r.id,{type:"button",class:"secondary"});button.addEventListener("click",()=>{selection.select(r.id);$("inspector").scrollIntoView({block:"nearest"});});const td=el("td");td.append(button);tr.append(td);
    [r.title,r.season,authorLabel[r.author],r.profileSupport+"/403",r.tags.length,group(r)===null?"No medida":group(r)+1,r.zero?"Ceros":alert(r)?"Revisar":"—"].forEach(v=>tr.append(el("td",v)));body.append(tr);
  }$("records").replaceChildren(header,body);$("tableSummary").textContent="Consultar tabla accesible ("+visible.length+" registros)";
}
function refresh(){
  visible=episodes.filter(matching);visibleIds=new Set(visible.map(r=>r.id));
  $("count").textContent=visible.length+" / "+episodes.length;
  $("empty").hidden=visible.length!==0;
  $("pcaControl").hidden=f("mode")!=="pca";
  $("shared").textContent=activeProfile===null?"":"Filtro activo: perfil exacto de 12 familias. Se combina con los otros filtros.";
  legend();renderGrid();renderInspector();renderPair();renderHeat();renderModels();renderRecords();
}
function clearFilters(){for(const id of fieldIds){if(!["metric","mode","component"].includes(id))$(id).value="";}activeProfile=null;}
for(const id of fieldIds)$(id).addEventListener(id==="search"?"input":"change",refresh);
$("reset").addEventListener("click",()=>{clearFilters();$("mode").value="author";$("metric").value="jaccard";refresh();});
$("pair").addEventListener("change",renderPair);
$("applyPair").addEventListener("click",()=>{const p=D.pairs[Number(f("pair"))];clearFilters();$("author").value="host";$("motif1").value="f:"+p.a;$("motif2").value="f:"+p.b;$("mode").value="motif";refresh();$("explorer").scrollIntoView({block:"start"});});
$("sameProfile").addEventListener("click",()=>{activeProfile=activeProfile===null?profile(selection.get()):null;refresh();});
$("prev").addEventListener("click",()=>selection.select(episodes[episodes.indexOf(selection.get())-1].id));
$("next").addEventListener("click",()=>selection.select(episodes[episodes.indexOf(selection.get())+1].id));
selection.subscribe(()=>{renderGrid();renderInspector();});
$("share").addEventListener("click",async()=>{
  writeUrl(selection.getId());
  try{await navigator.clipboard.writeText(location.href);$("shared").textContent="Enlace copiado.";}
  catch(_){const input=el("input",null,{"aria-label":"Enlace a la observación",readonly:""});input.value=location.href;$("shared").replaceChildren(input);input.select();}
});
function download(name,type,content){const a=el("a",null,{download:name});a.href=URL.createObjectURL(new Blob([content],{type}));document.body.append(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove();},1000);}
function csvCell(value){let s=value==null?"":String(value);if(typeof value==="string"&&/^[=+\-@\t\r]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"';}
$("export").addEventListener("click",()=>{
  const pc=D.pca?.components??[];
  const header=["episode","title","season","episode_number","guest","steve_ross","diane_andre","zero_all_67","profile_support_of_403","hierarchy_alerts","duplicate_title_ids","jaccard_k4","euclidean_k4","without_tree_k4","is_jaccard_medoid",...familyKeys.map(k=>"family_"+k),...D.tags,...pc,"dataset_hash","source_commit"];
  const rows=visible.map(r=>[r.id,r.title,r.season,r.number,+isGuest(r),+(r.author==="steve"),+(r.author==="diane"),+r.zero,r.profileSupport,r.hierarchy.join(";"),r.duplicateTitle.join(";"),r.clusters?.jaccard,r.clusters?.euclidean,r.clusters?.without_tree,r.clusters?+r.clusters.medoid:null,...familyKeys.map(k=>+r.families.includes(k)),...D.tags.map(k=>+r.tags.includes(k)),...pc.map(k=>D.pca.scores[r.id]?.[k]),D.datasetHash,D.sourceCommit]);
  download("bob-ross-atlas.csv","text/csv;charset=utf-8","\ufeff"+[header,...rows].map(row=>row.map(csvCell).join(",")).join("\r\n")+"\r\n");
});
const xml = s => String(s).replace(/[<>&"']/g,c=>({"<":"&lt;",">":"&gt;","&":"&amp;",'"':"&quot;","'":"&apos;"}[c]));
$("exportGrid").addEventListener("click",()=>{
  const max=pcaMax(),out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1190" role="img" aria-labelledby="title desc"><title id="title">Atlas de episodios de Bob Ross</title><desc id="desc">31 temporadas por 13 episodios. '+visible.length+' de 403 coinciden con los filtros. Modo '+xml(f("mode"))+'.</desc><rect width="900" height="1190" fill="#fffefa"/><g font-family="sans-serif" fill="#20352f"><text x="24" y="30" font-size="20" font-weight="bold">Atlas Bob Ross · '+visible.length+'/403 · '+xml(f("mode"))+'</text><text x="24" y="51" font-size="12">'+xml(Array.from($("legend").children).map(x=>x.textContent).join(" | "))+'</text>'];
  for(let i=1;i<=13;i++)out.push('<text x="'+(75+(i-1)*61)+'" y="75" font-size="12">'+i+'</text>');
  for(let s=1;s<=31;s++)out.push('<text x="15" y="'+(107+(s-1)*32)+'" font-size="12">T'+s+'</text>');
  for(const r of episodes){const [mark,color]=code(r,max),x=62+(r.number-1)*61,y=88+(r.season-1)*32,vis=visibleIds.has(r.id);out.push('<g><title>'+xml(r.id+" · "+r.title)+'</title><rect x="'+x+'" y="'+y+'" width="56" height="28" rx="4" fill="'+(vis?color:"#f0f1ed")+'" stroke="'+(r.id===selection.getId()?"#20352f":"#b4c0b5")+'" stroke-width="'+(r.id===selection.getId()?3:1)+'"/><text x="'+(x+28)+'" y="'+(y+18)+'" text-anchor="middle" font-size="11">'+xml(r.number+" "+mark)+'</text></g>');}
  out.push('<text x="24" y="1112" font-size="12">FiveThirtyEight / Walt Hickey · CC BY 4.0 (datos) · orden ordinal</text><text x="24" y="1132" font-size="11">SHA-256 '+xml(D.datasetHash)+'</text><text x="24" y="1152" font-size="11">Sin imágenes · celdas atenuadas fuera del filtro. Ver CSV para valores exactos.</text></g></svg>');
  download("bob-ross-atlas.svg","image/svg+xml",out.join(""));
});
const sourceLink=el("a","CSV congelado de FiveThirtyEight",{href:D.sourceUrl});
$("source").append(sourceLink,document.createTextNode(" · fuente del repositorio: "+D.sourceCommit+" · huella del dataset: "+D.datasetHash));
for(const [path,hash] of Object.entries(D.sources))$("hashes").append(el("li",path+" · "+hash));
refresh();
})();
