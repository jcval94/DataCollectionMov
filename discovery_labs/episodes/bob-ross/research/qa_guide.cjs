/* Static structure + shared renderer normalization; not browser QA. */
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const visual=require('../../../shared/visualization/adl-visual.js');
const page=fs.readFileSync(path.join(root,'research_guide.html'),'utf8');
const ids=[...page.matchAll(/\bid="([^"]+)"/g)].map(x=>x[1]);
// Ignore JS string literals when scanning real DOM by limiting to markup before scripts.
const markup=page.split('<script')[0]; const domIds=[...markup.matchAll(/\bid="([^"]+)"/g)].map(x=>x[1]);
assert.equal(domIds.length,new Set(domIds).size,'duplicate ids');
const bank=JSON.parse(fs.readFileSync(path.join(root,"entry_pack/questions_master.json"),"utf8")).questions;
assert.equal(page.match(/class="story-arc"/g).length,bank.length);
for(const q of bank)assert.ok(domIds.includes(q.id.toLowerCase()),q.id);
assert.equal(page.match(/id="preguntas"/g).length,1);
assert.ok(page.indexOf('id="contexto"')<page.indexOf('id="resumen"') && page.indexOf('id="resumen"')<page.indexOf('<figure'));
let checkedLinks=0;
for(const [,target] of markup.matchAll(/(?:href|src)="([^"]+)"/g)){
  if(target.startsWith('#'))assert.ok(domIds.includes(target.slice(1)),target);
  else if(!target.match(/^https?:/)) {
    const [file,fragment]=target.split("#");const destination=path.join(root,file);
    assert.ok(fs.existsSync(destination),target);
    if(fragment)assert.ok(fs.readFileSync(destination,"utf8").includes('id="'+fragment+'"'),target);
  }
  checkedLinks++;
}
let count=0;
for(const [,attributes,code] of page.matchAll(/<script([^>]*)>([\s\S]*?)<\/script>/g)){
  if(!attributes.includes('application/json'))new vm.Script(code);
  else {const data=JSON.parse(code);assert.equal(data.length,5);data.forEach(x=>{visual.normalize(x);assert.ok(domIds.includes(x.chart.chart_id));assert.ok(!x.chart.chart_id.startsWith('hf02'));count++;});}
}
assert.ok(!page.includes('id="research-data"'));
console.log(JSON.stringify({status:'PASS_STATIC_ONLY',cards:bank.length,charts:count,local_links_and_anchors:checkedLinks,browser:'NOT_VALIDATED'},null,2));
