(() => {
  "use strict";
  const data=JSON.parse(document.getElementById('br17-data').textContent);
  const el=id=>document.getElementById(id);
  const desc=el('scenario'), focus=el('focus'), relation=el('relation');
  let scenario, node, selected, candidates=[];
  function make(tag,txt,cls){const e=document.createElement(tag);if(txt!=null)e.textContent=txt;if(cls)e.className=cls;return e;}
  function link(id){const a=make('a',id+' · '+data.atlas[id].title);a.href='../../visualization/atlas/index.html#observation='+encodeURIComponent(id);return a;}
  function tags(parent,heading,values,diff=false){parent.append(make('h4',heading));if(!values.length)parent.append(make('p','Ningún motivo registrado','small'));else for(const v of values)parent.append(make('span',v,diff?'chip different':'chip'));}
  function pairDist(a,b){
    const A=new Set(a.profile),B=new Set(b.profile);const common=[...A].filter(v=>B.has(v)),onlyA=[...A].filter(v=>!B.has(v)),onlyB=[...B].filter(v=>!A.has(v)),h=onlyA.length+onlyB.length;
    return {common,onlyA,onlyB,h,j:common.length+h?h/(common.length+h):0};
  }
  function populate(){
    scenario=data.scenarios[desc.value];let prev=focus.value;focus.replaceChildren();
    for(const r of [...scenario.nodes].sort((a,b)=>b.degree-a.degree||a.id.localeCompare(b.id))){
      const o=make('option',r.id+' · '+r.degree+' vecinos · '+data.atlas[r.id].title);o.value=r.id;focus.append(o);
    }
    if(scenario.nodes.some(r=>r.id===prev))focus.value=prev;
    update();
  }
  function renderPair(){
    const root=el('pair');root.replaceChildren();if(!selected){root.append(make('p','No hay vecinos para esta clase. Cambia de episodio o de distancia.'));return;}
    const b=scenario.nodes.find(r=>r.id===selected),dist=pairDist(node,b);
    const left=make('p');left.append(link(node.id));root.append(left);const right=make('p');right.append(link(b.id));root.append(right);
    root.append(make('p','Hamming = '+dist.h+' · Jaccard = '+dist.j.toFixed(4)+' · '+(dist.h===0?'Perfil idéntico':dist.h===1?'Cambio de un motivo':'Más de un cambio')));
    if(node.zero_source||b.zero_source)root.append(make('p','Al menos un registro tiene 67 ceros en la fuente; comparación exclusivamente matemática.','notice'));
    tags(root,'Motivos comunes',dist.common);tags(root,'Solo '+node.id,dist.onlyA,true);tags(root,'Solo '+b.id,dist.onlyB,true);
    const raw=make('details'),sum=make('summary','Ver etiquetas originales del atlas');raw.append(sum);
    tags(raw,node.id,data.atlas[node.id].tags);tags(raw,b.id,data.atlas[b.id].tags);root.append(raw);
  }
  function draw(){
    const svg=el('ego'),ns='http://www.w3.org/2000/svg';svg.replaceChildren();
    function s(tag,attrs,txt){let e=document.createElementNS(ns,tag);for(const [k,v]of Object.entries(attrs))e.setAttribute(k,v);if(txt)e.textContent=txt;svg.append(e);return e;}
    const shown=candidates.slice(0,32);
    const pos=(i)=>[170+129*Math.cos(i*2*Math.PI/Math.max(1,shown.length)-Math.PI/2),170+129*Math.sin(i*2*Math.PI/Math.max(1,shown.length)-Math.PI/2)];
    shown.forEach((b,i)=>{const [x,y]=pos(i);s('line',{x1:170,y1:170,x2:x,y2:y,stroke:b.id===selected?'#be7832':'#a2bdb3','stroke-width':b.id===selected?3:1});});
    shown.forEach((b,i)=>{const [x,y]=pos(i);const c=s('circle',{cx:x,cy:y,r:8,fill:b.id===selected?'#be7832':'#137973',tabindex:'0',role:'button','aria-label':b.id});c.onclick=()=>choose(b.id);c.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();choose(b.id);}};const t=document.createElementNS(ns,'title');t.textContent=b.id;c.append(t);});
    s('circle',{cx:170,cy:170,r:28,fill:'#17362d'});s('text',{x:170,y:173,'text-anchor':'middle',fill:'#fff','font-size':10},node.id);
    el('graph-caption').textContent=candidates.length+' vecinos · '+shown.length+' dibujados; lista completa debajo (la disposición no mide distancia).';
  }
  function choose(id){selected=id;renderPair();draw();for(const b of el('neighbors').querySelectorAll('button'))b.setAttribute('aria-pressed',String(b.dataset.id===id));}
  function update(){
    node=scenario.nodes.find(r=>r.id===focus.value);
    if(!node)return;
    const r=relation.value;
    let ids=r==='h1'?node.h1:r==='same'?node.same:r==='jaccard'?node.nearest_ids:r==='jpositive'?node.nonidentical_nearest_ids:node.hamming_positive_ids;
    const set=new Set(ids);candidates=scenario.nodes.filter(n=>set.has(n.id)).sort((a,b)=>pairDist(node,a).j-pairDist(node,b).j||a.id.localeCompare(b.id));
    selected=candidates[0]?.id||null;
    el('view-summary').textContent=scenario.label+': '+scenario.covered+'/'+scenario.n+' episodios con H1 · '+scenario.edges_count+' aristas · '+scenario.identical_pairs+' pares idénticos · seleccionado '+node.id+' ('+node.degree+' H1; '+node.identical_degree+' idénticos).';
    const grid=el('mosaic');grid.replaceChildren();const byId=new Map(scenario.nodes.map(r=>[r.id,r]));const max=Math.max(1,...scenario.nodes.map(r=>r.degree));
    for(let season=1;season<=31;season++)for(let e=1;e<=13;e++){
      const id='S'+String(season).padStart(2,'0')+'E'+String(e).padStart(2,'0'),item=byId.get(id),b=make('button',e);b.type='button';b.disabled=!item;b.setAttribute('aria-pressed',String(id===node.id));b.title=id+(item?' · grado '+item.degree:' · fuera de población');b.setAttribute('aria-label',b.title);
      if(item?.degree){b.style.backgroundColor='rgba(19,121,115,'+(0.14+.86*item.degree/max)+')';if(item.degree/max>.55)b.style.color='white';}
      if(item)b.onclick=()=>{focus.value=id;update();};grid.append(b);
    }
    const list=el('neighbors');list.replaceChildren();
    for(const n of candidates){const d=pairDist(node,n),b=make('button',n.id+' · H='+d.h+' · J='+d.j.toFixed(3)+' · '+data.atlas[n.id].title);b.dataset.id=n.id;b.setAttribute('aria-pressed',String(n.id===selected));b.onclick=()=>choose(n.id);list.append(b);}
    if(!candidates.length)list.append(make('p','Sin vecinos de esta clase.','small'));
    draw();renderPair();
  }
  for(const [id,s] of Object.entries(data.scenarios)){const o=make('option',s.label);o.value=id;desc.append(o);}
  desc.onchange=populate;focus.onchange=relation.onchange=update;
  el('reset').onclick=()=>{desc.value='host_content';focus.value='';relation.value='h1';populate();};
  el('download').onclick=()=>{
    const lines=[['a','b','hamming','jaccard','common','only_a','only_b'],...candidates.map(b=>{const d=pairDist(node,b);return [node.id,b.id,d.h,d.j,d.common.join(';'),d.onlyA.join(';'),d.onlyB.join(';')];})];
    const csv=lines.map(row=>row.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\n');
    const url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));const a=make('a');a.href=url;a.download='br17-'+desc.value+'-'+node.id+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
  };
  populate();
})();
