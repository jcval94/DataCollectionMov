'use strict';
const fs=require('node:fs'),path=require('node:path');
function concepts(l) {
 return [
  ['Conteo','0–3 s · Compara dos totales','3–7 s · Agrega intersección','Barras desde cero','Confundir total y permanencia'],
  ['Persiana','0–3 s · Fija cada estación en una columna','3–7 s · Revela el corte siguiente debajo','Una celda por estación y hora','Suponer que son las mismas bicis'],
  ['Lupa','0–3 s · Elige una estación','3–7 s · Inspecciona ambas lecturas','Indicador binario por par','Generalizar una selección']
 ].map(([name,first,next,encoding,risk],i)=>({name,first,next,encoding,risk,
    mode:l.synthetic?'simulation':'plan_only',claim:l.claim_id,evidence:l.evidence_id,
    input:'pares completos',effort:['bajo','medio','medio'][i],cost:null,fallback:'tabla de pares'}));
}
function render({bundle,ledger,review}){
 if(review?.decision!=='review'||require('./index.cjs').check(bundle,ledger).decision!=='review') throw Error('restricted');
 const rows=bundle.find(a=>a.artifact_id==='bikes:paired').payload.sample;
 const {a,b,both,n}=require('./index.cjs').summarize(rows);
 const context={population:'Estaciones simuladas',n,denominator:n+' estaciones',unit:'Estaciones',
   baseline:'08 h',uncertainty:'Ejemplo construido, sin inferencia.'};
 const config={chart:{...context,chart_id:'bikes:pair-v',question_id:ledger.question_id,type:'bar',title:'¿Cuántas tienen bici?',
    chart_path:'preview.html',data_source:'Simulación v1',code_ref:ledger.code,dataset_hash:ledger.dataset_hash,
    evidence_ref:ledger.evidence_id,rights_status:'DATA_ONLY',desktop_checked:false,mobile_checked:false,alt_text:ledger.statement},
    spec:{type:'bar',label:'id',value:'count',valueLabel:'Estaciones'},
    fields:[{key:'id',label:'Corte'},{key:'count',label:'Estaciones'}],inspectorFields:['id','count'],
    views:[{id:'all',label:'Disponibilidad',context,rows:[{id:'08 h',count:a},{id:'09 h',count:b},{id:'Ambas',count:both}]}]};
 const core=ext=>fs.readFileSync(path.join(__dirname,'../../visualization/adl-visual.'+ext),'utf8');
 return `<!doctype html><html lang="es"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
 <title>¿En cuáles hay bicis? · Ejemplo sintético</title><style>${core('css')}
 body{margin:auto;max-width:820px;padding:5vw;background:#faf7f0;color:#113548;font:17px/1.45 system-ui}
 h1{font: bold clamp(32px,5vw,54px)/1.05 Georgia;margin:.55em 0}
 .tag{color:#125f60;letter-spacing:.1em;font-size:13px;font-weight:bold}
 main>svg{width:100%;height:auto;display:block}
 details{background:white;border-radius:12px;padding:14px;margin:14px 0}summary{cursor:pointer;font-weight:bold}
 </style><main><div class="tag">SIMULACIÓN · MOVILIDAD / 01</div>
 <h1>El total no cambia.<br>¿Y tu estación?</h1>
 <p>Las columnas son estaciones. Cada punto indica que hay al menos una bici. El guion indica que no hay ninguna.</p>
 ${matrix(rows,360)}
 <details><summary>¿En cuáles encontrarías bici las dos veces?</summary>
 <p>${rows.filter(r=>r.h8&&r.h9).map(r=>r.station).join(' y ')}. La disponibilidad por sí sola no permite seguir viajes ni identificar bicicletas.</p></details>
 <section id="counts"></section></main><script>${core('js')}</script>
 <script>ADLVisual.mount(document.querySelector('#counts'),${JSON.stringify(config).replace(/</g,'\\u003c')})</script></html>`;
}
module.exports={concepts,render};

// Same matrix as the browser preview, also usable for static review.
function matrix(rows,width){
 require('./index.cjs').summarize(rows);
 if(rows.length!==10||![360,1280].includes(width)) throw Error('expected fixture and review width');
 const scale=width/360;
 const marks=[];
 for(const [j,k] of ['h8','h9'].entries()){
   const y=36+j*36;
   marks.push('<text x="20" y="'+(y+20)+'">0'+(8+j)+' h</text>');
   rows.forEach((r,i)=>{
     const x=44+31*i;
     if(!j) marks.push('<text x="'+(x+14)+'" y="24">'+r.station+'</text>');
     marks.push('<rect x="'+x+'" y="'+y+'" width="28" height="32" rx="4" fill="'+(r[k]?'#096560':'#ebe3d6')+'"/>');
     marks.push(r[k]?'<circle cx="'+(x+14)+'" cy="'+(y+16)+'" r="4" fill="white"/>':
       '<path d="M'+(x+10)+' '+(y+16)+'h8" stroke="#113548" stroke-width="2"/>');
   });
 }
 return '<svg xmlns="http://www.w3.org/2000/svg" width="'+width+'" height="'+Math.ceil(scale*140)+'" viewBox="0 0 360 140" role="img" aria-label="Simulación de estaciones a dos horas"><rect width="360" height="140" fill="#faf7f0"/><g text-anchor="middle" font-family="DejaVu Sans" font-size="13" fill="#113548"><text x="20" y="24">ID</text>'+marks.join('')+'<text x="180" y="127">Simulación · Punto = bici disponible</text></g></svg>';
}
module.exports.matrix=matrix;
if(require.main===module) console.log(matrix(require('./index.cjs').demo().bundle[0].payload.sample,Number(process.argv[2])));
