// Logic-only DOM fixture; no claim of browser/layout/keyboard/tap verification.
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const root=path.join(__dirname,'..');
const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const payload=html.match(/<script id="br17-data" type="application\/json">([\s\S]*?)<\/script>/)[1], data=JSON.parse(payload);
class E{
 constructor(tag){this.tag=tag;this.children=[];this.attrs={};this.style={};this.dataset={};this.value='';this._txt='';}
 set textContent(v){this._txt=String(v);this.children=[];}get textContent(){return this._txt+this.children.map(x=>x.textContent).join('');}
 append(...list){this.children.push(...list);if(this.tag==='select'&&!this.value&&list[0])this.value=list[0].value;}
 replaceChildren(...list){this._txt='';this.children=list;if(this.tag==='select')this.value='';}
 setAttribute(k,v){this.attrs[k]=String(v);}
 querySelectorAll(t){return this.children.filter(c=>c.tag===t);}
 click(){this.onclick?.();}
}
function setup(){
 const ids=[...html.matchAll(/<(\w+)[^>]*\bid="([^"]+)"[^>]*>/g)];const elems=Object.fromEntries(ids.map(([,t,i])=>[i,new E(t)]));elems['br17-data'].textContent=payload;
 elems.relation.value='h1';let downloaded=null;
 const doc={getElementById:i=>elems[i],createElement:t=>new E(t),createElementNS:(n,t)=>new E(t)};
 const sandbox={document:doc,URL:{createObjectURL:b=>{downloaded=b;return'blob:fake'},revokeObjectURL:()=>{}},Blob,setTimeout:()=>{},console};
 vm.runInNewContext(fs.readFileSync(path.join(root,'inspector.js'),'utf8'),sandbox);
 const set=(id,v)=>{elems[id].value=v;elems[id].onchange();};return {e:elems,set,getDownload:()=>downloaded};
}
test('seven scenarios, H1 H0, zero, Jaccard, graph and atlas links',()=>{
 const {e,set}=setup();assert.equal(e.mosaic.children.length,403);assert.equal(e.focus.children.length,381);assert.match(e['view-summary'].textContent,/340\/381/);assert.equal(e.neighbors.children.length,24);
 set('focus','S09E10');assert.match(e.pair.textContent,/No hay vecinos/);set('relation','same');assert.equal(e.neighbors.children.length,2);assert.match(e.pair.textContent,/67 ceros/);assert.match(e.pair.textContent,/Hamming = 0/);
 set('scenario','complete_content');assert.equal(e.focus.children.length,378);assert.match(e['view-summary'].textContent,/340\/378/);
 set('scenario','guest_content');assert.equal(e.focus.children.length,22);assert.match(e['view-summary'].textContent,/9\/22/);assert.equal(e.mosaic.children.filter(x=>!x.disabled).length,22);
 e.reset.click();set('focus','S01E01');set('relation','jpositive');assert.ok(e.neighbors.children.length>0);set('relation','h1');let target=e.neighbors.children.find(b=>b.dataset.id==='S02E10');assert.ok(target);target.click();assert.match(e.pair.textContent,/BUSHES/);assert.match(e.pair.textContent,/Hamming = 1/);
 assert.ok(e.pair.children[0].children[0].href.endsWith('#observation=S01E01'));assert.ok(e.pair.children[1].children[0].href.endsWith('#observation=S02E10'));
});
test('CSV contains only selected class and exact metrics',async()=>{const {e,set,getDownload}=setup();set('focus','S01E01');e.download.click();const text=await getDownload().text();assert.match(text,/"S01E01","S02E10","1","0.25"/);assert.equal(text.split('\n').length,data.scenarios.host_content.nodes.find(x=>x.id==='S01E01').degree+1);});

test('Los tres gráficos cumplen el contrato compartido', () => {
  const visual = require(path.resolve(root, '../../../../../shared/visualization/adl-visual.js'));
  const configs = JSON.parse(html.split('id="adl-report-charts">')[1].split('</script>')[0]);
  assert.deepEqual(configs.map(c => c.chart.chart_id),
    ['br17-representation', 'br17-motifs', 'br17-seasons']);
  for (const config of configs) visual.normalize(config);
});
