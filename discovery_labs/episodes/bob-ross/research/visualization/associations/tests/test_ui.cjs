// DOM-light integration smoke test of the actual inline UI logic. Not browser QA.
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const payload=html.match(/<script id="payload" type="application\/json">([\s\S]*?)<\/script>/)[1];
const script=html.match(/<script>\s*([\s\S]*?)<\/script>/)[1];
const nodes=new Map();
function node(id){
 if(!nodes.has(id))nodes.set(id,{id,value:'',textContent:'',innerHTML:'',hidden:false,events:{},addEventListener(k,f){this.events[k]=f;},querySelectorAll(){return[];},scrollIntoView(){},focus(){},setAttribute(){}});
 return nodes.get(id);
}
node('payload').textContent=payload;
for(const id of ['direction','significance','dependence','season'])node(id).value='all';
for(const id of ['min-obs','min-exp'])node(id).value='0';
const D=JSON.parse(payload);
for(const f of [...D.families,...D.extra_labels])node('f-'+f.key).value='any';
let downloaded=null,href=null;
const context=vm.createContext({console,Blob,URL:{createObjectURL(b){downloaded=b;return'href';},revokeObjectURL(){}},setTimeout(){},document:{getElementById:node,querySelectorAll(){return[];},addEventListener(){},createElement(){return{click(){href=this.download;}};}}});
const run=s=>vm.runInContext(s,context);
run(script);
const count=()=>run('visiblePairs.length');
const shown=()=>run('shownEpisodes.length');
assert.equal(count(),66);
assert.equal((node('heatmap').innerHTML.match(/data-pair=/g)||[]).length,66);
assert.equal(shown(),20);
assert.match(node('pair-intro').textContent,/20/);
assert.match(node('pair-content').innerHTML,/Robustez por temporada e intervalo de lift no evaluados/);
node('direction').value='zero';node('direction').events.input();
assert.equal(count(),D.pairs.filter(p=>p.lift===0).length);
assert.ok(run('visiblePairs.every(p=>p.n===381)'));
node('min-obs').value='1';node('min-obs').events.input();
assert.equal(count(),0);assert.equal(node('empty-pairs').hidden,false);
node('reset').onclick();assert.equal(count(),66);
node('dependence').value='yes';node('dependence').events.input();
assert.equal(count(),1);assert.match(node('heatmap').innerHTML,/SNOWY_MOUNTAIN/);
run("showPair('montanas--nieve')");assert.match(node('pair-content').innerHTML,/Dependencia por construcción/);
run("showPair('arboles--rios')");assert.match(node('pair-content').innerHTML,/No definido/);
run("showPair('lagos--mar')");assert.equal(shown(),0);assert.match(node('episode-list').innerHTML,/No hay episodios/);
for(const p of D.pairs){
 for(const [a,b] of [[1,1],[1,0],[0,1],[0,0]]){
  run("setCombination(pairMap["+JSON.stringify(p.id)+"],"+a+","+b+")");
  assert.equal(shown(),p['n'+a+b],p.id+' '+a+b);
 }
}
run("showPair('cabin--winter')");assert.equal(shown(),28);assert.match(node('pair-content').innerHTML,/No aplica/);assert.match(node('robust-data').innerHTML,/378/);
node('clear-combo').onclick();assert.equal(shown(),381);
node('f-mar').value='1';node('f-rocas').value='1';node('f-sol').value='1';run('renderEpisodes()');
assert.equal(shown(),D.episodes.filter(e=>e.motifs.mar&&e.motifs.rocas&&e.motifs.sol).length);
node('clear-combo').onclick();node('episode-search').value='S09E10';node('episode-search').oninput();
assert.equal(shown(),1);run("selectedEpisode='S09E10';renderEpisodeCard()");assert.match(node('episode-card').innerHTML,/no es una pintura vacía/);
node('season').value='1';node('season').onchange();assert.equal(shown(),0);
node('clear-combo').onclick();node('download-episodes').onclick();assert.equal(href,'episodios-visualizados.csv');
(async()=>{let csv=await downloaded.text();assert.equal(csv.trim().split('\r\n').length,382);node('download-pairs').onclick();assert.equal(href,'parejas-visibles.csv');csv=await downloaded.text();assert.equal(csv.trim().split('\r\n').length,67); console.log('PASS: 66 heatmap cells, all 264 contingency queries, filters, zero/dependence/OR boundary, triple intersection, robust case, exact episode and CSV exports (DOM-light; not browser).');})().catch(e=>{console.error(e);process.exitCode=1;});
