const test=require("node:test"),assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const E=path.resolve(__dirname,"../../..");
const core=require("../../../../../shared/visualization/adl-visual.js");
const pages=["research_guide.html","research/visualization/integration/cluster_review.html",...["00","01","02"].map(x=>"human_feedback/HF-"+x+"/v02/report.html")];
function configs(name){return JSON.parse(fs.readFileSync(path.join(E,name),"utf8").match(/<script type="application\/json" id="adl-report-charts">([\s\S]*?)<\/script>/)[1])}
test("all 18 real report configurations normalize without inventing rows",()=>{
 let count=0;for(const p of pages)for(const c of configs(p)){const n=core.normalize(c);count++;for(const v of n.views){const j=JSON.parse(core.exportView(n,v));assert.equal(j.context.n,v.context.n);assert.equal(j.chart.dataset_hash,n.chart.dataset_hash);}}
 assert.equal(count,18);
});
test("percent domain stays 0–100 across filters, rejects clipping",()=>{
 const c=configs(pages[1]).find(c=>c.chart.chart_id==="cluster-profile");
 const n=core.normalize(c);assert.deepEqual(core.sharedDomain(n,["value"],true),[0,100]);assert.equal(n.views.length,5);
 c.spec.valueDomain=[0,1];assert.throws(()=>core.normalize(c),/Dominio fijo/);
});
