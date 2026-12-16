/* AI Discovery Labs: local, dependency-free rendering of precomputed evidence.
 * No network, calculations of
 * scientific metrics, or implicit disclosure of observation fields.
 */
(function (root, factory) {
  "use strict";
  const api = factory();
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.ADLVisual = api;
})(globalThis, function () {
  "use strict";
  const NS = "http://www.w3.org/2000/svg";
  const TYPES = new Set(["bar", "line", "scatter", "interval", "heatmap"]);
  const isNum = v => typeof v === "number" && Number.isFinite(v);
  const own = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
  const check = (ok, msg) => { if (!ok) throw new Error(msg); };
  const missing = v => v === null || v === undefined;
  const display = v => missing(v) ? "Sin dato" : String(v);
  const fmt = v => isNum(v) ? new Intl.NumberFormat("es-MX", {maximumSignificantDigits: 6}).format(v) : display(v);
  const esc = s => String(s);
  const uniq = a => [...new Set(a)];
  const nonempty = x => typeof x === "string" && x.trim().length > 0;

  // Project BEFORE serialization/publication; never send raw private rows to the browser.
  function projectRows(rows, fields, idKey = "id") {
    check(Array.isArray(rows), "rows debe ser array");
    check(Array.isArray(fields) && fields.length > 0, "fields debe declarar columnas permitidas");
    const keys = fields.map(f => f.key);
    check(keys.every(nonempty) && new Set(keys).size === keys.length, "fields: claves únicas");
    check(keys.includes(idKey), "El identificador debe estar permitido");
    const ids = new Set();
    return rows.map((row, i) => {
      check(row && typeof row === "object" && !Array.isArray(row), "Fila inválida: " + i);
      const projected = Object.create(null);
      for (const k of keys) {
        const v = own(row, k) ? row[k] : null;
        check(v === null || typeof v === "string" || typeof v === "boolean" || isNum(v),
          "Valor no escalar/finito en " + k);
        projected[k] = v;
      }
      const id = projected[idKey];
      check(nonempty(id) && !ids.has(id), "ID vacío o duplicado: " + id);
      ids.add(id);
      return projected;
    });
  }

  // Strings with a spreadsheet formula prefix are escaped; numbers retain sign.
  function csvCell(v) {
    if (missing(v)) return "";
    let str = String(v);
    if (typeof v === "string" && /^[\s\u0000-\u001f]*[=+\-@]/u.test(str)) str = "'" + str;
    return /[",\r\n]/.test(str) ? '"' + str.replace(/"/g, '""') + '"' : str;
  }
  function toCSV(rows, fields) {
    // Unique headers, use stable keys, null is an empty cell rather than zero.
    return [fields.map(f => csvCell(f.key)).join(","),
      ...rows.map(r => fields.map(f => csvCell(r[f.key])).join(","))].join("\r\n") + "\r\n";
  }

  function domain(values, {zero = false, reference = null} = {}) {
    const a = values.filter(isNum);
    if (zero) a.push(0);
    if (isNum(reference)) a.push(reference);
    if (!a.length) return [0, 1];
    let lo = Infinity, hi = -Infinity;
    for (const v of a) {lo=Math.min(lo,v); hi=Math.max(hi,v);}
    if (lo === hi) {
      const pad = lo===0?1:Math.max(Math.abs(lo) * 0.1, 1e-9);
      lo -= pad; hi += pad;
    }
    check(isNum(lo)&&isNum(hi)&&isNum(hi-lo)&&hi>lo,"Dominio numérico fuera de rango");
    return [lo, hi];
  }
  const scale = (d, r) => x => r[0] + (x - d[0]) * (r[1] - r[0]) / (d[1] - d[0]);
  function ticks(d, n=5) { return Array.from({length:n}, (_,i)=> d[0]+(d[1]-d[0])*i/(n-1)); }
  function lineSegments(rows, xKey, yKey) {
    const segments = []; let part = [];
    for (const row of rows) {
      if (isNum(row[xKey]) && isNum(row[yKey])) part.push(row);
      else if (part.length) { segments.push(part); part = []; }
    }
    if (part.length) segments.push(part);
    return segments;
  }
  const CONTEXT = ["population", "n", "denominator", "unit", "baseline", "uncertainty"];
  const CHART_FIELDS=["chart_id","title","question_id","type","chart_path","data_source","dataset_hash","evidence_ref","code_ref",...CONTEXT,"alt_text","rights_status","mobile_checked","desktop_checked","adversarial"];
  const pick=(obj,keys)=>Object.fromEntries(keys.filter(k=>own(obj,k)).map(k=>[k,obj[k]]));
  function normalize(config) {
    check(config && typeof config === "object", "Configuración requerida");
    const {chart, spec, fields, views} = config;
    check(chart && ["chart_id","title","question_id","chart_path","data_source","evidence_ref","code_ref","alt_text"].every(k=>nonempty(chart[k])), "Metadatos incompletos");
    check(typeof chart.mobile_checked==="boolean" && typeof chart.desktop_checked==="boolean", "Indicadores QA requeridos");
    check(["DATA_ONLY","AUTHORIZED_IMAGE"].includes(chart.rights_status), "Derechos bloqueados/no declarados");
    check(spec && TYPES.has(spec.type), "Tipo visual no soportado");
    check(chart.type === spec.type, "Tipo de gráfica no coincide con el manifiesto");
    check(Array.isArray(fields) && fields.length>0 && fields.every(f => f && nonempty(f.key) && nonempty(f.label)), "fields requiere key y label");
    const idKey = config.idKey || "id";
    const keys = new Set(fields.map(f => f.key));
    const required = ({bar:["label","value"],interval:["label","value","lower","upper"],
      line:["x","y"],scatter:["x","y"],heatmap:["x","y","value"]})[spec.type];
    const configured = ["label","value","lower","upper","x","y"].filter(k=>own(spec,k));
    for (const k of required) check(keys.has(spec[k]), "Campo requerido: " + k);
    for (const k of configured) check(keys.has(spec[k]), "Campo no permitido: " + k);
    check(!spec.lower || ["interval","line","scatter"].includes(spec.type), "Límites no soportados para esta gráfica");
    check((spec.lower === undefined) === (spec.upper === undefined), "Declarar ambos límites");
    if (spec.type === "scatter" || spec.type === "line") {
      check(nonempty(spec.xLabel) && nonempty(spec.yLabel), "Etiquetas de ejes requeridas");
    } else if (spec.type === "heatmap") {
      check(nonempty(spec.xLabel) && nonempty(spec.yLabel), "Etiquetas de ejes requeridas");
    } else check(nonempty(spec.valueLabel), "Etiqueta de eje requerida");
    check(Array.isArray(views) && views.length>0, "Se necesitan vistas precalculadas");
    const viewIds = new Set();
    const normalized = views.map(v => {
      check(v && nonempty(v.id) && nonempty(v.label) && !viewIds.has(v.id), "Vista inválida/duplicada");
      viewIds.add(v.id);
      const c = v.context;
      check(c && CONTEXT.every(k=>k === "n" ? Number.isInteger(c.n) && c.n >= 0 : nonempty(c[k])),
        "Cada filtro requiere contexto completo (n, denominador, referencia, incertidumbre...)");
      check(c.reference_value === undefined || c.reference_value === null || isNum(c.reference_value), "Referencia numérica no finita");
      const rows = projectRows(v.rows,fields,idKey);
      check(!(c.n===0 && rows.length), "n=0 no admite marcas de evidencia");
      if(v === views[0]) for (const key of CONTEXT) check(c[key] === chart[key], "Contexto inicial no coincide: " + key);
      const seen = new Set(); let prev = -Infinity;
      for (const r of rows) {
        const numeric = spec.type === "heatmap" ? ["value"] : spec.type === "bar" ? ["value"] :
          spec.type === "interval" ? ["value","lower","upper"] : ["x","y",...(["lower","upper"].filter(k=>own(spec,k)))];
        for (const k of numeric) check(r[spec[k]] === null || isNum(r[spec[k]]), "Valor numérico inválido: " + spec[k]);
        if (spec.type === "line") {
          check(isNum(r[spec.x]) && r[spec.x] > prev, "Línea requiere x numérico, único y ascendente");
          prev = r[spec.x];
        }
        if (spec.type === "bar" || spec.type === "interval") {
          check(nonempty(r[spec.label]), "Etiqueta categórica requerida");
          check(!seen.has(r[spec.label]), "Categoría duplicada"); seen.add(r[spec.label]);
        }
        if (spec.type === "heatmap") {
          check(nonempty(r[spec.x]) && nonempty(r[spec.y]), "Categorías de heatmap requeridas");
          const cell=JSON.stringify([r[spec.x],r[spec.y]]);
          check(!seen.has(cell), "Celda duplicada"); seen.add(cell);
        }
        if (spec.lower && spec.upper) {
          const value=r[spec.value || spec.y], lo=r[spec.lower], hi=r[spec.upper];
          check((lo === null && hi === null) || (isNum(value)&&isNum(lo)&&isNum(hi)&&lo<=value&&value<=hi), "Intervalo inválido/no contiene estimación");
        }
      }
      return {id:v.id,label:v.label,context:pick(c,[...CONTEXT,"reference_value"]),rows};
    });
    if (spec.valueDomain !== undefined) {
      check(["bar","interval","heatmap"].includes(spec.type) && Array.isArray(spec.valueDomain) &&
        spec.valueDomain.length===2 && spec.valueDomain.every(isNum) &&
        spec.valueDomain[0]<spec.valueDomain[1] && isNum(spec.valueDomain[1]-spec.valueDomain[0]),"Dominio fijo inválido");
      const [lo,hi]=spec.valueDomain;
      check(spec.type!=="bar"||(lo<=0&&hi>=0),"Una barra debe incluir cero");
      for(const view of normalized){
        const values=view.rows.flatMap(r=>[r[spec.value],r[spec.lower],r[spec.upper]]);
        values.push(view.context.reference_value);
        check(values.filter(isNum).every(v=>lo<=v&&v<=hi),"Dominio fijo excluye datos o referencia");
      }
    }
    const inspectorFields=config.inspectorFields || fields.map(f=>f.key);
    check(Array.isArray(inspectorFields)&&inspectorFields.every(k=>keys.has(k)), "Inspector contiene campos no autorizados");
    return {chart:pick(chart,CHART_FIELDS), spec:{...spec,...(spec.valueDomain?{valueDomain:[...spec.valueDomain]}:{})}, fields:fields.map(f=>pick(f,["key","label"])), idKey, views:normalized, inspectorFields:[...inspectorFields]};
  }

  // All precomputed views share the same axis extent; changing the filter
  // cannot silently rescale a comparison. Each view still declares its own reference.
  function sharedDomain(conf, keys, zero=false, includeReferences=false) {
    if(conf.spec.valueDomain && keys.includes(conf.spec.value))return [...conf.spec.valueDomain];
    const values=[];
    for (const view of conf.views) {
      for (const row of view.rows) for (const k of keys) values.push(row[k]);
      if (includeReferences) values.push(view.context.reference_value);
    }
    return domain(values,{zero});
  }

  function exportView(conf, view) {
    const {chart,fields,idKey}=conf;
    return JSON.stringify({chart:{...chart},view_id:view.id,view_label:view.label,
      context:{...view.context},fields,id_key:idKey,rows:projectRows(view.rows,fields,idKey)},null,2)+"\n";
  }

  // Uses textContent/createElement, never innerHTML or string-interpolated markup.
  function element(tag, text, attrs={}) {
    const el=document.createElement(tag);
    if (text !== undefined && text !== null) el.textContent=esc(text);
    for(const [k,v] of Object.entries(attrs)) el.setAttribute(k,String(v));
    return el;
  }
  function svgEl(tag,attrs={},txt) {
    const el=document.createElementNS(NS,tag);
    for (const [k,v] of Object.entries(attrs)) el.setAttribute(k,String(v));
    if(txt!==undefined)el.textContent=String(txt);
    return el;
  }
  const add=(parent,tag,attrs,txt)=>{const el=svgEl(tag,attrs,txt);parent.append(el);return el;};
  const text=(svg,x,y,t,extra={})=>add(svg,"text",{x,y,...extra},t);
  const line=(svg,x1,y1,x2,y2,extra={})=>add(svg,"line",{x1,y1,x2,y2,...extra});
  function makeSVG(w,h,chart) {
    const svg=svgEl("svg",{width:w,height:h,viewBox:"0 0 "+w+" "+h,role:"group","aria-label":chart.title,"class":"adl-svg"});
    add(svg,"title",{},chart.title);
    add(svg,"desc",{},chart.alt_text);
    return svg;
  }
  function mark(svg,row,choose,idKey,label) {
    const g=add(svg,"g",{role:"button",tabindex:0,"aria-label":label,"aria-pressed":"false","data-mark-id":row[idKey],"class":"adl-mark"});
    add(g,"title",{},label);
    const chooseIt=()=>choose(row[idKey]);
    g.addEventListener("click",chooseIt);
    g.addEventListener("focus",chooseIt);
    g.addEventListener("pointerenter",e=>{if(e.pointerType==="mouse"||e.pointerType==="pen")chooseIt();});
    g.addEventListener("keydown",e=>{if(e.key===" "||e.key==="Enter"){e.preventDefault();chooseIt();}});
    return g;
  }
  const abbreviate = (s,n) => s.length>n?s.slice(0,n-1)+"…":s;
  function xAxis(svg,d,s,x0,x1,y,label) {
    line(svg,x0,y,x1,y,{class:"adl-axis"});
    for(const x of ticks(d,x1-x0<260?3:5)) {line(svg,s(x),y,s(x),y+4,{class:"adl-axis"});text(svg,s(x),y+17,fmt(x),{"text-anchor":"middle",class:"adl-tick"});}
    text(svg,(x0+x1)/2,y+36,label,{"text-anchor":"middle",class:"adl-axis-label"});
  }
  function refLine(svg,s,ref,y1,y2){if(isNum(ref))line(svg,s(ref),y1,s(ref),y2,{class:"adl-reference"});}
  function renderBars(conf,view,w,choose) {
    const {spec,chart,idKey}=conf, rows=view.rows;
    const interval = spec.type==="interval";
    const h = Math.max(148, rows.length*35+74), top=16, bottom=h-48;
    const labelWidth=Math.min(190,Math.max(92,w*0.34)), x0=labelWidth, x1=w-30;
    const ref=view.context.reference_value;
    const d=sharedDomain(conf,interval?[spec.value,spec.lower,spec.upper]:[spec.value],!interval,true);
    const sx=scale(d,[x0,x1]), svg=makeSVG(w,h,chart);
    xAxis(svg,d,sx,x0,x1,bottom,spec.valueLabel);
    if(!interval)line(svg,sx(0),top,sx(0),bottom,{class:"adl-axis"});
    refLine(svg,sx,ref,top,bottom);
    rows.forEach((r,i)=>{
      const y=top+16+i*35, v=r[spec.value], l=r[spec.label];
      text(svg,x0-8,y+4,abbreviate(l,Math.max(9,Math.floor((labelWidth-10)/7))),{"text-anchor":"end",class:"adl-label"});
      const a=l+": "+display(v)+(interval&&isNum(r[spec.lower])?" ["+r[spec.lower]+", "+r[spec.upper]+"]":"");
      const g=mark(svg,r,choose,idKey,a);
      add(g,"rect",{x:x0-4,y:y-15,width:x1-x0+10,height:30,fill:"transparent",class:"adl-hit"});
      if (v===null) {text(g,x0+4,y+4,"Sin dato",{class:"adl-missing"});return;}
      if(interval) {
        if(isNum(r[spec.lower])) {
          line(g,sx(r[spec.lower]),y,sx(r[spec.upper]),y,{class:"adl-interval"});
          for (const v of [r[spec.lower],r[spec.upper]])line(g,sx(v),y-5,sx(v),y+5,{class:"adl-interval"});
        }
        add(g,"circle",{cx:sx(v),cy:y,r:5,class:"adl-point"});
      } else if(v===0) add(g,"circle",{cx:sx(0),cy:y,r:4,class:"adl-point"});
      else add(g,"rect",{x:Math.min(sx(0),sx(v)),y:y-9,width:Math.abs(sx(v)-sx(0)),height:18,
        class:v<0?"adl-negative":"adl-bar"});
    });
    return svg;
  }
  function renderXY(conf,view,w,choose) {
    const {spec,chart,idKey}=conf,rows=view.rows,h=300,x0=60,x1=w-28,y0=20,y1=h-59;
    const dX=sharedDomain(conf,[spec.x]),dY=sharedDomain(conf,[spec.y,spec.lower,spec.upper],false,true);
    const sx=scale(dX,[x0,x1]),sy=scale(dY,[y1,y0]),svg=makeSVG(w,h,chart);
    xAxis(svg,dX,sx,x0,x1,y1,spec.xLabel);
    line(svg,x0,y0,x0,y1,{class:"adl-axis"});
    for(const v of ticks(dY)){line(svg,x0,sy(v),x1,sy(v),{class:"adl-grid"});text(svg,x0-6,sy(v)+4,fmt(v),{"text-anchor":"end",class:"adl-tick"});}
    text(svg,14,(y0+y1)/2,spec.yLabel,{transform:"rotate(-90 14 "+(y0+y1)/2+")","text-anchor":"middle",class:"adl-axis-label"});
    if(isNum(view.context.reference_value))line(svg,x0,sy(view.context.reference_value),x1,sy(view.context.reference_value),{class:"adl-reference"});
    if(spec.type==="line")for(const seg of lineSegments(rows,spec.x,spec.y)){
      if(seg.length>1)add(svg,"polyline",{points:seg.map(r=>sx(r[spec.x])+","+sy(r[spec.y])).join(" "),class:"adl-series",fill:"none"});
    }
    for(const r of rows)if(isNum(r[spec.x])&&isNum(r[spec.y])){
      const x=sx(r[spec.x]),y=sy(r[spec.y]);
      const g=mark(svg,r,choose,idKey,r[idKey]+": "+r[spec.x]+", "+r[spec.y]);
      if(spec.lower&&isNum(r[spec.lower])){
        line(g,x,sy(r[spec.lower]),x,sy(r[spec.upper]),{class:"adl-interval"});
        for(const v of [r[spec.lower],r[spec.upper]])line(g,x-5,sy(v),x+5,sy(v),{class:"adl-interval"});
      }
      add(g,"circle",{cx:x,cy:y,r:12,fill:"transparent",class:"adl-hit"});
      add(g,"circle",{cx:x,cy:y,r:5,class:"adl-point"});
    }
    return svg;
  }
  function cellColor(v,ref,lo,hi) {
    if(v===null)return "#e5e7eb";
    // A shared range keeps equal deviations equally saturated; exact values stay visible.
    if(isNum(ref)){
      const t=Math.abs(v-ref)/Math.max(Math.abs(ref-lo),Math.abs(hi-ref),1e-12);
      const target=v<ref?[166,63,39]:[21,99,108];
      return "rgb("+target.map(c=>Math.round(250+(c-250)*Math.min(1,t))).join(",")+")";
    }
    const t=(v-lo)/Math.max(hi-lo,1e-12);
    return "rgb("+[21,99,108].map(c=>Math.round(235+(c-235)*t)).join(",")+")";
  }
  function renderHeatmap(conf,view,w,choose) {
    const {spec,chart,idKey}=conf,rows=view.rows;
    const xs=uniq(rows.map(r=>r[spec.x])),ys=uniq(rows.map(r=>r[spec.y]));
    const left=112,top=52,cell=Math.max(54,Math.min(100,(w-left-16)/Math.max(xs.length,1)));
    w=Math.max(w,left+xs.length*cell+20);
    const h=Math.max(168,top+ys.length*38+45),svg=makeSVG(w,h,chart);
    const ref=view.context.reference_value;
    const [lo,hi]=sharedDomain(conf,[spec.value],false,true);
    const map=new Map(rows.map(r=>[JSON.stringify([r[spec.x],r[spec.y]]),r]));
    text(svg,left+(xs.length*cell)/2,13,spec.xLabel,{"text-anchor":"middle",class:"adl-axis-label"});
    xs.forEach((x,i)=>text(svg,left+i*cell+cell/2,39,abbreviate(x,Math.max(6,Math.floor(cell/7))),{"text-anchor":"middle",class:"adl-label"}));
    ys.forEach((y,j)=>{
      text(svg,left-8,top+j*38+23,abbreviate(y,14),{"text-anchor":"end",class:"adl-label"});
      xs.forEach((x,i)=>{
        const r=map.get(JSON.stringify([x,y])),v=r?r[spec.value]:null, xx=left+i*cell,yy=top+j*38;
        const g=r?mark(svg,r,choose,idKey,y+" / "+x+": "+display(v)):svg;
        add(g,"rect",{x:xx,y:yy,width:cell-2,height:36,fill:cellColor(v,ref,lo,hi),stroke:"#bac2c4",class:"adl-hit"});
        // A light, opaque backing keeps text readable even on the darkest cell.
        add(g,"rect",{x:xx+3,y:yy+8,width:cell-8,height:20,rx:3,fill:"#fff",opacity:.92});
        text(g,xx+cell/2,yy+22,v===null?"—":fmt(v),{"text-anchor":"middle",class:"adl-label"});
      });
    });
    text(svg,12,top+ys.length*38+18,"— sin dato · cero es un valor",{class:"adl-label"});
    text(svg,12,30,spec.yLabel,{class:"adl-axis-label"});
    text(svg,12,top+ys.length*38+34,(isNum(ref)?"Centro: "+fmt(ref)+" · ":"")+"Escala: "+fmt(lo)+" a "+fmt(hi),{class:"adl-label"});
    return svg;
  }

  function mount(root,rawConfig) {
    check(root&&root.nodeType===1,"Elemento raíz requerido");
    const conf=normalize(rawConfig);
    const {spec,chart,fields,idKey,views,inspectorFields}=conf;
    root.replaceChildren();root.classList.add("adl-visual");
    const heading=element("h2",chart.title),qid=element("p","Pregunta: "+chart.question_id,{class:"adl-qid"});
    root.append(heading,qid,element("p",chart.alt_text,{class:"adl-description"}));
    const toolbar=element("div",null,{class:"adl-toolbar"}),viewLabel=element("label","Vista ");
    const select=element("select",null,{"aria-label":"Vista de datos"});
    views.forEach(v=>select.append(element("option",v.label,{value:v.id})));
    viewLabel.append(select);
    const reset=element("button","Restablecer",{type:"button"});
    const exportBtn=element("button","Exportar CSV",{type:"button"});
    const jsonBtn=element("button","Exportar JSON",{type:"button"});
    toolbar.append(viewLabel,reset,exportBtn,jsonBtn);root.append(toolbar);
    const context=element("dl",null,{class:"adl-context","aria-label":"Contexto científico"});
    const status=element("p","",{class:"adl-status",role:"status","aria-live":"polite"});
    const chartBox=element("div",null,{class:"adl-chartbox",role:"region","aria-label":"Gráfica desplazable",tabindex:0});
    const inspector=element("section",null,{class:"adl-inspector","aria-label":"Inspector de observación","aria-live":"polite"});
    const tableDetails=element("details",null,{class:"adl-table-details"});
    tableDetails.append(element("summary","Datos exactos de la vista"));
    const tableBox=element("div",null,{class:"adl-tablebox",role:"region","aria-label":"Tabla desplazable",tabindex:0});
    tableDetails.append(tableBox);
    const provenance=element("details",null,{class:"adl-provenance"});
    provenance.append(element("summary","Evidencia y procedencia"));
    const pd=element("dl");
    const pfields=[["Gráfica",chart.chart_id],["Fuente",chart.data_source],["Evidencia",chart.evidence_ref],["Código",chart.code_ref],["Hash",chart.dataset_hash||"No registrado"],["Derechos",chart.rights_status]];
    pfields.forEach(([k,v])=>pd.append(element("dt",k),element("dd",v)));provenance.append(pd);
    root.append(context,status,chartBox,inspector,tableDetails,provenance);
    let active=views[0],selected=null,disposed=false,lastWidth=0;
    function inspect(id,emit=true) {
      const row=active.rows.find(r=>r[idKey]===id);
      if(!row)return false;
      const changed=selected!==id;
      selected=id;
      inspector.replaceChildren(element("h3","Observación · "+id));
      const dl=element("dl");
      inspectorFields.forEach(k=>dl.append(element("dt",fields.find(f=>f.key===k).label),element("dd",display(row[k]))));
      inspector.append(dl);
      for(const g of chartBox.querySelectorAll("[data-mark-id]"))g.setAttribute("aria-pressed",String(g.getAttribute("data-mark-id")===id));
      if(emit&&changed)root.dispatchEvent(new CustomEvent("adl:selection",{detail:{id,chartId:chart.chart_id,viewId:active.id},bubbles:true}));
      return true;
    }
    function clearSelection() {
      selected=null;inspector.replaceChildren(element("h3","Inspector de observación"),element("p","Selecciona una marca o el identificador en la tabla."));
    }
    function draw() {
      const width=Math.max(310,Math.floor(chartBox.clientWidth||root.clientWidth||640)-4);
      lastWidth=width;chartBox.replaceChildren();
      if(!active.rows.length) {chartBox.append(element("p","Sin datos en esta vista.",{class:"adl-empty"}));return;}
      const drawable=active.rows.some(r=> spec.type==="line"||spec.type==="scatter"?isNum(r[spec.x])&&isNum(r[spec.y]):isNum(r[spec.value]));
      if(!drawable)chartBox.append(element("p","No hay valores numéricos medidos en esta vista; consulta los registros disponibles.",{class:"adl-empty"}));
      const svg=(spec.type==="heatmap"?renderHeatmap:spec.type==="bar"||spec.type==="interval"?renderBars:renderXY)(conf,active,width,inspect);
      chartBox.append(svg);
      if(selected!==null)inspect(selected,false);
    }
    function render() {
      context.replaceChildren();
      const c=active.context;
      [["Población",c.population],["n",c.n],["Denominador",c.denominator],["Unidad",c.unit],["Referencia",c.baseline],["Incertidumbre",c.uncertainty],...(isNum(c.reference_value)?[["Valor de referencia",c.reference_value]]:[])].forEach(([k,v])=>context.append(element("dt",k),element("dd",display(v))));
      status.textContent=active.label+" · "+active.rows.length+" registros de presentación · n = "+c.n;
      clearSelection();draw();
      const tbl=element("table"),head=element("thead"),hr=element("tr");
      fields.forEach(f=>hr.append(element("th",f.label,{scope:"col"})));head.append(hr);tbl.append(head);
      const body=element("tbody");
      active.rows.forEach(r=>{
        const tr=element("tr");
        fields.forEach(f=>{
          const td=element("td");
          if(f.key===idKey){const b=element("button",r[idKey],{type:"button","aria-label":"Inspeccionar "+r[idKey]});b.addEventListener("click",()=>inspect(r[idKey]));td.append(b);}
          else td.textContent=display(r[f.key]);
          tr.append(td);
        });body.append(tr);
      });tbl.append(body);tableBox.replaceChildren(tbl);exportBtn.disabled=!active.rows.length;jsonBtn.disabled=!active.rows.length;
    }
    function setView(id) {
      const v=views.find(v=>v.id===id);
      if(!v)return false;
      active=v;select.value=v.id;render();return true;
    }
    function getCSV(){return toCSV(active.rows,fields);}
    select.addEventListener("change",()=>setView(select.value));
    reset.addEventListener("click",()=>setView(views[0].id));
    function download(content,extension,mime) {
      const blob=new Blob([content],{type:mime});
      const url=URL.createObjectURL(blob),a=element("a",null,{href:url,download:chart.chart_id.replace(/[^a-zA-Z0-9_-]/g,"_")+"-"+active.id.replace(/[^a-zA-Z0-9_-]/g,"_")+"."+extension});
      root.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
    }
    const getJSON=()=>exportView(conf,active);
    exportBtn.addEventListener("click",()=>download(getCSV(),"csv","text/csv;charset=utf-8"));
    jsonBtn.addEventListener("click",()=>download(getJSON(),"json","application/json;charset=utf-8"));
    render();
    const observer=typeof ResizeObserver==="function"?new ResizeObserver(()=>{
      if(!disposed&&Math.max(310,Math.floor(chartBox.clientWidth||root.clientWidth||640)-4)!==lastWidth)draw();
    }):null;
    if(observer)observer.observe(chartBox);
    return Object.freeze({setView,select:id=>inspect(id),getCSV,getJSON,getView:()=>active.id,destroy:()=>{disposed=true;if(observer)observer.disconnect();root.replaceChildren();}});
  }

  // For host pages that need a visible fail-closed error instead of an exception.
  function mountSafe(root,config) {
    try { return {ok:true,controller:mount(root,config)}; }
    catch (error) {
      root.replaceChildren(element("p","No se puede mostrar la visualización: configuración o evidencia inválida.",{role:"alert",class:"adl-empty"}));
      root.classList.add("adl-visual");
      return {ok:false,error};
    }
  }
  return Object.freeze({mount,mountSafe,projectRows,toCSV,normalize,domain,lineSegments,cellColor,sharedDomain,exportView});
});
